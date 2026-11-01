"""Per model x setup table + heatmap (best-case configuration per cell, as in the paper figures)."""
import sys, re; sys.dont_write_bytecode = True
import numpy as np, pandas as pd
from pathlib import Path
from analysis import levels_figure_prototypes as fp
from analysis.paths import RESULTS
OUT = RESULTS / "item_consistency"; S = OUT
cfg = pd.read_csv(S / "all_configs_main_arm.csv"); perm = pd.read_csv(S / "perm_test.csv")
est = cfg[cfg.estimable & cfg.ratio_half.notna()]
spread = est.groupby(["model_slug", "setup"]).ratio_half.agg(n_configs="size", ratio_min="min", ratio_max="max").reset_index()
c = cfg[cfg.selected].merge(perm, on=["model_slug", "setup"]).merge(spread, on=["model_slug", "setup"], how="left")
# Benjamini-Hochberg over the 135 cells (all-pairs test)
p = c.p_all.values; o = np.argsort(p); q = np.empty_like(p); m = len(p)
q[o] = np.minimum.accumulate((p[o] * m / np.arange(1, m + 1))[::-1])[::-1]; c["q_all"] = np.minimum(q, 1)
c["Setup"] = c.setup.map(lambda s: fp.SETUPS[s][0]); c["Model"] = c.model_slug.map(fp.model_label)
def conf(r):
    return f"{r.task} | {r.profile} | {r.condition}"
c["config"] = c.apply(conf, axis=1)
def size(s):
    m_ = re.search(r"-([\d.]+)B", s); return float(m_.group(1)) if m_ else np.nan
c["_size"] = c.model_slug.map(size)
order = (c.drop_duplicates("model_slug").sort_values(["family", "_size", "Model"]).Model.tolist())
cols = ["Model", "Setup", "config", "acc", "within_half", "cross_half", "ratio_half", "p_all", "q_all", "p_distract",
        "p_nodistract", "L3b_verdict", "n_configs", "ratio_min", "ratio_max", "model_slug", "profile", "task", "condition", "family"]
c["Model"] = pd.Categorical(c.Model, order); c["Setup"] = pd.Categorical(c.Setup, [v[0] for v in fp.SETUPS.values()])
c.sort_values(["Model", "Setup"])[cols].to_csv(OUT / "per_model_setup.csv", index=False)
cfg.to_csv(OUT / "all_configs_main_arm.csv", index=False)
# heatmap
from plotnine import (aes, element_blank, element_text, facet_wrap, geom_text, geom_tile, ggplot, labs,
                      scale_fill_gradientn, scale_y_discrete, theme, theme_minimal, scale_color_identity, scale_x_discrete)
ramp = ["#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf", "#184f95", "#0d366b"]
long = pd.concat([
    c.assign(panel="Across versions ÷ within one version", v=c.ratio_half,
             lab=c.ratio_half.map("{:.2f}".format) + np.where(c.q_all < .05, "*", "")),
    c.assign(panel="Within one version (half vs half)", v=c.within_half, lab=c.within_half.map("{:.2f}".format))])
long["panel"] = pd.Categorical(long.panel, ["Within one version (half vs half)", "Across versions ÷ within one version"])
long["fillv"] = long.v.clip(0, 1); long["ink"] = np.where(long.fillv > 0.62, "#ffffff", "#1f1f1f")
p = (ggplot(long, aes("Setup", "Model", fill="fillv"))
     + geom_tile(color="#ffffff", size=0.6)
     + geom_text(aes(label="lab", color="ink"), size=6.5)
     + scale_color_identity()
     + facet_wrap("~panel")
     + scale_fill_gradientn(colors=ramp, limits=(0, 1), breaks=[0, .25, .5, .75, 1], name="")
     + scale_y_discrete(limits=order[::-1])
     + labs(x="", y="", title="Do the same questions stay hard across passage versions? One cell = one model × setup",
            subtitle="Listeners: within 0.81, ratio 0.95 (95% ≈ 0.82–1.08). Ratio 1 = difficulty does not depend on version beyond noise.\n"
                     "* = version-dependence beyond chance (permutation test, BH q < .05 over 135 cells). Best-case configuration per cell.")
     + theme_minimal(base_size=8)
     + theme(figure_size=(9.5, 8.6), panel_grid=element_blank(), axis_text_x=element_text(size=7.5),
             axis_text_y=element_text(size=7.5), plot_title=element_text(size=10, weight="bold"),
             plot_subtitle=element_text(size=7.5, color="#555555"), strip_text=element_text(size=8.5, weight="bold"),
             legend_position="right", legend_key_height=40, legend_key_width=8))
p.save(OUT / "fig_item_consistency_cells.png", dpi=200, verbose=False); p.save(OUT / "fig_item_consistency_cells.pdf", verbose=False)
print("written", len(c), "cells")
s = c.groupby("Setup", observed=True).agg(ratio_med=("ratio_half", "median"), below_082=("ratio_half", lambda v: (v < .82).sum()),
      sig=("q_all", lambda v: (v < .05).sum()), n=("q_all", "size"), within=("within_half", "median"))
print(s.round(2).to_string())
print("\ncells with ratio >= 0.82 and q >= .05:")
print(c[(c.ratio_half >= .82) & (c.q_all >= .05)][["Model", "Setup", "acc", "within_half", "ratio_half", "q_all"]].round(3).to_string())
print("\ncells with ratio >= 0.82 but q < .05:")
print(c[(c.ratio_half >= .82) & (c.q_all < .05)][["Model", "Setup", "acc", "within_half", "ratio_half", "q_all"]].round(3).to_string())
