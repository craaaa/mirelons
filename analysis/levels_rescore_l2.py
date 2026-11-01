#!/usr/bin/env python3
"""Rescore only the condition-level (Level 2) columns of levels.csv after a change to the contrasts.

compare_l2() replays levels_core.compare() draw for draw: it calls the same halving, resampling and matched-
subsample functions in the same order with the same seed (the question resample is drawn and discarded, as
compare() draws it before every bootstrap batch), but computes only version means, so it skips the option-level
counts. Every other column of a levels.csv row is unchanged by a contrast definition. level_rows() is then run
with compare() / item_reliability() swapped for this replay, and only its L2 columns are kept.

Exactness check (--verify): with the previous contrasts the replay reproduces the stored gain, cost and plateau
columns of levels.csv to the last digit.

    python -m analysis.levels_rescore_l2 --verify --limit 3
    python -m analysis.levels_rescore_l2 --shard 0/4 --out parts/l2_0.csv
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_core as lc

C = lc.NT * lc.NL
KEYS = ("gain", "cost", "plateau")


def old_contrasts(vm):   # amendment item 12 (before 2026-10-15): cost = SayThrice - Interfere
    return {"gain": vm[:, 1] - vm[:, 0], "cost": vm[:, 2] - vm[:, 3], "plateau": vm[:, 2] - vm[:, 1]}


def kn(pop: lc.Pop, W: np.ndarray):
    """K (S,T,L,Q), N (S,T,L) from the cell and cell x correct block of the design (no endorsements)."""
    X = np.atleast_2d(W) @ lc._design(pop)[:, :C * (1 + lc.NQ)]
    return X[:, C:].reshape(-1, lc.NT, lc.NL, lc.NQ), X[:, :C].reshape(-1, lc.NT, lc.NL)


def split_batch_l2(H, M, n_rep, n_inner, rng, boot, contrasts):
    S = n_rep * n_inner
    if not boot:
        WA, WB = lc.halve(H.strata, np.ones((S, H.U)), rng)
    elif H.meta.get("record_halves"):
        WA, WB = lc.boot_halves_records(H, n_rep, n_inner, rng)
    else:
        WA, WB = lc.boot_halves(H.strata, n_rep, n_inner, rng)
    KA, NA = kn(H, WA)
    KB, NB = kn(H, WB)
    pools = lc.model_pool(M, n_rep, n_inner, rng, resample=boot)
    WM, short = lc.matched_subsample(M, pools, NA.reshape(S, -1), rng)
    KM, NM = kn(M, WM)
    sA, sB, sM = (contrasts(lc.version_means(k, n)) for k, n in ((KA, NA), (KB, NB), (KM, NM)))
    two = lambda sX: {**{k: np.abs(sX[k] - sB[k]) for k in KEYS}, **{f"{k}_signed": sX[k] - sB[k] for k in KEYS}}
    return two(sA), two(sM), short


def compare_l2(H, M, truth=None, n_splits=2000, n_boot=1000, n_inner=20, seed=0, batch=500, contrasts=None):
    contrasts = contrasts or lc.contrasts
    rng = np.random.default_rng(seed)
    ab, mb, short, done = {}, {}, 0, 0
    while done < n_splits:
        s = min(batch, n_splits - done)
        a, m, sh = split_batch_l2(H, M, 1, s, rng, False, contrasts)
        for k in a:
            ab.setdefault(k, []).append(a[k])
            mb.setdefault(k, []).append(m[k])
        short += sh
        done += s
    ab = {k: np.concatenate(v) for k, v in ab.items()}
    mb = {k: np.concatenate(v) for k, v in mb.items()}
    boot_d = {k: np.zeros(n_boot) for k in ab}
    boot_m = {k: np.zeros(n_boot) for k in ab}
    per, b = max(1, batch // n_inner), 0
    while b < n_boot:
        nb = min(per, n_boot - b)
        rng.integers(0, lc.NQ, size=(nb, lc.NT, lc.NQ))     # compare() draws the question resample here
        a, m, sh = split_batch_l2(H, M, nb, n_inner, rng, True, contrasts)
        short += sh
        for k in boot_d:
            boot_d[k][b:b + nb] = np.nanmean((m[k] - a[k]).reshape(nb, n_inner), 1)
            boot_m[k][b:b + nb] = np.nanmean(m[k].reshape(nb, n_inner), 1)
        b += nb
    res = {}
    for k in boot_d:
        d = mb[k] - ab[k]
        lo, hi = np.nanpercentile(boot_d[k], [2.5, 97.5])
        row = {"d": float(np.nanmean(d)), "d_lo": float(lo), "d_hi": float(hi),
               "ref_mean": float(np.nanmean(ab[k])), "ref_median": float(np.nanmedian(ab[k])),
               "ref_p05": float(np.nanpercentile(ab[k], 5)), "ref_p95": float(np.nanpercentile(ab[k], 95)),
               "model_mean": float(np.nanmean(mb[k])),
               "model_lo": float(np.nanpercentile(boot_m[k], 2.5)), "model_hi": float(np.nanpercentile(boot_m[k], 97.5)),
               "p_boot": float(min(1.0, 2 * min(np.mean(boot_d[k] <= 0), np.mean(boot_d[k] >= 0))))}
        if k in lc.TWO_GROUP:
            row["verdict"] = lc._verdict(lo, hi, lc.TWO_GROUP[k][1])
        res[k] = row
    nan = {f: float("nan") for f in ("d", "d_lo", "d_hi", "ref_mean", "ref_median", "ref_p05", "ref_p95",
                                    "model_mean", "model_lo", "model_hi", "p_boot")}
    for k in ("acc", "acc_signed", "item_r", "tau"):     # not recomputed; the caller keeps the stored columns
        res[k] = {**nan, "verdict": "not recomputed"}
    res["_meta"] = {"n_splits": n_splits, "n_boot": n_boot, "n_inner": n_inner, "seed": seed,
                    "matched_size_shortfall": short}
    return res


def l2_columns(Hbar, M, truth, href, hboot, args) -> dict:
    """level_rows() with the replayed compare; only its L2 / L2why columns (and the shortfall check) are kept."""
    orig_compare, orig_rel = lc.compare, lc.item_reliability
    lc.compare = compare_l2
    lc.item_reliability = lambda *a, **k: {"split_half": float("nan"), "p05": float("nan"), "sb": float("nan")}
    try:
        rec = la.level_rows(Hbar, M, truth, href, hboot, args)
    finally:
        lc.compare, lc.item_reliability = orig_compare, orig_rel
    return {k: v for k, v in rec.items() if k.startswith("L2") or k == "matched_size_shortfall"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-csv", default=str(la.OUT_DIR / "levels.csv"))
    ap.add_argument("--runs-root", default=str(la.RUNS))
    ap.add_argument("--out", default=None)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--verify", action="store_true", help="previous contrasts; compare with the stored columns")
    a = ap.parse_args(argv)
    lv = pd.read_csv(a.levels_csv)
    i, n = (int(x) for x in a.shard.split("/"))
    rows = lv.iloc[i::n]
    if a.limit:
        rows = rows.iloc[:a.limit]
    bank, truth, H = la.load_ref()
    runs = {(r["model_slug"], r["profile"], r["task"]): r["jsonl"] for r in la.discover(Path(a.runs_root))}
    first = rows.iloc[0]
    args = SimpleNamespace(n_splits=int(first.n_splits), n_boot=int(first.n_boot), n_inner=20, seed=int(first.seed))
    assert (rows.bar == "record").all() and (rows.n_splits == args.n_splits).all() and (rows.n_boot == args.n_boot).all()
    Hbar = lc.record_halves_pop(H)
    href = la.human_reference(H, truth, args.n_splits, args.seed)
    hboot = lc.own_bootstrap(H, truth, args.n_boot, args.seed)
    out, t0 = [], time.time()
    done = set()
    if a.out and Path(a.out).exists() and not a.verify:      # resume: keep finished rows
        prev = pd.read_csv(a.out)
        out = prev.to_dict("records")
        done = {tuple(str(x) for x in t) for t in prev[list(la.KEY)].itertuples(index=False)}
    for _, r in rows.iterrows():
        if tuple(str(r[k]) for k in la.KEY) in done:
            continue
        p = runs[(r.model_slug, r.profile, r.task)]
        sha = la._sha1(p)
        assert sha == r.jsonl_sha1, f"{p}: run file changed since scoring"
        M = lc.load_model_jsonl(p, bank, r.condition)
        if a.verify:
            res = compare_l2(Hbar, M, None, args.n_splits, args.n_boot, args.n_inner, args.seed, contrasts=old_contrasts)
            got = {f"L2_{k}_{f}": res[k][x] for k in KEYS for f, x in (("d", "d"), ("d_lo", "d_lo"), ("d_hi", "d_hi"),
                   ("ref_median", "ref_median"), ("ref_p95", "ref_p95"))}
            got.update({f"L2_{k}_signed_gap": res[f"{k}_signed"]["model_mean"] for k in KEYS})
            got["matched_size_shortfall"] = res["_meta"]["matched_size_shortfall"]
            diff = max(abs(v - r[k]) for k, v in got.items())
            print(f"{r.model_slug}/{r.profile}/{r.task}:{r.condition}  max |replay - stored| = {diff:.2e}", flush=True)
            out.append({**{k: r[k] for k in la.KEY}, "max_abs_diff": diff})
            continue
        rec = {k: r[k] for k in la.KEY}
        rec["jsonl_sha1"] = sha
        rec.update(l2_columns(Hbar, M, truth, href, hboot, args))
        out.append(rec)
        print(f"{len(out)}/{len(rows)} {r.model_slug}/{r.profile}/{r.task}:{r.condition}  cost {rec['L2_cost_verdict']}"
              f"  ({time.time() - t0:.0f}s)", flush=True)
        if a.out:
            Path(a.out).parent.mkdir(parents=True, exist_ok=True)
            pd.DataFrame(out).to_csv(a.out, index=False)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(out).to_csv(a.out, index=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
