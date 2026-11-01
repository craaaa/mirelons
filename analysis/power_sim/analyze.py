"""Summarise power sims: empirical SD, model-SE calibration, direct power, MDE (80% power, alpha .05)."""
import glob, re
import numpy as np, pandas as pd
from scipy.stats import norm
from plotnine import *

from pathlib import Path
from analysis.paths import RESULTS
W = str(RESULTS / "power_sim")
r = pd.concat([pd.read_csv(f) for f in glob.glob(f"{W}/res/*.csv")])
TRUE = {"first": 0.5, "last": 0.5, "last:dist_c": 0.5, "qpos_c": -0.037}  # design D uses 0.25 for first/last
r["z"] = r.est / r.se
def parse(tag):
    m = re.match(r"(A|B|C|D)_(?:k(\d+)_)?(?:F\d+_)?N(\d+)", tag)
    d, k, n = m.groups()
    return d, int(k) if k else (4 if d in "AB" else None), int(n)
r[["design", "k_topics", "N"]] = pd.DataFrame(r.tag.map(parse).tolist(), index=r.index)
s = (r.groupby(["design", "k_topics", "N", "term"])
       .agg(nsim=("est", "size"), est_mean=("est", "mean"), sd_emp=("est", "std"), se_model=("se", "mean"),
            power_direct=("z", lambda z: np.mean(np.abs(z) > 1.96)))
       .reset_index())
s["true"] = s.term.map(TRUE)
s.loc[(s.design == "D") & s.term.isin(["first", "last"]), "true"] = 0.25
s["se_ratio"] = s.se_model / s.sd_emp                       # <1 => model SEs anticonservative
s["mde_logit"] = (norm.ppf(.975) + norm.ppf(.8)) * s.sd_emp  # honest MDE from the empirical sampling SD
BASE = 0.68                                                 # mean hit rate on single-source true options
s["mde_pp"] = 100 * (1 / (1 + np.exp(-(np.log(BASE / (1 - BASE)) + s.mde_logit))) - BASE)
d10 = np.log((BASE + .10) / (1 - BASE - .10)) - np.log(BASE / (1 - BASE))
s["power_at_10pp"] = norm.cdf(d10 / s.sd_emp - 1.96) + norm.cdf(-d10 / s.sd_emp - 1.96)
s["mc_se_power"] = np.sqrt(s.power_direct * (1 - s.power_direct) / s.nsim)
pd.set_option("display.width", 200)
print(s.round(3).to_string(index=False))
s.to_csv(f"{W}/power_summary.csv", index=False)

# ---- figure: MDE (pp) vs N, one panel per contrast ----
lab = {"first": "Primacy\n(first vs middle facts)", "last": "Recency\n(last vs middle facts)",
       "last:dist_c": "Recency x Interfere\n(change in last-vs-middle gap)"}
p = s[s.term.isin(lab)].copy()
p["contrast"] = pd.Categorical(p.term.map(lab), categories=list(lab.values()))
p["Design"] = p.apply(lambda x: {"A": "Current 4 passages, fixed fact order",
                                 "B": "Current 4 passages, fact order counterbalanced",
                                 "C": f"{x.k_topics} passages, fixed order (each person hears 4)",
                                 "D": f"{x.k_topics} new passages x 6 facts, counterbalanced"}[x.design], axis=1)
order = ["Current 4 passages, fixed fact order", "8 passages, fixed order (each person hears 4)",
         "16 passages, fixed order (each person hears 4)", "Current 4 passages, fact order counterbalanced",
         "8 new passages x 6 facts, counterbalanced", "12 new passages x 6 facts, counterbalanced"]
p["Design"] = pd.Categorical(p.Design, categories=[o for o in order if o in set(p.Design)])
pal = {"Current 4 passages, fixed fact order": "#2a78d6", "8 passages, fixed order (each person hears 4)": "#1baf7a",
       "16 passages, fixed order (each person hears 4)": "#008300", "Current 4 passages, fact order counterbalanced": "#eb6834",
       "8 new passages x 6 facts, counterbalanced": "#e87ba4", "12 new passages x 6 facts, counterbalanced": "#c2185b"}
shp = {"Current 4 passages, fixed fact order": "o", "8 passages, fixed order (each person hears 4)": "^",
       "16 passages, fixed order (each person hears 4)": "v", "Current 4 passages, fact order counterbalanced": "s",
       "8 new passages x 6 facts, counterbalanced": "D", "12 new passages x 6 facts, counterbalanced": "h"}
g = (ggplot(p, aes("N", "mde_pp", color="Design", shape="Design", group="Design"))
     + geom_hline(yintercept=5, linetype="dashed", color="#8a8a85", size=0.5)
     + annotate("text", x=3200, y=5.6, label="5 pp", ha="right", size=8, color="#6b6b66")
     + geom_vline(xintercept=201, linetype="dotted", color="#8a8a85", size=0.5)
     + geom_line(size=0.9) + geom_point(size=3, fill="white", stroke=1.1)
     + facet_wrap("~contrast", nrow=1)
     + scale_x_log10(breaks=[200, 400, 800, 1600, 3200])
     + scale_y_continuous(limits=(0, None), breaks=range(0, 35, 5))
     + scale_color_manual(values=pal) + scale_shape_manual(values=shp)
     + guides(color=guide_legend(ncol=2), shape=guide_legend(ncol=2))
     + labs(x="Participants (log scale; dotted = current N = 201)",
            y="Smallest detectable effect (pp)\n80% power, alpha = .05",
            color="", shape="")
     + theme_minimal(base_size=10)
     + theme(legend_position="bottom", legend_direction="horizontal", panel_grid_minor=element_blank(),
             figure_size=(9, 4.4), strip_text=element_text(size=9.5)))
g.save(f"{W}/power_mde.png", dpi=200, verbose=False)
print("saved")
