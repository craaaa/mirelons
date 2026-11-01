#!/usr/bin/env python3
"""Figure: model size vs item-level agreement with listeners, memory-limited setups.

One point per model x memory setup (Compactor, Summary, CBUS, CBUS + dropout) at the Figure 3 best-case
configuration; x = parameters (B, log scale; only open-weight models whose name gives a size: Qwen2.5, Qwen3,
Qwen3.8, Gemma 4), y = item agreement r (L3a_model_r_with_half). Yellow band = listener two-half reference (median, 5th percentile). Spearman rho over all points is printed, not drawn.

    python -m analysis.size_item_figure --font-dir <Source Sans Pro .ttf folder>
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import numpy as np
import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_figure_prototypes as fp
from analysis import levels_figures as lf


def data(src: Path) -> pd.DataFrame:
    df = lf.load(src / "levels.csv", src / "levels_human_reference.json", "C2")
    df["human_od"], df["human_od_lo"], df["human_od_hi"] = lf.human_once_distract()
    best = lf.select_best(df, lf.listener_scales())
    d = best[best.selected & (best.setup != "prompted")].copy()
    size = d.model_slug.str.extract(r"-([\d.]+)B(?:-|$)", expand=False)
    d = d[size.notna()].assign(size_b=size[size.notna()].astype(float))
    d["Setup"] = pd.Categorical(d.setup.map(lambda s: fp.SETUPS[s][0]),
                                [fp.SETUPS[s][0] for s in fp.SETUPS if s != "prompted"])
    d["r"] = d.L3a_model_r_with_half
    return d


def plot(d: pd.DataFrame, out: Path):
    from plotnine import (aes, annotate, element_blank, element_text, geom_line, geom_point, ggplot, guide_legend,
                          guides, labs, position_jitter, scale_x_log10, scale_y_continuous, theme)
    from scipy.stats import spearmanr
    rho = spearmanr(d.size_b, d.r).statistic
    med = d.groupby(["model_slug", "size_b"], as_index=False).r.median().sort_values("size_b")
    r_ref, r_lo = d.L3a_ref_median.median(), d.L3a_ref_p05.median()
    p = (ggplot(d, aes("size_b", "r"))
         + annotate("rect", xmin=0.4, xmax=90, ymin=r_lo, ymax=1.0, fill=fp.HUMAN_BAND, alpha=fp.HUMAN_BAND_ALPHA)
         + annotate("segment", x=0.4, xend=90, y=r_ref, yend=r_ref, color=fp.INK, linetype="dotted", size=0.5)
         + annotate("segment", x=0.4, xend=90, y=0, yend=0, color=fp.INK_SOFT, size=0.4)
         + geom_point(aes(shape="Setup", fill="Setup"), color=fp.INK, size=1.6, stroke=0.25, alpha=0.9,
                      position=position_jitter(width=0.03, height=0, random_state=2))
         + annotate("text", x=0.45, y=r_ref + 0.02, label="Listeners (two halves)", ha="left", va="bottom", size=6,
                    color=fp.INK, family=fp.FONT)
         + scale_x_log10(breaks=[0.5, 1, 2, 4, 8, 16, 32, 64], labels=["0.5", "1", "2", "4", "8", "16", "32", "64"])
         + scale_y_continuous(limits=(-0.55, 1.0), breaks=[-0.5, 0, 0.5, 1.0])
         + fp._scales()
         + labs(x="Parameters (B, log scale)", y="Item agreement with listeners (r)")
         + fp._theme()
         + guides(shape=guide_legend(nrow=1), fill=guide_legend(nrow=1))
         + theme(figure_size=(fp.ONE_COL, 2.4), legend_position="bottom", legend_title=element_blank(),
                 legend_text=element_text(size=6, margin={"l": 1, "r": 4, "units": "pt"}), legend_key_size=7,
                 legend_margin=0, legend_box_margin=0))
    out.mkdir(parents=True, exist_ok=True)
    fp._save(p.draw(), out, "fig_size_item")
    print(f"{len(d)} points, {d.model_slug.nunique()} models; Spearman rho = {rho:.2f}; "
          f"models: {', '.join(fp.model_label(m) for m in med.model_slug)}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-dir", default=str(la.OUT_DIR))
    ap.add_argument("--out-dir", default=str(la.FIG_DIR))
    ap.add_argument("--font-dir", default=str(la.FONTS))
    args = ap.parse_args(argv)
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    fp._register_fonts(args.font_dir)
    plot(data(Path(args.levels_dir)), Path(args.out_dir))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
