"""Step 1 checks for one topic. Usage: python3 check.py TOPIC_DIR [TOPIC_DIR ...]"""
import importlib.util, re, sys, os, itertools
from existing import EXISTING
STOP = set("a an the of to in on its is it when off from as by at with and only into for after because was were be this these that there".split())
def load(d):
    import types; ns = {}; exec(open(os.path.join(d, "values.py")).read(), ns)
    m = types.SimpleNamespace(**{k: v for k, v in ns.items() if not k.startswith("__")}); return m
def words(s): return [w for w in re.findall(r"[a-z][a-z\-']*", s.lower()) if w not in STOP]
def stem(w):  # fixed 27 Nov: the old rule turned "cubes" into "cub" but "cube" into "cube", so -e plurals never matched
    if len(w) > 3:
        if re.search(r"(ss|x|z|ch|sh)es$", w): w = w[:-2]
        elif w.endswith("s") and not w.endswith("ss"): w = w[:-1]
    if len(w) > 3 and w.endswith("e"): w = w[:-1]
    return w
def run(d, others):
    v = load(d); p = " ".join(v.BASE); low = p.lower(); out = []
    out.append(f"== {v.TOPIC}: {len(p.split())} words, {len(v.BASE)} sentences, name uses {low.count(v.NAME.lower())}")
    for s in v.BASE:
        if s.split()[0].lower() in {"it","its","they","this","that","these","their"}: out.append("  PRONOUN OPENER: " + s)
    xy = sum(1 for s in v.BASE if re.search(r", and ", s)); out.append(f"  'X, and Y' sentences: {xy}" + ("  <-- over 2" if xy > 2 else ""))
    if v.COUNTRY:
        for i, s in enumerate(v.BASE):
            if v.COUNTRY.lower() in s.lower() and i > 0: out.append("  COUNTRY OUTSIDE OPENING: " + s)
    for k in v.KEY:
        c = low.count(k.lower())
        if c != (3 if k == v.NAME else 1) and not (k == v.NAME and c in (2, 3)): out.append(f"  key '{k}' count {c}")
    for sf, (_, _, fr, (t, c, u)) in v.SUB.items():
        core = t.lower().removeprefix("a ").removeprefix("an ")
        if core not in low: out.append(f"  TRUE NOT IN PASSAGE {sf}: {t}")
        for lab, x in (("competitor", c), ("unrelated", u)):
            xc = x.lower().removeprefix("a ").removeprefix("an ")
            if re.search(r"\b" + re.escape(xc) + r"\b", low): out.append(f"  LURE IN PASSAGE {sf} {lab}: {x}")
        # lure words that appear in the passage
        pw = set(map(stem, words(p)))
        for lab, x in (("competitor", c), ("unrelated", u)):
            hit = [w for w in words(x) if stem(w) in pw and stem(w) not in set(map(stem, words(t)))]
            if hit: out.append(f"  lure word in passage {sf} {lab} '{x}': {hit}")
        # shared head nouns: all three or none
        heads = [words(x)[-1] if words(x) else "" for x in (t, c, u)]
        hs = [stem(h) for h in heads]
        if len(set(hs)) == 2: out.append(f"  HEAD NOUN SHARED BY TWO ONLY {sf}: {heads}")
        # unrelated shares a word with true or competitor
        sh = set(map(stem, words(u))) & (set(map(stem, words(t))) | set(map(stem, words(c))))
        if sh and len(set(hs)) != 1: out.append(f"  unrelated shares words {sf}: {sh}")
    for k, x in v.F5.items():
        if (x.lower() in low) != (k == "true"): out.append(f"  F5 problem {k} {x}")
    # distinctive words shared across sub-facts
    wsf = {}
    for sf, (_, _, _, vals) in v.SUB.items():
        for x in vals:
            for w in set(map(stem, words(x))): wsf.setdefault(w, set()).add(sf)
    for x in v.F5.values():
        for w in set(map(stem, words(x))): wsf.setdefault(w, set()).add("F5")
    shared = {w: sorted(s) for w, s in wsf.items() if len(s) > 1}
    out.append("  words shared across sub-facts: " + (str(shared) if shared else "none"))
    # cross-topic overlaps (existing six + other batch topics)
    mine = {}
    for sf, (_, _, _, vals) in v.SUB.items():
        for lab, x in zip(("true","competitor","unrelated"), vals):
            for w in set(map(stem, words(x))): mine.setdefault(w, []).append(f"{sf} {lab}")
    for lab, x in v.F5.items():
        for w in set(map(stem, words(x))): mine.setdefault(w, []).append(f"F5 {lab}")
    for w in set(map(stem, words(p))): mine.setdefault(w, []).append("passage")
    pool = dict(EXISTING); pool.update(others)
    hits = []
    for top, vals in pool.items():
        if top == v.TOPIC: continue
        ws = set(stem(w) for x in vals for w in words(x))
        for w in sorted(set(mine) & ws):
            if w in {v.NAME.lower()}: continue
            hits.append(f"{w} ({', '.join(sorted(set(mine[w])))}) ~ {top}")
    out.append("  cross-topic shared words: " + ("; ".join(hits) if hits else "none"))
    return "\n".join(out)
if __name__ == "__main__":
    ds = sys.argv[1:]; mods = {load(d).TOPIC: load(d) for d in ds}
    others = {t: [x for _, (_, _, _, vals) in m.SUB.items() for x in vals] + list(m.F5.values()) + m.BASE for t, m in mods.items()}
    for d in ds: print(run(d, others))
