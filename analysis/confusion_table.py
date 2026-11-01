#!/usr/bin/env python3
"""Option-level confusion matrix by passage version: listeners vs each setup's Figure 3 configurations.

Each question has four content options (option 5, "None of the above", is left out, as in levels_core.option_rates);
on this multi-select test every content option is either in the key or not, and either endorsed or not:

    true hit            endorsed, in the key            = hit rate
    missed              not endorsed, in the key        = 1 - hit rate
    false endorsement   endorsed, not in the key        = false-endorsement rate
    true abstention     not endorsed, not in the key    = 1 - false-endorsement rate

Rates are means over topics of the topic x version rate (levels_core.option_rates). Models: the best-case
configuration per model x setup (levels_figures.select_best, as in Figure 3); each model gets one rate per version and
a setup's value is the median over its models (IQR in the CSV).

With --nota: only the questions whose answer is "None of the above" (3 of 20, one in each of three topics), with
option 5 included, so the key is NOTA alone: true hit = endorsed NOTA, missed = did not, false endorsement =
endorsed a content option (of 4), true abstention = left a content option unendorsed; plus "accuracy" = the share
of responses that endorsed NOTA and nothing else, and "NOTA on answerable" = NOTA endorsed on the 17 content-keyed
questions (the false-alarm side). Means over topics.

    python -m analysis.confusion_table [--nota] [--runs-root data/models]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_core as lc
from analysis import levels_figure_prototypes as fp
from analysis import levels_figures as lf

VERSIONS = [lc.LEVEL_LABEL[l] for l in lc.LEVELS]
CELLS = ["true hit", "missed", "false endorsement", "true abstention"]


def cells(pop: lc.Pop, truth) -> pd.DataFrame:
    """Rows = versions, columns = the four cells (proportions)."""
    _, N, E = lc.counts(pop, np.ones((1, pop.U)))
    hit, fe = lc.option_rates(E, N, truth)
    return pd.DataFrame({"true hit": hit[0], "missed": 1 - hit[0], "false endorsement": fe[0],
                         "true abstention": 1 - fe[0]}, index=VERSIONS)


def nota_rates(K, N, E, truth):
    """(S,L) NOTA hit, content false-endorsement, accuracy on the NOTA-keyed questions and NOTA endorsed on the
    content-keyed questions; each a mean over the topics that have such questions."""
    qn = truth[:, :, lc.NOTA - 1]                                    # (T,Q) NOTA-keyed questions
    nq, nc = qn.sum(1)[None, :, None], (~qn).sum(1)[None, :, None]   # per topic: 0 or 1 NOTA question
    with np.errstate(invalid="ignore", divide="ignore"):
        hit = np.einsum("stlq,tq->stl", E[..., lc.NOTA - 1], qn) / (N * nq)
        fe = np.einsum("stlqo,tq->stl", E[..., :lc.NOTA - 1], qn) / (N * 4 * nq)
        acc = np.einsum("stlq,tq->stl", K, qn) / (N * nq)
        fnota = np.einsum("stlq,tq->stl", E[..., lc.NOTA - 1], ~qn) / (N * nc)
    return tuple(np.nanmean(x, 1) for x in (hit, fe, acc, fnota))


def cells_nota(pop: lc.Pop, truth) -> pd.DataFrame:
    """As cells, on the NOTA-keyed questions only (all five options; key = option 5), plus question accuracy and
    NOTA endorsed on answerable questions."""
    hit, fe, acc, fnota = (x[0] for x in nota_rates(*lc.counts(pop, np.ones((1, pop.U))), truth))
    return pd.DataFrame({"true hit": hit, "missed": 1 - hit, "false endorsement": fe, "true abstention": 1 - fe,
                         "accuracy": acc, "NOTA on answerable": fnota}, index=VERSIONS)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-dir", default=str(la.OUT_DIR))
    ap.add_argument("--runs-root", default=str(la.RUNS))
    ap.add_argument("--prompted-condition", default="C2")
    ap.add_argument("--nota", action="store_true", help="NOTA-keyed questions only")
    args = ap.parse_args(argv)
    fn, cols, tag = ((cells_nota, CELLS + ["accuracy", "NOTA on answerable"], "_nota") if args.nota
                     else (cells, CELLS, ""))
    src, runs = Path(args.levels_dir), Path(args.runs_root)
    bank, truth, H = la.load_ref()

    df = lf.load(src / "levels.csv", src / "levels_human_reference.json", args.prompted_condition)
    df["human_od"], df["human_od_lo"], df["human_od_hi"] = lf.human_once_distract()
    best = lf.select_best(df, lf.listener_scales())
    sel = best[best.selected]

    rows = [fn(H, truth).assign(group="Human", model="listeners")]
    for r in sel.itertuples():
        path = lc.run_files(runs / r.model_slug / r.profile / r.task / "tasks")[0]
        rows.append(fn(lc.load_model_jsonl(path, bank, r.condition), truth)
                    .assign(group=fp.SETUPS[r.setup][0], model=r.model_slug))
    long = pd.concat(rows).rename_axis("version").reset_index()

    order = ["Human"] + [v[0] for v in fp.SETUPS.values()]
    g = long.groupby(["group", "version"])[cols]
    summ = g.median().join(g.quantile(.25).add_suffix("_q25")).join(g.quantile(.75).add_suffix("_q75")).reset_index()
    summ["n_models"] = long.groupby(["group", "version"]).model.nunique().values
    summ["group"] = pd.Categorical(summ.group, order)
    summ["version"] = pd.Categorical(summ.version, VERSIONS)
    summ = summ.sort_values(["version", "group"])
    out = src / f"confusion_by_version{tag}.csv"
    summ.to_csv(out, index=False)
    long.to_csv(src / f"confusion_by_version{tag}_models.csv", index=False)

    for v in VERSIONS:
        t = summ[summ.version == v].set_index("group")[cols]
        print(f"\n{v} ({'NOTA-keyed questions, % of options' if args.nota else '% of content options'}; "
              f"setups: median over models)")
        print((100 * t).round(1).to_string())
    print(f"\n-> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
