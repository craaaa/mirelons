#!/usr/bin/env python3
"""Paper figure "Models forget; humans misremember": statement-level confusion matrices, Overall / SayOnce / Interfere.

Rows of each matrix = statement truth (true statement = keyed content option, false statement = unkeyed content
option; options 1-4, "None of the above" left out, as in confusion_table.cells), columns = endorsed / not endorsed,
cells = % of the row. Figure rows: listeners; memory-limited models (every main-arm configuration of Compactor,
Summary, CBUS and CBUS + dropout; median over configurations of each configuration's rate), or by default one
or by default one row per chosen configuration: Gemini 3.1 Pro, Compactor, k = 4, batch (the paper's fixed
configuration) and Qwen3-4B, Compactor, k = 5, thinking off (highest item agreement, r = 0.685); --config median for
the median row. Overall = mean of the four version rates.

    python -m analysis.forget_figure --font-dir <Source Sans Pro .ttf folder>
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from analysis import confusion_table as ct
from analysis.confusion_matrix_figure import cell_rects
from analysis import levels_analysis as la
from analysis import levels_core as lc
from analysis import levels_figure_prototypes as fp
from analysis import levels_figures as lf

COLS = ["Overall", "SayOnce", "Interfere"]
CELLS = [["true hit", "missed"], ["false endorsement", "true abstention"]]


def rates(src: Path, runs: Path, cache: Path | None, configs: list[str] | None = None,
          labels: list[str] | None = None) -> dict:
    """{group: {column: 2x2 array in %}} for listeners and memory-limited models, plus n configurations."""
    bank, truth, H = la.load_ref()
    if cache and cache.exists():
        per = pd.read_json(cache)
    else:
        df = lf.load(src / "levels.csv", src / "levels_human_reference.json", "C2")
        df = df[df.setup != "prompted"]
        rows = []
        for r in df.itertuples():
            path = lc.run_files(runs / r.model_slug / r.profile / r.task / "tasks")[0]
            c = ct.cells(lc.load_model_jsonl(path, bank, r.condition), truth)
            rows += [dict(config=f"{r.model_slug}|{r.profile}|{r.task}|{r.condition}", version=v, **c.loc[v].to_dict())
                     for v in c.index]
        per = pd.DataFrame(rows)
        if cache:
            per.to_json(cache)
    hum = ct.cells(H, truth)

    def mats(get):
        out = {}
        for col in COLS:
            out[col] = 100 * np.array([[get(col, c) for c in row] for row in CELLS])
        return out

    def h(col, c):
        return hum[c].mean() if col == "Overall" else hum.loc[col, c]

    w = per.pivot_table(index="config", columns="version", values=sum(CELLS, []))

    def m(col, c):
        x = w[c].mean(axis=1) if col == "Overall" else w[(c, col)]
        return x.median()

    if configs:                                   # one row per configuration ("model|profile|task|condition")
        out = {"Humans": mats(h)}
        for config, label in zip(configs, labels):
            if config not in w.index:
                raise SystemExit(f"unknown --config {config}; e.g. {w.index[0]}")
            out[label] = mats(lambda col, c, k=config: (w.loc[k, c].mean() if col == "Overall"
                                                         else w.loc[k, (c, col)]))
        return out, len(configs)
    return {"Humans": mats(h), "Memory-limited\nmodels": mats(m)}, w.shape[0]


def plot(M: dict, n_cfg: int, out: Path, fs: float = 7):
    """Matrices drawn transposed (rows = endorsed / not endorsed, columns = true / false statement) so every label
    fits on one line at one font size; row titles horizontal at one x, centred on their row."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list("abs", ["#ffffff", "#9cb8ff", "#1f3f99"])
    font, bold = {"family": fp.FONT}, {"family": fp.FONT, "weight": "bold"}
    groups = list(M)
    # empty spacer column after "Overall" so it reads as separate from the per-version columns
    # height derived from the (square) matrix width, so rows carry no vertical slack: top / bottom / gap in inches
    left, right, wspace, ratios = 0.485, 0.995, 0.06, [1, 0.18] + [1] * (len(COLS) - 1)
    units = sum(ratios) + wspace * (sum(ratios) / len(ratios)) * (len(ratios) - 1)
    w = fp.ONE_COL * (right - left) / units             # matrix side, inches
    top_in, bottom_in, gap_in = 0.15, 0.14, 0.05
    height = top_in + bottom_in + len(groups) * w + (len(groups) - 1) * gap_in
    fig = plt.figure(figsize=(fp.ONE_COL, height))
    gs = fig.add_gridspec(len(groups), len(COLS) + 1, width_ratios=ratios, left=left, right=right,
                          top=1 - top_in / height, bottom=bottom_in / height, wspace=wspace, hspace=gap_in / w)
    axes = np.array([[fig.add_subplot(gs[i, j if j == 0 else j + 1]) for j in range(len(COLS))]
                     for i in range(len(groups))])
    for i, g in enumerate(groups):
        for j, col in enumerate(COLS):
            ax, m = axes[i, j], M[g][col].T                  # rows: endorsed / not endorsed; cols: true / false
            cell_rects(ax, m, cmap, 0, 100)
            for (a, b), val in np.ndenumerate(m):
                txt = f"{val:.1f}" if (val < 10 or val > 99) and round(val, 1) not in (0, 100) else f"{val:.0f}"
                ax.text(b, a, txt, ha="center", va="center", fontsize=fs, fontdict=font,
                        color="white" if val > 55 else fp.TEXT)
            ax.set_xticks([0, 1])
            ax.set_yticks([0, 1])
            ax.set_xticklabels(["True", "False"] if i == len(groups) - 1 else [], fontsize=fs, fontdict=font)
            ax.set_yticklabels(["Endorsed", "Not endorsed"] if j == 0 else [], fontsize=fs, fontdict=font)
            ax.tick_params(length=0, pad=1.5)
            for sp in ax.spines.values():
                sp.set_color(fp.INK_SOFT)
                sp.set_linewidth(0.5)
            if i == 0:
                ax.set_title(col, fontsize=fs, fontdict=bold, pad=2.5)
        # row title: horizontal, left-aligned at a fixed x for every row, centred on the row
        box = axes[i, 0].get_position()
        fig.text(0.008, (box.y0 + box.y1) / 2, g, ha="left", va="center", fontsize=fs, fontdict=bold,
                 multialignment="left")
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "fig_forget_misremember.pdf", bbox_inches="tight", pad_inches=0.01)
    plt.close(fig)
    print(f"memory-limited configurations: {n_cfg}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-dir", default=str(la.OUT_DIR))
    ap.add_argument("--out-dir", default=str(la.FIG_DIR))
    ap.add_argument("--runs-root", default=str(la.RUNS))
    ap.add_argument("--cache", default=None, help="optional JSON cache of per-configuration rates")
    ap.add_argument("--config", nargs="+",
                    default=["gemini-3.1-pro-preview|gemini-3.1-pro|compactor-batch_k4|C2",   # paper's fixed config
                             "Qwen_Qwen3-4B|qwen3-off|compactor-batch_k5|C2"],                 # highest item r (0.685)
                    help='model rows, one configuration each ("model_slug|profile|task|condition"); "median" = '
                         "one row, median over all memory-limited configurations")
    ap.add_argument("--label", nargs="+", default=["Gemini 3.1 Pro\n(Compactor, k = 4)", "Qwen3-4B\n(Compactor, k = 5)"],
                    help="row labels, one per --config")
    ap.add_argument("--font-dir", default=str(la.FONTS))
    args = ap.parse_args(argv)
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    fp._register_fonts(args.font_dir)
    cfg = None if args.config == ["median"] else args.config
    if cfg and len(args.label) != len(cfg):
        raise SystemExit("give one --label per --config")
    M, n = rates(Path(args.levels_dir), Path(args.runs_root), Path(args.cache) if args.cache else None, cfg,
                 args.label)
    for g, d in M.items():
        print(g.replace("\n", " "), json.dumps({c: np.round(v, 1).tolist() for c, v in d.items()}))
    plot(M, n, Path(args.out_dir))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
