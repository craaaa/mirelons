"""Builds and checks the six versions of every v6 topic (step 3 draft, 28 Nov 2026).
Same checks as texts_build/buildtexts.py, with two differences: key terms, banned values and competitor values are
counted as whole words or phrases (not substrings, so "son" does not match "person"), and they are taken from
values_v6/<topic>/values.py rather than typed. Question files: ../<topic>/{questions,question_bank}.yaml
(data/stimuli/<topic>/ in the repository). With "write", the five text files with a filler, repeat or competitor
paragraph are written to ../<topic>/texts/ (control_nofiller.md is written by the features step, not here).
Usage: python3 build_texts_v6.py [write]"""
import os, re, sys
import yaml
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); import check
from texts_v6 import X
ALLOW = {}
# Sub-facts whose three values share a noun: count the distinctive word instead.
KEYFORM = {'dog_breeds': {'F1a': ('wiry', 'silky', 'curly')}}
STOP = set("""the and that this with from have been were their there which these those into onto over under
about than then them they what when where while also only most more much many some such each every very just
like its it is was are be by for of on in at to a an as or not no none above any select all apply if one has had
following correctly true describe""".split())
def wc(t): return len(t.split())
def cnt(t, k): return len(re.findall(r"(?<![a-z0-9])" + re.escape(k.lower()) + r"(?![a-z0-9])", t.lower()))
def words(s): return [w for w in re.findall(r"[a-z]+", s.lower()) if len(w) >= 3 and w not in STOP]
def stem(w):
    for suf in ("ing", "ed", "es", "er", "ly", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[: -len(suf)]; break
    return w[:-1] if w.endswith("e") and len(w) > 3 else w
def bare(v): return re.sub(r"^(a|an|the) ", "", v)
QF = os.path.join(HERE, "..", "{topic}", "{kind}.yaml")
def question_words(n, base_stems):
    lure, true = {}, set()
    q = yaml.safe_load(open(QF.format(topic=n, kind="questions")))
    for it in q["questions"]:
        md = it.get("metadata", {})
        if md.get("type") == "attention_check": continue
        for k, opt in it["options"].items():
            if opt == "None of the above": continue
            info = md.get("option_info", {}).get(k); ws = {stem(w) for w in words(opt)}
            if info and all(d["value"] == "true" for d in info): true |= ws
            else:
                for w in ws: lure.setdefault(w, opt)
    bank = yaml.safe_load(open(QF.format(topic=n, kind="question_bank"))); para = {}
    for i, fact in enumerate(bank["facts"], 1):
        P = para.setdefault(i, {}); texts = [fact.get("combined_template", "")]
        for sf in fact.get("subfacts") or [fact]:
            for vt, v in (sf.get("values") or {}).items():
                t = " ".join(x for x in (v.get("statement", ""), v.get("phrase", "")) if x); ws = {stem(w) for w in words(t)}
                if vt == "true": true |= ws; texts.append(t)
                else:
                    for w in ws: lure.setdefault(w, t)
        for t in texts:
            for w in words(t):
                if stem(w) not in base_stems: P.setdefault(stem(w), t)
    return {w: t for w, t in lure.items() if w not in true and w not in base_stems}, para
ok = True; REPORT = {}
for name, x in X.items():
    v = check.load(os.path.join(HERE, 'values_v6', name))
    B = v.BASE; S, T = x["second"], x["third"]
    key = v.KEY[1:]
    subs = list(v.SUB.values())
    comp_vals = [bare(s[3][1]) for s in subs] + [v.F5['competitor']]
    ban = [bare(s[3][2]) for s in subs] + [v.F5[r] for r in ('unrelated', 'near_miss_1', 'near_miss_2')]
    for sf, (tv, cv, uv) in KEYFORM.get(name, {}).items():
        i = list(v.SUB).index(sf); comp_vals[i] = cv; ban[i] = uv
    true_ban = [bare(s[3][0]) for s in subs] + [v.F5['true']]
    V = {}
    V["control_nofiller"] = " ".join(B)
    V["control"] = " ".join(B) + "\n\n" + " ".join(x["short"])
    V["control_longfiller"] = " ".join(B) + "\n\n" + " ".join(x["short"] + x["long_extra"])
    J = lambda q: " ".join(q) if isinstance(q, list) else q
    V["repeat_short"] = "\n\n".join(f"{b} {J(s)}" for b, s in zip(B, S))
    V["repeat_long"] = "\n\n".join(f"{b} {s[0]} {t[0]} {s[1]} {t[1]}" if isinstance(s, list) else f"{b} {s} {t}" for b, s, t in zip(B, S, T))
    V["distractor"] = " ".join(B) + "\n\n" + " ".join(x["comp"])
    x["V"] = V; w = {k: wc(t) for k, t in V.items()}; REPORT[name] = w
    probs = []
    exp = {"control_nofiller": 1, "control": 1, "control_longfiller": 1, "repeat_short": 2, "repeat_long": 3, "distractor": 1}
    for ver, text in V.items():
        for k in key:
            c = cnt(text, k)
            if c != exp[ver]: probs.append(f"KEYCOUNT {ver} '{k}' {c} (want {exp[ver]})")
        for b in ban:
            if cnt(text, b): probs.append(f"BANNED {ver} '{b}'")
        if ver != "distractor":
            for cv in comp_vals:
                if cnt(text, cv): probs.append(f"COMPVAL outside Interfere {ver} '{cv}'")
    comp = " ".join(x["comp"])
    for cv in comp_vals:
        if cnt(comp, cv) != 1: probs.append(f"COMP '{cv}' x{cnt(comp, cv)}")
    for tb in true_ban:
        if cnt(comp, tb): probs.append(f"TRUE in comp '{tb}'")
    for k in key:
        if cnt(" ".join(x["short"] + x["long_extra"]), k): probs.append(f"KEY in filler '{k}'")
    so, st, sth, itf, lf = w["control"], w["repeat_short"], w["repeat_long"], w["distractor"], w["control_longfiller"]
    for label, good in [("SayOnce 115-155", 115 <= so <= 155), ("SayTwice within 15 of SayOnce", abs(st - so) <= 15),
                        ("SayThrice 170-220", 170 <= sth <= 220), ("LongFiller within 10 of Interfere", abs(lf - itf) <= 10)]:
        if not good: probs.append(f"LENGTH {label}")
    base_stems = {stem(q) for q in words(" ".join(B))}
    lure, para = question_words(name, base_stems)
    checks = []
    for i, (s2, s3) in enumerate(zip(S, T), 1):
        for s in (s2 if isinstance(s2, list) else [s2]) + (s3 if isinstance(s3, list) else [s3]): checks.append(("repeat", i, s))
    for s in x["short"] + x["long_extra"]: checks.append(("filler", None, s))
    for kind, i, s in checks:
        for wd in words(s):
            sw = stem(wd)
            if wd in ALLOW.get(name, {}) or sw in ALLOW.get(name, {}): continue
            if sw in lure: probs.append(f"QWORD lure ({kind}) '{wd}' in \"{s}\" ~ \"{lure[sw]}\"")
            elif kind == "repeat" and sw in para.get(i, {}): probs.append(f"QWORD bank wording (F{i}) '{wd}' in \"{s}\" ~ \"{para[i][sw]}\"")
    print(name, w, "OK" if not probs else "")
    for p in probs: print("  ", p)
    ok = ok and not probs
print("ALL OK" if ok else "PROBLEMS")
if len(sys.argv) > 1:
    for name, x in X.items():
        d = os.path.join(HERE, "..", name, "texts"); os.makedirs(d, exist_ok=True)
        for ver, text in x["V"].items():
            if ver != "control_nofiller": open(f"{d}/{ver}.md", "w").write(text + "\n")
