# MODEL_ANALYSIS_PLAN.md §7 — amendment 2026-10-11 (§7 frozen)

Amends §7 ("Open decisions") of `application/listening_qa/MODEL_ANALYSIS_PLAN.md` (untracked in the main
checkout when this was written; merge this text into §7 there). Tags as in the plan.

[USER] 2026-10-11T02:22Z: all recommendations below accepted ("Recommended is fine for everything"). Decided
before any n = 50 run was scored. Implementation and gate evidence: `application/comparisons/levels/README.md`.

1. Bar = two groups of listeners (already [USER]).
2. Decision rule = average to average (§0), model subsampled per cell to the size of half A, compared with the
   same half B. "As close" = indistinguishable at this sample size, never "equivalent" or "closer".
3. Spearman across configurations (§4) is descriptive only (point + CI, bootstrap over base models). The 0.5
   bound is dropped; the meta-regression carries the §4 claim.
4. Capacity grid k ∈ {2, 3, 4, 5, 6}, one k scaling all four batch systems (Compactor k slots × 15 words, tool
   cap k + 2; sum-batch 15k words; prop-batch k; prop-dropout keep k of 3k). Pre-authorized add-on: k = 1 for a
   model × system whose k = 2 run is still above listener accuracy (46.7%), so the sweep can cross the listener
   level. This is the only data-dependent extension allowed.
5. Primary encode mode = **batch**; streaming is the robustness/realism check. Reason: the capacity sweep is
   batch-only, every model has batch, streaming has more parse failures and a summarizer primacy artefact.
6. Preregistered GLMM (§6): report the registered results unchanged in the appendix with a deviation table
   (plus the `FINDINGS.md` TOST correction). Rerun the amended spec only if the fruits foil relabelling happens
   for other reasons.
7. **The bar uses record halves**: each topic's listener responses are halved independently within Latin-square
   group (the CI still resamples whole listeners). Reason: listener halves carry person-level correlation that
   independent model samples lack. Measured half-to-half gaps go 1.74 → 1.30 pp (accuracy), 2.93 → 3.35 (gain),
   3.14 → 3.72 (cost), 3.10 → 3.75 (plateau). With record halves a perfect simulator has mean d ≈ 0 at every
   level; with listener halves it is −0.53 pp at Level 1 (lenient; +5 pp caught 62% vs 82%). Listener-half
   numbers go to the appendix. Bar values quoted in §0–§3 of the plan were computed with listener halves and
   will be restated with record halves.
8. Level 3b: average to average, d = τ(model) − τ(listener half). Verdicts: "question-specific shifts" if the CI
   of d excludes 0 upward; "uniform like listener groups" if the model's τ upper CI is below 0.4 (the planted
   misfit size of checklist 5); otherwise "can't tell". The band reading is dropped.
9. Holm adjustment over gain and cost only. Plateau is the negative control with its own rule ("keeps gaining"
   needs both its own effect and d to exclude 0), unadjusted.
10. A headroom rule replaces the 93% ceiling: an effect is precluded when the model has no room for a
    listener-sized effect. Gain: ceiling-precluded if 1 − SayOnce < listener gain (+11.0 pp, i.e. SayOnce > 89%).
    Plateau: ceiling-precluded if 1 − SayTwice < upper CI of the listener plateau. Cost: floor-precluded if
    SayOnce < listener cost (5.2 pp).
11. §4 uses the Level 3a two-group d (not r* against 0.9) in the figure and in the primary-estimand and reversal
    rules; r* is reported descriptively with no threshold line.

## Addendum (later on 2026-10-11)

12. [USER] Condition contrasts follow the design pairs. The passages were built to compare SayOnce with
    SayTwice, and SayThrice with Distract; SayThrice − Distract also keeps passage length constant (the third
    mention is replaced by the competing entity). Supersedes plan §2's contrasts:
    - gain G = SayTwice − SayOnce (listeners +10.6 pp; previously mean(SayTwice, SayThrice) − SayOnce, +11.0);
    - cost C = SayThrice − Distract (listeners +16.7 pp; previously SayOnce − Distract, +5.2);
    - plateau P = SayThrice − SayTwice (unchanged, +0.9 pp), kept as the negative control bridging the pairs.
    Follow-ons: the why-check measures the cost route against SayThrice; the headroom floor for cost is
    SayThrice < listener cost (16.7 pp). The cost now replicates across listener halves in 100% of splits
    (97.7% for the old definition). The paper's human-table "+.17" is this cost.

## Addendum (2026-10-15)

13. [USER] The interference effect is cost C = SayOnce − Interfere (listeners +5.2 pp [1.0, 9.5]), superseding
    item 12's SayThrice − Distract (+16.7 pp). The Distract version is renamed Interfere. Gain G = SayTwice −
    SayOnce and plateau P = SayThrice − SayTwice are unchanged. Follow-ons: the why-check measures the cost route
    against SayOnce (hits lost and false endorsements gained under Interfere); the headroom floor for cost is
    SayOnce < listener cost (5.2 pp), as in item 10; the zero-cost recovery gate copies SayOnce into Interfere.
    The cost replicates in sign across listener halves in 97.7% of splits. The paper's human-table "+.17" (item
    12) becomes +.05. Figure 3b already plotted SayOnce − Interfere and is unchanged.
    - Rescoring: the Level 2 columns of all 648 configurations in `levels.csv` were recomputed with
      `levels_rescore_l2.py`, which replays `levels_core.compare()` draw for draw (same seed, splits, bootstrap
      resamples) but computes only version means. With item 12's contrasts it reproduces the stored cost, gain and
      plateau columns to within 1e-16 (7 configurations: prompted, Compactor batch and stream, summary,
      CBUS + Dropout, thinking on, pure arm), and in the rescore the replayed gain and plateau columns equal the
      stored ones exactly for all 648 configurations. 23 columns replaced (all `L2_cost_*`, the cost
      why-check columns, and `L2_gain_p_holm`, since Holm runs over gain and cost); every other column is
      identical, and the Figure 3 best-case selection is unchanged. `levels_human_reference.json` regenerated.
    - Gates (40 replications, n = 50, record halves): perfect simulator never "further" at cost (1.00); planted
      zero cost "no detectable effect" 0.95; 2% false endorsements not routed through false endorsements 0.95.
    - Power: at n = 50 per cell a perfect simulator gets "as close" in 19/40 replications and "no detectable
      effect" in 21/40 (item 12's 16.7 pp cost: 40/40 "as close"). For this cost, "no detectable effect" is
      inconclusive, not absence of interference.
    - Main arm (578 configurations): as close 230, same direction but larger 173, no detectable effect 99,
      reverses 65 (57 of them prompted models at about 98% accuracy, a median 2.7 pp more accurate under
      Interfere), floor-precluded 11.
