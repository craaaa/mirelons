#!/usr/bin/env python3
"""Figure prototypes for the three-level comparison, drawn from SIMULATED configurations (no model data).

Main text (full width): one point per model x setup (prompted, Compactor, summary, chosen propositions, random
dropout), batch encoding, k = 4, thinking mode where the model has one.
  (a) accuracy (x) x item agreement (y): Pearson r of the 20-question target between the model, at a listener
      half's size, and the other listener half. Target (star) = listener accuracy x listener half-vs-half r.
  (b) restatement gain x distraction cost; target (star) = listeners, with their 95% CI.

Appendix (same two panels each):
  sweeps    capacity k = 2..6, batch, one small panel per memory system, a line per model across k
  streaming batch -> streaming (Compactor, summary), a segment per model x setup
  thinking  thinking off -> on (models with a toggle), a segment per model x setup

Hypothetical models come from the uniform-shift fit to the listeners (question + version logits within topic)
with knobs: capability, accuracy shift per setup / k / mode, gain and cost scaling, per-question idiosyncrasy
(one draw per model plus one per setup, reused across k / mode so pairs are coherent) and item x version noise.
Knob values exercise the figures; they are not predictions. Scored with the real pipeline
(levels_analysis.level_rows, record bar, small B).

    python -m analysis.levels_figure_prototypes simulate   # -> prototype/sim_levels.csv
    python -m analysis.levels_figure_prototypes plot --font-dir <Source Sans Pro .ttf folder>
"""
from __future__ import annotations

import argparse
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd

from analysis import levels_analysis as la
from analysis import levels_core as lc

OUT = la.OUT_DIR / "prototype"

# Paper style (application/paper_style.py on exp/listening-qa-fidelity): colour = kind of setup, shape = setup.
SETUP_KIND_COLOR = {"prompted": "#1690a2", "model-chosen memory": "#efab48", "random dropout": "#da6f56"}
SETUPS = {  # key -> (label, kind, matplotlib marker)
    "prompted": ("Prompted", "prompted", "o"),
    "compactor": ("Compactor", "model-chosen memory", "s"),
    "summary": ("Summary", "model-chosen memory", "D"),
    "chosen-propositions": ("CBUS", "model-chosen memory", "^"),
    "random-dropout": ("CBUS + Dropout", "random dropout", "p"),
}
# One colour per setup: IBM Design Library colour-blind-safe palette (all five). Validator: CVD separation
# dE >= 18; gold is too light on white (1.8:1, outside the lightness band) and blue/orange are just under 3:1 ->
# the per-setup marker shape is the secondary cue. (Previously tried: Okabe & Ito; a user palette.)
SETUP_COLOR = {"prompted": "#648FFF", "compactor": "#FE6100", "summary": "#785EF0",
               "chosen-propositions": "#DC267F", "random-dropout": "#009E73"}
MEMORY = [s for s in SETUPS if s != "prompted"]
# Model family (sweep figure colour): dataviz reference categorical slots 1, 3, 7 (blue, aqua, violet); aqua is
# below 3:1 contrast on the panel, so each family also gets its own line type.
FAMILY_COLOR = {"Family A": "#2a78d6", "Family B": "#1baf7a", "Family C": "#4a3aa7"}
FAMILY_LINE = {"Family A": "solid", "Family B": "dashed", "Family C": "dotted"}
FAMILY_MPL_LINE = {"Family A": "-", "Family B": "--", "Family C": ":"}
FAMILY_SLOTS = ["#008300", "#4a3aa7", "#e34948"]   # dataviz slots 6-8: never shared with a setup colour
LINE_SLOTS = [("solid", "-"), ("dashed", "--"), ("dotted", ":")]


def family_of(model: str) -> str:
    """Hypothetical families: models 1-2 = A, 3-4 = B, 5-6 = C (the swept models)."""
    m = int(model.split()[-1])
    return {1: "Family A", 2: "Family A", 3: "Family B", 4: "Family B", 5: "Family C", 6: "Family C"}.get(m, "other")
STREAMABLE = ["compactor", "summary"]
INK, INK_SOFT, PANEL, GRID, TEXT = "#5b4f41", "#6c6154", "#ffffff", "#ede9e3", "#000000"
# Appendix figures: colour = model, shape = family. Each family has one hue (dataviz reference categorical slots in
# fixed order); its models are shades of that hue from light (smallest / first) to dark. Families present in data
# but not listed here take the next free slot.
FAMILY_ORDER = ["Qwen2.5", "Qwen3", "Gemini", "Gemma", "GPT-6", "Claude", "DeepSeek", "GLM"]
FAMILY_HUE = {"Qwen2.5": "#2a78d6", "Qwen3": "#eb6834", "Gemini": "#1baf7a", "Gemma": "#eda100",
              "GPT-6": "#e87ba4", "Claude": "#008300", "DeepSeek": "#4a3aa7", "GLM": "#e34948"}
FAMILY_SHAPE = {"Qwen2.5": "o", "Qwen3": "s", "Gemini": "D", "Gemma": "<", "GPT-6": "^", "Claude": "v",
                "DeepSeek": "p", "GLM": "h"}
SPARE_SHAPES = ["8", ">", "H", "d", "*"]
MODEL_LABEL = {
    "gemini-3.1-pro-preview": "Gemini 3.1 Pro", "gemini-3.5-flash-lite": "Gemini 3.5 Flash-Lite",
    "gemini-3.6-flash": "Gemini 3.6 Flash", "gemini-3.8-flash": "Gemini 3.8 Flash",
    "google_gemma-4-31B-it": "Gemma 4 31B", "gpt-6-luna": "GPT-6 Luna", "gpt-6-sol": "GPT-6 Sol",
    "claude-haiku-5-5": "Claude Haiku 5.5", "claude-sonnet-5": "Claude Sonnet 5",
    "deepseek_deepseek-v4-pro-0813": "DeepSeek V4-Pro", "deepseek_deepseek-v4.1-flash": "DeepSeek V4.1-Flash",
    "z-ai_glm-5.2": "GLM-5.2", "z-ai_glm-5.3-flash": "GLM-5.3-Flash",
}


