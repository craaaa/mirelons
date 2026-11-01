#!/usr/bin/env python3
"""Paper figure "Model priors drive item-level agreement": item agreement r (model vs listener item difficulty,
L3a_model_r_with_half) per model (rows, sorted by mean over setups) and setup (columns), at the Figure 3 best-case
configuration of each model x setup. Horizontal banding = the model sets agreement across setups.

With --configs all (default), each cell is the median r over every main-arm configuration of that model x setup
(all k, encodings, thinking modes and prompt versions), leaving out configurations whose own item reliability is
below .5; output fig_model_priors_all.pdf. --configs best reproduces fig_model_priors.pdf.

    python -m analysis.priors_figure --font-dir <Source Sans Pro .ttf folder> [--configs best]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_figure_prototypes as fp
from analysis import levels_figures as lf
from analysis.confusion_matrix_figure import cell_rects

SETUP_KEYS = list(fp.SETUPS)                      # prompted, compactor, summary, chosen-propositions, random-dropout


def load(src: Path, configs: str = "all") -> pd.DataFrame:
    """Models x setups table of item agreement r (best-case configuration, or median over all estimable
    configurations), rows sorted by mean."""
    df = lf.load(src / "levels.csv", src / "levels_human_reference.json", "C2")
    df["human_od"], df["human_od_lo"], df["human_od_hi"] = lf.human_once_distract()
    best = lf.select_best(df, lf.listener_scales())
    if configs == "all":
        est = best[best.L3a_verdict != "not estimable"]
        R = est.pivot_table(index="model_slug", columns="setup", values="L3a_model_r_with_half", aggfunc="median")
        R = R.reindex(columns=SETUP_KEYS)
    else:
        R = best[best.selected].pivot_table(index="model_slug", columns="setup", values="L3a_model_r_with_half")[SETUP_KEYS]
    return R.loc[R.mean(axis=1).sort_values(ascending=False).index]


def plot(R: pd.DataFrame, out: Path, fs: float = 7, name: str = "fig_model_priors"):
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    font = {"family": fp.FONT}
    cmap = LinearSegmentedColormap.from_list("r", ["#ffffff", "#9cb8ff", "#1f3f99"])
    lo, hi = -0.2, 0.7
    fig, ax = plt.subplots(figsize=(fp.ONE_COL, 3.9))
    fig.subplots_adjust(left=0.3, right=0.995, top=0.915, bottom=0.005)
    M = R.values
    cell_rects(ax, np.clip(M, lo, hi), cmap, lo, hi)
    ax.set_aspect("auto")
    for (a, b), val in np.ndenumerate(M):
        if not np.isfinite(val):
            continue
        val = round(float(val), 2) + 0.0            # -0.004 -> 0.0, so no "−.00"
        ax.text(b, a, f"{val:.2f}".replace("0.", ".").replace("-.", "−."), ha="center", va="center", fontsize=5.5,
                fontdict=font, color="white" if val > 0.45 else fp.TEXT)
    ax.set_xticks(range(len(SETUP_KEYS)))
    ax.set_xticklabels([fp.SETUPS[s][0].replace(" + ", "\n+ ") for s in SETUP_KEYS], fontsize=6, fontdict=font)
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(R)))
    ax.set_yticklabels([fp.model_label(m) for m in R.index], fontsize=6, fontdict=font)
    ax.tick_params(length=0, pad=2)
    for sp in ax.spines.values():
        sp.set_visible(False)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.pdf")
    plt.close(fig)
    print(f"{len(R)} models x {len(SETUP_KEYS)} setups")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-dir", default=str(la.OUT_DIR))
    ap.add_argument("--out-dir", default=str(la.FIG_DIR))
    ap.add_argument("--font-dir", default=str(la.FONTS))
    ap.add_argument("--configs", choices=["all", "best"], default="all")
    args = ap.parse_args(argv)
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    fp._register_fonts(args.font_dir)
    plot(load(Path(args.levels_dir), args.configs), Path(args.out_dir),
         name="fig_model_priors_all" if args.configs == "all" else "fig_model_priors")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
