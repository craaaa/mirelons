"""Heatmap of version-dependence of item difficulty per model x setup (best-case configuration per cell).
Fill/label = shortfall = observed ratio (across ÷ within) − ratio expected if the question ranking were the same
in every version (parametric null that keeps each version's own accuracy; null_cells.py). Listeners: −0.06."""
import sys, re; sys.dont_write_bytecode = True
import numpy as np, pandas as pd
from pathlib import Path
from analysis import levels_figure_prototypes as fp
from analysis.paths import RESULTS
D = RESULTS / "item_consistency"
c = pd.read_csv(D / "per_model_setup.csv"); n = pd.read_csv(D / "null_test.csv")
lab = {v[0]: k for k, v in fp.SETUPS.items()}; c["setup"] = c.Setup.map(lab)
c = c.drop(columns=[x for x in list(n.columns) + ["shortfall", "q_null"] if x in c.columns and x not in ("model_slug", "setup")])
c = c.merge(n, on=["model_slug", "setup"], how="left")
c["shortfall"] = c.ratio_obs - c.ratio_null_median
p = c.p_null.values; o = np.argsort(p); m = len(p); q = np.empty_like(p)
q[o] = np.minimum.accumulate((p[o] * m / np.arange(1, m + 1))[::-1])[::-1]; c["q_null"] = np.minimum(q, 1)
c.to_csv(D / "per_model_setup.csv", index=False)
order = c.drop_duplicates("model_slug").Model.tolist()
c["Setup"] = pd.Categorical(c.Setup, [v[0] for v in fp.SETUPS.values()])
ok = c.shortfall.notna()
c["fillv"] = c.shortfall.clip(-0.5, 0.5)
c["lab"] = np.where(ok, c.shortfall.map(lambda v: f"{v:+.2f}".replace("-", "−")) + np.where(c.q_null < .05, "*", ""), "n.e.")
c["ink"] = np.where(ok & (c.fillv.abs() > 0.3), "#ffffff", "#1f1f1f")
from plotnine import (aes, element_blank, element_text, geom_text, geom_tile, ggplot, labs, scale_color_identity,
                      scale_fill_gradientn, scale_y_discrete, theme, theme_minimal)
div = ["#9e2a28", "#e34948", "#f2a7a3", "#f0efec", "#9ec5f4", "#3987e5", "#184f95"]
g = (ggplot(c, aes("Setup", "Model", fill="fillv"))
     + geom_tile(color="#ffffff", size=0.6)
     + geom_text(aes(label="lab", color="ink"), size=6.5)
     + scale_color_identity()
     + scale_fill_gradientn(colors=div, limits=(-0.5, 0.5), breaks=[-0.5, -0.25, 0, 0.25, 0.5],
                            labels=["−0.5 less consistent", "−0.25", "0  as expected", "+0.25", "+0.5"], name="",
                            na_value="#d9d9d6")
     + scale_y_discrete(limits=order[::-1])
     + labs(x="", y="", fill="", title="Does question difficulty depend on the passage version?",
            subtitle="One cell = one model × setup (best-case configuration, as in the paper figures).\n"
                     "Value = across-version ÷ within-version agreement, minus its value if every version\n"
                     "had the same question ranking (each keeping its own accuracy). 0 = no version-dependence.\n"
                     "Listeners: −0.06 (95% ≈ −0.19 to +0.07; p = .047).  * = BH q < .05 of 135.  n.e. = at ceiling.")
     + theme_minimal(base_size=8)
     + theme(figure_size=(6.6, 8.4), panel_grid=element_blank(), axis_text_x=element_text(size=7.5),
             axis_text_y=element_text(size=7.5), plot_title=element_text(size=9.5, weight="bold"),
             plot_subtitle=element_text(size=6.8, color="#555555"), legend_position="right",
             legend_key_height=46, legend_key_width=8, legend_text=element_text(size=6.5), legend_title=element_blank()))
g.save(D / "fig_item_consistency_cells.png", dpi=220, verbose=False); g.save(D / "fig_item_consistency_cells.pdf", verbose=False)
print(c.groupby("Setup", observed=True).agg(shortfall=("shortfall", "median"), sig=("q_null", lambda v: (v < .05).sum()),
      ne=("shortfall", lambda v: v.isna().sum()), n=("q_null", "size")).round(2).to_string())
print("\nnot significant (q >= .05):"); print(c[c.q_null >= .05][["Model", "Setup", "acc", "ratio_obs", "ratio_null_median", "shortfall", "q_null"]].round(2).to_string())
