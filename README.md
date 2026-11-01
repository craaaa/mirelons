# Mirelons

Data and analysis code for *Analyzing Repetition and Interference Effects in Memory-Constrained User Simulators*
(Leong, Tomlin and Linzen, 2026; [arXiv:2610.24232](https://arxiv.org/abs/2610.24232)).

201 listeners and 27 language models answer multi-select questions about short passages on invented entities (the
Mirelon is a fruit). Each passage comes in four versions: SayOnce, SayTwice, SayThrice (facts restated) and
Interfere (facts about a competing entity added). Models run as prompted readers and as memory-constrained
simulators (Compactor, Summary, CBUS, CBUS + Dropout). They are compared with listeners on overall accuracy,
condition effects (repetition and interference) and item difficulty.

```
data/        passages, questions, survey, listener responses, model runs   (see data/SCHEMA.md)
analysis/    code
results/     levels/  model-vs-listener scores for every configuration
             figures/ paper Figures 2-9
             tables/  paper Tables 1-3
```

The code that ran the models is in [simulating-memory](https://github.com/craaaa/simulating-memory); every run's
`config_snapshot.json` records its settings, prompts and the commit that produced it.

## Setup

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
```

Run every command from the repository root.

## Reproducing the paper

**1. Listener table** (seconds). Builds `data/human/longdata_strict.csv` from the raw export and checks the
listener statistics (accuracy, condition effects, hit and false-endorsement rates, split-half reliability) against their reported values.

```bash
python -m analysis.human.build_longdata
python -m analysis.levels_analysis check
```

**2. Score every model configuration against the listeners** → `results/levels/levels.csv`. About 20–30 s per
configuration (578 configurations, ~4 h on one core). `levels_qc.csv` records the inclusion checks for every run.

```bash
python -m analysis.levels_analysis qc
python -m analysis.levels_analysis run
```

To spread it over a SLURM cluster: `python -m analysis.levels_analysis plan` writes `todo.json`,
`analysis/slurm/submit_levels.sh` scores it in shards, and `python -m analysis.levels_analysis merge` combines them.

**3. All figures and tables** (under a minute) → `results/figures/`, `results/tables/`.

```bash
python -m analysis.paper
```

| Output | Paper |
|---|---|
| `figure2_human_accuracy.pdf` | Figure 2: listener accuracy by version and by question |
| `figure3_three_levels.pdf` | Figure 3: every configuration at the three levels, by setup |
| `figure4_endorsement.pdf` | Figure 4: statement endorsement, listeners vs two configurations |
| `figure5_human_version_pairs.pdf` | Figure 5: question accuracy in every pair of versions |
| `figure6_human_topics.pdf` | Figure 6: listener accuracy by topic |
| `figure7_item_agreement_by_model.pdf` | Figure 7: item agreement by model and setup |
| `figure8_three_levels_by_family.pdf` | Figure 8: the three levels by model family |
| `figure9_model_size.pdf` | Figure 9: the three levels against Qwen model size |
| `table1_passage_length.csv` | Table 1: passage length (word counts; the audio files are not in this repository) |
| `table2_human_by_true_statements.csv` | Table 2: listener accuracy by number of true statements |
| `table3_sampling.csv` | Table 3: sampling settings per model and thinking mode |

Figure 1 is a hand-made diagram and is not generated.

## Code

| File | What |
|---|---|
| `analysis/paths.py`, `design.py` | data locations; topics, versions and answer keys |
| `analysis/human/` | `build_longdata.py`: listener table from the Qualtrics export |
| `analysis/human_ingest.py` | option-level listener responses from the Qualtrics export |
| `analysis/levels_core.py` | loaders, counts, statistics, split-half and bootstrap machinery |
| `analysis/levels_analysis.py` | `check`, `qc`, `run` / `plan` / `merge`: scoring every configuration |
| `analysis/figure_data.py` | `levels.csv` → setups, hyperparameters and listener reference values |
| `analysis/fig_*.py`, `tables.py`, `plotting.py` | figures, tables and shared style |
| `analysis/paper.py` | builds every figure and table |
| `analysis/tests/` | `pytest analysis/tests` |

## Licenses

Code: MIT (`LICENSE`). Data: CC BY 4.0 (`DATA_LICENSE`). Fonts in `analysis/fonts/`: SIL Open Font License.
