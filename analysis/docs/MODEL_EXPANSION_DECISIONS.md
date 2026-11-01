# Listening QA model expansion (n=50, sampled) — decisions log

Decisions made 2026-10-10 for re-running the listening-QA task across a new set of models. Provenance tags:
`[USER]` decided by the user, `[TOOL]` measured from repo data / cluster logs, `[RESEARCH]` from read-only
vendor-doc / model-card research on 2026-10-10 (sources in the session's research reports; re-verify before
relying on prices), `[PROPOSED]` recommended but not yet decided. Superseded decisions are struck, not deleted.

## 1. Which existing runs count

- [USER] Exclude every run at temperature 0. Each sample is meant to stand for one individual in a population;
  greedy repeats are copies of one person.
- [USER] Also excluded: the 77 released runs (`runs/prompting/*`, most of `runs/compactor/*`) with no
  `config_snapshot.json`. Their temperature cannot be recovered (the source commits are not in this snapshot);
  most prompted ones show identical answers on >=75% of cells across repeats, i.e. effectively greedy.
- [USER] Target n = 50 repeats per passage version (16 cells: 4 topics x 4 levels) per condition.
- [TOOL] Human design for reference: 201 participants, each heard all 4 topics at 4 different levels (24
  Latin-square groups). Level comparisons within a topic are between-subjects, so independent sampled trials match
  the current level-pair metric; person-level statistics (split-half reliability, order effects) are not modelled.

## 2. Sampling hyperparameters

- [USER] Option C: main arm = each vendor's recommended sampling; robustness arm = pure sampling (T=1, top_p=1,
  top_k off, no penalties) on a subset. Option rejected: per-model temperature fitted to human variance (circular).
- [USER] Reasoning effort = vendor default, no effort sweep. [PROPOSED] Send the documented default explicitly,
  because OpenRouter metadata disagrees with the vendor for Claude Opus 5.5 and Gemini 3.1 Pro.
- [RESEARCH] Settings to use, sent explicitly on every request (vLLM otherwise applies `generation_config.json`
  as server defaults, which gives Qwen3 thinking-mode settings in non-thinking mode):
  - Qwen2.5-Instruct: T 0.7, top_p 0.8, top_k 20, repetition_penalty 1.05 (0.5B and 1.5B: 1.1).
  - Qwen3 non-thinking: T 0.7, top_p 0.8, top_k 20, min_p 0. Thinking: T 0.6, top_p 0.95, top_k 20, min_p 0.
  - Gemini 3.x: T 1.0 (vendor default). Claude 5.x and GPT-6 with reasoning on: no sampling params accepted, so
    API defaults; these cannot be in the robustness arm.
- Settings to omit per model need a client switch (sending `temperature` returns HTTP 400 on Claude 5.x and on
  GPT-6 with reasoning on).

## 3. Thinking vs non-thinking design

- [USER] Two groups, thinking and non-thinking, matched on vendor, size and era. Models with a thinking toggle run
  in both modes (same checkpoint = cleanest match).
- [RESEARCH] Most current closed flagships cannot turn thinking off (11 of 15); essentially no 2026 model is
  non-thinking only. Gemini 3.x has no true off (`minimal` = near-off, reported as such).

## 4. Conditions

Each run = model x mode x condition = 16 cells x n = 800 trials.

- [USER] Prompted: V1, C1, C2, C3. **C4 dropped** (prompt identical to C3).
- [USER] Compactor: batch encoding and sentence-streaming. Paragraph streaming dropped.
- [USER] Summarizer: sum-stream_60, sum-batch_60, prop-batch_4, prop-dropout.
- [USER] prop-dropout: pool size = the Compactor trial cap, kept = number of slots (4). With the current trial
  cap of 12 this equals the existing `max(12, 3 x 4) = 12`.
- [USER] Third-person prediction (P0/P1): not run in this round.

## 5. Compactor mechanics

- [USER] Streaming: enforce one tool call per response in our own code (Gemini has no such API setting;
  OpenRouter/DeepInfra drop `parallel_tool_calls`; vLLM honours it only by post-filtering). Batch encoding:
  parallel calls allowed, as before. Rationale for sequential streaming: `COMPACTOR_ITERATION_NOTES.md` (v10 design).
  Implemented: extra calls in a response are dropped and counted (`dropped_parallel_calls` per segment).
- [TOOL] Evidence: the released Kimi-K2 streaming run had 916 of 3,905 tool calls (23%) arrive as second or later
  calls in one response despite `parallel_tool_calls=False`. Batch encoding never sent the flag.
- Reasoning is passed back only within one tool exchange (required by Anthropic, DeepSeek and Gemini for thinking
  models). It never crosses the memory limit: each streaming segment starts a fresh conversation (system prompt +
  memory contents + sentence), and recall is a fresh request with memory contents + questions only. Tested
  (`test_recall_sees_memory_contents_only`). Assistant turns are rebuilt from the tool calls actually kept.
- Added `--encode-max-tokens` (default 1024, the previous hard-coded value) so thinking modes are not truncated
  during encoding.
