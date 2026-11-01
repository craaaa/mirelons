#!/usr/bin/env python3
"""Appendix figure: listener accuracy on each question by passage version, one table per topic
(fig_question_accuracy.pdf). Rebuilt 2026-10-12 because the original script was not in the repo.

Cells = exact-match accuracy per question x version from longdata_strict (201 listeners); rows ordered by mean
accuracy over the four versions (easiest on top); columns Interfere, SayOnce, SayTwice, SayThrice. Paper style from levels_figure_prototypes (Source Sans Pro, TrueType embedding).

    python -m analysis.question_accuracy_figure --font-dir <Source Sans Pro .ttf folder>
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_core as lc
from analysis import levels_figure_prototypes as fp

TOPIC_LABEL = {"astronomy": "Astronomy", "fabrics": "Fabrics", "fruits_v2": "Fruits", "martial_arts": "Martial arts"}
VERSIONS = [lc.LEVEL_LABEL[l] for l in lc.LEVELS]          # SayOnce, SayTwice, SayThrice, Interfere
COLUMNS = [VERSIONS[-1]] + VERSIONS[:-1]                  # Interfere on the left (user, 2026-10-12)


def table(csv: Path) -> pd.DataFrame:
    d = pd.read_csv(csv)
    d["Topic"] = d.topic.map(TOPIC_LABEL)
    d["Version"] = d.condition.map(lc.LEVEL_LABEL)
    d["Question"] = d.question_id.str.replace("_V2_", "", regex=False)          # QF_V2_01 -> QF01 (paper App. A)
    t = d.groupby(["Topic", "Question", "Version"]).agg(acc=("correct", "mean"), n=("correct", "size")).reset_index()
    order = (t.groupby(["Topic", "Question"]).acc.mean().reset_index()
             .sort_values(["Topic", "acc"], ascending=[False, True]))           # within topic: hardest first = bottom
    t["row"] = pd.Categorical(t.Topic + "|" + t.Question, categories=list(order.Topic + "|" + order.Question))
    t["Version"] = pd.Categorical(t.Version, categories=COLUMNS)
    t["Topic"] = pd.Categorical(t.Topic, categories=list(TOPIC_LABEL.values()))
    t["label"] = t.acc.map(lambda v: f"{v:.2f}".lstrip("0") if v < 1 else "1")
    t["light"] = t.acc > 0.6                                                    # dark text on the light cells
    return t


def plot(t: pd.DataFrame, out: Path):
    from plotnine import (aes, element_blank, element_text, facet_wrap, geom_text, geom_tile, ggplot, guide_colorbar,
                          labs, scale_color_manual, scale_fill_cmap, scale_x_discrete, scale_y_discrete, theme)
    p = (ggplot(t, aes("Version", "row", fill="acc"))
         + geom_tile(color="white", size=0.6)
         + geom_text(aes(label="label", color="light"), size=6.5, family=fp.FONT, show_legend=False)
         + facet_wrap("Topic", ncol=2, scales="free_y")
         + scale_fill_cmap("cividis", limits=(0, 1), breaks=[0, .25, .5, .75, 1],
                           labels=["0", ".25", ".5", ".75", "1"], name="Accuracy",
                           guide=guide_colorbar(nbin=50))
         + scale_color_manual(values={True: fp.TEXT, False: "white"})
         + scale_x_discrete(expand=(0, 0))
         + scale_y_discrete(labels=lambda xs: [x.split("|")[1] for x in xs], expand=(0, 0))
         + labs(x="", y="")
         + fp._theme()
         + theme(figure_size=(fp.TWO_COL, 3.3), legend_position="right",
                 legend_title=element_text(size=7, family=fp.FONT), legend_text=element_text(size=6.5, family=fp.FONT),
                 legend_key_height=60, legend_key_width=7,
                 panel_grid_major=element_blank(), axis_ticks=element_blank(),
                 panel_spacing_x=0.03, panel_spacing_y=0.05))
    out.mkdir(parents=True, exist_ok=True)
    p.save(out / "fig_question_accuracy.pdf", verbose=False)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out-dir", default=str(la.FIG_DIR))
    ap.add_argument("--font-dir", default=str(la.FONTS))
    args = ap.parse_args(argv)
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    fp._register_fonts(args.font_dir)
    t = table(la.HUMAN_CSV)
    print(f"cells {len(t)}; listeners per cell {t.n.min()}-{t.n.max()}")
    plot(t, Path(args.out_dir))
    print(f"-> {Path(args.out_dir) / 'fig_question_accuracy.pdf'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
