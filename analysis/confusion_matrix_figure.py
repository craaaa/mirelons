#!/usr/bin/env python3
"""Confusion-matrix figures (appendix): one 2 x 2 matrix per group (listeners, each setup) and passage version.

Rows of a matrix = truth (correct option / wrong option), columns = response (endorsed / not endorsed); cells are %
of that row, so each row sums to 100 (hit + missed, false endorsement + true abstention). The SayOnce column is
absolute (blue shading); the other columns are the change from SayOnce in percentage points (red = more, blue =
less). Setups: median over models of each model's own change (Figure 3 best-case configurations). Listener changes
carry * when the 95% CI of a stratified listener bootstrap excludes 0 (per cell, uncorrected). Two figures:

  fig_confusion_answerable.pdf   content options (1-4) of all questions        (confusion_by_version_models.csv)
  fig_confusion_nota.pdf         questions whose answer is "None of the above" (confusion_by_version_nota_models.csv):
                                 correct option = NOTA, wrong options = the four content options

Run confusion_table.py (with and without --nota) first.

--model SLUG: rows = listeners + that model's Figure 3 configuration in each setup (files ..._<model>.pdf).
--model SLUG --task TASK [--condition C]: listeners + that one configuration, read from the run files.

    python -m analysis.confusion_matrix_figure --font-dir <Source Sans Pro .ttf folder>
        [--model claude-sonnet-5 [--task compactor-batch_k4 --condition C2]]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from analysis import confusion_table as ct
from analysis import levels_analysis as la
from analysis import levels_core as lc
from analysis import levels_figure_prototypes as fp
from analysis import levels_figures as lf

VERSIONS = ["SayOnce", "SayTwice", "SayThrice", "Interfere"]
GROUPS = ["Human"] + [v[0] for v in fp.SETUPS.values()]
CELLS = [["true hit", "missed"], ["false endorsement", "true abstention"]]
DMAX = 20.0          # change colour scale saturates at +-20 pp


def human_delta_sig(nota: bool, n_boot: int = 10000, seed: int = 20261010) -> dict:
    """{version: (hit change significant, false-endorsement change significant)} vs SayOnce, from a stratified
    listener bootstrap (95% percentile CI excludes 0)."""
    bank, truth, H = la.load_ref()
    rng, hits, fes = np.random.default_rng(seed), [], []
    for b0 in range(0, n_boot, 500):
        K, N, E = lc.counts(H, lc.stratified_counts(H.strata, min(500, n_boot - b0), rng))
        hit, fe = ct.nota_rates(K, N, E, truth)[:2] if nota else lc.option_rates(E, N, truth)
        hits.append(hit[:, 1:] - hit[:, :1])
        fes.append(fe[:, 1:] - fe[:, :1])
    out = {}
    for j, v in enumerate(VERSIONS[1:]):
        sig = []
        for d in (np.concatenate(hits)[:, j], np.concatenate(fes)[:, j]):
            lo, hi = np.nanpercentile(d, [2.5, 97.5])
            sig.append(lo > 0 or hi < 0)
        out[v] = tuple(sig)
    return out


def matrices(long: pd.DataFrame) -> dict:
    """{(group, version): 2x2 array}: SayOnce absolute (%), other versions = median over models of the change (pp)."""
    out = {}
    for g, d in long.groupby("group"):
        w = d.pivot_table(index="model", columns="version", values=sum(CELLS, []))
        for v in VERSIONS:
            vals = {c: w[(c, v)] - (0 if v == "SayOnce" else w[(c, "SayOnce")]) for c in sum(CELLS, [])}
            out[(g, v)] = 100 * np.array([[vals[c].median() for c in row] for row in CELLS])
    return out


def cell_rects(ax, m: np.ndarray, cmap, vmin: float, vmax: float):
    """Draw a matrix as vector rectangles (imshow embeds a tiny raster that PDF viewers blur when scaling), laid out
    like imshow: cell (a, b) centred at x = b, y = a, first row on top, square cells."""
    from matplotlib.patches import Rectangle
    for (a, b), val in np.ndenumerate(m):
        ax.add_patch(Rectangle((b - 0.5, a - 0.5), 1, 1, facecolor=cmap((val - vmin) / (vmax - vmin)), edgecolor="none",
                               linewidth=0))
    ax.set_xlim(-0.5, m.shape[1] - 0.5)
    ax.set_ylim(m.shape[0] - 0.5, -0.5)
    ax.set_aspect("equal")


def plot(long: pd.DataFrame, sig: dict, out: Path, name: str, row_labels: tuple[str, str], title: str,
         groups: list[str] = GROUPS):
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    seq = LinearSegmentedColormap.from_list("abs", ["#ffffff", "#9cb8ff", "#1f3f99"])
    div = LinearSegmentedColormap.from_list("chg", ["#2b5bd7", "#c9d6fa", "#ffffff", "#f7c4c0", "#c8302a"])
    M = matrices(long)
    height = 1.0 + 1.07 * len(groups)
    fig, axes = plt.subplots(len(groups), len(VERSIONS), figsize=(fp.TWO_COL, height), squeeze=False)
    fig.subplots_adjust(left=0.235, right=0.985, top=1 - 0.67 / height, bottom=0.52 / height, wspace=0.12,
                        hspace=0.18)
    font = {"family": fp.FONT}
    for i, g in enumerate(groups):
        for j, v in enumerate(VERSIONS):
            ax, m = axes[i, j], M[(g, v)]
            if v == "SayOnce":
                cell_rects(ax, m, seq, 0, 100)
            else:
                cell_rects(ax, m, div, -DMAX, DMAX)
            for (a, b), val in np.ndenumerate(m):
                if v == "SayOnce":
                    txt, dark = f"{val:.0f}", val > 55
                else:
                    star = "*" if g == "Human" and sig[v][a] else ""
                    txt, dark = f"{val:+.0f}{star}" if round(val) != 0 else f"0{star}", abs(val) > 0.6 * DMAX
                ax.text(b, a, txt, ha="center", va="center", fontsize=7.5, fontdict=font,
                        color="white" if dark else fp.TEXT)
            ax.set_xticks([0, 1])
            ax.set_yticks([0, 1])
            ax.set_xticklabels(["Endorsed", "Not\nendorsed"] if i == len(groups) - 1 else [], fontsize=6.5,
                               fontdict=font)
            ax.set_yticklabels(list(row_labels) if j == 0 else [], fontsize=6.5, fontdict=font)
            ax.tick_params(length=0, pad=2)
            for s in ax.spines.values():
                s.set_color(fp.INK_SOFT)
                s.set_linewidth(0.6)
            if i == 0:
                ax.set_title(v if v == "SayOnce" else f"{v} − SayOnce", fontsize=8,
                             fontdict={**font, "weight": "bold"}, pad=4)
            if j == 0:
                ax.text(-0.62, 0.5, g, transform=ax.transAxes, ha="right", va="center", fontsize=8,
                        fontdict={**font, "weight": "bold"})
    fig.text(0.02, 1 - 0.1 / height, title, ha="left", va="top", fontsize=8, fontdict={**font, "weight": "bold"})
    fig.text(0.02, 1 - 0.27 / height, "SayOnce: % of row.  Other columns: change from SayOnce (pp; red = more, blue = less). "
             "* listener change, 95% CI excludes 0.", ha="left", va="top", fontsize=6.5, fontdict=font)
    fig.text(0.6, 0.08 / height, "Response", ha="center", va="bottom", fontsize=7.5, fontdict=font)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.pdf")
    plt.close(fig)


def single_config(src: Path, args) -> dict:
    """{nota: long rows} for one model configuration read from its run file (group = setup label)."""
    lv = lf.load(src / "levels.csv", src / "levels_human_reference.json", "C2")   # adds setup, main arm only
    r = lv[(lv.model_slug == args.model) & (lv.task == args.task)]
    if args.condition:
        r = r[r.condition == args.condition]
    if len(r) != 1:
        raise SystemExit(f"{len(r)} rows in levels.csv for {args.model} / {args.task} / {args.condition}; "
                         f"conditions: {sorted(set(r.condition))}")
    r = r.iloc[0]
    runs = la.RUNS
    bank, truth, _ = la.load_ref()
    path = lc.run_files(runs / r.model_slug / r.profile / r.task / "tasks")[0]
    pop = lc.load_model_jsonl(path, bank, r.condition)
    label = fp.SETUPS[r.setup][0]
    return {nota: (ct.cells_nota if nota else ct.cells)(pop, truth).assign(group=label, model=r.model_slug)
            .rename_axis("version").reset_index() for nota in (False, True)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-dir", default=str(la.OUT_DIR))
    ap.add_argument("--out-dir", default=str(la.FIG_DIR))
    ap.add_argument("--font-dir", default=str(la.FONTS))
    ap.add_argument("--model", default=None, help="model_slug: one model's configurations instead of setup medians")
    ap.add_argument("--task", default=None, help="with --model: one configuration (task name in levels.csv)")
    ap.add_argument("--condition", default=None, help="with --task: condition id (default: the task's only one)")
    args = ap.parse_args(argv)
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    fp._register_fonts(args.font_dir)
    src, out = Path(args.levels_dir), Path(args.out_dir)
    single = single_config(src, args) if args.task else None
    for nota, csv, name, rows, title in (
            (False, "confusion_by_version_models.csv", "fig_confusion_answerable", ("Correct\noption", "Wrong\noption"),
             "Option-level confusion matrices, all questions"),
            (True, "confusion_by_version_nota_models.csv", "fig_confusion_nota", ("NOTA\n(correct)", "Content\n(wrong)"),
             '"None of the above" questions')):
        sig = human_delta_sig(nota)
        print(name, "listener changes significant (hit, false endorsement):", sig)
        long, groups = pd.read_csv(src / csv), GROUPS
        if args.model:
            hum = long[long.group == "Human"]
            if single is not None:
                mod = single[nota]
            else:
                mod = long[long.model == args.model]
                if mod.empty:
                    raise SystemExit(f"no Figure 3 configurations for {args.model}")
            groups = ["Human"] + [g for g in GROUPS if g in set(mod.group)]
            long = pd.concat([hum, mod])
            name = f"{name}_{args.model}" + (f"_{args.task}" if args.task else "")
            title = f"{title}: {args.model}" + (f" ({args.task})" if args.task else "")
        plot(long, sig, out, name, rows, title, groups)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
