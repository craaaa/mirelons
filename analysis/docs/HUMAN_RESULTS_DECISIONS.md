# Listening QA human results (NAACL short paper) — decisions log

Decisions for writing up the human listener results (multi_v6, n = 201), started 2026-10-10. Provenance tags as in
`MODEL_EXPANSION_DECISIONS.md`: `[USER]` decided by the user, `[TOOL]` measured from repo data, `[RESEARCH]` from the
2026-10-10 literature review ("Statistics in human eval dataset papers"), `[PROPOSED]` recommended but not yet decided.
Superseded decisions are struck, not deleted. Analysis scripts currently live only in the session bundle
`listening_qa_human_stats.zip` (not yet in the repo; see §9).

## 1. Scope and framing

- [USER] The human results must (a) show reliability between human participants and (b) illustrate specific patterns
  of change between passage versions, at three levels: overall accuracy, condition (version) level, item level.
- [USER] Never write into the Overleaf folder; paper text is supplied as paste-ready snippets.
- [USER] Build a 3-panel plotnine figure (one panel per level) and draft §2.3 text.

## 2. Data and scoring

- [TOOL] Sample: 201 listeners (241 finished with a condition; 40 excluded for failing ≥1 of 4 attention checks;
  32 failed one, 8 failed two). Option-level table rebuilt with `analysis/py/01_ingest.py`; reconciles 1:1 with
  `longdata_strict` (4,020 question responses, 0 mismatches). Independent re-computation matched all headline numbers.
- [TOOL] Edge case: dedupe-by-longest-duration runs before the Finished filter, so pt-0538 (longest row unfinished,
  a shorter finished row passes all checks) is dropped. Deduping among finished rows gives N = 202.
  [PROPOSED] Keep 201 (matches longdata_strict and every existing analysis); footnote the rule.
- [TOOL] Primary score = exact match per question (chance 1/16). Version means = mean of the four topic means.
  CIs = 95% percentile bootstrap over participants (B = 4000). Split-half statistics = 2000 random splits of listeners.
- [TOOL] Condition names: control = SayOnce, repeat_short = SayTwice, repeat_long = SayThrice, distractor = Distract.

## 3. Level 1 — overall accuracy

- [TOOL] Accuracy 46.7% [44.1, 49.2]; per-statement accuracy 82%; listeners range 10–95% (SD 19 pp).
- [TOOL] Reliability: random halves differ by a median 1.9 pp (95th pct 5.3); split-half 1−W₁ of per-passage score
  distributions = 0.92 (5th pct 0.90). Individual ability across passages: split-half r = .40 (Spearman–Brown .57).
- [PROPOSED] Report the between-listener SD as a reference for variance compression in simulators.

## 4. Level 2 — condition (version) effects

- [TOOL] Model: `correct ~ version + topic (sum-coded) + position + (1|participant) + (1|question)`, lme4 binomial.
  SayTwice−SayOnce +10.6 pp [6.2, 15.1], OR 1.78 [1.46, 2.18]; SayThrice−SayTwice +0.9 pp [−3.2, 5.3], OR 1.05, p = .62;
  SayOnce−Distract +5.2 pp [0.6, 9.9], OR 1.31 [1.07, 1.61], p = .010; SayThrice−Distract +16.7 pp, OR 2.46.
  Version × topic χ²(9) = 4.6, p = .87. Order effect χ²(3) = 11.8, p = .008 (first passage lowest; counterbalanced).
- [TOOL] Reliability: both halves show the restatement gain in 100% of splits, the distractor cost in 97%, and the full
  order (SayTwice/SayThrice > SayOnce > Distract) in 97%. Median half-to-half gap 2.8 pp (gain), 3.1 pp (cost).
- [TOOL] Mechanism: restating raises hits on true options (64% → 73–75%); distraction raises false endorsements
  (10.9% → 14.4%, OR 1.35, p < .001); the hit drop under Distract is not reliable (p = .07).
- [PROPOSED] Score models per contrast (signed and absolute error in pp, inside/outside human CI), not by a correlation
  across 2–3 contrasts. [RESEARCH] No precedent found for split-half replication of condition effects.

## 5. Level 3 — item level

- [TOOL] Item-difficulty reliability (split-half Spearman): 0.79 over 80 question×version cells (Spearman–Brown 0.88);
  0.82 centred within passage (SB 0.90; 5th pct 0.76); 0.94 over the 20 questions pooled (SB 0.97).
- [PROPOSED] One definition everywhere: headline = within-passage centred, uncorrected 0.82. The draft table's 0.88†
  is the SB-corrected *uncentred* value and must be replaced or relabelled.
- [TOOL] Change pattern = uniform shift: item ranks stable across versions (ρ .78–.92); question explains 78% of
  80-cell variance, version 13%; item×version GLMM variance = 0 (LRT p ≈ 1); per-item gain/cost split-half ρ ≈ 0.
- [PROPOSED] Do not use per-item change in difficulty as a simulator target; present its unreliability as a property
  of the human target and test models on whether they reproduce the uniform shift. [RESEARCH] Only precedent: SAP
  benchmark (Huang et al. 2024, JML), for reading times.
- [TOOL] Exploratory exception: the 3 "None of the above" questions do not gain from restating and lose more under
  Distract (version × NOTA χ²(3) = 10.3, p = .017; QFB04 does gain). [PROPOSED] One hedged clause or appendix only.

## 6. Errors and response patterns

- [TOOL] Under-selection: 1.38 options chosen vs 1.65 in the key; 65% of answers pick exactly one. Of errors: 46%
  omission only, 5% commission only, 48% both. Accuracy 67/42/26% for 1/2/3 correct options.
- [TOOL] 28.6% of responses include ≥1 false option (25.6% excluding NOTA); per-option false endorsement 11.1%.
  "None of the above" chosen on 3.6% of questions where wrong, 36% where right.
