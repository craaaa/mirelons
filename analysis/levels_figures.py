#!/usr/bin/env python3
"""Paper figures for the three-level comparison from scored runs (results/levels/levels.csv).

Same layout as the simulated prototypes (levels_figure_prototypes.py), whose plotting code is reused:
  fig_main_levels          (a) overall accuracy, (b) condition level, (c) item level; one point per model x
                           setup: batch, k = 4, thinking on where the model has a toggle
  fig_relations            item agreement vs accuracy gap and vs condition-level distance (plan §4)
  fig_main_levels_best, fig_relations_best   same, with the best case per model x setup over k, thinking and
                           streaming (closest on accuracy + gain + cost, in units of listener-group disagreement)
  fig_appendix_sweeps      capacity k = 2..6 (batch), line per model, colour = model family
  fig_appendix_streaming   batch (hollow) -> streaming (filled), Compactor and summary
  fig_appendix_thinking    thinking off (hollow) -> on (filled), models with a toggle
  fig_appendix_size        model size within family (Qwen2.5, Qwen3) vs the three levels; (b) repetition gain x
                           interference (SayOnce - Interfere), point size = parameters

Mapping from run folders: task prompted -> setup "prompted" (fixed figures: condition C2 = task + simulate human, the
framing the memory systems use; best case: any of V1, C1, C2, C3); compactor-batch_k<k> / compactor-stream_k4 -> Compactor; sum-batch_<15k> / sum-stream_60 ->
summary; prop-batch_<k> -> chosen propositions; prop-dropout_<k> -> random dropout. Thinking from the profile
name: *-think / qwen3-think -> on, *-off / qwen3-off -> off; a model with only one mode is "n/a" (its only mode).
The robustness arm (pure sampling, profiles *-pure) is left out of these figures.

    python -m analysis.levels_figures --font-dir <Source Sans Pro .ttf folder>
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_figure_prototypes as fp

FAMILY_RULES = [("qwen2.5", "Qwen2.5"), ("qwen3", "Qwen3"), ("gemini", "Gemini"), ("gpt-6", "GPT-6"),
                ("claude", "Claude"), ("deepseek", "DeepSeek"), ("glm", "GLM"), ("gemma", "Gemma")]


def family(slug: str) -> str:
    s = slug.lower()
    return next((f for k, f in FAMILY_RULES if k in s), slug)


def parse_task(task: str):
    """task folder -> (setup, k, encode) or None for tasks not in the figures."""
    if task == "prompted":
        return "prompted", float("nan"), "batch"
    m = re.fullmatch(r"compactor-(batch|stream)_k(\d+)", task)
    if m:
        return "compactor", int(m.group(2)), m.group(1)
    m = re.fullmatch(r"sum-(batch|stream)_(\d+)", task)
    if m:
        return "summary", int(m.group(2)) // 15, m.group(1)
    m = re.fullmatch(r"prop-(batch|dropout)_(\d+)", task)
    if m:
        return ("chosen-propositions" if m.group(1) == "batch" else "random-dropout"), int(m.group(2)), "batch"
    return None


def thinking_of(profile: str) -> str:
    p = profile.lower()
    if p.endswith("-think") or "think" in p.split("-")[-1]:
        return "on"
    if p.endswith("-off"):
        return "off"
    return "n/a"


def load(levels_csv: Path, ref_json: Path, prompted_condition: str) -> pd.DataFrame:
    df = pd.read_csv(levels_csv)
    parsed = df.task.map(parse_task)
    df = df[parsed.notna()].copy()
    df[["setup", "k", "encode"]] = pd.DataFrame(parsed[parsed.notna()].tolist(), index=df.index)
    # all prompt versions are kept for the best-case selection; fixed / appendix figures use prompted_condition
    df["prompt_default"] = (df.setup != "prompted") | (df.condition == prompted_condition)
    df["thinking"] = df.profile.map(thinking_of)
    # a model with only one thinking mode -> "n/a" (its only mode is the main one)
    modes = df.groupby("model_slug").thinking.agg(lambda x: set(x) - {"n/a"})
    single = modes[modes.map(len) < 2].index
    df.loc[df.model_slug.isin(single), "thinking"] = "n/a"
    # robustness arm (pure sampling, profile *-pure) is reported separately; figures use the main arm only
    df = df[~df.profile.str.endswith("-pure")].copy()
    df["model"] = df.model_slug
    df["family"] = df.model_slug.map(family)
    ref = json.loads(ref_json.read_text())["bootstrap"]
    for k in ("acc", "gain", "cost"):
        df[f"human_{k}"], df[f"human_{k}_lo"], df[f"human_{k}_hi"] = ref[k]["est"], ref[k]["lo"], ref[k]["hi"]
    return df.reset_index(drop=True)


def human_once_distract(n_boot: int = 10000, seed: int = 20261010) -> tuple[float, float, float]:
    """Listeners' SayOnce - Distract accuracy difference with its 95% CI, from the same stratified listener
    bootstrap (draws, seed, chunking) as levels_human_reference.json, which reproduces its cost CI exactly."""
    import numpy as np
    from analysis import levels_core as lc
    bank, truth, H = la.load_ref()
    est = lc.summary_stats(*lc.counts(H, np.ones((1, H.U))), truth)
    est = float(est["vm_control"][0] - est["vm_distractor"][0])
    rng, v = np.random.default_rng(seed), []
    for b0 in range(0, n_boot, 500):
        st = lc.summary_stats(*lc.counts(H, lc.stratified_counts(H.strata, min(500, n_boot - b0), rng)), truth)
        v.append(st["vm_control"] - st["vm_distractor"])
    lo, hi = np.nanpercentile(np.concatenate(v), [2.5, 97.5])
    return est, float(lo), float(hi)


def listener_scales() -> dict:
    """Median gap between two record halves of listeners for accuracy, gain, cost and SayOnce - Distract (od) (pp):
    how much two listener groups typically differ, used to put the distances on one scale. od uses the same
    halves as human_reference (rng [seed, 1], 2000 splits)."""
    import numpy as np
    from analysis import levels_core as lc
    bank, truth, H = la.load_ref()
    Hr = lc.record_halves_pop(H)
    ref = la.human_reference(Hr, truth, 2000, 20261010)
    out = {k: 100 * ref[f"half_gap_{k}_median"] for k in ("acc", "gain", "cost")}
    WA, WB = lc.halve(Hr.strata, np.ones((2000, Hr.U)), np.random.default_rng([20261010, 1]))
    a, b = lc.summary_stats(*lc.counts(Hr, WA), truth), lc.summary_stats(*lc.counts(Hr, WB), truth)
    od_gap = (a["vm_control"] - a["vm_distractor"]) - (b["vm_control"] - b["vm_distractor"])
    out["od"] = 100 * float(np.median(np.abs(od_gap)))
    return out


def select_best(df: pd.DataFrame, scales: dict) -> pd.DataFrame:
    """Per model x setup, mark the configuration (any k, thinking mode, encoding; main arm) closest to listeners on
    overall accuracy and the two condition effects of Figure 3b, repetition gain and SayOnce - Distract (od): minimum
    of
        sqrt((dacc / s_acc)^2 + (dgain / s_gain)^2 + (dod / s_od)^2),
    each gap in pp divided by the typical gap between two listener groups. Item agreement is not used, so the
    item level at the selected configuration is an out-of-selection check. Best of N: optimistic by design."""
    import numpy as np
    d = df.copy()
    h = d.iloc[0]
    d["closeness"] = np.sqrt((100 * (d.L1_model_acc - h.human_acc) / scales["acc"]) ** 2
                             + (100 * (d.L2_gain_model - h.human_gain) / scales["gain"]) ** 2
                             + (100 * (d.L2_cost_model - h.human_od)       # L2 cost = SayOnce - Interfere (amendment item 13)
                                / scales["od"]) ** 2)
    d["n_candidates"] = d.groupby(["model", "setup"]).closeness.transform("size")
    best = d.groupby(["model", "setup"]).closeness.idxmin()
    d["selected"] = False
    d.loc[best.values, "selected"] = True
    return d


def select_best_r(df: pd.DataFrame) -> pd.DataFrame:
    """Per model x setup, mark the configuration with the highest item agreement r (same candidates as
    select_best). Selected on the plotted statistic itself, so the item level is optimistic (best of N noisy r)."""
    d = df.copy()
    d["n_candidates"] = d.groupby(["model", "setup"]).L3a_model_r_with_half.transform("count")
    best = d.dropna(subset=["L3a_model_r_with_half"]).groupby(["model", "setup"]).L3a_model_r_with_half.idxmax()
    d["selected"] = False
    d.loc[best.values, "selected"] = True
    return d


def add_w1(df: pd.DataFrame, mask, runs_root: Path, n_ref: int = 200, seed: int = 20261011) -> pd.DataFrame:
    """Condition-level humanlikeness for the rows in `mask`: 1 - mean over versions of W1 between the model's and
    the listeners' per-passage score distributions (src/score.py's humanlikeness, per version). Reference
    (plan §1): a perfect simulator at n = 50 per cell (listener records resampled; levels_analysis.synthetic),
    n_ref draws -> median and 2.5/97.5 percentiles in columns w1_ref, w1_ref_lo, w1_ref_hi."""
    import numpy as np
    from analysis import levels_core as lc
    bank, truth, H = la.load_ref()
    hh = lc.version_score_hist(H)
    df = df.copy()
    df["w1_hl"] = np.nan
    for i in df.index[mask]:
        r = df.loc[i]
        path = lc.run_files(runs_root / r.model_slug / r.profile / r.task / "tasks")[0]
        M = lc.load_model_jsonl(path, bank, r.condition)
        df.loc[i, "w1_hl"] = lc.humanlikeness_w1(lc.version_score_hist(M), hh)
    rng = np.random.default_rng(seed)
    ref = [lc.humanlikeness_w1(lc.version_score_hist(la.synthetic(H, truth, "perfect", 50, rng)), hh)
           for _ in range(n_ref)]
    df["w1_ref"], df["w1_ref_lo"], df["w1_ref_hi"] = np.median(ref), np.percentile(ref, 2.5), np.percentile(ref, 97.5)
    return df


LADDERS = {"Qwen2.5": r"^Qwen_Qwen2\.5-", "Qwen3": r"^Qwen_Qwen3-"}   # Qwen3.8 is a different release


def condition_reference(n_splits: int = 2000, seed: int = 20261010) -> tuple[float, float]:
    """How far apart two groups of listeners land in the (gain, SayOnce - Distract) plane of Figure 3b: distance in
    pp between two record halves (the bar used everywhere else), median and 95th percentile over splits."""
    import numpy as np
    from analysis import levels_core as lc
    bank, truth, H = la.load_ref()
    Hr = lc.record_halves_pop(H)
    WA, WB = lc.halve(Hr.strata, np.ones((n_splits, Hr.U)), np.random.default_rng([seed, 7]))
    a = lc.summary_stats(*lc.counts(Hr, WA), truth)
    b = lc.summary_stats(*lc.counts(Hr, WB), truth)
    od_gap = (a["vm_control"] - a["vm_distractor"]) - (b["vm_control"] - b["vm_distractor"])
    dist = 100 * np.hypot(a["gain"] - b["gain"], od_gap)
    return float(np.median(dist)), float(np.percentile(dist, 95))


def ladder_mask(df: pd.DataFrame):
    """Configurations in the size-ladder figure: Qwen2.5 / Qwen3 sizes, batch, k = 4 (prompted: default prompt),
    main sampling arm, both thinking modes."""
    pat = "|".join(LADDERS.values())
    return (df.model_slug.str.contains(pat, regex=True) & (df.k.isna() | (df.k == 4)) & (df.encode == "batch")
            & df.prompt_default)


SIZE_RANGE_B, SIZE_PT = (0.5, 72.0), (0.6, 2.8)   # (b) point size: parameters (B, log scale) -> plotnine size
SIZE_BREAKS_B = (0.5, 3, 14, 72)                    # sizes shown in the (b) point-size legend


def size_pt(b):
    """Point size in row (b) of the size figure: linear in log10(parameters) over SIZE_RANGE_B."""
    import numpy as np
    lo, hi = np.log10(SIZE_RANGE_B)
    t = np.clip((np.log10(b) - lo) / (hi - lo), 0, 1)
    return SIZE_PT[0] + t * (SIZE_PT[1] - SIZE_PT[0])


def plot_size_ladder(df: pd.DataFrame, out: Path):
    """Appendix: model size (parameters, log scale) within a family against the three levels. Rows (a) overall
    accuracy and (c) item agreement (r) against size; (b) condition level as in Figure 3b, repetition gain (x)
    against interference, SayOnce - Interfere (y), with point size growing with parameters and a path per family x
    thinking mode joining the sizes in order. One panel per setup; colour = family, line type = thinking mode
    (Qwen3); human value (dotted line in (a), (c); star in (b)) and 95% range (shaded)."""
    import re
    import numpy as np
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    from plotnine import (aes, annotate, facet_wrap, geom_hline, geom_line, geom_path, geom_point, geom_rect,
                          ggplot, labs,
                          scale_color_manual, scale_fill_manual, scale_linetype_manual, scale_shape_manual,
                          scale_size_identity, scale_x_log10, theme)
    d = fp._prep(df[ladder_mask(df)])
    d["Family"] = [next(f for f, pat in LADDERS.items() if re.search(pat, m)) for m in d.model_slug]
    d["size_b"] = [float(re.search(r"([\d.]+)B", m).group(1)) for m in d.model_slug]
    d["Mode"] = np.where(d.thinking == "off", "thinking off", "thinking on / n/a")
    d["line"] = d.Family + " · " + d.Mode
    d["pt"] = size_pt(d.size_b)
    d = d.sort_values("size_b")
    R = fp._refs(df)
    col = {f: fp.FAMILY_HUE[f] for f in LADDERS}
    shp = {"Qwen2.5": fp.FAMILY_SHAPE["Qwen2.5"], "Qwen3": fp.FAMILY_SHAPE["Qwen3"]}
    lt = {"thinking on / n/a": "solid", "thinking off": "dashed"}
    style = [scale_color_manual(values=col), scale_fill_manual(values=col), scale_shape_manual(values=shp),
             scale_linetype_manual(values=lt)]
    breaks = [0.5, 1, 3, 7, 14, 32, 72]

    def by_size(y, title, ylab, ref, lo, hi):
        e = d[np.isfinite(d[y])]
        # finite x range: an infinite band does not survive the log10 scale transform
        band = pd.DataFrame({"xmin": [0.4], "xmax": [90.0], "ymin": [lo], "ymax": [hi]})
        return (ggplot(e, aes("size_b", y))
                + geom_rect(aes(xmin="xmin", xmax="xmax", ymin="ymin", ymax="ymax"), data=band,
                            inherit_aes=False, fill=fp.HUMAN_BAND, alpha=fp.HUMAN_BAND_ALPHA)
                + geom_hline(yintercept=ref, color=fp.INK, linetype="dotted", size=0.5)
                + geom_line(aes(group="line", color="Family", linetype="Mode"), size=0.5, alpha=0.9)
                + geom_point(aes(fill="Family", shape="Family"), color=fp.INK, size=1.1, stroke=0.25)
                + facet_wrap("Setup", nrow=1)
                + scale_x_log10(breaks=breaks, labels=[f"{b:g}" for b in breaks], limits=(0.4, 90),
                                expand=(0, 0))
                + style + labs(title=title, x=("Parameters (B)" if y == "r" else ""), y=ylab) + fp._theme()
                + theme(axis_text_x=fp_text(6)))

    # (b) condition level, axes as in Figure 3b; the path follows increasing size, points are drawn largest first
    # so a small model under a large one stays visible; human value as a star over its 95% range (both effects)
    e = d[np.isfinite(d.gain_pp) & np.isfinite(d.od_pp)]
    mid = (ggplot(e, aes("gain_pp", "od_pp")) + fp._ref_layers_b(R, fp.HUMAN_BAND, fp.HUMAN_BAND_ALPHA, y="od")
           + geom_path(aes(group="line", color="Family", linetype="Mode"), size=0.4, alpha=0.6)
           + geom_point(aes(fill="Family", shape="Family", size="pt"), data=e.sort_values("size_b", ascending=False),
                        color=fp.INK, stroke=0.25)
           + annotate("point", x=R["gain"], y=R["od"], shape="*", size=3.2, color=fp.INK)
           + facet_wrap("Setup", nrow=1) + style + scale_size_identity()
           + labs(title="(b) Condition level", **fp.LAB_B) + fp._theme())
    top = by_size("acc_pct", "(a) Overall accuracy", "Accuracy (%)", R["acc"], R["acc_lo"], R["acc_hi"])
    bot = by_size("r", "(c) Item agreement", "Item agreement (r)", R["r"], R["r_lo"], 1.0)
    top = top + theme(plot_margin_bottom=0.005)
    mid = mid + theme(plot_margin_bottom=0.005)
    bot = bot + theme(plot_margin_bottom=0.095)
    fig = ((top / mid / bot) & theme(figure_size=(fp.TWO_COL, 6.3))).draw()
    mk = dict(markersize=4, markeredgecolor=fp.INK, markeredgewidth=0.5, linewidth=1)
    handles = [Line2D([], [], color=col["Qwen2.5"], markerfacecolor=col["Qwen2.5"], marker=shp["Qwen2.5"],
                      label="Qwen2.5", **mk),
               Line2D([], [], color=col["Qwen3"], markerfacecolor=col["Qwen3"], marker=shp["Qwen3"],
                      label="Qwen3, thinking on", **mk),
               Line2D([], [], color=col["Qwen3"], markerfacecolor=col["Qwen3"], marker=shp["Qwen3"], linestyle="--",
                      label="Qwen3, thinking off", **mk),
               Line2D([], [], color=fp.INK, linestyle=":", linewidth=1.0, marker="*", markersize=6,
                      label="Human value"),
               Patch(facecolor=fp.HUMAN_BAND, alpha=fp.HUMAN_BAND_ALPHA, edgecolor="none",
                     label="Bootstrapped 95% Confidence Interval")]
    prop = {"family": fp.FONT, "size": 7}
    leg = fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.022), ncol=len(handles),
                     frameon=False, prop=prop, handletextpad=0.4, columnspacing=1.2)
    fig.add_artist(leg)
    # point size in (b): plotnine draws a point of size s with stroke w as a marker (s + w) * sqrt(pi) pt across
    sq = float(np.sqrt(np.pi))
    sizes = [Line2D([], [], linestyle="none", label="(b) point size:")]
    sizes += [Line2D([], [], linestyle="none", marker="o", markerfacecolor="#d9d4cc", markeredgecolor=fp.INK,
                     markeredgewidth=0.25 * sq, markersize=(float(size_pt(b)) + 0.25) * sq,
                     label=f"{b:g}B") for b in SIZE_BREAKS_B]
    fig.legend(handles=sizes, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=len(sizes), frameon=False,
               prop=prop, handletextpad=0.3, columnspacing=1.0, handlelength=1.0)
    fp._save(fig, out, "fig_appendix_size")
    return d.groupby("Family").model_slug.nunique().to_dict()


def fp_text(size):
    from plotnine import element_text
    return element_text(size=size)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--levels-dir", default=str(la.OUT_DIR))
    ap.add_argument("--out-dir", default=str(la.FIG_DIR))
    ap.add_argument("--prompted-condition", default="C2")
    ap.add_argument("--font-dir", default=str(la.FONTS))
    ap.add_argument("--runs-root", default=str(la.RUNS),
                    help="runs used for 1 - W1 (per-trial scores); default: the main checkout's working copy")
    args = ap.parse_args(argv)
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    fp._register_fonts(args.font_dir)
    src = Path(args.levels_dir)
    df = load(src / "levels.csv", src / "levels_human_reference.json", args.prompted_condition)
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    od = human_once_distract()
    df["human_od"], df["human_od_lo"], df["human_od_hi"] = od
    best = select_best(df, listener_scales())   # candidates: k, thinking, streaming and (prompted) prompt version
    best_r = select_best_r(df)                  # same candidates, chosen on item agreement
    cd, cd_hi = condition_reference()
    for x in (df, best, best_r):
        x["cond_ref"], x["cond_ref_hi"] = cd, cd_hi
    df = df[df.prompt_default].copy()     # fixed + appendix figures: default prompt only
    df.to_csv(out / "figure_data.csv", index=False)
    best.to_csv(out / "figure_data_best.csv", index=False)
    n_drop = fp.plot_main(df, out)
    fp.plot_relations(df, out)
    fp.plot_combined(df, out)
    # best case per model x setup over k, thinking and streaming (R1-style, not cross-fitted)
    fp.plot_main(best, out, suffix="_best")
    fp.plot_relations(best, out, suffix="_best")
    fp.plot_combined(best, out, suffix="_best")
    fp.plot_main(best_r, out, suffix="_bestr")
    fp.plot_combined(best_r, out, suffix="_bestr")
    # every main-arm configuration (all k, encodings, thinking modes and prompt versions; no robustness arm)
    fp.plot_relations(best.assign(selected=True), out, suffix="_all")
    sel = best[best.selected]
    print(f"best case: {len(sel)} points; candidates per model x setup median {sel.n_candidates.median():.0f} "
          f"(max {sel.n_candidates.max()}); chosen k: {sel.k.value_counts(dropna=False).to_dict()}; "
          f"streaming {int((sel.encode == 'stream').sum())}; thinking {sel.thinking.value_counts().to_dict()}; "
          f"prompted prompt chosen {sel[sel.setup == 'prompted'].condition.value_counts().to_dict()}")
    print(f"condition-level reference (two listener groups): median {cd:.2f} pp, 95th pct {cd_hi:.2f} pp")
    print(f"listeners SayOnce - Distract: {100 * od[0]:.2f} pp [{100 * od[1]:.2f}, {100 * od[2]:.2f}]")
    n_stream = fp.plot_pairs(df, out, "fig_appendix_streaming", "encode", "batch", "stream",
                             ("batch (whole passage)", "streaming (sentence by sentence)"), fp.STREAMABLE)
    n_think = fp.plot_pairs(df, out, "fig_appendix_thinking", "thinking", "off", "on",
                            ("thinking off", "thinking on"), list(fp.SETUPS))
    n_ladder = plot_size_ladder(df, out)
    print(f"size ladder: models per family {n_ladder}")
    swept = df[(df.setup != "prompted") & (df.encode == "batch")].groupby(["model", "setup"]).k.nunique()
    n_sweep = fp.plot_sweeps(df, out) if (swept > 1).any() else 0
    main_pts = df[(df.k.isna() | (df.k == 4)) & (df.encode == "batch") & df.thinking.isin(["on", "n/a"])]
    print(f"main: {len(main_pts)} points ({main_pts.model.nunique()} models; {n_drop} not estimable in (a)); "
          f"streaming pairs {n_stream}; thinking pairs {n_think}; sweep models {n_sweep or 'none yet'}")
    print(f"-> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
