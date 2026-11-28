"""Synthesize the audio for the v2 stimulus sets with OpenAI text-to-speech.

Settings follow the paper (Appendix B.3): gpt-4o-mini-tts, voice "marin", with a style
instruction asking for a slow, deliberate pace, long pauses at sentence ends, and stronger
emphasis on key facts and figures. The paper gives the instruction only in paraphrase;
INSTRUCTIONS below is the exact text sent for v2. Output is the API's default MP3
(24 kHz mono, as in the four published topics).

A topic is a v2 topic if it has texts/control_nofiller.md. Every text in texts/ gets
audio/<version>.mp3. Each topic's audio/synthesis.json records the settings and a hash of
each text, so a file is regenerated only when its text or the settings change (or --force).

The model sometimes drops a passage's last sentence. Every file is therefore transcribed
(gpt-4o-transcribe) and compared with its text; a file with a dropped or added phrase is
generated again, up to MAX_ATTEMPTS times. The accepted transcript is kept in synthesis.json.

    python data/stimuli/audio_build/synthesize.py                 # all v2 topics
    python data/stimuli/audio_build/synthesize.py bridges lakes   # some topics
    python data/stimuli/audio_build/synthesize.py --dry-run       # list what would be made

Reads the key from OPENAI_API_KEY.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

STIMULI = Path(__file__).resolve().parent.parent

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
MAX_ATTEMPTS = 4


def v2_topics() -> list[str]:
    return sorted(p.parent.parent.name for p in STIMULI.glob("*/texts/control_nofiller.md"))


def read_text(path: Path) -> str:
    """Paragraphs joined by a blank line, whitespace inside each paragraph collapsed."""
    paras = [" ".join(p.split()) for p in path.read_text(encoding="utf-8").split("\n\n")]
    return "\n\n".join(p for p in paras if p)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return round(float(out.stdout.strip()), 3)


def synthesize(text: str, key: str, retries: int = 4) -> bytes:
    body = json.dumps({"input": text, **SETTINGS}).encode("utf-8")
    for attempt in range(retries + 1):
        req = urllib.request.Request(
            URL, data=body, method="POST",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:500]
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(2 ** (attempt + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {msg}") from None
        except urllib.error.URLError:
            if attempt < retries:
                time.sleep(2 ** (attempt + 1))
                continue
            raise
    raise AssertionError("unreachable")


def transcribe(path: Path, key: str) -> str:
    boundary = "----mirelons" + hashlib.md5(path.name.encode()).hexdigest()
    parts = [
        f'--{boundary}\r\nContent-Disposition: form-data; name="model"\r\n\r\n{TRANSCRIBE_MODEL}\r\n'.encode(),
        f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{path.name}"\r\n'
        f"Content-Type: audio/mpeg\r\n\r\n".encode() + path.read_bytes() + b"\r\n",
        f"--{boundary}--\r\n".encode(),
    ]
    req = urllib.request.Request(
        TRANSCRIBE_URL, data=b"".join(parts), method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["text"]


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


def problems(text: str, transcript: str) -> list[str]:
    """Differences between text and transcript that point to an error in the audio.

    Flagged: a dropped or added phrase; any difference touching a number; a changed
    lowercase word of four or more letters ("drum" heard as "brum") unless it is only a
    spelling variant. Not flagged: capitalised words, which are mostly invented names that
    the transcriber spells its own way ("Selvarite" as "selverite"), and short function words.
    """
    ref, hyp = words(text), words(transcript)
    capitalised = {w.lower() for w in re.findall(r"\b[A-Z][a-z']+", text)}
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
        content = any(len(w) >= 4 and w not in capitalised for w in r)
        if numeric or long_phrase or (op == "replace" and content):
            out.append(f"{op}: text '{rs}' / audio '{hs}'")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("topics", nargs="*", help="topics to synthesize (default: every v2 topic)")
    ap.add_argument("--force", action="store_true", help="regenerate even if text and settings are unchanged")
    ap.add_argument("--dry-run", action="store_true", help="list what would be generated and stop")
    args = ap.parse_args()

    topics = args.topics or v2_topics()
    unknown = [t for t in topics if not (STIMULI / t / "texts" / "control_nofiller.md").exists()]
    if unknown:
        sys.exit(f"not v2 topics (no texts/control_nofiller.md): {', '.join(unknown)}")

    key = os.environ.get("OPENAI_API_KEY", "")
    if not key and not args.dry_run:
        sys.exit("OPENAI_API_KEY is not set")

    made = skipped = 0
    failed: list[str] = []
    for topic in topics:
        tdir = STIMULI / topic
        adir = tdir / "audio"
        manifest_path = adir / "synthesis.json"
        manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"files": {}}
        same_settings = manifest.get("settings") == SETTINGS

        for version in VERSIONS:
            src = tdir / "texts" / f"{version}.md"
            if not src.exists():
                sys.exit(f"missing {src.relative_to(STIMULI.parent.parent)}")
            text = read_text(src)
            out = adir / f"{version}.mp3"
            rec = manifest["files"].get(version)
            if (not args.force and same_settings and out.exists() and rec and rec["text_sha256"] == sha(text)):
                skipped += 1
                continue
            label = f"{topic}/{version}"
            if args.dry_run:
                print(f"would make {label} ({len(text.split())} words)")
                continue
            print(f"{label} ({len(text.split())} words) ...", end=" ", flush=True)
            adir.mkdir(exist_ok=True)
            for attempt in range(1, MAX_ATTEMPTS + 1):
                out.write_bytes(synthesize(text, key))
                transcript = transcribe(out, key)
                found = problems(text, transcript)
                if not found:
                    break
                print(f"\n  attempt {attempt} rejected: {'; '.join(found)}", end="", flush=True)
            else:
                failed.append(label)
                print(f"\n  FAILED after {MAX_ATTEMPTS} attempts; keeping the last one, not recorded")
                continue
            secs = duration(out)
            manifest["files"][version] = {
                "text_sha256": sha(text), "words": len(text.split()), "seconds": secs,
                "attempts": attempt, "transcript": transcript,
                "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            }
            manifest["settings"] = SETTINGS
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
            print(f"{secs:.1f} s")
            made += 1

    if not args.dry_run:
        print(f"made {made}; up to date {skipped}; failed {len(failed)}" + (f": {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
