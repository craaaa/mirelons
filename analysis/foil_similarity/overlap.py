import re, yaml, pandas as pd, numpy as np
from scipy.stats import spearmanr
from pathlib import Path
HERE = Path(__file__).resolve().parent
from analysis.paths import RESULTS, STIMULI
OUT = RESULTS / "foil_similarity"
STOP = set("""a an the and or of to in on at by for with from as is are was were be been being it its it's this that these
those which who whom whose what how when where why than then so such not no nor any all each other some more most very can
may must only own same too also into over after before during about above below up down out off again further once both few
through under until while because if do does did has have had having their them they he she his her we you your i me my our
one two three do""".split())
def stem(w):
    for suf in ("ings", "ing", "edly", "ed", "es", "s", "ly"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w
def toks(text):
    ws = re.findall(r"[a-z0-9]+", text.lower().replace("-", " "))
    return [stem(w) for w in ws if w not in STOP]
TOPICS = ["astronomy", "fruits", "martial_arts", "fabrics"]
LEVELS = ["control", "repeat_short", "repeat_long", "distractor"]
texts = {(t, l): set(toks(open(STIMULI / t / "texts" / f"{l}.md").read())) for t in TOPICS for l in LEVELS}
# tested-entity part of the distractor text = control text (verbatim first paragraph); competing part = rest
comp = {}
for t in TOPICS:
    full = open(STIMULI / t / "texts" / f"distractor.md").read()
    ctrl = open(STIMULI / t / "texts" / f"control.md").read().split("\n\n")[0]
    comp[t] = set(toks(full.replace(ctrl, "")))
rel = yaml.safe_load(open(HERE / "foil_relation.yaml"))
rows = []
for t in TOPICS:
    q = yaml.safe_load(open(STIMULI / t / "questions.yaml"))
    for x in q["questions"]:
        if x["metadata"]["type"] != "content": continue
        for n, o in x["options"].items():
            if n in x["answer"] or n == 5: continue
            oid = f"{x['q_id']}_o{n}"; ot = toks(o)
            r = {"topic": t, "question_id": x["q_id"], "option_id": oid, "text": o, "n_content": len(ot),
                 "relation": "partial_true" if oid in rel["partial_true"] else "minimal_edit" if oid in rel["minimal_edit"] else "other"}
            for l in LEVELS:
                r[f"ov_{l}"] = np.mean([w in texts[(t, l)] for w in ot])
            r["ov_competing"] = np.mean([w in comp[t] for w in ot])
            rows.append(r)
f = pd.DataFrame(rows)
OUT.mkdir(parents=True, exist_ok=True)
f.to_csv(OUT / "foils.csv", index=False)
print(len(f), f.relation.value_counts().to_dict())
print(f.groupby("relation")[["ov_control", "ov_competing"]].mean().round(2))
print((f.ov_distractor - f.ov_control).describe().round(3))
print(f.loc[(f.ov_competing > 0), ["option_id", "text", "ov_control", "ov_competing"]].round(2).to_string())
