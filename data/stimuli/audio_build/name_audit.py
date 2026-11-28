"""Cut every spoken instance of each name out of a topic's audio, for checking pronunciation by ear.

For each topic, writes <out>/<topic>.mp3 and <out>/<topic>.txt. The MP3 plays, for each name in
turn, every instance of it in the six versions (half a second apart, two seconds between names).
The cue sheet lists what plays when, and how the transcriber spelled each instance.

Word timings come from whisper-1. Names are the capitalised words that are not at the start of a
sentence and are not ordinary place names or months, plus the target and competitor from
features.md, plus any extra names given with --name.

    python data/stimuli/audio_build/name_audit.py --out /tmp/names               # every v2 topic
    python data/stimuli/audio_build/name_audit.py --out /tmp/names festivals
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
import tempfile
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synthesize as s  # noqa: E402

NOT_NAMES = {
    "england", "wales", "ireland", "scotland", "sweden", "finland", "germany", "italy", "spain",
    "hungary", "canada", "idaho", "india", "indian", "sri", "lankan", "english", "january",
    "february", "march", "april", "may", "june", "july", "august", "september", "october",
    "november", "december", "the", "a", "an", "its", "it", "in", "today", "every", "traditionally",
    # ordinary English words and common English names: one obvious pronunciation
    "bridge", "viaduct", "castle", "brook", "hollow", "elm", "grove", "dog", "dogs", "walter", "harper",
    "ernest", "turner", "island", "hannah", "grace", "ellen", "rose", "lake", "black", "wren", "long",
    "acre", "widow's", "thimble", "ada", "bennett", "nora", "wilson", "velvet", "moon", "marble", "fern",
    "silver", "heron", "tall", "willow", "sans", "swift", "swifts", "harlow", "hartwell",
}


def names_in(topic: str, extra: list[str]) -> list[str]:
    found: dict[str, None] = {}
    feats = (s.STIMULI / topic / "features.md").read_text(encoding="utf-8")
    m = re.search(r"## Entities\n(.*?)\n## ", feats, re.S)
    if m:
        for row in m.group(1).splitlines():
            cells = [c.strip() for c in row.split("|")]
            if len(cells) > 3 and cells[1] in ("Target", "Competitor"):
                for w in s.words(cells[2]):
                    if w not in NOT_NAMES and w not in s.words("bridge castle lake island dog script tea "
                                                               "cheese pottery ware loaf pepper horn pipe"):
                        found[w] = None
    for v in s.VERSIONS:
        text = s.read_text(s.STIMULI / topic / "texts" / f"{v}.md")
        for sent in re.split(r"(?<=[.!?])\s+", text):
            for w in re.findall(r"(?<!^)(?<=\s)[\"“]?([A-Z][a-z']+)", sent):
                w = s.words(w)[0] if s.words(w) else ""
                if w and w not in NOT_NAMES:
                    found[w.removesuffix("'s")] = None
    for w in extra:
        found[w.lower()] = None
    return list(found)


def timed_words(path: Path, key: str) -> list[dict]:
    boundary = "----mirelons" + hashlib.md5(path.name.encode()).hexdigest()
    fields = {"model": "whisper-1", "response_format": "verbose_json", "timestamp_granularities[]": "word"}
    parts = [f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
             for k, v in fields.items()]
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{path.name}"\r\n'
                 f"Content-Type: audio/mpeg\r\n\r\n".encode() + path.read_bytes() + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    req = urllib.request.Request(
        s.TRANSCRIBE_URL, data=b"".join(parts), method="POST",
        headers={"Authorization": f"Bearer {key}", "Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["words"]


def occurrences(topic: str, version: str, names: list[str], key: str) -> list[tuple[str, float, float, str]]:
    """(name, start, end, transcriber's spelling) for every instance of a name in one file."""
    text_words = s.words(s.read_text(s.STIMULI / topic / "texts" / f"{version}.md"))
    tw = timed_words(s.STIMULI / topic / "audio" / f"{version}.mp3", key)
    # one timed entry per normalised token, so the two sides line up word for word
    flat = [(tok, w["start"], w["end"]) for w in tw for tok in s.words(w["word"])]
    hyp = [t for t, _, _ in flat]
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, text_words, hyp, autojunk=False).get_opcodes():
        if op == "delete" or j1 == j2:
            continue
        for k in range(i1, i2):
            w = text_words[k].removesuffix("'s")
            if w in names:
                # equal: the matching word; replace: the whole aligned span (a name can split in two)
                a, b = (j1 + (k - i1), j1 + (k - i1) + 1) if op == "equal" else (j1, j2)
                out.append((w, flat[a][1], flat[b - 1][2], " ".join(hyp[a:b])))
    return out


def build(topic: str, out_dir: Path, key: str, extra: list[str]) -> None:
    names = names_in(topic, extra)
    per_name: dict[str, list[tuple[str, float, float, str]]] = {n: [] for n in names}
    for v in s.VERSIONS:
        for name, a, b, heard in occurrences(topic, v, names, key):
            per_name[name].append((v, a, b, heard))

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        gap = tmp / "gap.wav"
        long_gap = tmp / "long_gap.wav"
        for p, secs in ((gap, 0.5), (long_gap, 2.0)):
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                            "-t", str(secs), str(p)], check=True)
        pieces, cues, t = [], [], 0.0
        for name, occ in per_name.items():
            if not occ:
                cues.append(f"{name}: no instance found")
                continue
            cues.append(f"\n{name}")
            for n, (v, a, b, heard) in enumerate(occ):
                a, b = max(0.0, a - 0.08), b + 0.12
                clip = tmp / f"{len(pieces)}.wav"
                subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}",
                                "-i", str(s.STIMULI / topic / "audio" / f"{v}.mp3"), "-ar", "24000", "-ac", "1",
                                str(clip)], check=True)
                cues.append(f"  {t:6.1f} s  {v:20s} heard as '{heard}'")
                pieces += [clip, gap]
                t += (b - a) + 0.5
            pieces[-1] = long_gap
            t += 1.5
        listing = tmp / "list.txt"
        listing.write_text("".join(f"file '{p}'\n" for p in pieces))
        out_dir.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
                        "-b:a", "128k", str(out_dir / f"{topic}.mp3")], check=True)
    (out_dir / f"{topic}.txt").write_text(f"{topic}: names in the order they play\n" + "\n".join(cues) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("topics", nargs="*")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--name", action="append", default=[], help="extra word to include (repeatable)")
    args = ap.parse_args()
    key = os.environ.get("OPENAI_API_KEY") or sys.exit("OPENAI_API_KEY is not set")
    for topic in args.topics or s.v2_topics():
        build(topic, args.out, key, args.name)
        print(f"{topic}: {args.out / (topic + '.mp3')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