def model_label(slug: str) -> str:
    """Short display name: Qwen_Qwen2.5-7B-Instruct -> 'Qwen2.5 7B', Qwen_Qwen3-0.6B -> 'Qwen3 0.6B', etc."""
    import re
    if slug in MODEL_LABEL:
        return MODEL_LABEL[slug]
    m = re.fullmatch(r"Qwen_Qwen([\d.]+)-([\d.]+B)(-Instruct)?", slug)
    return f"Qwen{m.group(1)} {m.group(2)}" if m else slug


def _size_key(label: str):
    import re
    m = re.search(r"([\d.]+)B\b", label)
    return (0, float(m.group(1)), label) if m else (1, 0.0, label)


def _shade(hex_color: str, t: float) -> str:
    """t in [-1, 1]: mix toward white (t < 0) or black (t > 0)."""
    import matplotlib.colors as mc
    rgb = np.array(mc.to_rgb(hex_color))
    rgb = rgb + (1 - rgb) * (-t) if t < 0 else rgb * (1 - t)
    return mc.to_hex(np.clip(rgb, 0, 1))


def model_styles(df: pd.DataFrame) -> pd.DataFrame:
    """One row per model in df: label, family, colour, shape, legend order. Built from the full data so a model
    keeps its colour in every appendix figure."""
    fam_col = df["family"] if "family" in df.columns else df.model.map(family_of)
    m = pd.DataFrame({"model": df.model, "family": fam_col}).drop_duplicates("model")
    m["label"] = m.model.map(model_label)
    fams = [f for f in FAMILY_ORDER if f in set(m.family)] + sorted(set(m.family) - set(FAMILY_ORDER))
    free = [c for c in ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#4a3aa7", "#e34948"]
            if c not in {FAMILY_HUE[f] for f in fams if f in FAMILY_HUE}]
    spare = iter(SPARE_SHAPES)
    rows = []
    for fi, f in enumerate(fams):
        hue = FAMILY_HUE.get(f) or free.pop(0)
        shape = FAMILY_SHAPE.get(f) or next(spare)
        sub = m[m.family == f].copy()
        sub = sub.iloc[sorted(range(len(sub)), key=lambda i: _size_key(sub.label.iloc[i]))]
        n = len(sub)
        ts = [0.0] if n == 1 else list(np.linspace(-0.40, 0.45, n))
        for j, (_, r) in enumerate(sub.iterrows()):
            rows.append(dict(model=r.model, family=f, label=r.label, color=_shade(hue, ts[j]), shape=shape,
                             order=(fi, j)))
    return pd.DataFrame(rows).set_index("model")


def _as_style_cats(d: pd.DataFrame, st: pd.DataFrame) -> pd.DataFrame:
    """Model / Family as ordered categoricals (plotnine's manual shape scale mis-maps pandas string columns)."""
    o = st.sort_values("order")
    d = d.copy()
    d["Model"] = pd.Categorical(d.model.map(st.label).astype(object), categories=list(dict.fromkeys(o.label)))
    d["Family"] = pd.Categorical(d.model.map(st.family).astype(object), categories=list(dict.fromkeys(o.family)))
    return d


def _model_scales(st: pd.DataFrame):
    from plotnine import scale_color_manual, scale_fill_manual, scale_shape_manual
    col = dict(zip(st["label"], st["color"]))
    shp = dict(zip(st["family"], st["shape"]))
    return [scale_color_manual(values=col), scale_fill_manual(values=col), scale_shape_manual(values=shp)]


