# Listening QA — model analysis plan (NAACL short paper)

Drafted 2026-10-10. Tags as in `HUMAN_RESULTS_DECISIONS.md`: `[USER]` decided by Cara, `[TOOL]` measured from repo
data, `[RESEARCH]` from the 2026-10-10 literature review ("Model human comparison analysis plan" report),
`[PROPOSED]` recommended but not yet decided. Numbers marked ‡ are our own calculations or simulations, not published
values; recompute them on the final data. **Freeze the `[PROPOSED]` margins and rules before opening any n = 50 run.**

## 0. Structure and conventions

- [USER] The model analysis follows the same three levels as the human results: (1) overall accuracy, (2) condition
  level, (3) item level. At each level the human result supplies the pattern a model is compared with, and the human
  reliability supplies how close counts as close.
- [PROPOSED] One estimand for both populations: exact-match scoring; version mean = mean of four topic means; overall =
  mean of four version means; identical code for listeners and models.
- [PROPOSED] Uncertainty: one joint bootstrap (B = 10,000) that resamples whole listeners (stratified by the 24
  Latin-square groups) and model samples within each topic × version cell. Resampling whole listeners matters: it raises
  the human SE of overall accuracy from 0.98 to 1.31 pp‡. Item-level claims add a question resample.
- [USER] 2026-10-10: **the bar at every level is what two groups of listeners would show.** Split the listeners at
  random into two groups many times, compute the same statistic between the groups, and use its average with a
  confidence interval as the reference. This replaces the fixed ±5 pp and 0.9 margins proposed earlier (struck below).
- [PROPOSED] Two rules make the comparison fair:
  1. **Same group size.** Humans give ~50 listeners per cell, so the groups are halves (~25 per cell). The model enters
     as a third group of the same size: subsample 25 of its 50 samples per cell (repeat over subsamples). Never compare
     the model with all listeners against a half-vs-half reference — the model would face less noise and pass too easily.
  2. **Same comparison group, averaged.** In each random split, compute S(A, B) for human half A vs half B and S(M, B) for
     the model vs the same half B; d = S(M, B) − S(A, B). Average d over 2,000 splits × model subsamples. The CI of the
     average comes from a bootstrap over listeners (the splits reuse the same 201 people, so their spread alone
     understates uncertainty).
- [PROPOSED] Decision at every level: **average to average, not average to band.** "As close to listeners as another
  group of listeners" if the CI of d includes 0; "further from listeners than another group would be" if it excludes 0
  in the worse direction. Checking the model's average against the 95% band of single splits is rejected: it would pass
  a model that is consistently off by up to the band edge (e.g. 5 pp in accuracy, when two listener groups differ by
  1.9 pp on average). "As close as another group" means indistinguishable at this sample size, not equivalence.
- [PROPOSED] Inference uses only the sampled n = 50 runs (`MODEL_EXPANSION_DECISIONS.md`); temperature-0 and
  config-less runs are excluded; legacy n = 20 results are descriptive only. Every configuration is analysed at n = 50.

| Level | Human result (pattern · reliability) | Measured for each model | Bar: two groups of listeners (median; 95% of splits) | Verdicts |
|---|---|---|---|---|
| 1. Overall accuracy | 46.7% [44.1, 49.2] · random halves differ by ≤ 5.3 pp (95th pct) | \|model − listener-half accuracy\| (pp) | 1.9 pp; ≤ 5.3 pp | as close as another group · further (over-/under-remembers) |
| 2. Condition level | Restating +11.0 pp, distraction −5.2 pp, third mention +0.9 pp · same sign in 100% / 97% of splits | \|model effect − listener-half effect\|, per contrast; sign of the model's own effect | gain 2.8 pp (≤ 8.3); cost 3.1 pp (≤ 9.3); plateau 3.0 pp (≤ 9.0) | wrong direction · further than another group · as close as another group (only with the right direction) |
| 3a. Item difficulty | Questions range 15–85% · split-half 0.94 (SB 0.97) | Correlation with listener-half difficulty, 20 questions | 0.94; ≥ 0.90 | as close as another group · further |
| 3b. Item change across versions | All questions shift by the same amount · per-question changes don't replicate | Variation of the model's per-question shifts (τ), at half-group size | τ of a listener half (to compute) | uniform like listener groups · question-specific shifts listeners lack · can't tell |

Relationship among the three levels (§4) is analysed across configurations; it is not a fourth level.

## 1. Overall accuracy

**Human reference.** 46.7% [44.1, 49.2]; chance 6.25%; per-statement accuracy 82%. Random listener halves differ by a
median 1.9 pp, 95th percentile 5.3 pp.

