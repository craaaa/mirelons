# Listening-QA model expansion: where run information lives

Companion to `MODEL_EXPANSION_DECISIONS.md` (what was decided and why). State as of 2026-10-10.

## Per-run outputs

One directory per model x profile x task:

```
runs/expansion/<model_slug>/<profile>/<task>/tasks/
    *_full_grid.jsonl          per-trial rows (answers, scores, memory logs, reasoning when available)
    *_full_grid_summary.json   per-cell aggregates + llm_usage (tokens, cached tokens, reasoning tokens,
                               truncations, billed cost on OpenRouter)
    config_snapshot.json       exact settings: model, backend, the full sampling profile, token limits,
                               slots / capacity wording / budget, prompts, git provenance
    provenance.txt             Torch only: vLLM / torch versions, GPU, serve flags, HF snapshot sha, repo sha
    .running                   transient PID marker while a task runs (API launcher)
```

- `<profile>` is a key of `model_profiles.yaml` (e.g. `qwen3-think`, `gemini-3.1-pro`).
- `<task>`: `prompted` (V1, C1, C2, C3), `compactor-batch_k<slots>`, `compactor-stream_k4`, `sum-stream_<B>`,
  `sum-batch_<B>`, `prop-batch_<C>`, `prop-dropout_<C>`. Capacity-sweep runs use k = 2, 3, 5, 6 with
  B = 15k and C = k.

| Where | What | Committed? |
|---|---|---|
| Branch `exp/listening-qa-model-expansion`, `runs/expansion/` | Finished runs, copied with `sync_expansion_runs.py` (private paths / account names redacted, API-key check) | **Yes** (user decision 2026-10-10: commit for reproducibility); runs finishing later are added the same way |
| Local main checkout `runs/expansion/` | Working copy: API runs (written there directly) + Torch runs (rsync'd), incl. unfinished runs and `_logs/` | No (source for the sync) |
| Torch `/scratch/<user>/simulating-memory-expansion/runs/expansion/` | Torch runs (original) | No (cluster only) |
| Torch `.../runs/expansion/_smoke/` | Torch smoke tests (n = 1, one topic) | No |

To add newly finished runs: rsync Torch outputs into the working copy, then
`python application/listening_qa/sync_expansion_runs.py --src <working copy>/runs/expansion --dst runs/expansion --user <user> --redact <account> ...`
and commit by model family. In the committed copy, JSONL files over 50 MB are stored gzipped
(`*_full_grid.jsonl.gz`; GitHub rejects files over 100 MB). These are the thinking-mode Compactor-streaming
runs, which store reasoning for every sentence (up to ~150 MB uncompressed, ~12-23 MB gzipped); read them
with `gzip.open(path, "rt")`. The working copy keeps plain `.jsonl`.

## Logs

| Where | What |
|---|---|
| Local `runs/expansion/_logs/api_*_launcher.log` | API launcher: START / DONE / FAIL / SKIP per task |
| Local `runs/expansion/_logs/<profile>.<task>.log` | Each API run's stdout/stderr (request counter, retries, errors) |
| Worktree `logs/llm_openai_errors/`, `logs/llm_anthropic_errors/` | Request dump for every failed API request (gitignored) |
| Torch `/scratch/<user>/expansion_logs/<job name>_<job id>.out/.err` | SLURM job logs (task start / rc / JOB_DONE) |
| Torch `/scratch/<user>/expansion_logs/<job id>_vllm_server.log` | vLLM server log per job (no per-request sampling log in production jobs) |

## Code and configuration

| Where | What | Committed? |
|---|---|---|
| Branch `exp/listening-qa-model-expansion` (worktree `.claude/worktrees/listening-qa-model-expansion`) | All code, `model_profiles.yaml`, job scripts, launchers, tests, these docs | **Yes, locally; not pushed** |
| Torch `/scratch/<user>/simulating-memory-expansion/` | rsync'd copy of the branch (no `.git`); `GIT_SHA` names the commit the jobs ran | n/a |
| Torch `/scratch/<user>/venvs/vllm-0.31` | vLLM 0.31.0 venv (`ladder_slurm/build_venv.sbatch`) | n/a |

Commands: `run_api_expansion.sh` (API, resumable), `ladder_slurm/submit_expansion.sh` (Torch;
`--set main|sweep|robust`, `SMOKE=1`), `expansion_progress.py` (progress bars).

## Not kept

API smoke tests and pilot outputs were written to the session's temporary directory and will be deleted
with it; their findings are recorded in `MODEL_EXPANSION_DECISIONS.md`.