def _model_legend(fig, st: pd.DataFrame, models, pair=None, line: str | None = None, ncol: int = 6,
                  y0: float = 0.0, row_h: float = 0.032, star: bool = True):
    """Legend under the figure: models grouped by family (colour + family shape), then pair ends / line note and
    the human references. Returns the figure fraction used, so callers can size the bottom margin."""
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    kw = dict(frameon=False, prop={"family": FONT, "size": 6.5}, handletextpad=0.3, columnspacing=1.1,
              borderaxespad=0.1)
    sub = st.loc[[m for m in st.index if m in set(models)]].sort_values("order")
    hm = [Line2D([], [], marker=r.shape, markerfacecolor=r.color, markeredgecolor=INK, markeredgewidth=0.5,
                 linestyle="none", markersize=5, label=r.label)
          for r in sub.itertuples()]
    extra = []
    if pair:
        extra += [Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor=INK_SOFT, color=INK_SOFT,
                         linestyle="none", markersize=5, label=pair[0]),
                  Line2D([], [], marker="o", markerfacecolor=INK_SOFT, markeredgecolor=INK, markeredgewidth=0.5,
                      linestyle="none", markersize=5, label=pair[1])]
    if line:
        extra += [Line2D([], [], color=INK_SOFT, linewidth=0.8, label=line)]
    if star:
        extra += [Line2D([], [], marker="*", color=INK, linestyle="none", markersize=8, label="Human")]
    extra += [Line2D([], [], color=INK, linestyle=":", linewidth=1.0, label="Human value"),
              Patch(facecolor=INK, alpha=0.15, edgecolor="none", label="Human 95% range")]
    n_rows = -(-len(hm) // ncol)
    # matplotlib fills legends column by column; reorder so the family-grouped list reads row by row
    grid = [hm[i::ncol] for i in range(ncol)]
    ordered = [h for col in grid for h in col]
    fig.legend(handles=extra, loc="lower center", bbox_to_anchor=(0.5, y0), ncol=len(extra), **kw)
    fig.legend(handles=ordered, loc="lower center", bbox_to_anchor=(0.5, y0 + row_h * 1.1), ncol=ncol, **kw)
    return row_h * (n_rows + 1.1)


ONE_COL, TWO_COL = 3.0, 6.3
FONT = "DejaVu Sans"
# Figure 3: human-like region (human 95% range) in light yellow; where the x and y ranges cross, the overlap is
# a little darker. Appendix figures keep the grey band.
HUMAN_BAND, HUMAN_BAND_ALPHA = "#FFE066", 0.4
# Figure 3 human marker: "cross" (bold +, open centre so a point on the human value stays visible) or "star" (hollow)
HUMAN_MARK = "cross"   # "melon" (hollow melon outline), "cross" (bold +) or "star" (hollow)


def _melon_path(w: float = 0.16):
    """Melon outline as a matplotlib marker path built from thin filled bands (body ring, two curved ribs, a stem):
    plotnine fills custom marker shapes with the line colour, so the outline has to be made of area."""
    from matplotlib.path import Path

    def band(x, y):                       # a polyline thickened to width w (closed polygon)
        dx, dy = np.gradient(x), np.gradient(y)
        nrm = np.hypot(dx, dy)
        nx, ny = -dy / nrm * w / 2, dx / nrm * w / 2
        return list(zip(x + nx, y + ny)) + list(zip(x[::-1] - nx[::-1], y[::-1] - ny[::-1]))

    t = np.linspace(0, 2 * np.pi, 61)
    outer = list(zip((1.1 + w / 2) * np.cos(t), (0.9 + w / 2) * np.sin(t) - 0.1))
    inner = list(zip((1.1 - w / 2) * np.cos(t[::-1]), (0.9 - w / 2) * np.sin(t[::-1]) - 0.1))   # opposite winding
    u = np.linspace(-np.pi / 2, np.pi / 2, 21)
    parts = [outer, inner] + [band(side * 0.5 * np.cos(u), 0.9 * np.sin(u) - 0.1) for side in (-1, 1)]
    parts.append(band(np.linspace(0.0, 0.15, 5), np.linspace(0.75, 1.15, 5)))                     # stem
    verts, codes = [], []
    for part in parts:
        verts += part + [part[0]]
        codes += [Path.MOVETO] + [Path.LINETO] * (len(part) - 1) + [Path.CLOSEPOLY]
    return Path(verts, codes)


def _human_pt(x, y):
    """Figure 3 human marker at (x, y) (annotate layer)."""
    from plotnine import annotate
    if HUMAN_MARK == "melon":
        return annotate("point", x=x, y=y, shape=_melon_path(), size=5, color=INK, stroke=0)
    if HUMAN_MARK == "cross":
        return annotate("point", x=x, y=y, shape="+", size=5, color=INK, stroke=1.1)
    return annotate("point", x=x, y=y, shape="*", size=4.5, fill="none", color=INK, stroke=0.4)


def _human_handle():
    """Legend handle matching _human_pt."""
    from matplotlib.lines import Line2D
    if HUMAN_MARK == "melon":
        return Line2D([], [], marker=_melon_path(), color=INK, markeredgewidth=0, linestyle="none", markersize=9,
                      label="Human")
    if HUMAN_MARK == "cross":
        return Line2D([], [], marker="+", color=INK, markeredgewidth=1.6, linestyle="none", markersize=8,
                      label="Human")
    return Line2D([], [], marker="*", markerfacecolor="none", markeredgecolor=INK, markeredgewidth=0.6,
                  linestyle="none", markersize=8, label="Human")

# Hypothetical knobs per setup: accuracy shift at k = 4 (logits), gain scale, cost scale, setup-specific
# idiosyncrasy SD, item x version noise SD.
KNOBS = {
    "prompted": (2.6, 0.3, 0.3, 0.2, 0.10),
    "compactor": (0.6, 0.7, 2.5, 0.3, 0.15),
    "summary": (0.3, 0.8, 2.0, 0.3, 0.15),
    "chosen-propositions": (0.0, 0.5, 3.0, 0.3, 0.15),
    "random-dropout": (-0.2, 1.0, 1.0, 0.2, 0.10),
}
K_SLOPE = 0.35                         # logits per slot
STREAM = dict(shift=-0.4, cost=1.3, idio=0.2)
THINK = dict(shift=0.5, gain=1.1, idio=0.1)
N_MODELS, N_SWEEP_MODELS = 12, 6       # models 1..6 get capacity sweeps; odd-numbered models have a thinking toggle


def simulate_pop(eta, truth, shift, g, c, idio, tau, n, rng) -> lc.Pop:
    base = eta[:, 0:1, :]                                           # SayOnce logits (T,1,Q)
    scale = np.array([1.0, g, g, c])[None, :, None]
    logit = base + (eta - base) * scale + shift + idio[:, None, :] + rng.normal(0, tau, eta.shape)
    ts, ls, corr, end = [], [], [], []
    for t in range(lc.NT):
        for l in range(lc.NL):
            cc = (rng.random((n, lc.NQ)) < 1 / (1 + np.exp(-logit[t, l]))).astype(float)
            e = np.broadcast_to(truth[t], (n, lc.NQ, lc.NO)).astype(float).copy()
            w = np.nonzero(cc == 0)
            o = rng.integers(0, lc.NO - 1, len(w[0]))
            e[w[0], w[1], o] = 1 - e[w[0], w[1], o]
            ts += [t] * n
            ls += [l] * n
            corr.append(cc)
            end.append(e)
    t, l = np.array(ts), np.array(ls)
    return lc.Pop("sim", t, l, np.concatenate(corr), np.concatenate(end), np.arange(len(t)), t * lc.NL + l)


def configurations(rng) -> list[dict]:
    """Every (model, setup, k, encode, thinking) to simulate, with its knobs."""
    out = []
    for m in range(1, N_MODELS + 1):
        offset = rng.normal(0.5, 0.7)
        idio_model = rng.normal(0, 0.5, (lc.NT, lc.NQ))
        toggle = m % 2 == 1
        for setup, (shift, g, c, s_idio, tau) in KNOBS.items():
            idio = idio_model + rng.normal(0, s_idio, (lc.NT, lc.NQ))
            stream_idio = rng.normal(0, STREAM["idio"], (lc.NT, lc.NQ))
            think_idio = rng.normal(0, THINK["idio"], (lc.NT, lc.NQ))
            modes = ["on", "off"] if toggle else ["n/a"]
            ks = [2, 3, 4, 5, 6] if (m <= N_SWEEP_MODELS and setup != "prompted") else [4]
            encodes = ["batch", "stream"] if setup in STREAMABLE else ["batch"]
            for think in modes:
                main_think = think in ("on", "n/a")
                for enc in encodes:
                    for k in ks:
                        # appendix grids only around the main configuration
                        if enc == "stream" and (k != 4 or not main_think):
                            continue
                        if k != 4 and not main_think:
                            continue
                        sh = shift + offset + (K_SLOPE * (k - 4) if setup != "prompted" else 0)
                        gg, cc_, ii = g, c, idio.copy()
                        if enc == "stream":
                            sh += STREAM["shift"]; cc_ *= STREAM["cost"]; ii = ii + stream_idio
                        if think == "on":
                            sh += THINK["shift"]; gg *= THINK["gain"]; ii = ii + think_idio
                        out.append(dict(model=f"Model {m}", setup=setup, k=k if setup != "prompted" else np.nan,
                                        encode=enc, thinking=think, shift=sh, g=gg, c=cc_, idio=ii, tau=tau))
    return out


def cmd_simulate(args) -> int:
    bank, truth, H = la.load_ref()
    K, N, _ = lc.counts(H, np.ones((1, H.U)))
    eta = la.uniform_shift_logits(K[0], N[0])
    bar = lc.record_halves_pop(H)
    a = SimpleNamespace(n_splits=args.n_splits, n_boot=args.n_boot, n_inner=args.n_inner, seed=args.seed)
    href = la.human_reference(H, truth, args.n_splits, args.seed)
    hboot = lc.own_bootstrap(H, truth, args.n_boot, args.seed)
    rng = np.random.default_rng(args.seed)
    cfgs = configurations(rng)
    print(f"{len(cfgs)} simulated configurations", flush=True)
    rows = []
    for i, c in enumerate(cfgs):
        M = simulate_pop(eta, truth, c["shift"], c["g"], c["c"], c["idio"], c["tau"], 50, rng)
        rec = {k: c[k] for k in ("model", "setup", "k", "encode", "thinking")}
        rec.update(la.level_rows(bar, M, truth, href, hboot, a))
        rows.append(rec)
        if i % 20 == 0:
            print(f"  {i}/{len(cfgs)}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    for k in ("acc", "gain", "cost"):
        df[f"human_{k}"], df[f"human_{k}_lo"], df[f"human_{k}_hi"] = hboot[k]["est"], hboot[k]["lo"], hboot[k]["hi"]
    df.to_csv(OUT / "sim_levels.csv", index=False)
    print(f"-> {OUT / 'sim_levels.csv'}")
    return 0


# ---------------------------------------------------------------- plotting
def _register_fonts(font_dir: str | None):
    global FONT
    if not font_dir:
        return
    from matplotlib import font_manager
    fs = sorted(Path(font_dir).glob("*.ttf"))
    for f in fs:
        font_manager.fontManager.addfont(str(f))
    if fs:
        FONT = "Source Sans Pro"


def _theme(base_size=8):
    from plotnine import element_blank, element_line, element_rect, element_text, theme, theme_bw
    return theme_bw(base_size=base_size) + theme(
        text=element_text(family=FONT, color=TEXT),
        axis_text=element_text(color=TEXT, size=base_size - 1),
        axis_text_y=element_text(va="center"),
        axis_title=element_text(color=TEXT, size=base_size),
        axis_title_x=element_text(margin={"t": 0, "units": "pt"}),
        axis_text_x=element_text(margin={"t": 0.5, "units": "pt"}),
        axis_title_y=element_text(margin={"r": 1.5, "units": "pt"}),
        plot_title=element_text(color=TEXT, size=base_size, ha="left", weight="bold", margin={"b": 1.5, "units": "pt"}),
        panel_background=element_rect(fill=PANEL),
        panel_border=element_rect(color=INK_SOFT, size=0.6),
        panel_grid_major=element_line(color=GRID, linetype="dashdot", size=0.45),
        panel_grid_minor=element_blank(),
        axis_ticks=element_line(color=INK_SOFT, size=0.4),
        strip_background=element_rect(fill="#000000", color="#000000"),
        strip_text=element_text(color="white", size=base_size - 0.5, va="center",   # centre on glyphs, not baseline
                                margin={"t": 1.6, "b": 3.4, "units": "pt"}),   # nudged up (user)
        legend_position="none",
        plot_background=element_rect(fill="white", color="white"),
        plot_margin=0.01,
    )


def _scales():
    from plotnine import scale_color_manual, scale_fill_manual, scale_shape_manual
    return [scale_shape_manual(values={v[0]: v[2] for v in SETUPS.values()}),
            scale_color_manual(values={SETUPS[k][0]: c for k, c in SETUP_COLOR.items()}),
            scale_fill_manual(values={SETUPS[k][0]: c for k, c in SETUP_COLOR.items()})]


def _prep(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["Setup"] = pd.Categorical(df.setup.map(lambda s: SETUPS[s][0]), categories=[v[0] for v in SETUPS.values()])
    df["acc_pct"] = 100 * df.L1_model_acc
    df["r"] = df.L3a_model_r_with_half
    df["gain_pp"], df["cost_pp"] = 100 * df.L2_gain_model, 100 * df.L2_cost_model
    # SayOnce - Interfere (Figure 3b y axis) is the Level 2 cost itself since amendment item 13 (2026-10-15)
    df["od_pp"] = 100 * df.L2_cost_model
    if "human_od" in df.columns:   # condition-level distance from the human point of Figure 3b (gain, SayOnce - Distract)
        df["cond_dist"] = np.hypot(df.gain_pp - 100 * df.human_gain, df.od_pp - 100 * df.human_od)
    return df


def _refs(df: pd.DataFrame) -> dict:
    h = df.iloc[0]
    return dict(acc=100 * h.human_acc, acc_lo=100 * h.human_acc_lo, acc_hi=100 * h.human_acc_hi,
                r=df.L3a_ref_median.median(), r_lo=df.L3a_ref_p05.median(),
                gain=100 * h.human_gain, gain_lo=100 * h.human_gain_lo, gain_hi=100 * h.human_gain_hi,
                cost=100 * h.human_cost, cost_lo=100 * h.human_cost_lo, cost_hi=100 * h.human_cost_hi,
                od=100 * h.get("human_od", np.nan), od_lo=100 * h.get("human_od_lo", np.nan),
                od_hi=100 * h.get("human_od_hi", np.nan),
                w1=h.get("w1_ref", np.nan), w1_lo=h.get("w1_ref_lo", np.nan), w1_hi=h.get("w1_ref_hi", np.nan),
                cd=h.get("cond_ref", np.nan), cd_hi=h.get("cond_ref_hi", np.nan))


def _ref_layers_a(R):
    from plotnine import annotate, geom_hline, geom_vline
    return [annotate("rect", xmin=R["acc_lo"], xmax=R["acc_hi"], ymin=-np.inf, ymax=np.inf, fill=INK, alpha=0.12),
            annotate("rect", xmin=-np.inf, xmax=np.inf, ymin=R["r_lo"], ymax=1.0, fill=INK, alpha=0.08),
            geom_vline(xintercept=R["acc"], color=INK, linetype="dotted", size=0.5),
            geom_hline(yintercept=R["r"], color=INK, linetype="dotted", size=0.5)]


def _star_a(R):
    from plotnine import annotate
    return annotate("point", x=R["acc"], y=R["r"], shape="*", size=5, color=INK)


def _star_b(R, hollow=False, y="cost"):
    """Listener star for gain x cost, drawn on top of the points; hollow in Figure 3 so a setup point under it
    stays visible."""
    from plotnine import annotate
    if hollow:
        return _human_pt(R["gain"], R[y])
    return annotate("point", x=R["gain"], y=R[y], shape="*", size=5, color=INK)


def _ref_layers_b(R, band=INK, alpha=0.12, y="cost"):
    from plotnine import annotate, geom_hline, geom_vline
    return [geom_hline(yintercept=0, color=INK_SOFT, size=0.5),
            geom_vline(xintercept=0, color=INK_SOFT, size=0.5),
            annotate("rect", xmin=R["gain_lo"], xmax=R["gain_hi"], ymin=R[f"{y}_lo"], ymax=R[f"{y}_hi"],
                     fill=band, alpha=alpha)]


LAB_A = dict(x="Accuracy (%)", y="Item agreement (r)")
LAB_B = dict(x="Effect of Repetition (Δ%)", y="Effect of Interference (Δ%)")


def _legend(fig, setups, pair: tuple[str, str] | None = None, lines: str | None = None, gap: float = 0.06,
            families: list[str] | None = None):
    """Shared legend under the whole figure: row 1 = setups (+ pair ends / line) or families, row 2 = listener
    references."""
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    kw = dict(frameon=False, prop={"family": FONT, "size": 7}, handletextpad=0.4, columnspacing=1.4)
    h1 = [Line2D([], [], marker=SETUPS[s][2], markerfacecolor=SETUP_COLOR[s], markeredgecolor=INK,
                 markeredgewidth=0.5, linestyle="none",
                 markersize=5.5, label=SETUPS[s][0]) for s in setups]
    if families:
        h1 = [Line2D([], [], color=FAMILY_COLOR[f], linestyle=FAMILY_MPL_LINE[f], linewidth=1.2, marker="o",
                     markersize=4, label=f) for f in families]
    if pair:
        h1 += [Line2D([], [], marker="o", markerfacecolor="white", markeredgecolor=INK_SOFT, color=INK_SOFT,
                      linestyle="none", markersize=5, label=pair[0]),
               Line2D([], [], marker="o", markerfacecolor=INK_SOFT, markeredgecolor=INK, markeredgewidth=0.5,
                      linestyle="none", markersize=5, label=pair[1])]
    if lines:
        h1 += [Line2D([], [], color=INK_SOFT, linewidth=0.8, label=lines)]
    h2 = [_human_handle(),
          Line2D([], [], color=INK, linestyle=":", linewidth=1.0, label="Human value"),
          Patch(facecolor=HUMAN_BAND, alpha=HUMAN_BAND_ALPHA, edgecolor="none", label="Bootstrapped 95% Confidence Interval")]
    fig.legend(handles=h1, loc="lower center", bbox_to_anchor=(0.5, gap), ncol=len(h1), **kw)
    fig.legend(handles=h2, loc="lower center", bbox_to_anchor=(0.5, 0.0), ncol=len(h2), **kw)


def _snap_ytitles(fig, renderer, pad_pt: float = 3.0, min_gap_pt: float = 8.0):
    """Move a vertical axis title that sits far from its own panel's tick labels back next to them (stacked
    compositions align panel edges across rows, which can strand a title under a panel with long row labels).
    Only the x position changes; runs right after plotnine's layout engine (see _save)."""
    px = fig.dpi / 72
    width = fig.bbox.width
    boxes = [(a, a.get_window_extent(renderer)) for a in fig.axes if a.get_visible()]
    for t in fig.texts:
        if abs(t.get_rotation() - 90) > 1 or not t.get_text().strip():
            continue
        tb = t.get_window_extent(renderer)
        ty = (tb.y0 + tb.y1) / 2
        right = [(a, bb) for a, bb in boxes if bb.y0 <= ty <= bb.y1 and bb.x0 >= tb.x1 - 1]
        if not right:
            continue
        ax, bb = min(right, key=lambda x: x[1].x0 - tb.x1)
        labels = [l.get_window_extent(renderer).x0 for l in ax.get_yticklabels() if l.get_text()]
        target = min(labels + [bb.x0]) - pad_pt * px
        gap = target - tb.x1
        if gap > min_gap_pt * px:
            x, y = t.get_position()
            t.set_position((x + gap / width, y))


def _save(fig, out: Path, name: str, tight: bool = False):
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    if not hasattr(fig.canvas, "get_renderer"):
        FigureCanvasAgg(fig)
    engine = fig.get_layout_engine()
    if engine is not None and not getattr(engine, "_snaps_ytitles", False):
        layout = engine.execute

        def execute(f):   # plotnine lays the figure out on every draw; adjust y titles right after it
            layout(f)
            _snap_ytitles(f, f._get_renderer())
        engine.execute = execute
        engine._snaps_ytitles = True
    # PDF only (user, 2026-10-11); tight = crop the page to its content (no vertical slack; user, 2026-10-12)
    fig.savefig(out / f"{name}.pdf", **({"bbox_inches": "tight", "pad_inches": 0.01} if tight else {}))


def _main_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Main-text configurations. Default (fixed, the plan's R0): batch, k = 4 (prompted: no k), thinking on where
    the model has a toggle. If df has a boolean `selected` column (best case per model x setup), those rows."""
    if "selected" in df.columns:
        return _prep(df[df.selected.astype(bool)])
    return _prep(df[(df.k.isna() | (df.k == 4)) & (df.encode == "batch") & df.thinking.isin(["on", "n/a"])])


def _strip(d: pd.DataFrame, x: str, R: dict, kind: str, title: str, xlab: str, show_y: bool):
    """One row per setup (+ a Human row on top): a horizontal boxplot of the models (Tukey whiskers) with the
    individual models as small faint points; human star, value line and 95% range; zero line."""
    from plotnine import (aes, annotate, coord_flip, element_blank, geom_boxplot, geom_hline, geom_point, ggplot,
                          labs, position_jitter, scale_x_discrete, theme)
    rows = ["Human"] + [v[0] for v in SETUPS.values()]
    d = d.assign(row=pd.Categorical(d["Setup"].astype(str), categories=rows[::-1]))
    star, lo, hi = (R["acc"], R["acc_lo"], R["acc_hi"]) if kind == "acc" else (R["r"], R["r_lo"], 1.0)
    # vertical boxes + coord_flip (plotnine draws boxplots along x); the value axis is y before flipping
    p = (ggplot(d, aes("row", x))
         + annotate("rect", ymin=lo, ymax=hi, xmin=-np.inf, xmax=np.inf, fill=HUMAN_BAND, alpha=HUMAN_BAND_ALPHA)
         + geom_hline(yintercept=0, color=INK_SOFT, size=0.5)            # zero line, as the axes at 0 in (b)
         + geom_hline(yintercept=star, color=INK, linetype="dotted", size=0.5)
         + geom_boxplot(aes(fill="Setup"), color=INK, width=0.62, size=0.35, alpha=0.75, outlier_shape="")
         + geom_point(aes(shape="Setup"), fill="white", color=INK, size=0.7, stroke=0.2, alpha=0.7,
                      position=position_jitter(width=0.14, height=0, random_state=1))
         + _human_pt("Human", star)
         + scale_x_discrete(drop=False) + _scales() + coord_flip()
         + labs(title=title, y=xlab, x="") + _theme())
    if kind == "r":   # label the human dotted line, written along it just to its left, below the star
        p = p + annotate("text", x=3.05, y=star - 0.035, label="Human split-half reliability", angle=90,
                         family=FONT, size=5, color=INK, va="center", ha="center")
    if not show_y:
        p = p + theme(axis_text_y=element_blank(), axis_ticks_major_y=element_blank())
    return p


def _spearman(x, y) -> float:
    from scipy.stats import spearmanr
    ok = np.isfinite(x) & np.isfinite(y)
    return float(spearmanr(x[ok], y[ok]).statistic) if ok.sum() > 2 else float("nan")


def _relation(d: pd.DataFrame, x: str, R: dict, title: str, xlab: str, ref_x: float, x_band=None):
    """Item agreement (y) against a level-1 / level-2 measure (x). Star = listeners (ref_x, listener half-vs-half r);
    dashed line = least-squares trend (visual guide); Spearman rho printed."""
    from plotnine import aes, annotate, geom_hline, geom_point, geom_vline, ggplot, labs
    est = d[np.isfinite(d.r) & np.isfinite(d[x])]
    xs, ys = est[x].to_numpy(), est.r.to_numpy()
    rho = _spearman(xs, ys)
    slope, icept = np.polyfit(xs, ys, 1)
    lo_x, hi_x = xs.min(), xs.max()
    layers = [annotate("rect", xmin=-np.inf, xmax=np.inf, ymin=R["r_lo"], ymax=1.0, fill=HUMAN_BAND,
                       alpha=HUMAN_BAND_ALPHA),
              geom_hline(yintercept=R["r"], color=INK, linetype="dotted", size=0.5),
              geom_vline(xintercept=ref_x, color=INK, linetype="dotted", size=0.5)]
    if x_band is not None:
        layers.insert(0, annotate("rect", xmin=x_band[0], xmax=x_band[1], ymin=-np.inf, ymax=np.inf,
                                  fill=HUMAN_BAND, alpha=HUMAN_BAND_ALPHA))
    return (ggplot(est, aes(x, "r")) + layers
            + geom_point(aes(shape="Setup", fill="Setup"), color=INK, size=1.15, stroke=0.25, alpha=0.85)
            + annotate("segment", x=lo_x, xend=hi_x, y=icept + slope * lo_x, yend=icept + slope * hi_x,
                       color=INK, linetype="dashed", size=0.6)
            + _human_pt(ref_x, R["r"])
            + annotate("text", x=hi_x, y=ys.min(), label=f"Spearman ρ = {rho:.2f}", ha="right", va="bottom",
                       size=6.5, color=INK, family=FONT)
            + _scales() + labs(title=title, x=xlab, y="Item agreement (r)") + _theme())


def _setup_summary_layers(d: pd.DataFrame, y: str = "cost_pp"):
    """Panel (b): one point per setup (median gain and cost over its models) with interquartile error bars in both
    directions, over the individual models as faint small points (matches the boxplots in (a) and (c))."""
    from plotnine import aes, geom_point, geom_segment
    q = d.groupby("Setup", observed=True).agg(
        gain=("gain_pp", "median"), g25=("gain_pp", lambda v: v.quantile(.25)), g75=("gain_pp", lambda v: v.quantile(.75)),
        cost=(y, "median"), c25=(y, lambda v: v.quantile(.25)), c75=(y, lambda v: v.quantile(.75)),
    ).reset_index()
    return [geom_point(aes(shape="Setup", fill="Setup"), color="none", size=0.8, alpha=0.3),
            geom_segment(aes(x="g25", xend="g75", y="cost", yend="cost", color="Setup"), data=q, size=0.7),
            geom_segment(aes(x="gain", xend="gain", y="c25", yend="c75", color="Setup"), data=q, size=0.7),
            geom_point(aes("gain", "cost", shape="Setup", fill="Setup"), data=q, color=INK, size=2.0, stroke=0.4)]


def _panels(df: pd.DataFrame, letters: str = "abcde"):
    """The five panels: (a) overall accuracy, (b) condition level, (c) item level, (d) items vs accuracy,
    (e) items vs condition-level humanlikeness (1 - W1 of per-version score distributions; needs `w1_hl`)."""
    from plotnine import aes, geom_point, ggplot, labs
    d = _main_rows(df)
    R = _refs(df)
    est = d[np.isfinite(d.r)]
    L = iter(letters)
    pa = _strip(d, "acc_pct", R, "acc", f"({next(L)}) Overall accuracy", "Accuracy (%)", show_y=True)
    # (b) y = SayOnce - Distract (distractor effect vs a single presentation); appendix pairs keep SayThrice - Distract
    # human mark: a cross goes under the setup points (its arms show around a point on it), a hollow star on top
    human, setups = _star_b(R, hollow=True, y="od"), _setup_summary_layers(d, y="od_pp")
    pb = (ggplot(d, aes("gain_pp", "od_pp")) + _ref_layers_b(R, HUMAN_BAND, HUMAN_BAND_ALPHA, y="od")
          + ([human] + setups if HUMAN_MARK == "cross" else setups + [human])
          + _scales() + labs(title=f"({next(L)}) Condition level", **LAB_B) + _theme())
    pc = _strip(est, "r", R, "r", f"({next(L)}) Item level", "Correlation on item difficulty (r)",
                show_y=False)
    pd_ = _relation(est, "acc_pct", R, f"({next(L)}) Items vs overall accuracy", "Accuracy (%)", R["acc"],
                    x_band=(R["acc_lo"], R["acc_hi"]))
    pe = None
    if "cond_dist" in d.columns and np.isfinite(R["cd"]):
        pe = _relation(est, "cond_dist", R, f"({next(L)}) Items vs condition level",
                       "Distance from human gain & cost (Δ%)", R["cd"], x_band=(0, R["cd_hi"]))
    return (pa, pb, pc, pd_, pe), len(d) - len(est)


def plot_main(df: pd.DataFrame, out: Path, suffix: str = ""):
    """Main figure, one panel per level: (a) overall accuracy, (b) condition level, (c) item level."""
    from plotnine import theme
    (a, b, c, _, _), n_drop = _panels(df)
    fig = ((a | b | c) & theme(figure_size=(TWO_COL, 2.3), plot_margin_bottom=0.06)).draw()
    _legend(fig, list(SETUPS))
    _save(fig, out, "fig_main_levels" + suffix, tight=True)
    return n_drop


def plot_relations(df: pd.DataFrame, out: Path, suffix: str = ""):
    """Relations across configurations (plan §4): item agreement against accuracy and against condition-level
    humanlikeness. Descriptive Spearman rho per panel."""
    from plotnine import theme
    (_, _, _, d_, e), _ = _panels(df, letters="xyzab")
    fig = ((d_ | e) if e is not None else d_) & theme(figure_size=(TWO_COL, 2.6), plot_margin_bottom=0.1)
    fig = fig.draw()
    _legend(fig, list(SETUPS))
    _save(fig, out, "fig_relations" + suffix)


def plot_combined(df: pd.DataFrame, out: Path, suffix: str = ""):
    """Main + relations in one figure with one legend: top row levels (a-c), bottom row relations (d-e)."""
    from plotnine import theme
    (a, b, c, d_, e), _ = _panels(df)
    bottom = (d_ | e) if e is not None else d_
    # legend space only under the bottom row (a margin set with & applies to every panel)
    top = (a | b | c) & theme(plot_margin_bottom=0.01)
    bottom = bottom & theme(plot_margin_bottom=0.075, plot_margin_top=0.0)
    fig = ((top / bottom) & theme(figure_size=(TWO_COL, 3.95))).draw()
    _legend(fig, list(SETUPS), gap=0.03)
    _save(fig, out, "fig_levels_combined" + suffix)


def plot_pairs(df: pd.DataFrame, out: Path, name: str, key: str, frm: str, to: str, labels: tuple[str, str],
               setups: list[str]):
    """Appendix: one panel per setup; a segment per model from condition `frm` (hollow) to `to` (filled).
    Colour = model, shape = family. Rows: (a) accuracy x item agreement, (b) gain x cost."""
    from plotnine import aes, facet_wrap, geom_point, geom_segment, ggplot, labs, theme
    st = model_styles(df)
    d = _prep(df[(df.k.isna() | (df.k == 4)) & df.setup.isin(setups)])
    if key == "thinking":
        d = d[d.encode == "batch"]
    else:                                   # other comparisons at the main thinking mode
        d = d[d.thinking.isin(["on", "n/a"])]
    idx = ["model", "setup", "Setup"]
    A = d[d[key] == frm].set_index(idx)
    B = d[d[key] == to].set_index(idx)
    both = A.join(B, lsuffix="_0", rsuffix="_1", how="inner").reset_index()
    both = _as_style_cats(both, st)
    both["Setup"] = both.Setup.cat.remove_unused_categories()
    R = _refs(df)

    def panel(x, y, refs, title, lab, star):
        return (ggplot(both) + refs
                + geom_segment(aes(x=f"{x}_0", y=f"{y}_0", xend=f"{x}_1", yend=f"{y}_1", color="Model"),
                               size=0.35, alpha=0.75)
                + geom_point(aes(f"{x}_0", f"{y}_0", shape="Family", color="Model", fill="Model"), size=1.45,
                             stroke=0.45)
                + geom_point(aes(f"{x}_0", f"{y}_0", shape="Family"), color="white", fill="white", size=0.85,
                             stroke=0)
                + geom_point(aes(f"{x}_1", f"{y}_1", shape="Family", fill="Model"), color=INK, size=1.3,
                             stroke=0.35)
                + star + facet_wrap("Setup", nrow=1) + _model_scales(st) + labs(title=title, **lab) + _theme())

    a = panel("acc_pct", "r", _ref_layers_a(R), "(a)", LAB_A, _star_a(R))
    # (b) interference = SayOnce - Interfere (od), as in Figure 3b (decision 2026-10-12)
    b = panel("gain_pp", "od_pp", _ref_layers_b(R, y="od"), "(b)", LAB_B, _star_b(R, y="od"))
    n_models = both.model.nunique()
    n_cols = both.Setup.nunique()
    height = (4.0 if n_cols <= 2 else 3.6) + 0.16 * (-(-n_models // 6))
    leg = 0.027 * 4.9 / height
    used = leg * ((-(-n_models // 6)) + 1.1)
    # legend space under the bottom row only (a margin set with & applies to every panel)
    fig = (((a + theme(plot_margin_bottom=0.01)) / (b + theme(plot_margin_bottom=used + 0.02)))
           & theme(figure_size=(TWO_COL, height))).draw()
    _model_legend(fig, st, both.model.unique(), pair=labels, row_h=leg)
    _save(fig, out, name)
    return len(both)


def plot_sweeps(df: pd.DataFrame, out: Path):
    """Appendix: memory capacity k = 2..6 (batch) against the three levels, like the size figure. Rows: (a) overall
    accuracy, (b) condition level (distance from the human gain/cost point, pp), (c) item agreement (r); one panel
    per memory system; a line per model (in the thinking mode its sweep was run in); colour = model, shape =
    family; human value (dotted) and 95% range (shaded) per row."""
    from plotnine import (aes, annotate, facet_wrap, geom_hline, geom_line, geom_point, ggplot, labs,
                          scale_x_continuous, theme)
    st = model_styles(df)
    d = _prep(df[(df.encode == "batch") & df.setup.isin(MEMORY)])
    swept = d.groupby(["model", "thinking", "setup"]).k.nunique()
    keep = swept[swept > 1].index
    d = d.set_index(["model", "thinking", "setup"]).loc[keep].reset_index().sort_values("k")
    d = _as_style_cats(d, st)
    d["line"] = d.model.astype(str) + "|" + d.thinking.astype(str)
    R = _refs(df)
    rows = [("acc_pct", "(a) Overall accuracy", "Accuracy (%)", R["acc"], R["acc_lo"], R["acc_hi"]),
            ("cond_dist", "(b) Condition level", "Distance from human\ngain & cost (Δ%)", R["cd"], 0.0, R["cd_hi"]),
            ("r", "(c) Item agreement", "Item agreement (r)", R["r"], R["r_lo"], 1.0)]
    panels = []
    for y, title, ylab, ref, lo, hi in rows:
        e = d[np.isfinite(d[y])]
        panels.append(ggplot(e, aes("k", y))
                      + annotate("rect", xmin=-np.inf, xmax=np.inf, ymin=lo, ymax=hi, fill=INK, alpha=0.12)
                      + geom_hline(yintercept=ref, color=INK, linetype="dotted", size=0.5)
                      + geom_line(aes(group="line", color="Model"), size=0.4, alpha=0.85)
                      + geom_point(aes(shape="Family", fill="Model"), color=INK, size=1.1, stroke=0.25)
                      + facet_wrap("Setup", nrow=1) + _model_scales(st)
                      + scale_x_continuous(breaks=[2, 3, 4, 5, 6], limits=(1.7, 6.3), expand=(0, 0))
                      + labs(title=title, x=("Memory capacity k" if y == "r" else ""), y=ylab) + _theme())
    n_models = d.model.nunique()
    height = 5.6 + 0.16 * (-(-n_models // 6))
    leg = 0.027 * 4.9 / height
    used = leg * ((-(-n_models // 6)) + 1.1)
    fig = (((panels[0] + theme(plot_margin_bottom=0.005)) / (panels[1] + theme(plot_margin_bottom=0.005))
            / (panels[2] + theme(plot_margin_bottom=used + 0.015)))
           & theme(figure_size=(TWO_COL, height))).draw()
    _model_legend(fig, st, d.model.unique(), row_h=leg, star=False)
    _save(fig, out, "fig_appendix_sweeps")
    return n_models


def cmd_plot(args) -> int:
    import matplotlib
    matplotlib.rcParams["pdf.fonttype"] = 42
    _register_fonts(args.font_dir)
    df = pd.read_csv(OUT / "sim_levels.csv", keep_default_na=False, na_values=[""])
    for f in OUT.glob("fig_*"):
        f.unlink()
    n_drop = plot_main(df, OUT)
    plot_relations(df, OUT)
    n_stream = plot_pairs(df, OUT, "fig_appendix_streaming", "encode", "batch", "stream",
                          ("batch (whole passage)", "streaming (sentence by sentence)"), STREAMABLE)
    n_think = plot_pairs(df, OUT, "fig_appendix_thinking", "thinking", "off", "on",
                         ("thinking off", "thinking on"), list(SETUPS))
    n_sweep = plot_sweeps(df, OUT)
    print(f"main: {n_drop} not estimable in (a); streaming pairs {n_stream}; thinking pairs {n_think}; "
          f"sweep models {n_sweep}")
    print(f"-> {OUT}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("simulate")
    s.add_argument("--seed", type=int, default=20261011)
    s.add_argument("--n-splits", type=int, default=500)
    s.add_argument("--n-boot", type=int, default=500)
    s.add_argument("--n-inner", type=int, default=10)
    p = sub.add_parser("plot")
    p.add_argument("--font-dir", default=None, help="folder with Source Sans Pro .ttf files (paper font)")
    args = ap.parse_args(argv)
    return {"simulate": cmd_simulate, "plot": cmd_plot}[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
