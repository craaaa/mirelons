# Mushrooms: the widow's thimble

Status: **approved, steps 1 to 3**, by the reviewer on 28 November 2026: step 1 (value tables and base passage), step 2 (questions) and step 3 (texts). The values and the passage were agreed in chat and recorded in `batch23_rethink.md`, then revised after the separate reader (`reader_v4_triage.md`; change log below). The step 2 and step 3 records are at the end of this file.

## Entities

| Role | Name | Country | Note |
|---|---|---|---|
| Target | the widow's thimble | none | Invented, from the slate. Combines words from two real common names (weeping widow; thimble cap); kept (reviewer, 27 November) |
| Competitor | the fennicap | none | Invented, from the slate. No match found |

## Value table: facts 1 to 4 (two sub-facts each)

Rows follow the passage order.

| Sub-fact | Attribute: statement frame | Kind | True | Competitor | Unrelated |
|---|---|---|---|---|---|
| F1a | The color of its cap: "Its cap is the color of …" | category | rust | chalk | soot |
| F1b | What it smells of: "It smells of …" | description | garlic | anise | almond |
| F2a | What is under its cap: "It has …" | category | forked gills | tiny pores | soft spines |
| F2b | How it grows: "It grows …" | category | in circles | in lines | singly |
| F3a | What it grows on: "It grows on …" | category | mossy banks | sheep dung | burnt ground |
| F3b | When it appears: "It appears only …" | category | in late fall | in early summer | in midwinter |
| F4a | What it was once used to make: "It was once used to make …" | category | a cough remedy | a sleeping tonic | an eye ointment |
| F4b | Who first described it: "It was first described by …" | category | a pharmacist | a priest | a schoolteacher |

## Value table: fact 5

Attribute: The year it was named. Kind: year (parts: first two digits, last two digits). Frame: "It was named in …."

| Value type | Value | What it is |
|---|---|---|
| True | 1891 | The target's value; heard in every version |
| Competitor | 1764 | The competitor's value; heard only in Interfere |
| Unrelated | 1932 | Appears in no text; shares neither part with the true value |
| Near-miss 1 | 1847 | Keeps the first part of the true value; appears in no text |
| Near-miss 2 | 1991 | Keeps the second part of the true value; appears in no text |

## Base passage (texts/control_nofiller.md)

The widow's thimble is a mushroom whose cap is the color of rust, and it smells of garlic. The mushroom has forked gills and grows in circles. The widow's thimble grows on mossy banks and appears only in late fall. The mushroom was once used to make a cough remedy, and a pharmacist first described it. The widow's thimble was named in 1891.

## Key terms

widow's thimble; rust; garlic; mossy banks; late fall; forked; cough remedy; pharmacist; circles; 1891.

## Untested details in the base passage

"a mushroom". No question touches them.

## Set 1 assignment

| F1a | F1b | F2a | F2b | F3a | F3b | F4a | F4b | Combined fact | F5 true value shown |
|---|---|---|---|---|---|---|---|---|---|
| TU | CU | TC | TU | TU | TC | TC | CU | F2 | yes |

The row applies to the sub-fact positions as numbered above (TC: true and competitor; TU: true and unrelated; CU: competitor and unrelated).

## Change log

### Step 1 review, 28 November 2026

The reviewer's comments on this file; agreed in chat.

