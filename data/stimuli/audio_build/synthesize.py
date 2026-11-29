"""Synthesize the audio for the v2 stimulus sets with OpenAI text-to-speech.

Settings follow the paper (Appendix B.3): gpt-4o-mini-tts, voice "marin", with a style
instruction asking for a slow, deliberate pace, long pauses at sentence ends, and stronger
emphasis on key facts and figures. The paper gives the instruction only in paraphrase;
INSTRUCTIONS below is the exact text sent for v2. Output is the API's default MP3
(24 kHz mono, as in the four published topics).

Names. Invented names came out differently from one generation to the next ("Sanneth" as
SAN-uth in one file, SAN-if in another). pronunciations.json gives, per topic, a respelling of
each name that is sent to the TTS in its place; the texts themselves are unchanged.

Checking. The model sometimes drops a passage's last sentence, and occasionally misreads a word
or a number (1652 as 1862). Every file is transcribed (gpt-4o-transcribe) and compared with its
text, and generated again, up to MAX_ATTEMPTS times, if a phrase is missing or added, a number
differs, or an ordinary word changes. Names and British spellings may differ.

Fallback. If every attempt drops the last sentence, the passage is generated with a throwaway
sentence (TAIL) after it, and the recording is cut between the real last sentence and the
throwaway one, using word timings from whisper-1. The cut file is checked like any other. The
real last sentence is then not read as the end of the passage, so listen to these files; they are
marked "method": "trimmed" in synthesis.json.

Each topic's audio/synthesis.json records the settings, the respellings, a hash of each text,
the accepted transcript and the number of attempts, so a file is regenerated only when its text
or the settings change (or --force).

    python data/stimuli/audio_build/synthesize.py                 # all v2 topics
    python data/stimuli/audio_build/synthesize.py bridges lakes   # some topics
    python data/stimuli/audio_build/synthesize.py --dry-run       # list what would be made

Reads the key from OPENAI_API_KEY.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import http.client
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STIMULI = HERE.parent

MODEL = "gpt-4o-mini-tts"
VOICE = "marin"
RESPONSE_FORMAT = "mp3"
INSTRUCTIONS = (
    "Read this passage aloud to a listener who will hear it only once. "
    "Speak at a slow, deliberate pace. "
    "Leave a long pause at the end of every sentence. "
    "Give stronger emphasis to key facts and figures: names, numbers, colours and other specific details."
)
SETTINGS = {"model": MODEL, "voice": VOICE, "response_format": RESPONSE_FORMAT, "instructions": INSTRUCTIONS}

VERSIONS = ["control_nofiller", "control", "control_longfiller", "repeat_short", "repeat_long", "distractor"]
URL = "https://api.openai.com/v1/audio/speech"
TRANSCRIBE_URL = "https://api.openai.com/v1/audio/transcriptions"
TRANSCRIBE_MODEL = "gpt-4o-transcribe"
MAX_ATTEMPTS = 10
ACCEPT_CLOSEST = False  # --accept-closest: if no attempt is in RATE_BAND, keep the nearest one that passes the check
FALLBACK_ATTEMPTS = 4
TAIL = "Thank you for listening. This is the end of the passage."  # two sentences: the last one is the one dropped
PRONUNCIATIONS = HERE / "pronunciations.json"
# Speaking rate, words per minute. The TTS rate varies from file to file (124 to 192 in the first
# full run), so versions of one topic could differ in pace as well as in content. A file outside
# this band counts as a failed attempt. Not part of the recorded settings: changing it remakes only
# the files whose recorded rate falls outside the new band.
RATE_BAND = (145.0, 165.0)

_print_lock = threading.Lock()


def log(msg: str) -> None:
    with _print_lock:
        print(msg, flush=True)


# --- texts -------------------------------------------------------------------------------------

def v2_topics() -> list[str]:
    return sorted(p.parent.parent.name for p in STIMULI.glob("*/texts/control_nofiller.md"))


def read_text(path: Path) -> str:
    """Paragraphs joined by a blank line, whitespace inside each paragraph collapsed."""
    paras = [" ".join(p.split()) for p in path.read_text(encoding="utf-8").split("\n\n")]
    return "\n\n".join(p for p in paras if p)


def respellings(topic: str) -> dict[str, str]:
    table = json.loads(PRONUNCIATIONS.read_text(encoding="utf-8"))
    return table.get(topic, {})


def respell(text: str, table: dict[str, str]) -> str:
    """Put each name's respelling in its place, keeping a capital first letter and a following 's."""
    for name, spoken in table.items():
        def sub(m: re.Match) -> str:
            word = m.group(0)
            return spoken[0].upper() + spoken[1:] if word[0].isupper() else spoken[0].lower() + spoken[1:]
        text = re.sub(rf"\b{re.escape(name)}(?=\b|'s)", sub, text, flags=re.IGNORECASE)
    return text


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# --- API ---------------------------------------------------------------------------------------

def _post(req_factory, retries: int = 4) -> bytes:
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req_factory(), timeout=300) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:500]
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(2 ** (attempt + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {msg}") from None
        except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException):
            if attempt < retries:
                time.sleep(2 ** (attempt + 1))
                continue
            raise
    raise AssertionError("unreachable")


def synthesize(text: str, key: str) -> bytes:
    body = json.dumps({"input": text, **SETTINGS}).encode("utf-8")
    return _post(lambda: urllib.request.Request(
        URL, data=body, method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}))


def _transcription(path: Path, key: str, fields: dict[str, str]) -> dict:
    boundary = "----mirelons" + hashlib.md5(path.name.encode()).hexdigest()
    parts = [f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
             for k, v in fields.items()]
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{path.name}"\r\n'
                 f"Content-Type: audio/mpeg\r\n\r\n".encode() + path.read_bytes() + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    body = b"".join(parts)
    return json.loads(_post(lambda: urllib.request.Request(
        TRANSCRIBE_URL, data=body, method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": f"multipart/form-data; boundary={boundary}"})))


def transcribe(path: Path, key: str) -> str:
    return _transcription(path, key, {"model": TRANSCRIBE_MODEL})["text"]


def timed_words(path: Path, key: str) -> list[dict]:
    """[{word, start, end}] from whisper-1."""
    return _transcription(path, key, {"model": "whisper-1", "response_format": "verbose_json",
                                      "timestamp_granularities[]": "word"})["words"]


def duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return round(float(out.stdout.strip()), 3)


# --- checking ----------------------------------------------------------------------------------

_UNITS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
    "sixteen seventeen eighteen nineteen".split())}
_TENS = {w: 10 * i for i, w in enumerate("_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if w != "_"}


def _numbers_to_digits(ws: list[str]) -> list[str]:
    """'thirty eight' -> '38', so spelled-out numbers in a text match the digits a transcriber writes."""
    out: list[str] = []
    i = 0
    while i < len(ws):
        w = ws[i]
        if w in _TENS:
            n = _TENS[w]
            if i + 1 < len(ws) and ws[i + 1] in _UNITS and _UNITS[ws[i + 1]] < 10:
                n += _UNITS[ws[i + 1]]
                i += 1
            out.append(str(n))
        elif w in _UNITS and w not in ("one", "zero"):  # "one" is too often not a number
            out.append(str(_UNITS[w]))
        else:
            out.append(w)
        i += 1
    return out


def words(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))  # coupé -> coupe
    return _numbers_to_digits(re.sub(r"[^a-z0-9' ]", " ", text.lower().replace("-", " ")).split())


def spelling_variant(a: str, b: str) -> bool:
    """British/American spelling or spacing only: "flavour"/"flavor", "oak woods"/"oakwoods"."""
    a, b = a.replace(" ", ""), b.replace(" ", "")
    return a == b or a.replace("our", "or") == b


def name_words(text: str, table: dict[str, str]) -> set[str]:
    """Words the check treats as names: capitalised words in the text and every name in the table."""
    out = {w.lower() for w in re.findall(r"\b[A-Z][a-z']+", text)}
    for name in table:
        out.update(words(name))
    return out | {w + "'s" for w in out}


def differences(text: str, transcript: str, names: set[str]) -> list[tuple[str, int, int, str, str]]:
    """Differences that point to an error in the audio: (op, i1, i2, text words, audio words).

    Flagged: a dropped or added phrase; any difference touching a number; a changed ordinary word
    of four or more letters ("drum" heard as "brum") unless it is only a spelling variant.
    Not flagged: names, which the transcriber spells its own way ("Selvarite" as "selverite"),
    a name run together with the next word ("Rothney ware" as "rothneyware"), and short words.
    """
    ref, hyp = words(text), words(transcript)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, hyp, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        r, h = ref[i1:i2], hyp[j1:j2]
        rs, hs = " ".join(r), " ".join(h)
        if spelling_variant(rs, hs):
            continue
        numeric = any(ch.isdigit() for ch in rs + hs)
        long_phrase = (op in ("delete", "insert") and max(len(r), len(h)) >= 2) or max(len(r), len(h)) >= 3
        has_name = any(w in names for w in r)
        content = any(len(w) >= 4 and w not in names for w in r)
        if numeric or long_phrase or (op == "replace" and content and not (has_name and len(r) <= 2)):
            out.append((op, i1, i2, rs, hs))
    return out


def rate(text: str, path: Path) -> float:
    return round(len(text.split()) / duration(path) * 60, 1)


def in_band(wpm: float) -> bool:
    return RATE_BAND[0] <= wpm <= RATE_BAND[1]


def describe(diffs) -> str:
    return "; ".join(f"{op}: text '{rs}' / audio '{hs}'" for op, _, _, rs, hs in diffs)


def only_end_dropped(text: str, diffs) -> bool:
    n = len(words(text))
    return bool(diffs) and all(op == "delete" and i2 == n for op, _, i2, _, _ in diffs)


# --- making one file ---------------------------------------------------------------------------

def encode(src: Path, dst: Path, cut: float | None = None) -> None:
    args = ["ffmpeg", "-v", "error", "-y", "-i", str(src)]
    if cut is not None:
        args += ["-t", f"{cut:.3f}", "-af", f"afade=t=out:st={max(0.0, cut - 0.05):.3f}:d=0.05"]
    args += ["-ar", "24000", "-ac", "1", "-b:a", "128k", str(dst)]
    subprocess.run(args, check=True)


def trimmed(text: str, spoken: str, key: str, tmp: Path) -> tuple[bytes, float] | None:
    """Generate the passage with TAIL after it and cut TAIL off. None if the cut could not be placed."""
    raw = tmp / "tail_raw.mp3"
    raw.write_bytes(synthesize(spoken + "\n\n" + TAIL, key))
    timed = timed_words(raw, key)
    flat = [(tok, w["start"], w["end"]) for w in timed for tok in words(w["word"])]
    ref = words(text) + words(TAIL)
    n_text = len(words(text))
    last_end = first_tail = None
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, [t for t, _, _ in flat], autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                if i1 + k == n_text - 1:
                    last_end = flat[j1 + k][2]
                if i1 + k == n_text and first_tail is None:
                    first_tail = flat[j1 + k][1]
    if last_end is None or first_tail is None or first_tail <= last_end:
        return None
    cut = min((last_end + first_tail) / 2, last_end + 0.7)
    out = tmp / "tail_cut.mp3"
    encode(raw, out, cut)
    return out.read_bytes(), round(cut, 3)


def make(text: str, spoken: str, names: set[str], key: str, out: Path, label: str) -> dict | None:
    """Write out; return its record, or None if no attempt passed the check."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        diffs = []
        best = None  # (distance from the band, audio, record) of the best attempt that failed only on rate

        def keep(wpm: float, record: dict) -> None:
            nonlocal best
            gap = RATE_BAND[0] - wpm if wpm < RATE_BAND[0] else wpm - RATE_BAND[1]
            if best is None or gap < best[0]:
                best = (gap, out.read_bytes(), record)

        def closest() -> dict | None:
            if not ACCEPT_CLOSEST or best is None:
                return None
            out.write_bytes(best[1])
            log(f"  {label}: keeping the closest attempt, {best[2]['words_per_minute_at_accept']:.0f} words per minute")
            return {**best[2], "rate_exception": True}

        for attempt in range(1, MAX_ATTEMPTS + 1):
            out.write_bytes(synthesize(spoken, key))
            transcript = transcribe(out, key)
            diffs = differences(text, transcript, names)
            wpm = rate(text, out)
            if not diffs and in_band(wpm):
                return {"method": "direct", "attempts": attempt, "transcript": transcript}
            if diffs:
                ending_only = only_end_dropped(text, diffs)
                log(f"  {label}: attempt {attempt} rejected: {describe(diffs)}")
            else:
                keep(wpm, {"method": "direct", "attempts": attempt, "transcript": transcript,
                           "words_per_minute_at_accept": wpm})
                log(f"  {label}: attempt {attempt} rejected: {wpm:.0f} words per minute")
        if not diffs or not ending_only:
            return closest()
        for attempt in range(1, FALLBACK_ATTEMPTS + 1):
            got = trimmed(text, spoken, key, tmp)
            if got is None:
                log(f"  {label}: fallback {attempt}: could not place the cut")
                continue
            audio, cut = got
            out.write_bytes(audio)
            transcript = transcribe(out, key)
            diffs = differences(text, transcript, names)
            wpm = rate(text, out)
            if not diffs and not in_band(wpm):
                keep(wpm, {"method": "trimmed", "attempts": MAX_ATTEMPTS + attempt, "cut_at_s": cut, "tail": TAIL,
                           "transcript": transcript, "words_per_minute_at_accept": wpm})
                log(f"  {label}: fallback {attempt} rejected: {wpm:.0f} words per minute")
                continue
            if not diffs:
                return {"method": "trimmed", "attempts": MAX_ATTEMPTS + attempt, "cut_at_s": cut, "tail": TAIL,
                        "transcript": transcript}
            log(f"  {label}: fallback {attempt} rejected: {describe(diffs)}")
        return closest()


