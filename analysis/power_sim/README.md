# Power simulation: serial-position (primacy/recency) effects in listening-QA

Question: on the multi_v6 human data (N = 201), can we test primacy/recency of the *tested fact
within the passage*, and if not, how many participants (or what design change) would we need?

## Pipeline

Python steps run from the repository root, R steps from `analysis/power_sim/`. All inputs and outputs are in
`results/power_sim/` (`out/` below means that folder).

```bash
python -m analysis.power_sim.build_data   # option-level table + display orders + source-sentence position -> out/options.csv
cd analysis/power_sim
Rscript fit_real.R            # GLMM on existing data -> variance components, observed position effects
Rscript run_sims.R B          # counterbalanced fact order        (~20 min on 2 cores)
Rscript run_sims.R A          # current stimuli, more participants (~30 min)
Rscript run_sims.R C          # more passages, fixed order         (~15 min)
Rscript sim_D.R               # new counterbalanced passages w/ passage-level slopes (~40 min)
Rscript fit_interaction.R     # exploratory position x condition on existing data
cd ../.. && python -m analysis.power_sim.analyze   # out/power_summary.csv + out/power_mde.png
```

- `source_positions.yaml` — hand-coded map from each true option to the fact sentence it tests
  (control passage; the fact order is the same in all four versions). NOTA answers and options
  that need two sentences (QA04_o1, QF_V2_04_o1) are excluded.
- Position coding: `first` = fact sentence 1, `last` = final fact sentence (sentence 4 in
  astronomy/fabrics/martial arts; fruits has no singly tested last fact), `middle` = everything else.
- Simulation parameters (`sim_lib.R`, object `P`) are the fitted values from `fit_real.R`.
  Item (option) effects are redrawn every simulation, so the result is about facts in general, not these 28.
- MDE is computed from the empirical SD of the estimate across simulations (2.80 × SD), so it
  stays honest even if the fitted model's SEs are miscalibrated; `se_ratio` in the summary reports that calibration.

## Inputs taken from the existing data (`fit_real.R`, 2026-10-20)

Option-level GLMM on the 28 single-source true options (5,628 responses, 201 listeners):
`endorsed ~ pos + level + topic + q/opt/passage display position + (1|listener) + (1|listener:passage) + (1|sentence) + (1|option)`.

| Component | SD (logit) |
|---|---|
| listener | 0.63 |
| listener × passage | 0.36 |
| option (true statement) | 0.56 |
| fact sentence (beyond option) | 0.00 |
| by-option restatement slope / Distract slope (`fit_real.R` m3) | 0.18 / ≈0 |

Observed position effects (vs middle facts): first +0.00 (SE 0.26), last −0.25 (SE 0.31). Only 8 first, 15 middle
and 5 last options, and position is fixed per fact, so these are between-fact comparisons confounded with content.
Question and option display order *were* randomized per listener (option position: −0.11 logit per slot, z = −3.9).

Exploratory (`fit_interaction.R`, by-option random slopes for condition): the position profile differs by condition,
χ²(4) = 10.9, p = .03. In SayOnce last facts trend below middle (−0.61, p = .07); Restated and Interfere both close
the gap (last × Interfere +0.55, p = .02). Not preregistered, 5 last-position options in 3 topics; treat as a lead.

## Results (`out/power_summary.csv`, `out/power_mde.png`)

Smallest detectable effect, 80% power, α = .05, in percentage points of hit rate around the 68% baseline:

| Design | N | Primacy | Recency | Recency × Interfere |
|---|---|---|---|---|
| A: current 4 passages, fixed order | 200 | 12.5 | 15.3 | 11.4 |
| | 800 | 12.4 | 14.9 | 7.0 |
| | 3200 | 12.9 | 15.7 | 4.6 |
| C: 8 passages, fixed order (hear 4) | 800 | 9.6 | 9.9 | 5.9 |
| C: 16 passages, fixed order (hear 4) | 800 | 7.6 | 8.4 | 5.7 |
| B: current 4 passages, order counterbalanced | 200 | 5.4 | 5.3 | 9.4 |
| | 800 | 3.4 | 3.4 | 5.1 |
| D: 8 new passages × 6 facts, counterbalanced | 200 / 400 / 800 | 5.6 / 4.9 / 3.8 | 4.9 / 4.4 / 4.0 | – |
| D: 12 new passages × 6 facts, counterbalanced | 200 / 400 / 800 | 4.9 / 4.5 / 3.5 | 5.2 / 4.0 / 3.3 | – |

Takeaways

1. With fixed fact order, primacy/recency are limited by the number of facts, not listeners: the MDE is flat
   from N = 200 to 3200. More fixed-order passages help only slowly (√ of the number of facts).
2. Counterbalancing fact order makes position a within-fact contrast; that, not N, is what makes ~5 pp detectable.
3. Position × condition interactions compare each fact with itself across conditions, so they do scale with N.
   At large N the analysis model must include by-option condition slopes: in design A at N = 3200 the model that
   omits them under-estimates the SE by about a third (`se_ratio` 0.65).
4. **Design B is not a generalisable finding.** It has no passage-to-passage variation in the position effect
   and only 4 passages. It answers "is there a position effect in *these* passages" (a good, cheap way to get an
   unconfounded effect-size estimate). Design D includes passage-level slopes (assumed SD 0.15 logit, no
   estimate available) and is the design for a claim about passages in general.
5. Design D at a 5 pp effect: power ≈ .74–.85 at N = 200, .85–.96 at N = 400, ≥ .96 at N = 800. "Same sign in both
   random halves of listeners" holds with probability ≥ .98 at N = 400. "Significant in both halves" needs
   ≈ 90% power at N/2, i.e. N ≈ 800 with 12 passages (≈ .75–.85 probability) or more with 8.

## Assumptions and caveats

- Effect sizes in the simulation: 0.5 logit for A–C, 0.25 logit (≈ 5 pp) for D. MDEs come from the empirical
  SD, which barely depends on the true effect at these sizes.
- The 5 pp bar is a convention anchored on the smallest headline effect in the paper (SayOnce − Interfere = 5.2 pp),
  not on published estimates; no unconfounded estimate of within-passage sentence position effects for short
  spoken passages tested by recognition was found (closest: Freedle & Kostin 1999, TOEFL minitalks, observational).
- Simulation of D uses simple cyclic rotations; real stimuli should use a balanced (Williams) Latin square, ideally
  with fact sentences synthesised as separate clips so each fact's audio is identical across orders.
- Fits use `nAGQ = 0` for speed; fixed effects show ≈ 5% attenuation, SE calibration is reported per cell.
