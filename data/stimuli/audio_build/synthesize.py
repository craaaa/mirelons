"""Synthesize the audio for the v2 stimulus sets with OpenAI text-to-speech.

Settings follow the paper (Appendix B.3): gpt-4o-mini-tts, voice "marin", with a style
instruction asking for a slow, deliberate pace, long pauses at sentence ends, and stronger
emphasis on key facts and figures. The paper gives the instruction only in paraphrase;
INSTRUCTIONS below is the exact text sent for v2. Output is the API's default MP3
(24 kHz mono, as in the four published topics).

A topic is a v2 topic if it has texts/control_nofiller.md. Every text in texts/ gets
audio/<version>.mp3. Each topic's audio/synthesis.json records the settings and a hash of
each text, so a file is regenerated only when its text or the settings change (or --force).

    python data/stimuli/audio_build/synthesize.py                 # all v2 topics
    python data/stimuli/audio_build/synthesize.py bridges lakes   # some topics
    python data/stimuli/audio_build/synthesize.py --dry-run       # list what would be made

Reads the key from OPENAI_API_KEY.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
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
            audio = synthesize(text, key)
            adir.mkdir(exist_ok=True)
            out.write_bytes(audio)
            secs = duration(out)
            manifest["files"][version] = {
                "text_sha256": sha(text), "words": len(text.split()), "seconds": secs,
                "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            }
            manifest["settings"] = SETTINGS
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
            print(f"{secs:.1f} s")
            made += 1

    if not args.dry_run:
        print(f"made {made}; up to date {skipped}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
