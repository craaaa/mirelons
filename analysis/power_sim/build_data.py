"""Option-level human table + display-order covariates + source-sentence position."""
import csv
from pathlib import Path
import pandas as pd, yaml
from analysis import human_ingest as ing
from analysis.paths import HUMAN_TSV, RESULTS
HERE = Path(__file__).resolve().parent          # analysis/power_sim
OUT = RESULTS / "power_sim"
bank = ing.load_question_bank()
labs = ing.load_option_labels()
df = pd.DataFrame(ing.ingest_humans(bank))

# display orders
with open(HUMAN_TSV, encoding="utf-16") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))[2:]
QS_DO = {"astronomy": "astronomy_qs-Jun29,2026_DO", "fruits": "fruits_v2_qs_DO",
         "martial_arts": "martial_arts_qs-Jun29,2026_DO", "fabrics": "fabrics_qs_DO"}
best = {}
for r in rows:
    pid = (r.get("PROLIFIC_PID") or "").strip()
    if not pid: continue
    dur = float(r.get("Duration (in seconds)", 0) or 0)
    if pid not in best or dur > float(best[pid].get("Duration (in seconds)", 0) or 0):
        best[pid] = r
qpos, opos = {}, {}
for pid, r in best.items():
    for topic in ing.TOPICS:
        tok = ing.HUMAN_TSV_TOKEN[topic]
        order = [x.replace(f"{tok}_", "", 1) for x in (r.get(QS_DO[topic]) or "").split("|")
                 if x.startswith(tok) and "timing" not in x]
        content = [q for q in order if not q.startswith("AT_")]
        for i, q in enumerate(content):
            qpos[(pid, q)] = i + 1           # 1..5 among content questions
        for q in bank[topic]:
            do = (r.get(f"{tok}_{q['q_id']}_DO") or "").split("|")
            for n, txt in q["options"].items():
                if txt in do:
                    opos[(pid, q["q_id"], n)] = do.index(txt) + 1
df["q_display_pos"] = [qpos.get((p, q)) for p, q in zip(df.respondent_id, df.question_id)]
df["opt_display_pos"] = [opos.get((p, q, n)) for p, q, n in zip(df.respondent_id, df.question_id, df.option_n)]
df["option_type"] = [labs.get((t, q, n), {}).get("option_type") for t, q, n in zip(df.topic, df.question_id, df.option_n)]
df["cue_match"] = [labs.get((t, q, n), {}).get("cue_match") for t, q, n in zip(df.topic, df.question_id, df.option_n)]
sp = yaml.safe_load(open(HERE / "source_positions.yaml"))
df["n_facts"] = df.topic.map(sp["n_facts"])
df["src_sent"] = [sp["single"].get(t, {}).get(o) for t, o in zip(df.topic, df.option_id)]
df["src_multi"] = [o in sp["multi"].get(t, {}) for t, o in zip(df.topic, df.option_id)]
nota = (df.option_n == 5)
df["is_nota"] = nota
df["sentence_id"] = [f"{t}_s{int(s)}" if pd.notna(s) else None for t, s in zip(df.topic, df.src_sent)]
# n true options in the question (under-selection makes this matter)
df["n_true_in_q"] = df.groupby(["topic", "question_id"]).option_is_true.transform("sum") // df.groupby(["topic","question_id"]).respondent_id.transform("nunique")
OUT.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT / "options.csv", index=False)
print(df.shape, df.respondent_id.nunique())
print(df.q_display_pos.isna().sum(), df.opt_display_pos.isna().sum())
t = df[df.option_is_true & df.src_sent.notna()]
print(t.groupby(["topic", "src_sent"]).agg(hit=("endorsed", "mean"), n_opt=("option_id", "nunique")).round(3))
print(t.groupby("src_sent").endorsed.mean().round(3))
