"""Cross-topic checks on the fillers of the 20 topics (added 29 November 2026).

Each listener hears one topic's short filler and a different topic's long filler, so no two fillers may sound like
the same text. This script reads the built text files (../<topic>/texts/), so it covers the six earlier topics as
well as the 14 built by build_texts_v6.py. Per topic it checks that control.md and control_longfiller.md open with
the base passage (control_nofiller.md) and that the short filler is the start of the long filler. For every ordered
pair of topics (A's short filler against B's long filler), with each target's name masked, it checks:
  - content-word overlap (Jaccard on stemmed words, stop words dropped) at most 0.15;
  - no shared four-word sequence;
  - no shared three-word sentence opener.
Topics in PENDING still hold their old fillers and are reported but not counted.
Usage: python3 check_fillers.py
"""
import itertools, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
# Topics that still hold their old fillers (none since 29 November 2026).
PENDING = set()
NAMES = {"minerals": ["selvarite"], "bridges": ["the Lindqvist Bridge"], "festivals": ["Sanneth"], "lakes": ["Lake Sekino"],
         "spices": ["Soria pepper"], "musical_instruments": ["the Hartwell horn"], "dog_breeds": ["a Thornby Dog", "Thornby Dog"],
         "volcanoes": ["Monte Sarrano"], "teas": ["Kirindale tea"], "vintage_cars": ["the Lorenzi Tempesta"],
         "writing_systems": ["Melthic script"], "dinosaurs": ["Cantabrosaurus"], "islands": ["Harlow Island"],
         "cheeses": ["Aldermoor cheese"], "castles": ["Ballyhennan Castle"], "typefaces": ["Halden Sans"],
         "mushrooms": ["the widow's thimble"], "breads": ["Elsterbrot"], "pottery": ["Rothney ware"],
         "traditional_houses": ["a tulvar", "the tulvar"]}
STOP = set("""the and that this with from have been were their there which these those into onto over under
about than then them they what when where while also only most more much many some such each every very just
like its it is was are be by for of on in at to a an as or not no none above any select all apply if one has had
so how why who""".split())
CAP = 0.15
split = lambda p: re.split(r'(?<=[.!?])\s+(?=[A-Z"])', p.strip())
def mask(t, s):
    for n in sorted(NAMES[t], key=len, reverse=True): s = re.sub(re.escape(n), "X", s, flags=re.I)
    return s
def low(t, s): return [w.lower() for w in re.findall(r"[A-Za-z']+", mask(t, s))]
def stem(w):
    for suf in ("ing", "ed", "es", "ly", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3: return w[:-len(suf)]
    return w
def content(t, sents): return {stem(w) for s in sents for w in low(t, s) if w not in STOP and w != "x" and len(w) > 2}
def ngrams(t, sents, n=4):
    out = set()
    for s in sents:
        w = low(t, s); out |= {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}
    return out
def openers(t, sents): return {" ".join(low(t, s)[:3]) for s in sents}
ok = True; FILL = {}
for t in sorted(NAMES):
    rd = lambda v: open(os.path.join(ROOT, t, "texts", v + ".md")).read().strip()
    base, so, lf = rd("control_nofiller"), rd("control"), rd("control_longfiller")
    for label, txt in (("control", so), ("control_longfiller", lf)):
        if not txt.startswith(base + "\n\n"): ok = False; print(f"  {t}: {label}.md does not open with the base passage")
    short, long_ = so[len(base):].strip(), lf[len(base):].strip()
    if not long_.startswith(short + " "): ok = False; print(f"  {t}: the short filler is not the start of the long filler")
    FILL[t] = (split(short), split(long_))
    print(f"{t:20s} short {len(short.split()):3d} words, long {len(long_.split()):3d} words{'   (old filler, pending)' if t in PENDING else ''}")
bad = 0; top = 0.0
for a, b in itertools.permutations(FILL, 2):
    A, B = FILL[a][0], FILL[b][1]
    ca, cb = content(a, A), content(b, B)
    j = len(ca & cb) / len(ca | cb); g = ngrams(a, A) & ngrams(b, B); o = openers(a, A) & openers(b, B)
    if a in PENDING or b in PENDING: continue
    top = max(top, j)
    if j > CAP or g or o:
        bad += 1; print(f"  PAIR {a} (short) / {b} (long): overlap {j:.2f}; shared sequences {sorted(g)}; shared openers {sorted(o)}")
n = len(FILL) - len(PENDING)
print(f"{n} topics compared ({n * (n - 1)} ordered pairs); highest overlap {top:.2f}; failing pairs {bad}")
if PENDING: print("Not compared (old fillers):", ", ".join(sorted(PENDING)))
ok = ok and not bad
print("ALL OK" if ok else "PROBLEMS")
sys.exit(0 if ok else 1)
