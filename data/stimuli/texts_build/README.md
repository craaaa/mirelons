# Text build for the 14 v6 topics

Builds and checks the six passage versions of the 14 topics added in November 2026 (breads, castles, cheeses,
dinosaurs, dog_breeds, islands, mushrooms, pottery, teas, traditional_houses, typefaces, vintage_cars, volcanoes,
writing_systems). Each topic's `features.md` cites these files in its step 3 record.

| File | What it is |
|---|---|
| `texts_v6.py` | Source of every version: base sentences, second and third mentions, short filler, long-filler extra sentences, competitor paragraph. |
| `build_texts_v6.py` | Assembles the versions and checks them: key-term counts, banned and competitor values, no key term in a filler, lure and paraphrase words from the question files, and the length rules. |
| `check.py`, `existing.py` | Value loading and the word lists the build uses. |
| `check_fillers.py` | Cross-topic checks on the fillers of all 20 topics, read from the built text files: base passage unchanged, short filler is the start of the long filler, and no two topics' fillers share wording (overlap at most 0.15, no shared four-word sequence, no shared sentence opener). Added 29 November 2026 with the rewritten fillers; see `../fillers_v2_approved.md`. |
| `values_v6/<topic>/values.py` | Each topic's attributes and values (true, competitor, unrelated) and key terms. |
| `records/` | `gen_features_v6.py` and `mk_records_v6.py`, which wrote the `features.md` records. Kept as a record only: they read review-round data (ratings, guessing forms, reader reports) that is not in the repository, and their paths are those of the session that ran them. |

Run from this folder (needs PyYAML):

```bash
python3 build_texts_v6.py          # check only; prints word counts per version and ALL OK
python3 build_texts_v6.py write    # also rewrites ../<topic>/texts/*.md (all but control_nofiller.md)
python3 check_fillers.py           # cross-topic filler checks on the built texts of all 20 topics
```

The six earlier topics (minerals, bridges, festivals, lakes, spices, musical_instruments) were built by a separate
set of scripts (`texts.py`, `texts_pilot.py`, `buildtexts.py`), which are in the Project under `stimuli/texts_build/`.
