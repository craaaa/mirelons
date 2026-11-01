#!/usr/bin/env python3
"""Paper figure: error types by passage version, listeners vs model setups (signal-detection layout).

  (a) Questions with an answer in the passage: hit rate (keyed content options endorsed) against false-endorsement
      rate (unkeyed content options endorsed).
  (b) "None of the above" questions: NOTA endorsed when it is the answer (3 questions) against NOTA endorsed when
      an answer was in the passage (17 questions).

One panel per version; faint points = models (Figure 3 best-case configurations), large markers = setup medians,
cross = listeners; dotted diagonal = chance (endorsing regardless of the key). Reads the CSVs written by
confusion_table.py (run it with and without --nota first).

    python -m analysis.confusion_figure --font-dir <Source Sans Pro .ttf folder>
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_figure_prototypes as fp

VERSIONS = ["SayOnce", "SayTwice", "SayThrice", "Interfere"]
SETUP_LABELS = [v[0] for v in fp.SETUPS.values()]


def _row(d: pd.DataFrame, x: str, y: str, title: str, xlab: str, ylab: str, xmax: float, xbreaks: list):
    from plotnine import (aes, annotate, coord_cartesian, facet_wrap, geom_point, ggplot, labs, scale_x_continuous,
                          scale_y_continuous)
    d = d.assign(xp=100 * d[x], yp=100 * d[y])
    hum = d[d.group == "Human"]
    mod = d[d.group != "Human"].assign(Setup=lambda v: pd.Categorical(v.group, SETUP_LABELS))
    med = mod.groupby(["Setup", "version"], observed=True)[["xp", "yp"]].median().reset_index()
    return (ggplot(mod, aes("xp", "yp"))
            + annotate("segment", x=0, xend=100, y=0, yend=100, color=fp.INK_SOFT, linetype="dotted", size=0.45)
            + geom_point(aes(shape="Setup", fill="Setup"), color="none", size=0.8, alpha=0.3)
            + geom_point(data=hum, shape="+", size=5, color=fp.INK, stroke=1.1)
            + geom_point(aes(shape="Setup", fill="Setup"), data=med, color=fp.INK, size=2.0, stroke=0.4)
            + facet_wrap("version", nrow=1) + fp._scales()
            + scale_x_continuous(breaks=xbreaks) + scale_y_continuous(breaks=[0, 25, 50, 75, 100])
            + coord_cartesian(xlim=(0, xmax), ylim=(0, 100))
            + labs(title=title, x=xlab, y=ylab) + fp._theme())


def plot(src: Path, out: Path):
    from matplotlib.lines import Line2D
    from plotnine import theme
    cont = pd.read_csv(src / "confusion_by_version_models.csv")
    nota = pd.read_csv(src / "confusion_by_version_nota_models.csv")
    for d in (cont, nota):
        d["version"] = pd.Categorical(d.version, VERSIONS)
    xa = max(30.0, 100 * cont["false endorsement"].max() * 1.05)
    a = _row(cont, "false endorsement", "true hit", "(a) Questions with an answer in the passage",
             "False endorsements (% of wrong options)", "Hits (% of correct options)", xa, [0, 10, 20, 30])
    b = _row(nota, "NOTA on answerable", "true hit", '(b) "None of the above" questions',
             "NOTA chosen when an answer exists (%)", "NOTA chosen when correct (%)", 100, [0, 25, 50, 75, 100])
    fig = ((a / b) & theme(figure_size=(fp.TWO_COL, 3.8), plot_margin_bottom=0.04)).draw()
    h = [Line2D([], [], marker=fp.SETUPS[s][2], markerfacecolor=fp.SETUP_COLOR[s], markeredgecolor=fp.INK,
                markeredgewidth=0.5, linestyle="none", markersize=5.5, label=fp.SETUPS[s][0]) for s in fp.SETUPS]
    h += [fp._human_handle(), Line2D([], [], color=fp.INK_SOFT, linestyle=":", linewidth=1.0, label="Chance")]
    fig.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=len(h), frameon=False,
               prop={"family": fp.FONT, "size": 7}, handletextpad=0.4, columnspacing=1.2)
    out.mkdir(parents=True, exist_ok=True)
    fp._save(fig, out, "fig_error_types")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-dir", default=str(la.OUT_DIR))
    ap.add_argument("--out-dir", default=str(la.FIG_DIR))
    ap.add_argument("--font-dir", default=str(la.FONTS))
    args = ap.parse_args(argv)
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    fp._register_fonts(args.font_dir)
    plot(Path(args.levels_dir), Path(args.out_dir))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
