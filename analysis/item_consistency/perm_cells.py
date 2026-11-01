"""Permutation test per configuration: shuffle version labels within topic (difficulty cannot depend on version),
compare the observed median (cross - within) at half size with the null. Same statistic as for listeners."""
import sys, time; sys.dont_write_bytecode = True
import numpy as np, pandas as pd
from pathlib import Path
from analysis import levels_analysis as la, levels_core as lc
from analysis.paths import LEVELS, RESULTS, RUNS
from analysis.item_consistency.item_consistency import prof, r_rows, PAIRS, NL, NT
DP = [i for i,(a,b) in enumerate(PAIRS) if 3 in (a,b)]; OP = [i for i,(a,b) in enumerate(PAIRS) if 3 not in (a,b)]
def stat(P0, l, rng, S):
    R = len(P0.t)
    P = lc.Pop("x", P0.t, l, P0.corr, P0.end, np.arange(R), P0.t*NL + l)
    WA, WB = lc.halve(P.strata, np.ones((S, R)), rng)
    pA, pB = prof(*lc.counts(P, WA)[:2]), prof(*lc.counts(P, WB)[:2])
    with np.errstate(all="ignore"):
        win = np.stack([r_rows(pA[:,:,k], pB[:,:,k]) for k in range(NL)], 1); W = np.nanmean(win, 1)
        crs = np.stack([r_rows(pA[:,:,a], pB[:,:,b]) for a,b in PAIRS], 1)
        return np.array([np.nanmedian(np.nanmean(crs,1)-W), np.nanmedian(np.nanmean(crs[:,DP],1)-W), np.nanmedian(np.nanmean(crs[:,OP],1)-W)])
def test(P0, rng, n_perm, S_obs=200, S_null=30):
    obs = stat(P0, P0.l, rng, S_obs); null = []
    for _ in range(n_perm):
        l = P0.l.copy()
        for t in range(NT):
            m = P0.t == t; l[m] = rng.permutation(l[m])
        null.append(stat(P0, l, rng, S_null))
    null = np.array(null)
    p = [(1 + np.sum(null[:,j] <= obs[j])) / (1 + n_perm) for j in range(3)]
    return obs, p
if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--n-perm", type=int, default=200)
    ap.add_argument("--budget-s", type=float, default=150); ap.add_argument("--runs-root", default=str(RUNS)); ap.add_argument("--limit", type=int, default=None)
    a = ap.parse_args()
    bank, truth, H = la.load_ref()
    cfg = pd.read_csv(RESULTS / "item_consistency" / "all_configs_main_arm.csv")
    cfg = cfg[cfg.selected].reset_index(drop=True)
    runs = {(r["model_slug"], r["profile"], r["task"]): r["jsonl"] for r in la.discover(Path(a.runs_root))}
    outp = Path(a.out); prev = pd.read_csv(outp) if outp.exists() else pd.DataFrame(columns=["model_slug","setup"])
    done = set(zip(prev.model_slug, prev.setup)); rows = []; t0 = time.time()
    for _, r in cfg.iterrows():
        if (r.model_slug, r.setup) in done: continue
        if time.time() - t0 > a.budget_s or (a.limit and len(rows) >= a.limit): break
        M = lc.load_model_jsonl(runs[(r.model_slug, r.profile, r.task)], bank, r.condition)
        obs, p = test(M, np.random.default_rng(abs(hash((r.model_slug, r.setup))) % 2**32), a.n_perm)
        rows.append({"model_slug": r.model_slug, "setup": r.setup, "perm_diff_all": obs[0], "perm_diff_distract": obs[1],
                     "perm_diff_nodistract": obs[2], "p_all": p[0], "p_distract": p[1], "p_nodistract": p[2], "n_perm": a.n_perm})
    df = pd.concat([prev, pd.DataFrame(rows)], ignore_index=True); df.to_csv(outp, index=False)
    print(f"{len(rows)} new in {time.time()-t0:.0f}s; total {len(df)}/{len(cfg)}")