def do_topic(topic: str, key: str, force: bool, dry_run: bool) -> tuple[int, int, list[str]]:
    tdir, adir = STIMULI / topic, STIMULI / topic / "audio"
    manifest_path = adir / "synthesis.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"files": {}}
    table = respellings(topic)
    settings = {**SETTINGS, "respellings": table}
    if manifest.get("settings") != settings:
        manifest = {"settings": settings, "files": {}}  # settings changed: every file is remade
    made = skipped = 0
    failed: list[str] = []
    for version in VERSIONS:
        label = f"{topic}/{version}"
        text = read_text(tdir / "texts" / f"{version}.md")
        out = adir / f"{version}.mp3"
        rec = manifest["files"].get(version)
        if (not force and out.exists() and rec and rec["text_sha256"] == sha(text)
                and (rec.get("rate_exception") or in_band(rec["words"] / rec["seconds"] * 60))):
            skipped += 1
            continue
        if dry_run:
            log(f"would make {label} ({len(text.split())} words)")
            continue
        adir.mkdir(exist_ok=True)
        spoken = respell(text, table)
        result = make(text, spoken, name_words(text, table), key, out, label)
        if result is None:
            failed.append(label)
            manifest["files"].pop(version, None)
            log(f"{label}: FAILED; the last attempt is left in place but not recorded")
        else:
            manifest["files"][version] = {
                "text_sha256": sha(text), "words": len(text.split()), "seconds": duration(out),
                "words_per_minute": rate(text, out),
                **{k: v for k, v in result.items() if k != "words_per_minute_at_accept"}, "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            }
            made += 1
            log(f"{label}: {manifest['files'][version]['seconds']:.1f} s, {result['method']}, "
                f"attempt {result['attempts']}")
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    return made, skipped, failed


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("topics", nargs="*", help="topics to synthesize (default: every v2 topic)")
    ap.add_argument("--force", action="store_true", help="regenerate even if text and settings are unchanged")
    ap.add_argument("--dry-run", action="store_true", help="list what would be generated and stop")
    ap.add_argument("--jobs", type=int, default=4, help="topics worked on at once")
    ap.add_argument("--attempts", type=int, default=MAX_ATTEMPTS, help="direct attempts per file")
    ap.add_argument("--accept-closest", action="store_true",
                    help="if no attempt is in the rate band, keep the nearest that passes the check (rate_exception)")
    ap.add_argument("--fallback-attempts", type=int, default=FALLBACK_ATTEMPTS, help="trimmed attempts per file")
    args = ap.parse_args()
    globals().update(MAX_ATTEMPTS=args.attempts, FALLBACK_ATTEMPTS=args.fallback_attempts,
                     ACCEPT_CLOSEST=args.accept_closest)

    topics = args.topics or v2_topics()
    unknown = [t for t in topics if not (STIMULI / t / "texts" / "control_nofiller.md").exists()]
    if unknown:
        sys.exit(f"not v2 topics (no texts/control_nofiller.md): {', '.join(unknown)}")
    key = os.environ.get("OPENAI_API_KEY", "")
    if not key and not args.dry_run:
        sys.exit("OPENAI_API_KEY is not set")

    def safe(topic: str) -> tuple[int, int, list[str]]:
        try:
            return do_topic(topic, key, args.force, args.dry_run)
        except Exception as e:  # one topic's crash must not stop the others
            log(f"{topic}: CRASHED: {type(e).__name__}: {e}")
            return 0, 0, [f"{topic} (crashed)"]

    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        results = list(ex.map(safe, topics))
    if args.dry_run:
        return 0
    made = sum(r[0] for r in results)
    skipped = sum(r[1] for r in results)
    failed = [f for r in results for f in r[2]]
    log(f"made {made}; up to date {skipped}; failed {len(failed)}" + (f": {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