- [USER] Stream trial cap removed. Runaway guard = per-segment cap (4) x number of sentences (28-60 calls).
  [TOOL] Passages have 7-15 sentences; with the old cap of 12, 45-99% of GPT-4.1 trials hit the cap, mostly on
  repeat_long/distractor (the longest), so the cap tracked the level manipulation. The first Qwen3-8B pilot
  (old code) hit it in 32/32 trials. prop-dropout pool stays 12 (= 3 x slots), no longer tied to the trial cap.
- [USER] 15-word slot limit enforced: a longer value is rejected like a write to a full memory ("Error: value has N
  words; the limit is 15. Not written."), nothing is stored, and the model may retry within its remaining calls.
  Counted per trial (`metrics.rejected_long_writes`). Earlier runs did not enforce it (Qwen3-0.6B median 74 words).

## 6. Models and where they run

Budget [USER]: $500 maximum for non-Gemini APIs; Gemini has no cap (estimate tracked below).

| Model | Where | Modes | Conditions | Est. cost |
|---|---|---|---|---|
| GPT-6 Luna | OpenAI (Responses API) | off + thinking | all incl. streaming | ~$21 before caching |
| Claude Haiku 5.5 | Anthropic | off + thinking | all incl. streaming | ~$21 before caching |
| GPT-6 Sol | OpenAI | off | all except streaming | ~$33 before caching |
| Claude Sonnet 5 | Anthropic | off | all except streaming | ~$33 before caching |
| ~~Claude Opus 5~~ | Anthropic | off | all except streaming | **skipped** (user, 2026-10-10): smoke-test projection ~$174 |
| DeepSeek-V4-Pro | OpenRouter (DeepInfra) | off + thinking | all except streaming | ~$79 |
| DeepSeek-V4.1-Flash | OpenRouter (DeepInfra) | off + thinking | all | ~$24 |
| GLM-5.3-Flash | OpenRouter (DeepInfra, fp4) | thinking only | all | ~$10 |
| GLM-5.2 | OpenRouter (DeepInfra, fp4) | off | all | ~$26 |
| Gemini 3.5 Flash-Lite | Gemini API | `minimal` | all | ~$26 |
| Gemini 3.6 Flash | Gemini API | `minimal` | all | ~$53 |
| Gemini 3.8 Flash | Gemini API | default (`medium`) | all | ~$137 (promo price, run before 2026-12-31) |
| Gemini 3.1 Pro | Gemini API | default (`high`) | all | ~$420 |
| Qwen2.5 0.5-72B, Qwen3 0.6-32B | Torch | section 7 | all | GPU time |
| Qwen3.8-27B (effort medium), Gemma-4-31B | Torch | off + thinking | all | GPU time |

- [USER] Removed: Inkling and Inkling-Small. Not in the $500 plan: Qwen3.8-2.4T, Claude Opus 5.5, Grok 4.7,
  Mistral Large 4, thinking mode for GPT-6 Sol / Sonnet 5 / Opus 5.
- [USER] On hold (time permitting): the whole Nemotron family (3.5-Lightning, 3-Super, 3-Ultra).
- [USER] Cheap OpenRouter set with streaming: DeepSeek-V4.1-Flash, GLM-5.3-Flash, GLM-5.2 (the "cheap five" minus
  the two Nemotron models, which are on hold).
- [USER] Qwen3.8-27B thinking effort `medium` instead of the default `xhigh` (context overrun risk).
- [USER] Responses API used for GPT-6 in both modes and all request types.
- [RESEARCH] Prompt caching cuts multi-turn input ~61-83% on OpenAI and Anthropic (cache breakpoint after tools +
  system prompt); 0% on Gemini (4,096-token minimum). Batch APIs not used (the summarizer's two dependent
  requests per trial would need a two-phase runner); without them the closed models cost ~$35 more.
  Non-Gemini estimate: ~$265 + cheap set ~$60 = ~$325 (base reasoning); see section 8 for the measured
  reasoning length.
- [RESEARCH] Torch: new models need vLLM >= 0.30 (0.31.0 recommended); the cluster venv is 0.25.1. Qwen3.8-2.4T
  does not fit one node. GLM-5.3 and GLM-5.3-Flash cannot turn thinking off.
- [USER] GPU constraint: do not restrict to H200 unless the model needs it (other GPUs queue faster). Qwen <= 14B
  fits a 48 GB L40S; Qwen 32B, Qwen3.8-27B, Gemma-4-31B need an 80 GB GPU; 72B needs two 80 GB GPUs.
- Cost control: `--max-cost-usd` per run (list price from the profile, checked before every request).

## 7. Qwen ladder on Torch

- [USER] ~~Qwen2.5 existing T=1 pure runs become the robustness arm (top up n=20 -> 50); top up the Qwen3
  summarizer t0.7 runs.~~ Superseded 2026-10-10: **rerun everything fresh at n = 50 on the new vLLM**, so no file
  mixes vLLM versions and the ladder matches the new models.
- Per model: Qwen2.5 x7: 10 conditions at recommended settings + 10 at pure sampling (robustness arm); Qwen3 x6:
  10 conditions thinking off + 10 thinking on. The old Qwen3 t0.7 / top_k -1 runs are archived (neither arm).
- [TOOL] Caveat for the archived runs: the Qwen2.5-14B and -32B summarizer t1.0 snapshots do not record top_p.

## 8. Capacity sweep

- [USER] Option 2: sweep memory capacity, batch encoding only (no streaming), on the Torch models and the Gemini
  models. [TOOL] In this repo no listening-QA run varies capacity (all summarizer runs are 60 words / 4
  propositions; `MAX_KEYS = 4` on every branch; calibration was never run). On Torch only
  (`/scratch/<user>/simulating-memory-issue2/runs/summarizer`, 2026-10-08, not synced): Qwen2.5 3B/7B/14B/32B/72B
  prop-batch at C = 2 and 3, prop-dropout keep 6 of 12, and a prop-batch_4 "remember" prompt variant; T = 1.0,
  top_p 1.0, n = 20, vLLM 0.25.1. Not mergeable with the fresh n = 50 runs (different vLLM, n, sampling arm);
  useful as a preview. No run varies Compactor slots or sum-* word budgets.
- [PROPOSED] One capacity k scales all four batch systems together: Compactor k slots x 15 words; sum-batch 15k
  words; prop-batch k; prop-dropout keep k of 3k. k in {2, 3, 5, 6} plus the main runs at k = 4. Compactor batch
  tool cap k + 2 (currently 6 = 4 + 2). OPEN: confirm grid, pool and cap rules, and which Torch models / modes.
- Cost estimate (Gemini, 4 extra k values): 3.1 Pro ~$356, 3.8 Flash ~$115, 3.6 Flash ~$89, Flash-Lite ~$22.

## 9. API smoke tests and launch (2026-10-10)

- [TOOL] Smoke tests (n = 1, ~$3 in total) passed for every API profile. Fixes from them: OpenRouter
  thinking profiles must send `reasoning.enabled = true` (DeepSeek-V4-Pro did not think otherwise);
  GLM-5.3-Flash moved from DeepInfra (persistent 429) to Z.AI (fp8, $0.15/$0.50); 429s now retried up to
  15 times. Claude 5.x and GPT-6 return no reasoning text (Claude: empty thinking blocks with signatures),
  so only reasoning-token counts are recorded for them; Gemini thoughts are not requested.
- [TOOL] Projected n = 50 costs from smoke data: non-Gemini ~$235 without Opus (Claude Haiku both modes
  ~$12, Sonnet 5 ~$62); Gemini main ~$650-750.
- [USER] Claude via the native Anthropic API (key added to .env). Claude Opus 5 skipped.
- API main runs launched 15:43-16:04 EDT, detached; logs in `runs/expansion/_logs/` (main checkout).

## 11. Output checks (2026-10-10)

- [TOOL] Torch main runs finished so far (84 runs: Qwen2.5 0.5-14B, Qwen3 0.6-14B): correct row counts, no
  empty answers, no `<think>` leaks, reasoning in 100% of thinking-mode rows (summarizer included), profile
  recorded everywhere, vLLM 0.31.0 on L40S. Accuracy rises with size.
- [TOOL] Qwen2.5-0.5B cannot do the task (17-52% parse errors, accuracy ~0.01-0.03, 26% zero-write Compactor
  batch trials); keep, flag in analysis (as the earlier ladder did). Truncations are mostly runaway generation
  by 0.5B/1.5B models: e.g. a keyword list after complete answers (prompted), or the model inventing further
  "Segment N of 10" turns after its tool calls (Compactor streaming); possible invented memory writes in
  0.5B/1.5B streaming not yet checked.
- [TOOL] Summarizer budget fallback (rewrite once, then keep the first B words) fires often for small models:
  Qwen3-1.7B thinking-off sum-stream: 36% of 8,550 updates over budget, 12% cut. Keeping the first B words
  drops the newest content, a mechanical primacy bias that interacts with passage length (longer levels are
  cut more). [USER] Keep the rule as is; report cut rates per run and flag cut-heavy runs in analysis. Only
  the post-enforcement summary is logged, not the over-long attempts.

## 10. Pilot results

- [TOOL] Qwen3-8B Compactor streaming, n = 2 (32 trials/mode), old code (6a8845d), vLLM 0.25.1: 32/32 rows, no
  parse errors, no zero-write trials, no think tags in answers. Every trial hit the old 12-call cap. Run time
  excluding model loading: ~0.7 min (thinking off) vs ~6.7 min (thinking on) per 32 trials, i.e. ~18 min and
  ~2.8 h at n = 50 for 8B; larger thinking models need jobs split per condition. Thinking on: ~744 output tokens
  per request (above the ~500 assumed in cost estimates for tool turns).
- Rerun on the current code (profiles, reasoning capture, no trial cap, word limit): jobs 19538041 / 19538051.