**Measure.** [PROPOSED] S = |accuracy of group 1 − accuracy of group 2|. Bar: listener half vs listener half, median
1.9 pp (95% of splits ≤ 5.3 pp). Model: |model (25 per cell) − the same listener half|. Verdict by the paired average d
(§0). Report the signed gap too, so "over-" vs "under-remembers" is visible.

**Why this measure.** It is unbiased at any n, in the units readers use, and the most sensitive level test: at n = 50
it detects a 5-pp shift 96% of the time vs 58% for a Wasserstein band‡. A truly matched model passes TOST 85% of the
time at n = 50 (60% at n = 20)‡.

~~**Why ±5 pp.**~~ Superseded by the two-group bar. (For the record: the two-group 95% band, 5.3 pp, is close to the
±5 pp margin and to the preregistered ±0.2213 log-odds at 46.7%, +5.5/−5.4 pp‡, so the two approaches agree here.)

**Verdicts → claims.**
- As close as another group → "S's overall accuracy is as close to listeners' as another group of listeners would be
  (x% vs 46.7%)." Not "S is human-like" or "S matches".
- Further → "S over-/under-remembers: d pp further from listeners than another group would be [l, u]." 

**Secondary (appendix).** 1−W₁ of per-passage score distributions, judged against what a perfect simulator scores at the
same n (0.942 at n = 50, 5th pct 0.930‡), NOT the human split-half 0.92; reported split into level / profile / shape.
Spread: within-cell SD ratio of per-passage scores (perfect simulator 1.0; no-individual-differences binomial ≈ 0.82‡),
never against the listener-level SD (model samples are not persons).

**Retired.** "Model point estimate inside the human 95% CI" (ignores model noise; counts swing with the criterion).

## 2. Condition level

**Human reference.** Three contrasts, fixed in advance:
- Restatement gain G = mean(SayTwice, SayThrice) − SayOnce = +11.0 pp [6.9, 15.4]
- Distraction cost C = SayOnce − Distract = +5.2 pp [0.6, 9.9]
- Plateau P = SayThrice − SayTwice = +0.9 pp [−3.2, 5.3] (negative control)
Both G and C replicate across listener halves (same sign in 100% / 97% of 2,000 splits). Mechanism: restating raises
hits (64% → 73–75%); distraction raises false endorsements (10.9% → 14.4%).

**Measure.** [PROPOSED] For each contrast: (1) direction check on the model's own effect (same sign / null / reversed);
(2) S = |effect in group 1 − effect in group 2| in pp, compared with the two-group bar (gain 2.8 pp, 95% ≤ 8.3; cost
3.1 pp, ≤ 9.3; plateau 3.0 pp, ≤ 9.0) by the paired average d (§0); (3) the signed model − listener effect, so "smaller"
vs "larger" is visible. ~~Three-sided test at ±5 pp~~ superseded.

**Why "as close as another group" needs the direction check (and is never "matches").** Two groups of 25 listeners
per cell can disagree about the distraction cost by up to 9 pp, which is larger than the cost itself (5.2 pp). So a
model with no distraction effect at all could look as close to listeners as another group would. "As close as another
group" is therefore only stated when the model's own effect is in listeners' direction (its CI excludes 0); otherwise
the verdict is the direction verdict. This precision limit is itself a result worth stating.
**Earlier rationale (kept for the record).** Human SEs of the effects are 2.2–2.4 pp. Even a noiseless perfect simulator would pass
equivalence at ±5 pp only ~49% (G) / ~36% (C) of the time; at n = 50 essentially never (≤ 6%)‡. For distraction, any
workable margin is ≥ 75% of the effect itself, so "equivalent" could not distinguish a human-sized cost from none.
[PROPOSED] Declare in advance that condition-level equivalence is not claimed.

**Verdicts → claims.**
- Reversed → "S reverses listeners' [restating] effect" (holds on any scale).
- Same sign, further than another group → "in listeners' direction but smaller / larger than another group of
  listeners would show (+a vs +11.0 pp)."
- Same sign, as close as another group → "S's [restating] effect is as close to listeners' as another group of listeners
  would be." Not "S reproduces the effect".
- Null effect → "no detectable effect (x pp) vs +5.2 pp for listeners", whatever the two-group comparison says.
- Model keeps gaining from a third mention (P > 0 and Δ_P > 0) → "unlike listeners, S keeps gaining."
- SayOnce > 93% → "ceiling-precluded": S cannot show a listener-sized gain; no other reading.

