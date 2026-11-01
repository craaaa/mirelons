"""Item-difficulty consistency across passage versions, listeners and each model configuration.

Profile = 20 centred empirical logits per version: log((k+.5)/(n-k+.5)) per (topic, version, question), centred
within topic x version (same transform as levels_core.item_target, but NOT averaged over versions).
Per split, every (topic, version) cell is halved (listeners: record halves within Latin-square group x topic;
models: samples within cell):
  within = r(version l, half A ; version l, half B), mean over the 4 versions
  cross  = r(version l1, half A ; version l2, half B), mean over the 12 ordered pairs l1 != l2
Both at the same per-cell size, so cross / within ~ 1 means difficulty does not depend on the version beyond noise.
Full sample: cross_full = mean pairwise r over the 6 version pairs; disattenuated by the Spearman-Brown
reliabilities of each version's profile.
"""
import sys, json, time
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np, pandas as pd
from analysis import levels_analysis as la, levels_core as lc
from analysis.paths import LEVELS, RESULTS, RUNS
from analysis.levels_figures import parse_task

NT, NL, NQ = lc.NT, lc.NL, lc.NQ
PAIRS = [(a, b) for a in range(NL) for b in range(NL) if a != b]
UPAIRS = [(a, b) for a in range(NL) for b in range(a + 1, NL)]

def prof(K, N):
    y = np.log((K + .5) / (N[..., None] - K + .5))
    return y - y.mean(-1, keepdims=True)

def r_rows(X, Y):
    return lc.pearson_rows(X.reshape(len(X), -1), Y.reshape(len(Y), -1))

def spearman_vec(x, y):
    rx = pd.Series(x).rank().values; ry = pd.Series(y).rank().values
    return float(np.corrcoef(rx, ry)[0, 1])

def analyse(pop, n_splits, seed):
    rng = np.random.default_rng(seed)
    WA, WB = lc.halve(pop.strata, np.ones((n_splits, pop.U)), rng)
    pA, pB = prof(*lc.counts(pop, WA)[:2]), prof(*lc.counts(pop, WB)[:2])
    with np.errstate(all="ignore"):
        win = np.stack([r_rows(pA[:, :, l], pB[:, :, l]) for l in range(NL)], 1)      # S, L
        crs = np.stack([r_rows(pA[:, :, a], pB[:, :, b]) for a, b in PAIRS], 1)        # S, 12
        W, C = np.nanmean(win, 1), np.nanmean(crs, 1)
    K, N, _ = lc.counts(pop, np.ones((1, pop.U)))
    pF = prof(K, N)[0]
    acc = (K[0].sum(-1) / (NQ * N[0])).mean()
    rel = {}
    for l in range(NL):
        m = np.nanmedian(win[:, l]); rel[l] = 2 * m / (1 + m) if np.isfinite(m) else np.nan
    cf, cd, cs = [], [], []
    for a, b in UPAIRS:
        x, y = pF[:, a].ravel(), pF[:, b].ravel()
        r = float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else np.nan
        cf.append(r)
        cs.append(spearman_vec(x, y) if np.isfinite(r) else np.nan)
        cd.append(r / np.sqrt(rel[a] * rel[b]) if rel[a] > 0 and rel[b] > 0 else np.nan)
    with np.errstate(all="ignore"):
        ratio = C / W
    out = dict(acc=float(acc), within_half=float(np.nanmedian(W)), cross_half=float(np.nanmedian(C)),
               diff_half=float(np.nanmedian(C - W)), diff_p05=float(np.nanpercentile(C - W, 5)),
               diff_p95=float(np.nanpercentile(C - W, 95)),
               ratio_half=float(np.nanmedian(C) / np.nanmedian(W)),
               rel_sb_mean=float(np.nanmean(list(rel.values()))), rel_sb_min=float(np.nanmin(list(rel.values()))),
               cross_full=float(np.nanmean(cf)), cross_full_min=float(np.nanmin(cf)), cross_full_max=float(np.nanmax(cf)),
               cross_full_spearman=float(np.nanmean(cs)), cross_disatt=float(np.nanmean(cd)),
               n_cell_min=int(N[0].min()), n_cell_median=float(np.median(N[0])))
    for l, lev in enumerate(lc.LEVELS):
        out[f"within_{lev}"] = float(np.nanmedian(win[:, l]))
    for (a, b), r in zip(UPAIRS, cf):
        out[f"full_{lc.LEVELS[a]}__{lc.LEVELS[b]}"] = r
    return out

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=0); ap.add_argument("--end", type=int, default=None)
    ap.add_argument("--n-splits", type=int, default=500); ap.add_argument("--seed", type=int, default=20261015)
    ap.add_argument("--out", required=True); ap.add_argument("--humans", action="store_true")
    ap.add_argument("--budget-s", type=float, default=150); ap.add_argument("--runs-root", default=str(RUNS))
    a = ap.parse_args()
    root = Path(".")
    bank, truth, H = la.load_ref()
    if a.humans:
        Hr = lc.record_halves_pop(H)
        res = {"who": "listeners (record halves)", **analyse(Hr, 2000, a.seed)}
        res2 = {"who": "listeners (whole-listener halves)", **analyse(H, 2000, a.seed)}
        pd.DataFrame([res, res2]).to_csv(a.out, index=False); print(pd.DataFrame([res, res2]).T); sys.exit()
    lv = pd.read_csv(LEVELS / "levels.csv")
    runs = {(r["model_slug"], r["profile"], r["task"]): r["jsonl"] for r in la.discover(Path(a.runs_root))}
    end = len(lv) if a.end is None else min(a.end, len(lv))
    done = set()
    outp = Path(a.out)
    if outp.exists():
        prev = pd.read_csv(outp); done = set(prev.idx)
    t0 = time.time(); rows = []
    for i in range(a.start, end):
        if i in done: continue
        if time.time() - t0 > a.budget_s: break
        r = lv.iloc[i]
        key = (r.model_slug, r.profile, r.task)
        rec = {"idx": i, "model_slug": r.model_slug, "profile": r.profile, "task": r.task, "condition": r.condition,
               "L3b_verdict": r.L3b_verdict, "L3a_model_r_with_half": r.L3a_model_r_with_half,
               "L3a_rel_model_sb": r.L3a_rel_model_sb}
        p = parse_task(r.task)
        rec["setup"] = p[0] if p else None
        if key not in runs:
            rec["error"] = "jsonl not found"; rows.append(rec); continue
        try:
            M = lc.load_model_jsonl(runs[key], bank, r.condition)
            rec.update(analyse(M, a.n_splits, a.seed))
        except Exception as e:
            rec["error"] = repr(e)[:200]
        rows.append(rec)
    df = pd.DataFrame(rows)
    if outp.exists():
        df = pd.concat([pd.read_csv(outp), df], ignore_index=True)
    df.to_csv(outp, index=False)
    print(f"{len(rows)} new rows in {time.time()-t0:.0f}s; total {len(df)}; next start idx {max(df.idx)+1 if len(df) else 0}")