- [TOOL] Lure endorsement tracks word overlap with the passage (ρ = .42 over 50 false options; GLMM β = .49/SD).
- [TOOL] ~~Distraction produces specific intrusions from the competing entity~~ — not supported: against a SayOnce
  baseline the foil-match × Distract interaction is p = .94 (p = .04 only when SayTwice/SayThrice are in the baseline).
  Foil-match coding is post hoc and needs a blind second coder. [PROPOSED] Drop the intrusion claim.

## 7. Corrections to the draft (main.tex as of 2026-10-10)

- [TOOL] "Endorsed a false candidate in 48% of questions" → 28.6% (48% = share of errors with both a miss and a false pick).
- [TOOL] "About 50%" → 46.7% [44.1, 49.2].
- [TOOL] Abstract ρ 0.82 vs table 0.88† use different definitions (§5).
- [TOOL] "All false candidate answers paired the tested entity with a value not mentioned in a passage" is false:
  ≥8/50 false options state a property of the competing entity. Fruits question notes and `analysis/stimuli/option_labels.yaml`
  describe an older foil ("Thornweld"), so the prereg `false_interference` labels for fruits do not match the heard passage.
- [TOOL] SayThrice third sentences often add new information rather than restating; "restated in different words" is
  inaccurate for SayThrice.
- [TOOL] Confirmed as written: 241/40/201, 38–56 per cell, 13.8 min median, chance 1/16, Table 1 word counts and
  audio lengths, human table row (.42/.53/.54/.37, +.17, 1−W₁ .92, foils .11, NOTA .04).

## 8. Preregistration status

- [PROPOSED] Label all human analyses above as descriptive / not preregistered. Report the preregistered option-level
  GLMM with TOST (`analysis/PREREG.md`, tag `prereg-v1`) and its deviations (`analysis/DEVIATIONS.md`) in the appendix.

## 9. Figure and open items

- [USER] Figure approved in principle (2026-10-10): three panels (overall + versions with one dot per question;
  split-half item reliability coloured by version, no topic; SayOnce vs other versions with fitted uniform-shift
  curves), larger text, repo paper style (`application/paper_style.py` on `exp/listening-qa-fidelity`).
- [TOOL] Palette check on CONDITION_COLOR: SayOnce #94a3b8 fails the chroma floor (reads grey — intended as the
  neutral baseline) and three colours are below 3:1 contrast on the panel → every version also gets its own marker
  shape (secondary encoding), per the paper-style rule that colour is never the only cue.
- [PROPOSED] Open: which branch gets the analysis scripts and this log (currently untracked on
  `exp/listening-qa-third-person-prediction`); blind second coder for foil-match labels; state which noise ceiling
  (half-vs-half ~0.8 vs noiseless ~0.94) model item correlations are judged against.
- [TOOL] Figure built 2026-10-10: `fig_human_levels.pdf` (6.3 × 2.35 in, base text 9 pt; script `fig_human_levels.py`,
  session bundle only). Panel (c) curves = constant log-odds shift per version fitted to the 80 cells (binomial GLM,
  question + version); it fits at noise level (deviance 56.3 on 57 df, p = .50; ignores participant clustering).
- [TOOL] matplotlib embeds Type 3 fonts by default (also true of the figures currently in the Overleaf folder), which ACL
  pubcheck can flag; the new figure sets `matplotlib.rcParams["pdf.fonttype"] = 42`. [PROPOSED] Add that line to
  `application/paper_style.py` so every paper figure embeds TrueType.
- [PROPOSED] §2.3 text drafted in chat (not written to Overleaf), organised by the three levels.
- [USER] 2026-10-10: cut the split-half reliability panel (report ρ = 0.82 in text only); the figure must fit one
  column with large enough text. [TOOL] Rebuilt as `fig_human_1col.pdf` (3.02 × 1.75 in; tick 8 pt, axis titles 9 pt,
  panel titles 9.5 pt): (a) horizontal version means + per-question points + overall band + chance line;
  (b) SayOnce vs other-version question accuracy with uniform log-odds shift curves. Supersedes the 3-panel layout above.
- [TOOL] 2026-10-10: reliability of the item target proposed in the model-analysis plan (20 questions, empirical
  logits centred within topic×version, pooled over versions): split-half 0.94 (5th pct 0.90), Spearman–Brown 0.97;
  Pearson and Spearman agree. [PROPOSED] If the model item metric adopts this target, report this number (not the
  80-cell 0.82) as the human item reliability, so the human and model analyses use one definition.
- [USER] 2026-10-10: the model analysis follows the same three levels (overall, condition, item); plan in
  `MODEL_ANALYSIS_PLAN.md` (margins and rules there are [PROPOSED] until frozen).
- [USER] 2026-10-11: figure panel (a) is a (horizontal) bar chart with 95% error bars; chance line removed; overall
  band + dashed line kept. [USER] Figure is NOT written to Overleaf by Claude; Cara uploads `fig_human_1col.pdf` herself.
- [USER] 2026-10-11: tighter gap between tick labels and x-axis titles; colour/shape legend added (one row under both
  panels, since an in-panel legend covered points); overall line in (a) labelled "overall". Figure now 3.02 × 1.97 in.
- [USER] 2026-10-11: legend = SayTwice / SayThrice / Distract (no SayOnce) + "Mean overall accuracy" (dashed line
  over its CI band); no in-panel "overall" label. [TOOL] Panel (b) no-change diagonal made dotted so "dashed" means
  only the overall mean. Figure 3.02 × 2.15 in.
- [USER] 2026-10-11: one-row legend; dashed-line entry labelled "Overall Accuracy" at 8 pt. Figure 3.02 × 1.97 in.