- F1b true: ~~cucumber~~ **garlic**, because a cucumber smell was weird (the reviewer's comment). Garlic rates 3.8; guessing gives 27 / 36 / 37 against anise and almond. Sentence 1: ~~smells of cucumber~~ **smells of garlic**.
- F3a true: ~~old fence posts~~ **mossy banks**, because mushrooms that grow in circles grow on the ground, not on posts. Mossy banks rate 5.7; guessing gives 35 / 34 / 30 against sheep dung and burnt ground. Sentence 3: ~~grows on old fence posts~~ **grows on mossy banks**.
- F3b replaced: ~~It appears only after a hard frost / after a thunderstorm / after a gale~~ **It appears only in late fall / in early summer / in midwinter**, because the hard frost was weird (the reviewer's comment). It rates 4.0 / 4.0 / 3.2; guessing gives 36 / 38 / 26. Sentence 3: ~~appears only after a hard frost~~ **appears only in late fall**.
- F4a replaced: ~~It is eaten mostly by mice / slugs / beetles~~ **It was once used to make a cough remedy / a sleeping tonic / an eye ointment**, because mice and a pharmacist made a weird pair in one sentence (the reviewer's comment). It rates 4.3 / 4.0 / 3.2; guessing gives 33 / 31 / 35. Sentence 4: ~~The mushroom is eaten mostly by mice~~ **The mushroom was once used to make a cough remedy**.

### Reader round, 27 November 2026

After the separate reader; agreed with the reviewer in chat. Every new value was rated and guess-checked (table under Checks).

- F2a: ~~Its gills are forked / crowded / widely spaced~~ **It has forked gills / tiny pores / soft spines**, because gills can be forked and crowded at once.
- US words: F1b unrelated ~~aniseed~~ **anise**, F3a unrelated ~~burnt heath~~ **burnt ground**, F3b competitor ~~after a mild spell~~ **after a thunderstorm**, F4b competitor ~~a gamekeeper~~ **a priest**.
- F1a frame ~~colour~~ **color**: US spelling; ratings and guessing are pooled with the British spelling.

### Review round, 27 November 2026

Agreed with the reviewer in chat; the full record, with the reasons, is in `batch23_rethink.md`. Some of these values were replaced in the reader round (above).

- ~~used to dye silk~~ **has forked gills** (crowded / widely spaced).
- ~~first found in a churchyard~~ **grows in circles** (in lines / singly).
- ~~grows on rotting poplar logs~~ **grows on old fence posts** (sheep dung / burnt heath).
- Eaten by: ~~slugs~~ **mice** (slugs / beetles).
- ~~The first description … dates from 1891~~ **was named in 1891**.
- Regrouped: the gills now come straight after the cap and smell.

### Before the review: the overnight draft, 27 November 2026

Kept for the record. Many of these values have since been replaced (above).

- First draft written in one pass, then values changed to remove words shared with other topics (`check.py` across all twenty topics, the finished ones included).
- Reader round 1 must-fix applied: competitor use "make ink" (too close to "dye silk") → "reduce fever"; unrelated "in a warm spell" (not worded alike, and a temperature scale with frost) → "after a gale"; cap colour "olive" → "soot"; "beech" (sounds like "beach") → "poplar"; near-misses 1858 and 1991 (1791 shared "17" with the competitor).

## Checks

- **Names.** "Widow's thimble" combines words from two real mushroom names (kept); "fennicap" not found. A search finding nothing is not proof a name is unused.
- **Structure** (`check.py`): five sentences in fact order, no pronoun opener, the name used 2 or 3 times, at most two "X, and Y" sentences, the country (if any) only in sentence 1, no lure value in the passage. Clean.
- **Words shared with other topics** (all 20 topics; the values of this topic compared word by word, plurals matched): "tiny" (F2a competitor) ~ dinosaurs "tiny"; "spines" (F2a unrelated) ~ dinosaurs "spines"; "lines" (F2b competitor) ~ bridges "line"; "ground" (F3a unrelated) ~ lakes "ground". All left as they are.
- **Separate reader** (a fresh Opus subagent given only the value tables and the passage, with `reader_rules_v2.md`, 27 November): its points were sorted with the reviewer in `reader_v4_triage.md`, and the ones acted on are under "Reader round" in the change log. Left as they are, as agreed: "the mushroom" as a sentence opener; and, for every topic, passages that join with "and", and fact 5 distances and spoken lengths.
- **Plausibility ratings** (Haiku, 1–7, pooled over every round by statement; number of ratings in brackets) and **no-passage guessing** (Haiku splits 100 points; pooled by option set; flat forms left out). Flags: a rating at or below 3; a true rating 2 or more above its lowest lure; a true guessing share of 50 or more; a competitor–unrelated gap of 20 or more. Values whose only change is US spelling are pooled with their British spelling.

| Sub-fact | Ratings: true / competitor / unrelated | Guessing: true / competitor / unrelated (forms) | Flags |
|---|---|---|---|
| F1a | 5.0 (6) / 5.5 (8) / 5.2 (4) | 36 / 31 / 34 (10) | none |
| F1b | 3.8 (6) / 4.7 (6) / 4.8 (4) | 30 / 36 / 34 (71) | none |
| F2a | 4.5 (6) / 5.2 (6) / 4.2 (6) | 34 / 38 / 29 (10) | none |
| F2b | 4.5 (6) / 3.5 (8) / 4.3 (6) | 29 / 29 / 42 (20) | none |
| F3a | 5.7 (6) / 4.5 (6) / 5.3 (6) | 35 / 34 / 30 (8) | none |
| F3b | 4.0 (6) / 4.0 (6) / 3.2 (6) | 41 / 31 / 28 (71) | none |
| F4a | 4.3 (6) / 4.0 (6) / 3.2 (6) | 33 / 31 / 35 (7) | none |
| F4b | 4.3 (11) / 5.0 (6) / 4.3 (10) | 31 / 33 / 36 (10) | none |
| F5 | 4.8 (118) / 4.4 (7) / 4.6 (7) / 4.3 (6) / 4.6 (5) (true / competitor / unrelated / near-miss 1 / near-miss 2) | 30 / 18 / 22; near-miss 1 30 (21) | none |

## Step 2 record (questions)

Approved 28 November 2026. Question set 1 is `questions.yaml`; every statement that can be asked is in `question_bank.yaml`. Both are built from the value tables above by `build_v6.py`, with the wording in `spec_v6.py`. The full review, with every question as asked, is `stimuli/step2_questions_review.md`.

### Set 1

| Question | Tests | Format | Key |
|---|---|---|---|
| 1 | the color of its cap; what it smells of | split | [1] |
| 2 | what is under its cap; how it grows | combined | [1] |
| 3 | what it grows on; when it appears | split | [1, 3] |
| 4 | what it was once used to make; who first described it | split | [1] |
| 5 | year it was named | four values | [1] |
| Attention check | which option mentions a day of the week | — | [2] |

Option 5 is always "None of the above". Options 1–4 are shuffled when shown.

### Wording

Reworded sub-facts (2 of 8): all three values are reworded, so the statement does not repeat the passage's words. The rest keep the passage words. Each option in `questions.yaml` is tagged by how its value relates to the value in the table above: `verbatim` (the same content words), `part` (part of a word shared) or `paraphrase` (nothing shared).

| Sub-fact | Attribute | Passage words | Question words | Ratings | Guessing (%) |
|---|---|---|---|---|---|
| F2a | What is under its cap | forked gills / tiny pores / soft spines | gills that split into branches / pores that are very small / spines that bend easily | 4.0 / 5.0 / 3.6 (n = 4–12) | 37 / 31 / 32 (18 forms) |
| F3a | What it grows on | mossy banks / sheep dung / burnt ground | slopes covered in moss / droppings left by sheep / land scorched by fire | 6.0 / 4.8 / 5.9 (n = 8) | 34 / 29 / 37 (35 forms) |

Rewordings tried and dropped (back to the passage words):

- F3b. When it appears: "in the last weeks of fall / in the first weeks of summer / in the depths of winter". The true wording was rated 5.8, 2.0 above "in the depths of winter", so a listener could pick it because it sounds more likely.
- F4a. What it was once used to make: "a medicine for coughs / a drink to bring on sleep / a cream for the eyes". "a cream for the eyes" was rated 2.8 out of 7, so a listener could rule it out as unlikely without remembering anything.

Other changes and decisions:

- Attention check: ~~a number ("Found by two walkers")~~ **a day of the week ("Found on a Friday walk")**, because the passage has a year.

### Checks

- Plausibility ratings: Haiku rated every statement 1–7 without the passage, pooled over rounds by exact wording. Flags: a value rated 3 or below; a true value rated 2 or more above its lowest lure.
- Guessing without the passage: Haiku spread 100 points over each question's options without hearing the passage, flat forms left out. Flags: the true wording drawing 50% or more; a gap of 20 points or more between competitor and unrelated.
- Every reworded sub-fact above passes both flag rules as worded now.
- Separate readers: four rounds on the questions against the passages (keys, hedges, ties to the target, shape, naturalness), every must-fix applied. The text readers then rechecked every key against all six versions, and a fifth round read every change made on 28 November 2026; it found no must-fix.
- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions of the passage.

## Step 3 record (texts)

Approved 28 November 2026. Built by `build_texts_v6.py` from `texts_v6.py`; the script checks every count and length below. The full review, with every version printed, is `stimuli/step3_texts_review.md`.

### Versions

| File | Version | Words | Sentences |
|---|---|---|---|
| `texts/control_nofiller.md` | SayOnce, no filler | 63 | 5 |
| `texts/control.md` | SayOnce | 115 | 9 |
| `texts/control_longfiller.md` | SayOnce, long filler | 145 | 12 |
| `texts/repeat_short.md` | SayTwice | 124 | 14 |
| `texts/repeat_long.md` | SayThrice | 189 | 23 |
| `texts/distractor.md` | Interfere | 135 | 11 |

Length rules (all met): SayOnce 115–155 words; SayTwice within 15 of SayOnce; SayThrice 170–220; long-filler SayOnce within 10 of Interfere. Interfere is not matched to SayThrice.

### Mentions per fact

Every SayOnce version and Interfere: the base sentence only. SayTwice adds the second mentions; SayThrice adds the second and third, grouped by sub-fact in the order the base sentence gives them (a, then b, for every fact).

**F1**

- Base: The widow's thimble is a mushroom whose cap is the color of rust, and it smells of garlic.
- F1a second: Its cap is the color of rust.
- F1a third: The rust color stands out.
- F1b second: The mushroom gives off a smell of garlic.
- F1b third: That garlic smell is strong.

**F2**

- Base: The mushroom has forked gills and grows in circles.
- F2a second: Its gills are forked.
- F2a third: Those forked gills are packed close together.
- F2b second: The mushroom grows in circles.
- F2b third: Some of the circles are very wide.

**F3**

- Base: The widow's thimble grows on mossy banks and appears only in late fall.
- F3a second: It is found on mossy banks.
- F3a third: The mossy banks it grows on are often near streams.
- F3b second: Late fall is the only time to find it.
- F3b third: Each year, people wait for late fall to go looking for it.

**F4**

- Base: The mushroom was once used to make a cough remedy, and a pharmacist first described it.
- F4a second: A cough remedy was once made from it.
- F4a third: People said the cough remedy tasted bitter.
- F4b second: The mushroom was first described by a pharmacist.
- F4b third: The pharmacist kept careful notes.

**F5**

- Base: The widow's thimble was named in 1891.
- Second: It got its name in 1891.
- Third: The name has not changed since 1891.

Mentions of each sub-fact: 1 in every SayOnce version and Interfere, 2 in SayTwice, 3 in SayThrice.

### Key-term counts (case-insensitive)

The name (widow's thimble) is left out: it appears as often as each version needs it.

| Key term | SayOnce, no filler | SayOnce | SayOnce, long filler | SayTwice | SayThrice | Interfere |
|---|---|---|---|---|---|---|
| rust | 1 | 1 | 1 | 2 | 3 | 1 |
| garlic | 1 | 1 | 1 | 2 | 3 | 1 |
| mossy banks | 1 | 1 | 1 | 2 | 3 | 1 |
| late fall | 1 | 1 | 1 | 2 | 3 | 1 |
| forked | 1 | 1 | 1 | 2 | 3 | 1 |
| cough remedy | 1 | 1 | 1 | 2 | 3 | 1 |
| pharmacist | 1 | 1 | 1 | 2 | 3 | 1 |
| circles | 1 | 1 | 1 | 2 | 3 | 1 |
| 1891 | 1 | 1 | 1 | 2 | 3 | 1 |

### Competitor paragraph (Interfere)

1. The fennicap, a related mushroom, is often compared with the widow's thimble. — opening (names the target once)
2. The fennicap is a mushroom whose cap is the color of chalk, and it smells of anise. — F1a, F1b
3. This mushroom has tiny pores and grows in lines. — F2a, F2b
4. The fennicap grows on sheep dung and appears only in early summer. — F3a, F3b
5. This mushroom was once used to make a sleeping tonic, and a priest first described it. — F4a, F4b
6. The fennicap was named in 1764. — F5

No padding: the paragraph is the opening sentence plus the competitor's values. No true, unrelated or near-miss value appears in it.

### Fillers

- Short (SayOnce): Mushroom hunters count the widow's thimble as a lucky find. They usually spend a few minutes looking at it before moving on, and some stay a good deal longer. Many take a photograph to show to other enthusiasts later. Hunters who keep a list of their sightings are glad to add it.
- Long (SayOnce, long filler) = short filler + Beginners and experts are equally taken with it. Coming across it is often described as the best part of the outing. Most who have not yet seen one hope to.
- Both fillers were rewritten on 29 November 2026 and approved by the reviewer. The old fillers followed one template across topics, and each listener hears one topic's short filler and another topic's long filler. The new ones are plain statements about how people react to this kind of thing, worded differently in every topic. Wording, checks and the leanings the reviewer accepted are in `fillers_v2_approved.md`; the cross-topic check is `texts_build/check_fillers.py`. Anything said about filler wording elsewhere in this file refers to the old fillers. The audio has not yet been re-recorded.

### Untested details

- Base passage: "a mushroom".
- Third mentions (each adds at most one small detail that no question asks about): The rust color stands out. That garlic smell is strong. Those forked gills are packed close together. Some of the circles are very wide. The mossy banks it grows on are often near streams. Each year, people wait for late fall to go looking for it. People said the cough remedy tasted bitter. The pharmacist kept careful notes. The name has not changed since 1891.
- Competitor paragraph: the opening sentence only (that the competitor is often compared with the target).

### Checks

- Script (`build_texts_v6.py`): key-term counts; no unrelated value in any version and no competitor value outside Interfere; the question-word check (no repeat or filler uses a word from any wrong answer in `questions.yaml` or `question_bank.yaml`, and no repeat uses the wording of its own reworded question); length rules: all pass.
- Separate readers: five rounds. The first three read all six versions of every topic; the fourth and fifth read every changed sentence in place. Every must-fix finding was fixed; the reviewer decided the minor points.
- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions: the repeats add nothing a question tests, and the third-mention details are untested.
