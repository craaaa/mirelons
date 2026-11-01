# Mirelons: listening-QA memory study (multi_v6)

Data and analysis code for the listening-comprehension study ("Mirelons" is the made-up fruit in one of the four
passages). 201 listeners (Prolific, audio) and 27 language models, each run as a plain prompted reader and as
several memory-limited systems, answer the same multi-select questions after hearing one of four versions of each
passage: SayOnce, SayTwice, SayThrice, Distract. The paper compares models with listeners at three levels:
overall accuracy, condition effects, and item difficulty.

```
data/        inputs (read-only)
analysis/    code: Python package `analysis` + R scripts
results/     every table and figure the code writes
```

The code that *generated* the model outputs (prompting, the Compactor memory agent, summarizers, model clients) is
not here; it is in [simulating-memory](https://github.com/craaaa/simulating-memory) (`application/listening_qa/`,
`bench/core/`). Each run's `config_snapshot.json` records the exact settings and the simulating-memory commit.

## data/

| Path | What |
|---|---|
| `stimuli/<topic>/texts/{control,repeat_short,repeat_long,distractor}.md` | Passage texts (SayOnce, SayTwice, SayThrice, Distract) for astronomy, fabrics, fruits, martial_arts |
| `stimuli/<topic>/questions.yaml` | Questions, options, answer key (1-indexed, Qualtrics choice order), item notes |
| `stimuli/<topic>/features.md` | Every mention of each tested fact in each version (3 topics) |
| `stimuli/option_labels.yaml` | Blind option-type labels (from the preregistration) |
| `survey/multi_v6.qsf`, `survey/participant_text.txt` | Qualtrics survey and its participant-facing text |
| `human/results.tsv` | Raw Qualtrics export (UTF-16, tab-separated; participant IDs pseudonymized) |
| `human/longdata_strict.csv` | One row per listener × topic × question; listeners who passed all 4 attention checks (N = 201). Built by `analysis/human/build_longdata.py` |
| `human/longdata.csv` | Same, excluding only the topic with a failed attention check (not used in the paper) |
| `models/<model>/<profile>/<task>/tasks/` | Model runs: `*_full_grid.jsonl[.gz]` (one row per sample), `*_summary.json`, `config_snapshot.json`, `provenance.txt` (local GPU runs) |
| `models/model_profiles.yaml` | Model and sampling profiles used for the runs |

Model runs: 27 models, 510 runs, 648 scored configurations (model × profile × task × condition). `<task>` is
`prompted` (conditions V1, C1, C2, C3), `compactor-batch_k<k>`, `compactor-stream_k4`, `sum-stream_<B>`,
`sum-batch_<B>`, `prop-batch_<C>` or `prop-dropout_<C>`. JSONL files over 50 MB are gzipped; the loaders read both.
See `analysis/docs/EXPANSION_RUNS.md` and `MODEL_EXPANSION_DECISIONS.md`.

## Setup

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
# R (power simulation, foil similarity): data.table, lme4
```

All Python commands run from the repository root.

## Reproducing the results

**1. Listener data** (deterministic, seconds)

```bash
python -m analysis.human.build_longdata     # data/human/longdata*.csv from data/human/results.tsv
python -m analysis.levels_analysis check    # reproduces the documented listener numbers; prints PASS
```

**2. Score every model configuration against listeners** → `results/levels/levels.csv`,
`levels_human_reference.json`, `levels_qc.csv`. About 18–30 s per configuration with the paper's B = 10,000
(~4–5 h on one core for all 648); `analysis/slurm/` runs it as a SLURM array.

```bash
python -m analysis.levels_analysis qc
python -m analysis.levels_analysis run --plan-frozen               # everything, locally
# or: python -m analysis.levels_analysis plan  ->  todo.json, then analysis/slurm/submit_levels.sh, then `merge`
python -m analysis.levels_analysis gates --reps 40                 # synthetic recovery gates (gates_*.csv)
python -m analysis.confusion_table && python -m analysis.confusion_table --nota
```

**3. Figures** → `results/figures/` (Source Sans Pro from `analysis/fonts/` is used by default)

```bash
python -m analysis.human_figure                 # fig_human_results, fig_appendix_human_*
python -m analysis.question_accuracy_figure     # fig_question_accuracy
python -m analysis.levels_figures               # fig_main_levels*, fig_relations*, fig_levels_combined*, fig_appendix_*, figure_data*.csv
python -m analysis.family_levels_figure         # fig_main_levels_all_<family>, _all_models (add --configs best for *_best_*)
python -m analysis.forget_figure                # fig_forget_misremember
python -m analysis.confusion_figure             # fig_error_types
python -m analysis.confusion_matrix_figure      # fig_confusion_answerable, fig_confusion_nota (--model/--task for one configuration)
python -m analysis.priors_figure                # fig_model_priors_all (--configs best: fig_model_priors)
python -m analysis.size_item_figure             # fig_size_item
```

**4. Item consistency across versions** → `results/item_consistency/` (see `analysis/item_consistency/`)

**5. Exploratory listener analyses (R)**: serial-position power simulation (`analysis/power_sim/README.md`) and
lure similarity (`analysis/foil_similarity/README.md`).

## Methods and decisions

`analysis/docs/`: `MODEL_ANALYSIS_PLAN.md` and its frozen amendment (`MODEL_ANALYSIS_AMENDMENT_2026-10-11.md`),
`LEVELS_METHODS.md` (what each level computes, split engine, recovery gates), `HUMAN_RESULTS_DECISIONS.md`,
`MODEL_EXPANSION_DECISIONS.md`, `EXPANSION_RUNS.md`.

## Licenses

Code: MIT (`LICENSE`). Data: CC BY 4.0 (`DATA_LICENSE`). Fonts: SIL Open Font License (Source Sans Pro).
