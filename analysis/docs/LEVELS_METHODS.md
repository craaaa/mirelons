# Listening QA — model vs listeners at three levels (scripts)

Implements the per-configuration comparisons of `application/listening_qa/MODEL_ANALYSIS_PLAN.md` (drafted
2026-10-10; untracked in the main checkout at the time of writing): Level 1 overall accuracy, Level 2 condition
contrasts (+ option-level why-check), Level 3a item difficulty, Level 3b item change across versions. The bar at
every level is two groups of listeners (plan §0).

**Status (2026-10-11): §7 frozen** (`application/listening_qa/MODEL_ANALYSIS_AMENDMENT_2026-10-11.md`; all
recommendations accepted). Scripts follow the amendment and are validated on listener data and synthetic
simulators only. **No n = 50 expansion run has been scored yet.** `run` still requires `--plan-frozen`, so that
opening the results is a deliberate step.

| File | What |
|---|---|
| `application/listening_qa/levels_core.py` | Shared listener/model module: loaders, count tensors, estimands, split engine, bootstrap, τ |
| `application/listening_qa/levels_analysis.py` | CLI: `check`, `qc`, `gates`, `run` |
| `application/listening_qa/tests/test_levels.py` | Unit tests (15) incl. a one-seed planted-misfit test |
| `levels_qc.csv` | Inclusion checks for every committed expansion run (no accuracy-derived columns) |
| `gates_listener_bar.csv`, `gates_record_bar.csv` | Synthetic recovery gate results (40 reps each) |

```bash
# deps: numpy, pandas, pyyaml, scipy (e.g. uv run --no-project --with numpy --with pandas --with pyyaml --with scipy)
python -m application.listening_qa.levels_analysis check            # listener numbers vs the decision logs
python -m application.listening_qa.levels_analysis qc [--runs-root runs/expansion]
python -m application.listening_qa.levels_analysis gates --reps 40   # synthetic recovery gates (checklist 5)
python -m application.listening_qa.levels_analysis run --plan-frozen [--bar listener|record] [--only <substr> ...] [--include-flagged]
```

`run` writes `levels.csv` (one row per model × profile × task × condition) and
`levels_human_reference.json`. At the plan's B = 10,000 × 20 inner splits one configuration takes ~18 s (listener bar) or ~30 s (record
bar): about 80 min or 2.3 h for the 271 committed configurations.

## What each level computes

Both populations go through the same code: counts `K[topic, version, question]`, `N[topic, version]` and
option endorsements `E[..., option]`, built from per-unit weights (a listener or one model sample).

| Level | Statistic S between two groups | Worse direction | Model-only extras |
|---|---|---|---|
| 1 | \|accuracy(X) − accuracy(B)\| | larger | signed gap → over-/under-remembers |
| 2 | \|effect(X) − effect(B)\| for gain, cost, plateau | larger | the model's own effect and its direction (full n, bootstrap CI); headroom rule (gain ceiling-precluded if 1 − SayOnce < listener gain; plateau if 1 − SayTwice < listener plateau upper CI; cost floor-precluded if SayOnce < listener cost); Holm over gain and cost (plateau unadjusted, own "keeps gaining" rule); why-check splits gain and cost into Δhits and Δfalse endorsements |
| 3a | Pearson r of the 20-question target (centred empirical logits, averaged over versions) | lower | full-sample r, model split-half reliability (Spearman-Brown), r\* (descriptive); "not estimable" when model reliability < 0.5 |
| 3b | τ = SD of question × version effects, within group (X vs A) | larger | "question-specific" if d's CI excludes 0 upward; "uniform" if the model's τ upper CI < 0.4; else "can't tell" |

