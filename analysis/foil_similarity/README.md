# Does lexical similarity drive lure endorsement, or near-miss structure? (multi_v6, exploratory)

Follow-up to the HUMAN_RESULTS_DECISIONS §6 line "lure endorsement tracks word overlap with the passage
(ρ = .42 over 50 false options; GLMM β = .49/SD)". Exploratory, not preregistered. 2026-10-20.

## Run

```bash
python -m analysis.foil_similarity.overlap   # (repo root) results/foil_similarity/foils.csv: overlap of each false option with each version's text
cd analysis/foil_similarity
Rscript fit_foils.R      # between-foil models (needs results/power_sim/options.csv from power_sim/build_data.py)
Rscript fit_delta.R      # within-foil models: overlap gained in a version vs endorsement in that version
```

- **Overlap** = share of an option's content words (stop words removed, crude suffix stemming) that occur in the
  heard text. The original script lives only in the session bundle, so this is a reimplementation; it reproduces
  the headline (ρ = .39, β = .46/SD vs .42 and .49).
- **Relation** (`foil_relation.yaml`, single coder, from stimulus text only; **needs a blind second coder**):
  `partial_true` (≥2 claims, at least one true: 2×2 combinations, right label + wrong description; n = 10),
  `minimal_edit` (reuses a distinctive passage term and changes one element: 1967, *thornellin*, *Thyrsocarpus
  pallens*, three years; n = 17), `other` (n = 23).
- Models: option-level binomial GLMM, false non-NOTA options only (10,050 responses), version + topic + option
  and question display position, random intercepts for listener, listener × passage and option.

## Results

**Between foils, overlap is mostly near-miss structure.**

| Model | Overlap β (per SD) | partial_true | minimal_edit |
|---|---|---|---|
| overlap only | 0.46 (SE 0.14) | – | – |
| + relation | 0.16 (0.18), p = .38 | +1.26 (0.40) | +0.50 (0.37) |
| + relation, source, exactness, length | 0.08 (0.17) | +0.82 (0.42) | +0.69 (0.40) |

Mean false-alarm rate: partial_true 20%, minimal_edit 12%, other 6.5%. Adding overlap to a relation-only model:
χ²(1) = 0.77, p = .38. Overlap and relation are collinear across only 50 foils, so this cannot rule out a
moderate lexical effect (95% CI for overlap β roughly −0.19 to 0.51); it only shows the between-foil correlation
is not evidence for one.

**Within foils, lexical familiarity shows up.** The foil text is the same in every version, but the versions
differ incidentally in how many of a foil's words the listener heard (restatements add words; Interfere adds the
competing passage). Holding the foil and the version's overall effect fixed:

| Overlap gained vs SayOnce text | Effect per +10 points of overlap |
|---|---|
| in SayTwice/SayThrice | +0.15 log-odds (SE 0.06), p = .014 |
| in Interfere | +0.29 (SE 0.07), p < .001 |

Both survive by-foil random slopes for condition (+0.15, p = .03; +0.27, p < .001). The Interfere effect also
survives leaving out any single foil (z ≥ 3.4). Example: "The surface is smooth and glossy" goes from 7% to 19%
under Interfere, where the competing fruit was described as "ribbed rather than smooth" — the word was heard,
not the claim.

## Interpretation and caveats

- The ρ = .42 line overstates the evidence for lexical similarity *between* foils; the within-foil result is the
  better support for it. If the paper mentions lexical overlap, cite the within-foil effect.
- Part of the Interfere cost (false endorsements 10.9% → 14.4%) may be lexical familiarity from the competing
  passage rather than intrusion of its traits. That fits the null content-based intrusion test (p = .94).
- Overlap gains are incidental, not designed: added sentences can change plausibility as well as wording. One
  coder made the relation labels. Several analyses on one dataset. Treat everything here as leads for the new
  stimuli, where foil wording should be manipulated within item (high- vs low-overlap wording of the same false
  claim, counterbalanced).
