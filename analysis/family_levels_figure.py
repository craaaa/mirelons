#!/usr/bin/env python3
"""Model-specific versions of fig_main_levels_best: one figure per model family, same three panels (overall
accuracy, condition level, item level) at the Figure 3 best-case configurations, but every model drawn as its own
point (colour = model, named in the legend; shape = setup) instead of per-setup box plots.

  fig_main_levels_best_<family>.pdf   (Qwen2.5, Qwen3, Gemini, Gemma, GPT-6, Claude, DeepSeek, GLM)
  fig_main_levels_best_models.pdf     all models in one appendix figure: one row per group (small families merged),
                                      shared axis ranges, model legend at the right of each row

With --configs all (default), every main-arm configuration is drawn (all k, encodings, thinking modes and prompt
versions; no robustness arm) instead of the best case, and the files are named fig_main_levels_all_*. Item
agreement is left out for configurations whose own item reliability is below .5 ("not estimable").

    python -m analysis.family_levels_figure --font-dir <Source Sans Pro .ttf folder> [--configs best]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_figure_prototypes as fp
from analysis import levels_figures as lf

# distinct colours for up to 7 models in a family (Okabe-Ito order, black last), smallest / first model first
MODEL_COLORS = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#D55E00", "#56B4E9", "#000000"]
SETUP_LABELS = [v[0] for v in fp.SETUPS.values()]
SETUP_SHAPES = {v[0]: v[2] for v in fp.SETUPS.values()}


def load(src: Path, configs: str = "all") -> pd.DataFrame:
    df = lf.load(src / "levels.csv", src / "levels_human_reference.json", "C2")
    df["human_od"], df["human_od_lo"], df["human_od_hi"] = lf.human_once_distract()
    best = lf.select_best(df, lf.listener_scales())
    cd, cd_hi = lf.condition_reference()
    best["cond_ref"], best["cond_ref_hi"] = cd, cd_hi
    d = fp._prep(best if configs == "all" else best[best.selected])
    d.loc[d.L3a_verdict == "not estimable", "r"] = np.nan   # model's own item reliability < .5
    return d


def family_figure(d: pd.DataFrame, R: dict, fam: str, out: Path, fs: float = 7, prefix: str = "fig_main_levels_best_",
                  pt: dict | None = None):
    pt = pt or dict(size=1.6, alpha=1.0)
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    from plotnine import (aes, annotate, coord_flip, element_blank, geom_hline, geom_point, geom_vline, ggplot, labs,
                          position_dodge, scale_color_manual, scale_fill_manual, scale_shape_manual,
                          scale_x_discrete, theme)
    labels = sorted(d.model.map(fp.model_label).unique(), key=fp._size_key)
    col = dict(zip(labels, MODEL_COLORS))
    d = d.assign(Model=pd.Categorical(d.model.map(fp.model_label), labels),
                 Setup=pd.Categorical(d.Setup.astype(str), SETUP_LABELS))
    rows = ["Human"] + SETUP_LABELS
    d = d.assign(row=pd.Categorical(d.Setup.astype(str), rows[::-1]))
    scales = [scale_color_manual(values=col), scale_fill_manual(values=col),
              scale_shape_manual(values=SETUP_SHAPES)]
    dodge = position_dodge(width=0.7)

    def strip(x, lo, hi, star, title, xlab, show_y):
        p = (ggplot(d, aes("row", x, group="Model"))
             + annotate("rect", ymin=lo, ymax=hi, xmin=-np.inf, xmax=np.inf, fill=fp.HUMAN_BAND,
                        alpha=fp.HUMAN_BAND_ALPHA)
             + geom_hline(yintercept=0, color=fp.INK_SOFT, size=0.5)
             + geom_hline(yintercept=star, color=fp.INK, linetype="dotted", size=0.5)
             + geom_point(aes(fill="Model", shape="Setup"), color=fp.INK, size=pt["size"], alpha=pt["alpha"],
                          stroke=0.25, position=dodge)
             + fp._human_pt("Human", star)
             + scale_x_discrete(drop=False) + coord_flip() + labs(title=title, y=xlab, x="") + fp._theme()
             + scales)
        return p if show_y else p + theme(axis_text_y=element_blank(), axis_ticks_major_y=element_blank())

    pa = strip("acc_pct", R["acc_lo"], R["acc_hi"], R["acc"], "(a) Overall accuracy", "Accuracy (%)", True)
    pb = (ggplot(d, aes("gain_pp", "od_pp")) + fp._ref_layers_b(R, fp.HUMAN_BAND, fp.HUMAN_BAND_ALPHA, y="od")
          + fp._star_b(R, hollow=True, y="od")
          + geom_point(aes(fill="Model", shape="Setup"), color=fp.INK, size=pt["size"], alpha=pt["alpha"], stroke=0.25)
          + labs(title="(b) Condition level", **fp.LAB_B) + fp._theme() + scales)
    pc = strip("r", R["r_lo"], 1.0, R["r"], "(c) Item level",
               "Correlation on item difficulty (r)", False)
    fig = ((pa | pb | pc) & theme(figure_size=(fp.TWO_COL, 2.8), plot_margin_bottom=0.14)).draw()
    kw = dict(frameon=False, prop={"family": fp.FONT, "size": 6.5}, handletextpad=0.3, columnspacing=1.0,
              borderaxespad=0.1)
    hm = [Line2D([], [], marker="o", markerfacecolor=col[l], markeredgecolor=fp.INK, markeredgewidth=0.5,
                 linestyle="none", markersize=5, label=l) for l in labels]
    hs = [Line2D([], [], marker=SETUP_SHAPES[s], markerfacecolor="white", markeredgecolor=fp.INK,
                 markeredgewidth=0.6, linestyle="none", markersize=5, label=s) for s in SETUP_LABELS]
    hr = [fp._human_handle(), Line2D([], [], color=fp.INK, linestyle=":", linewidth=1.0, label="Human value"),
          Patch(facecolor=fp.HUMAN_BAND, alpha=fp.HUMAN_BAND_ALPHA, edgecolor="none", label="Bootstrapped 95% Confidence Interval")]
    fig.legend(handles=hm, loc="lower center", bbox_to_anchor=(0.5, 0.11), ncol=len(hm), **kw)
    fig.legend(handles=hs, loc="lower center", bbox_to_anchor=(0.5, 0.055), ncol=len(hs), **kw)
    fig.legend(handles=hr, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=len(hr), **kw)
    name = prefix + fam.lower().replace(".", "").replace("-", "")
    fp._save(fig, out, name)
    return name


GROUPS = [("Qwen2.5", ["Qwen2.5"]), ("Qwen3", ["Qwen3"]), ("Google", ["Gemini", "Gemma"]),
          ("Anthropic + OpenAI", ["Claude", "GPT-6"]), ("DeepSeek + GLM", ["DeepSeek", "GLM"])]


def combined_figure(d: pd.DataFrame, R: dict, out: Path, row_h: float = 1.55, name: str = "fig_main_levels_best_models",
                    pt: dict | None = None):
    pt = pt or dict(size=1.4, alpha=1.0)
    """All models: one row per group, shared axis ranges, per-row model legend on the right."""
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    from plotnine import (aes, annotate, coord_flip, element_blank, geom_hline, geom_point, ggplot, labs,
                          position_dodge, scale_color_manual, scale_fill_manual, scale_shape_manual,
                          scale_x_continuous, scale_x_discrete, scale_y_continuous, theme)
    pad = lambda lo, hi, f=0.06: (lo - f * (hi - lo), hi + f * (hi - lo))
    gx = pad(min(d.gain_pp.min(), R["gain_lo"]), max(d.gain_pp.max(), R["gain_hi"]))
    gy = pad(min(d.od_pp.min(), R["od_lo"]), max(d.od_pp.max(), R["od_hi"]))
    rlim = (min(np.nanmin(d.r), 0) - 0.05, 1.02)
    rows = ["Human"] + SETUP_LABELS
    n = len(GROUPS)
    plots, legends = [], []
    for i, (gname, fams) in enumerate(GROUPS):
        sub_ = d[d.family.isin(fams)]
        labels = sorted(sub_.model.map(fp.model_label).unique(),
                        key=lambda l: (fams.index(sub_[sub_.model.map(fp.model_label) == l].family.iloc[0]),
                                       fp._size_key(l)))
        col = dict(zip(labels, MODEL_COLORS))
        e = sub_.assign(Model=pd.Categorical(sub_.model.map(fp.model_label), labels),
                        Setup=pd.Categorical(sub_.Setup.astype(str), SETUP_LABELS),
                        row=pd.Categorical(sub_.Setup.astype(str), rows[::-1]))
        scales = [scale_color_manual(values=col), scale_fill_manual(values=col),
                  scale_shape_manual(values=SETUP_SHAPES)]
        top, bottom = i == 0, i == n - 1

        def strip(x, lo, hi, star, title, xlab, lim, show_y):
            p = (ggplot(e, aes("row", x, group="Model"))
                 + annotate("rect", ymin=lo, ymax=hi, xmin=-np.inf, xmax=np.inf, fill=fp.HUMAN_BAND,
                            alpha=fp.HUMAN_BAND_ALPHA)
                 + geom_hline(yintercept=0, color=fp.INK_SOFT, size=0.5)
                 + geom_hline(yintercept=star, color=fp.INK, linetype="dotted", size=0.5)
                 + geom_point(aes(fill="Model", shape="Setup"), color=fp.INK, size=pt["size"], alpha=pt["alpha"],
                              stroke=0.25, position=position_dodge(width=0.7))
                 + fp._human_pt("Human", star)
                 + scale_x_discrete(drop=False) + scale_y_continuous(limits=lim) + coord_flip()
                 + labs(title=title if top else "", y=xlab if bottom else "", x="") + fp._theme() + scales)
            return p if show_y else p + theme(axis_text_y=element_blank(), axis_ticks_major_y=element_blank())

        pa = strip("acc_pct", R["acc_lo"], R["acc_hi"], R["acc"], "(a) Overall accuracy", "Accuracy (%)",
                   (0, 100), True)
        pb = (ggplot(e, aes("gain_pp", "od_pp")) + fp._ref_layers_b(R, fp.HUMAN_BAND, fp.HUMAN_BAND_ALPHA, y="od")
              + fp._star_b(R, hollow=True, y="od")
              + geom_point(aes(fill="Model", shape="Setup"), color=fp.INK, size=pt["size"], alpha=pt["alpha"],
                           stroke=0.25)
              + scale_x_continuous(limits=gx) + scale_y_continuous(limits=gy)
              + labs(title="(b) Condition level" if top else "", x=fp.LAB_B["x"].replace(" (", "\n(") if bottom else "",
                     y=fp.LAB_B["y"].replace(" (", "\n(")) + fp._theme() + scales)
        pc = strip("r", R["r_lo"], 1.0, R["r"], "(c) Item level",
                   "Correlation on item difficulty (r)", rlim, False)
        pc = pc + theme(plot_margin_right=0.19)
        if bottom:
            pa, pb, pc = (q + theme(plot_margin_bottom=0.062) for q in (pa, pb, pc))
        plots.append(pa | pb | pc)
        legends.append((gname, labels, col))
    comp = plots[0]
    for q in plots[1:]:
        comp = comp / q
    fig = (comp & theme(figure_size=(fp.TWO_COL, row_h * n + 0.9))).draw()
    kw = dict(frameon=False, prop={"family": fp.FONT, "size": 6.5}, handletextpad=0.3, borderaxespad=0.0,
              labelspacing=0.35)
    item_axes = [a for k, a in enumerate(fig.axes) if k % 3 == 2]
    row_legends = []
    for (gname, labels, col), ax in zip(legends, item_axes):
        hm = [Line2D([], [], marker="o", markerfacecolor=col[l], markeredgecolor=fp.INK, markeredgewidth=0.5,
                     linestyle="none", markersize=4.5, label=l) for l in labels]
        leg = fig.legend(handles=hm, loc="center left", bbox_to_anchor=(0.82, 0.5), title=gname,
                         title_fontproperties={"family": fp.FONT, "size": 7, "weight": "bold"}, **kw)
        leg._legend_box.align = "left"
        row_legends.append((leg, ax))

    # plotnine positions the axes only when the figure is laid out (on save), so anchor each row legend to its
    # item-level panel after every layout pass
    engine = fig.get_layout_engine()
    layout = engine.execute

    def execute(f):
        layout(f)
        for leg, ax in row_legends:
            pos = ax.get_position()
            leg.set_bbox_to_anchor((pos.x1 + 0.012, (pos.y0 + pos.y1) / 2), transform=f.transFigure)
    engine.execute = execute
    hs = [Line2D([], [], marker=SETUP_SHAPES[s_], markerfacecolor="white", markeredgecolor=fp.INK,
                 markeredgewidth=0.6, linestyle="none", markersize=5, label=s_) for s_ in SETUP_LABELS]
    hr = [fp._human_handle(), Line2D([], [], color=fp.INK, linestyle=":", linewidth=1.0, label="Human value"),
          Patch(facecolor=fp.HUMAN_BAND, alpha=fp.HUMAN_BAND_ALPHA, edgecolor="none", label="Bootstrapped 95% Confidence Interval")]
    fig.legend(handles=hs, loc="lower center", bbox_to_anchor=(0.5, 0.017), ncol=len(hs),
               **{**kw, "columnspacing": 1.0})
    fig.legend(handles=hr, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=len(hr),
               **{**kw, "columnspacing": 1.0})
    fp._save(fig, out, name)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-dir", default=str(la.OUT_DIR))
    ap.add_argument("--out-dir", default=str(la.FIG_DIR))
    ap.add_argument("--font-dir", default=str(la.FONTS))
    ap.add_argument("--configs", choices=["all", "best"], default="all",
                    help="all main-arm configurations, or the best case per model x setup (select_best)")
    args = ap.parse_args(argv)
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    fp._register_fonts(args.font_dir)
    d = load(Path(args.levels_dir), args.configs)
    R = fp._refs(d)
    prefix = f"fig_main_levels_{args.configs}_"
    pt_fam = dict(size=1.6, alpha=1.0) if args.configs == "best" else dict(size=1.1, alpha=0.7)
    pt_all = dict(size=1.4, alpha=1.0) if args.configs == "best" else dict(size=0.9, alpha=0.7)
    for fam in [f for f in fp.FAMILY_ORDER if f in set(d.family)]:
        sub = d[d.family == fam]
        print(fam, sub.model.nunique(), "models ->", family_figure(sub, R, fam, Path(args.out_dir), prefix=prefix,
                                                                   pt=pt_fam))
    combined_figure(d, R, Path(args.out_dir), name=prefix + "models", pt=pt_all)
    print(f"-> {prefix}models: {len(d)} configurations, {d.model.nunique()} models, "
          f"{int(d.r.isna().sum())} without item agreement")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