Split engine (default `--bar record`, amendment item 7): each topic's listener responses are halved
independently within each of the 24 Latin-square groups (A, B); `--bar listener` halves whole listeners
(the plan's original bar, for the appendix). The model is subsampled
without replacement in each cell to |A ∩ cell|; d = S(M, B) − S(A, B) (3b: τ(M) − τ(A)). Point = mean d over
2,000 splits. CI = percentiles over B bootstrap replicates of the mean d over 20 splits; each replicate
resamples listeners within Latin-square group and model samples within cell, and that resample is shared by
its 20 splits; Level 3a also resamples questions within topic. The verdict is "further" only when the CI
excludes 0 in the worse direction, so a CI that excludes 0 in the better direction still reads "as close",
never "closer" (plan §5.4).

## `check`: listener numbers reproduced

All 21 documented values reproduce within tolerance: accuracy 46.71%; version means .4249/.5308/.5400/.3726;
G +11.05, C +5.23, P +0.92 pp; hits 63.5 → 72.9/74.9% (documented 64 → 73–75); false endorsements 11.1 → 13.9%
(documented 10.9 → 14.4; different averaging, see below); gain and cost sign replication 100% / 97.7%; item
split-half .944 (5th pct .901). The half-to-half gaps come out a little smaller than documented (accuracy
median 1.7 pp, 95th pct 4.9, vs 1.9 / 5.3), because the halves here are stratified by Latin-square group; the
documented ones were not. τ on the full listener data: moment estimator 0.09, Laplace GLMM 0.00 (documented
item × version variance: 0).

## Synthetic recovery gates (checklist 5)

Simulators are built from the listeners. The reference is all 201 listeners.

- **Record-based kinds** (perfect, +5 pp, zero cost, FE 2%) draw 50 samples per cell from a *bootstrap
  pseudo-population* of that cell's listeners. The extra resample gives the simulator the population sampling
  error a real model has relative to these 201 people. Drawing straight from the listener records would let the
  simulator share B's sample, so it would pass too easily.
- **Level 3b kinds** (perfect-uniform, τ = 0.4) draw from the uniform-shift fit to the listeners, plus
  N(0, 0.4) logit noise for the τ gate. The pseudo-population itself adds item × version noise.

40 reps per kind, B = 1,000 × 20 inner splits, 1,000 point splits (`gates_listener_bar.csv`,
`gates_record_bar.csv`). Pass rate = share of reps with the expected verdict.

| Simulator | Expected verdict | Listener bar (plan) | Record bar |
|---|---|---|---|
| perfect | L1 as close | 1.00 | 1.00 |
| perfect | 3a as close | 0.95 | 0.95 |
| perfect | gain as close | 0.97 | 0.97 |
| perfect | cost not "further" | 1.00 | 1.00 |
| perfect-uniform | 3b uniform (avg / band) | 1.00 / 1.00 | 1.00 / 1.00 |
| +5 pp accuracy | L1 over-remembers | **0.62** | **0.82** |
| zero distraction cost | no detectable effect | 0.95 | 0.95 |
| τ = 0.4 | 3b question-specific (avg / band) | 0.97 / 0.97 | 0.97 / 0.97 |
| false endorsements 2% | cost not via false endorsements | 0.95 | 0.95 |

Calibration (mean point d of the perfect simulator; ≈ 0 when the bar is fair):
listener bar L1 −0.53 pp (SD 0.49), gain +0.33, cost +0.33, plateau +0.55; record bar L1 −0.08, gain +0.09,
cost +0.06, plateau +0.01. Item r: ≈ 0 with both bars.

**Under the frozen rules** (record bar, 3b with "can't tell", Holm over gain and cost, headroom rule; 40 reps,
`gates_frozen_rules.csv`): perfect L1 1.00, 3a 0.95, gain 0.97, cost not "further" 1.00; +5 pp caught 0.82; zero
cost 0.95; τ = 0.4 flagged 0.97; FE 2% route 0.95. The uniform simulator (true τ = 0) reads "uniform" in only
12/40 reps and "can't tell" in 28/40 (never "question-specific"): at n = 50 Level 3b can detect question-specific
shifts but rarely confirm uniformity, so "can't tell" will be the common 3b verdict.

**With the design-pair contrasts** (amendment item 12: gain = SayTwice − SayOnce, cost = SayThrice − Distract;
`gates_design_pairs.csv`, 40 reps): perfect L1 1.00, 3a 0.95, gain 0.93, cost 1.00 ("as close" in 40/40); +5 pp
0.82; zero cost 0.95; τ = 0.4 0.97; FE 2% route 1.00; uniform τ "uniform" 12/40, else "can't tell". Perfect
simulator mean d ≈ 0 at every level. The length-matched cost (+16.7 pp) removes the earlier power problem: a
perfect simulator's cost no longer reads "no detectable effect". The numbers above this paragraph used the old
contrasts.

Figure prototypes on simulated configurations (`prototype/`, `levels_figure_prototypes.py`) show the Level 2
power limit concretely: a system with a 14.5 pp distraction cost (2.8× listeners' 5.2 pp) still reads "as
close" (d = +5.0 pp, CI [−1.0, +12.3]), because two half-size listener groups can differ by up to ~10 pp on cost.

The perfect simulator's own distraction cost (5 pp at n = 50) has a CI that includes 0 in 21/40 reps, so its
cost verdict reads "no detectable effect" about half the time with either bar. This is the power limit the plan
anticipates (§2).

## Implementation choices not fixed by the plan

1. Halves are stratified by Latin-square group. The model is matched per cell to |A ∩ cell| (≈19–28), not a
   flat 25.
2. In a bootstrap replicate the resampled draws are the units that get halved, so a listener drawn twice can
   land in both halves. Keeping copies together roughly doubles the half-to-half variance and biased d
   downward (found and fixed during validation).
3. Hits and false endorsements leave out "None of the above". With it left out, the documented hit rates
   reproduce; false endorsement then reads 11.1 → 13.9% (topic-averaged) against the documented 10.9 → 14.4.
4. Unparsed questions count as wrong with no option endorsed.
5. τ uses a moment estimator inside the split/bootstrap loops: double-centred empirical logits minus their
   expected binomial variance. A Laplace-approximation GLMM (`glmm_tau_laplace`, lme4's nAGQ = 0 scheme; lme4
   is not installed locally) cross-checks it on full data. On simulated data the moment estimator runs about
   0.05–0.15 higher than the GLMM (τ = 0.4 truth: 0.27–0.51 vs 0.18–0.45; uniform truth: 0–0.21 vs 0–0.06). Both
   give 0 to 0.09 on listeners.
6. The question resample applies only to Level 3a.
7. Effects use percentage points on the plan's estimand (version mean = mean of topic means).
8. Effective sampling settings come from `config_snapshot.json → profile.sampling`. The top-level `temperature`
   in the snapshot is a CLI default (0.0 even for sampled runs).

## QC (`levels_qc.csv`)

The QC records n per cell, parse rate, truncation, empty responses, identical-answer share, zero-write share and
slot overflow (Compactor), memory over budget, and summary cut/fallback shares (summarizer). Exclusion applies
only to a missing config snapshot, temperature 0, or n < 50 in any cell. Every other flag is informational:
`parse_failures` (> 2% unparsed), `low_answer_variability` (all samples identical in ≥ 75% of cells; at sampled
temperatures this means peaked or ceiling answers, not greedy decoding), `zero_write` (> 10%),
`summary_cut_heavy` (> 10% of trials cut), `memory_over_limit`. On the 184 committed runs, all 271
configurations pass inclusion; no memory-limit violations were found.

## Decisions (frozen 2026-10-11)

All in `application/listening_qa/MODEL_ANALYSIS_AMENDMENT_2026-10-11.md`. The ones implemented here:

- **Bar = record halves** (item 7). A listener contributes one record per topic, each at a different version,
  so listener halves carry person-level correlation that independent model samples lack. Measured on the
  listeners, record halves within (group, topic) change the half-to-half gap from 1.74 to 1.30 pp (accuracy),
  2.93 to 3.35 (gain), 3.14 to 3.72 (cost) and 3.10 to 3.75 (plateau); item r is unchanged. With the listener
  bar, a perfect simulator sits 0.5 pp *closer* than a listener group at Level 1 (lenient: +5 pp detected 62% vs
  82%) and slightly further at Level 2. The record bar is calibrated (mean d ≈ 0) and still resamples whole
  listeners for the CI. The listener bar stays available (`--bar listener`) for the appendix.
- Level 3b average to average with a "can't tell" verdict (item 8); band reading dropped.
- Holm over gain and cost only (item 9).
- Headroom rule replaces the 93% ceiling (item 10).
- Not code here, but binding for the next scripts: §4 uses the Level 3a d, not r* vs 0.9 (item 11); Spearman
  descriptive only (item 3); batch is the primary encode mode (item 5); capacity grid k = 2–6 with the k = 1
  add-on rule (item 4); preregistered GLMM reported as archived (item 6).

Known limit, not a decision: a perfect simulator at n = 50 shows "no detectable effect" for the distraction
cost in about half the gate reps, because its own CI cannot exclude 0 for a 5-pp effect (plan §2 anticipates
this). Cost verdicts must be worded accordingly.

## Not built yet

- §4 relationship across configurations (figures, meta-regression, Spearman coupling, R0/R1 cross-fitting):
  waits for the capacity-sweep runs.
- Level 1 secondary measures (1 − W₁ against the perfect-simulator null; within-cell SD ratio).
- Level 3a context numbers (equivalent listeners per cell, RMSE vs noise floor, partial r beyond number of keyed
  options / lexical overlap).
- §6: appendix table of the registered results + deviation table (decided: archived, no rerun).