**Why-check (option level).** [PROPOSED] For G and C, split the effect into change in hits and change in false
endorsements. "Same route" = gain via hits and cost via false endorsements, as in listeners. "Different route" =
e.g. "S reproduces the distraction cost by losing correct options, not by endorsing false ones as listeners do."
Legacy runs already suggest this for summaries/chosen propositions (cost 0.18–0.21, false-endorsement shift ≤ 0.01).

**Scale rule.** Percentage points are primary; every "smaller/larger than listeners" names its scale. Log-odds
versions only for systems with all cells within 5–95%. Model/human ratio reported for G only.

## 3. Item level

### 3a. Item difficulty — which questions are hard

**Human reference.** Question accuracy 15–85%. Target = 20 question effects (empirical logits, centred within each
topic × version, averaged over versions): split-half 0.94 (5th pct 0.90), Spearman–Brown 0.97 [TOOL].

**Measure.** [PROPOSED] S = Pearson correlation of the 20-question target between two groups. Bar: listener half vs
listener half, median 0.94 (95% of splits ≥ 0.90). Model: correlation of the model (25 per cell) with the same listener
half; verdict by the paired average d (§0), CIs also resampling questions within topic. The noise-corrected r* (with the
model's own reliability) is reported alongside as a size-free summary. ~~0.9 threshold on r*~~ superseded.

**Why this measure.** Comparing at the same group size puts the same noise on both sides, so no correction formula is
needed for the verdict. Centring stops condition effects from inflating it. Twenty
questions, not 80 cells, is the honest sample size, because human difficulty doesn't change with version.
The old bar (model ρ vs the human split-half 5th pct 0.76) is too lenient: a perfect simulator scores 0.81–0.88 there‡.

**Verdicts → claims.**
- Further → "S agrees with listeners about which questions are hard less than another group of listeners does
  (r = x vs 0.94)."
- As close as another group → "S's question-difficulty profile agrees with listeners' as well as another group of
  listeners does."
- Not estimable (model reliability < 0.5, e.g. near-ceiling prompted models) → "item difficulty not estimable for S";
  never "S fails at item level".

**Context numbers.** Equivalent listeners per cell; RMSE in logits vs its noise floor; partial r beyond two trivial
predictors (number of keyed options: listeners score 67/42/26% for 1/2/3 correct options; lexical overlap).

### 3b. Item change across versions — do questions shift together

**Human reference.** Rank order preserved across versions (ρ .78–.92); item × version variance estimated at 0; a
constant log-odds shift fits all 80 cells (deviance 56.3 on 57 df, p = .50); per-question gains/costs don't replicate.

**Measure.** [PROPOSED] τ = SD of question-specific shifts (logits) from the same aggregated-binomial GLMM fitted to
both populations: `cbind(k, n−k) ~ topic*version + (1|question) + (1|question:version)`. Bar: τ estimated in listener
halves (~25 per cell) across splits — its average and 95% band. Model: τ at 25 samples per cell, averaged over
subsamples. τ is a within-group statistic, so the comparison is model τ vs listener-half τ at the same size. [TOOL] To
compute.

**Why this measure.** The human per-question change is unreliable, so correlating model and human per-question gains
would score even a perfect simulator near 0. What humans DO show reliably is uniformity; τ tests that, and unlike I²
or V2 it does not depend on per-cell n.

**Verdicts → claims.**
- Model τ above the listener-half band → "S changes which questions are hard across versions; listener groups don't."
- Within → "Like listener groups of the same size, S shifts all questions by a common amount."
- Otherwise → can't tell. Never claim failure on item change from a correlation.

## 4. Relationship among the three levels

**Figures.** [PROPOSED] (i) accuracy gap (L1) × item r* (L3a) for every configuration, with the human accuracy band,
the 0.9 line, and lines joining each bottleneck sweep; (ii) restatement gain × distraction cost (L2) with the human
CI box and the two-listener-group band.

**Primary estimand.** [PROPOSED] Predicted r* at zero accuracy gap, from a meta-regression across configurations
(random effects for base model and family; SEs clustered by base model). Message supported if its upper CI < 0.9 AND
bottleneck size explains much of the variance in accuracy but little in r* (permutation test within sweeps).

**Companion.** Spearman correlation across configurations between accuracy gap and effect error, and between accuracy
gap and 1 − r* (Li & Ji style), with a bootstrap over base models. With ~30 configurations the CI is about ±0.37‡, so
the licensed claim is "excludes strong coupling" (upper bound < 0.5), not "ρ ≈ 0".

**Bottleneck size (the "dose").** [PROPOSED]
- Fix the grid now: k ∈ {2, 3, 4, 5, 6}; report every size.
- Calibrate on overall accuracy (all four versions), not SayOnce — SayOnce enters both effect contrasts.
- Two rows per base model × family in Table 1: R0 = nominal size (4 slots / 60 words / k = 4, no selection);
  R1 = size closest to human accuracy, chosen on one half of listeners and evaluated on the other (cross-fitted).
- "Accuracy is tunable" rests on sweeps crossing the listener level, not on a selected size passing the bar.

**Patterns → message.**
| Pattern | Claim |
|---|---|
| Sweeps cross the listener level; R1 as close as another group | Bottleneck size moves accuracy across the human level |
| At R1, ≥ 1 effect differs (Holm) and verdicts vary by family | Matching accuracy did not reliably produce listeners' condition effects |
| Every estimable configuration is further than another group at 3a | No simulator agreed with listeners about which questions are hard as well as another group of listeners does |
| At matched accuracy, item agreement stays below the two-group level; size drives accuracy not item agreement | Bottleneck size is a coarse knob: how much is remembered, not which questions are hard |
| Reversals (pre-registered): R1 rows match direction, route and plateau in ≥ 2 families; or ≥ 1 configuration reaches r* ≥ 0.9 on held-out selection; or r* rises with accuracy match | Message changes accordingly — state it |

## 5. Do not claim

1. Human-likeness from overall accuracy alone.
2. A match from any non-significant difference.
3. That any simulator reproduces condition effects.
4. "More human than humans" from beating a split-half statistic.
5. "N of M match" without naming the criterion, or counting sizes/ladder steps as independent models.
6. A hand-picked best run as representative.
7. Item-level failure for near-ceiling models ("not estimable").
8. Failure on item change from any correlation.
9. Person-level properties (spread across listeners, order effects) from independent model samples.
10. Mechanism ("forgets like listeners") from behavioural agreement; intrusions (the human claim was dropped).
11. "Smaller/larger effect" without naming the scale; κ as an alignment score.

## 6. Preregistered analysis

- [PROPOSED] Report the preregistered option-level GLMM + TOST (`analysis/PREREG.md`) unchanged in the appendix as the
  registered record, with a deviation table (post-data split fits; inputs that fail the 2026-10-10 sampling rules;
  TOST infeasibility). Rerun the amended specification once on the n = 50 Compactor runs after fixing the fruits
  foil labels; read it as the option-level companion to §2.
- [TOOL] Correct `analysis/FINDINGS.md`: the TOST at ±0.2213 needed SE < 0.135; median SE was 0.164, so "not an
  artifact of an unwinnable equivalence test" is wrong for equivalence (the 31 "different" verdicts stand).

## 7. Open decisions (need Cara)

- [USER] Bar = two groups of listeners (§0). ~~±5 pp margin; 0.9 item threshold~~ superseded.
- [PROPOSED] Average-to-average decision with matched group size and paired comparison group (§0).
- [PROPOSED] Spearman < 0.5 coupling bound (§4) — or drop it and rely on the meta-regression.
- [PROPOSED] Bottleneck grid k ∈ {2–6} with one k scaling all batch systems (expansion log marks this OPEN).
- [PROPOSED] Primary encode mode: streaming (closest to hearing a passage once) with batch as robustness, or the reverse.
- [PROPOSED] Whether to rerun the preregistered GLMM (§6) or report it as archived only.

## 8. Checklist

1. Freeze §7 as a dated amendment before opening n = 50 results.
2. Fix inputs: fruits foil labels (blind second coder); one item-ρ definition; reconcile item-change reliability (≈0 here vs ~0.17 in the fidelity README).
3. Inclusion pipeline: n = 50 sampled runs; flags for effectively-greedy runs, parse failures, slot-limit violations.
4. One shared human/model module: bootstrap, version means, G/C/P, hits/false endorsements, 20-question target and its reliability, τ_U, W₁ null.
5. Synthetic recovery gates: a perfect simulator resampled from human cells must get L1 match (~85%), r* ≈ 1, τ ≤ τ_U; four planted misfits (+5 pp accuracy, zero distraction cost, τ = 0.4, false endorsements 2%) must get their known verdicts.
6. Per run: Level 1, Level 2 (+ why-check), Level 3a, Level 3b.
7. Across runs: §4 figures, meta-regression, Spearman, dose variance shares, R0/R1 rows.
8. Appendix: secondary Level-1 measures, preregistered GLMM, specification curve over arbitrary choices (Pearson vs Spearman; margin 4/5/6 pp; batch vs stream).
9. Write results only from the claim wordings above.

**Recompute before quoting (‡):** model SEs at n = 50 (assume within-cell SD 22–27 pp); equivalence power figures;
W₁ perfect-simulator null; τ_U and its power; perfect-simulator lower bound of r*.
