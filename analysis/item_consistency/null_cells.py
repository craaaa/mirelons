"""Parametric null per population: logit p[t,l,q] = a[t,l] + b[t,q] (same question ranking in every version, each
version keeps its own accuracy), fitted to the population's own counts (+0.5/+1 pseudo-counts against separation);
records re-simulated with the population's own (topic, version) layout; ratio and cross - within recomputed.
Answers: how consistent would this population look if its ranking really did not depend on version?"""
import sys, time; sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np, pandas as pd
from analysis import levels_analysis as la, levels_core as lc
from analysis.paths import LEVELS, RESULTS, RUNS
from analysis.item_consistency.item_consistency import prof, r_rows, PAIRS, NL, NT, NQ

def fit_additive(K, N, iters=50):
    """K (T,L,Q), N (T,L) -> p (T,L,Q) under a[t,l] + b[t,q]; per topic IRLS on pseudo-counted binomials."""
    p = np.zeros((NT, NL, NQ))
    for t in range(NT):
        k = (K[t] + .5).ravel(); n = np.repeat(N[t] + 1., NQ)
        X = np.zeros((NL * NQ, NL + NQ - 1)); L, Q = np.meshgrid(np.arange(NL), np.arange(NQ), indexing="ij")
        X[np.arange(NL * NQ), L.ravel()] = 1
        for q in range(NQ - 1):
            X[Q.ravel() == q, NL + q] = 1
        X[Q.ravel() == NQ - 1, NL:] = -1
        beta = np.zeros(X.shape[1])
        for _ in range(iters):
            eta = X @ beta; mu = 1 / (1 + np.exp(-eta)); w = n * mu * (1 - mu)
            step = np.linalg.solve(X.T @ (X * w[:, None]) + 1e-8 * np.eye(X.shape[1]), X.T @ (k - n * mu))
            beta += step
            if np.abs(step).max() < 1e-10: break
        p[t] = (1 / (1 + np.exp(-(X @ beta)))).reshape(NL, NQ)
    return p

def stat(t, l, corr, rng, S):
    R = len(t)
    P = lc.Pop("x", t, l, corr, np.zeros((R, NQ, 5)), np.arange(R), t * NL + l)
    WA, WB = lc.halve(P.strata, np.ones((S, R)), rng)
    pA, pB = prof(*lc.counts(P, WA)[:2]), prof(*lc.counts(P, WB)[:2])
    with np.errstate(all="ignore"):
        W = np.nanmean(np.stack([r_rows(pA[:, :, k], pB[:, :, k]) for k in range(NL)], 1), 1)
        C = np.nanmean(np.stack([r_rows(pA[:, :, a], pB[:, :, b]) for a, b in PAIRS], 1), 1)
    return np.nanmedian(C) / np.nanmedian(W), np.nanmedian(C - W)

def null_test(pop, rng, B=300, S_obs=200, S_null=30):
    K, N, _ = lc.counts(pop, np.ones((1, pop.U)))
    p = fit_additive(K[0], N[0])
    obs = stat(pop.t, pop.l, pop.corr, rng, S_obs)
    sims = np.array([stat(pop.t, pop.l, (rng.random(pop.corr.shape) < p[pop.t, pop.l]).astype(float), rng, S_null)
                     for _ in range(B)])
    return {"ratio_obs": obs[0], "diff_obs": obs[1], "ratio_null_median": float(np.nanmedian(sims[:, 0])),
            "ratio_null_p05": float(np.nanpercentile(sims[:, 0], 5)), "diff_null_median": float(np.nanmedian(sims[:, 1])),
            "p_null": float((1 + np.sum(sims[:, 1] <= obs[1])) / (1 + B)),
            "acc_by_version": "/".join(f"{x:.2f}" for x in (K[0].sum(-1) / (NQ * N[0])).mean(0))}

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--runs-root", default=str(RUNS))
    ap.add_argument("--B", type=int, default=300); ap.add_argument("--budget-s", type=float, default=140)
    ap.add_argument("--humans", action="store_true"); ap.add_argument("--limit", type=int, default=None)
    a = ap.parse_args()
    bank, truth, H = la.load_ref()
    if a.humans:
        Hr = lc.record_halves_pop(H)
        Hr2 = lc.Pop("h", Hr.t, Hr.l, Hr.corr, Hr.end, np.arange(len(Hr.t)), Hr.t * NL + Hr.l)  # halve within cell
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in null_test(Hr2, np.random.default_rng(5), B=1000).items()}); sys.exit()
    cfg = pd.read_csv(RESULTS / "item_consistency" / "all_configs_main_arm.csv"); cfg = cfg[cfg.selected]
    runs = {(r["model_slug"], r["profile"], r["task"]): r["jsonl"] for r in la.discover(Path(a.runs_root))}
    outp = Path(a.out); prev = pd.read_csv(outp) if outp.exists() else pd.DataFrame(columns=["model_slug", "setup"])
    done = set(zip(prev.model_slug, prev.setup)); rows = []; t0 = time.time()
    for _, r in cfg.iterrows():
        if (r.model_slug, r.setup) in done: continue
        if time.time() - t0 > a.budget_s or (a.limit and len(rows) >= a.limit): break
        M = lc.load_model_jsonl(runs[(r.model_slug, r.profile, r.task)], bank, r.condition)
        rows.append({"model_slug": r.model_slug, "setup": r.setup, "B": a.B,
                     **null_test(M, np.random.default_rng(abs(hash((r.model_slug, r.setup))) % 2**32), B=a.B)})
    df = pd.concat([prev, pd.DataFrame(rows)], ignore_index=True); df.to_csv(outp, index=False)
    print(f"{len(rows)} new in {time.time()-t0:.0f}s; total {len(df)}/{len(cfg)}")
