# Pottery: Rothney ware

Status: **approved, steps 1 to 3**, by the reviewer on 28 November 2026: step 1 (value tables and base passage), step 2 (questions) and step 3 (texts). The values and the passage were agreed in chat and recorded in `batch23_rethink.md`, then revised after the separate reader (`reader_v4_triage.md`; change log below). The step 2 and step 3 records are at the end of this file.

## Entities

| Role | Name | Country | Note |
|---|---|---|---|
| Target | Rothney ware | none | Invented, from the slate. No match found |
| Competitor | Vosk pottery | none | Invented, from the slate. "Vosk" means "wax" in several Slavic languages |

## Value table: facts 1 to 4 (two sub-facts each)

Rows follow the passage order.

| Sub-fact | Attribute: statement frame | Kind | True | Competitor | Unrelated |
|---|---|---|---|---|---|
| F1a | Where its clay is dug: "Its clay is dug from …" | category | a riverbank | a hillside | a marsh |
| F1b | What it is fired with: "It is fired with …" | category | driftwood | sawdust | straw |
| F2a | Its glaze: "It has … glaze" | description | a crackled | a speckled | a mottled |
| F2b | What it is decorated with: "It is decorated with …" | description | painted birds | carved designs | cut-out diamonds |
| F3a | What it is known for being: "It is known for being very …" | category | lightweight | smooth | glossy |
| F3b | What each piece is marked with on its base: "Each piece is marked on its base with …" | category | an acorn | a swan | an arrow |
| F4a | Its best-known pieces: "Its best-known pieces are …" | category | butter dishes | serving platters | candlesticks |
| F4b | What it was traditionally given as: "It was traditionally given as …" | category | a farewell gift | an anniversary gift | a housewarming gift |

## Value table: fact 5

Attribute: The year it was first made. Kind: year (parts: first two digits, last two digits). Frame: "It was first made in …."

| Value type | Value | What it is |
|---|---|---|
| True | 1792 | The target's value; heard in every version |
| Competitor | 1667 | The competitor's value; heard only in Interfere |
| Unrelated | 1884 | Appears in no text; shares neither part with the true value |
| Near-miss 1 | 1756 | Keeps the first part of the true value; appears in no text |
| Near-miss 2 | 1892 | Keeps the second part of the true value; appears in no text |

## Base passage (texts/control_nofiller.md)

Rothney ware is a kind of pottery made from clay dug from a riverbank and fired with driftwood. The pottery has a crackled glaze and is decorated with painted birds. Rothney ware is known for being very lightweight, and each piece is marked on its base with an acorn. The pottery's best-known pieces are butter dishes, and it was traditionally given as a farewell gift. Rothney ware was first made in 1792.

## Key terms

Rothney ware; riverbank; crackled; painted birds; driftwood; butter dishes; lightweight; farewell gift; acorn; 1792.

## Untested details in the base passage

"a kind of pottery"; "very"; "traditionally". No question touches them.

## Set 1 assignment

| F1a | F1b | F2a | F2b | F3a | F3b | F4a | F4b | Combined fact | F5 true value shown |
|---|---|---|---|---|---|---|---|---|---|
| TU | TC | TC | TU | TU | TC | CU | CU | F4 | yes |

The row applies to the sub-fact positions as numbered above (TC: true and competitor; TU: true and unrelated; CU: competitor and unrelated).

## Change log

### Step 1 review, 28 November 2026

The reviewer's comments on this file; agreed in chat.

- F2b competitor: ~~stamped hearts~~ **carved designs** (the reviewer's comment on the step 3 review, 28 November 2026). Carved designs rates 6.0 (4 ratings); guessing gives 29 / 43 / 28 (11 forms) against painted birds and cut-out diamonds. Interfere sentence: ~~decorated with stamped hearts~~ **decorated with carved designs**.
- F3a true: ~~light~~ **lightweight**, because "very light" could be heard as pale in color. Lightweight rates 4.5; guessing gives 29 / 32 / 38 against smooth and glossy. Sentence 3: ~~known for being very light~~ **known for being very lightweight**. "An engagement gift" was tested in place of "a farewell gift" (3.5 against 3.9) and not used.

### Reader round, 27 November 2026

After the separate reader; agreed with the reviewer in chat. Every new value was rated and guess-checked (table under Checks).

- F1b: ~~gorse / brushwood~~ **sawdust / straw**. Driftwood and brushwood share "wood", and "gorse" is British; "corncobs" rated 2.3. "Sawdust" is also the house's unrelated value: heard here (in Interfere), never heard there.
- F3b unrelated: ~~a wheatsheaf~~ **an arrow**, and F4b competitor: ~~a harvest gift~~ **an anniversary gift** (both British).

### Review round, 27 November 2026

Agreed with the reviewer in chat; the full record, with the reasons, is in `batch23_rethink.md`. Some of these values were replaced in the reader round (above).

- ~~every piece made is marked with a thumbprint~~ **known for being very light** (smooth / glossy).
- ~~A cobbler first made the pottery, which was first sold at a horse auction~~ **traditionally given as a farewell gift, and each piece is marked on its base with an acorn** (a harvest gift / a housewarming gift; a swan / a wheatsheaf).
- The competitor year is now 1667, because 1683 is the bread's year.
- Regrouped: the clay and firing come first, then the look and feel, then the pieces and customs.

### Before the review: the overnight draft, 27 November 2026

Kept for the record. Many of these values have since been replaced (above).

- First draft written in one pass, then values changed to remove words shared with other topics (`check.py` across all twenty topics, the finished ones included).
- Reader round 1 must-fix applied: unrelated glaze "glossy" (crackle glazes are glossy) → "mottled"; kiln types replaced by fuel (driftwood / seaweed / coal), since "wood-fired" could be true of a pit kiln; decorations worded alike; maker's marks all bare nouns; makers all one-word trades; sale places no longer share "side" (quayside / roadside).

## Checks

- **Names.** No Rothney ware or Vosk pottery found. A search finding nothing is not proof a name is unused.
- **Structure** (`check.py`): five sentences in fact order, no pronoun opener, the name used 2 or 3 times, at most two "X, and Y" sentences, the country (if any) only in sentence 1, no lure value in the passage. Clean.
- **Words shared with other topics** (all 20 topics; the values of this topic compared word by word, plurals matched): "sawdust" (F1b competitor) ~ traditional_houses "sawdust"; "straw" (F1b unrelated) ~ spices "straw"; "carved" (F2b competitor) ~ castles "carved"; "diamonds" (F2b unrelated) ~ typefaces "diamonds". All left as they are.
- **Separate reader** (a fresh Opus subagent given only the value tables and the passage, with `reader_rules_v2.md`, 27 November): its points were sorted with the reviewer in `reader_v4_triage.md`, and the ones acted on are under "Reader round" in the change log. Left as they are, as agreed: "swan" goes with "painted birds"; "housewarming" is close to "farewell"; platters are tableware like butter dishes; a riverbank as typical for clay; and, for every topic, passages that join with "and", and fact 5 distances and spoken lengths.
- **Plausibility ratings** (Haiku, 1–7, pooled over every round by statement; number of ratings in brackets) and **no-passage guessing** (Haiku splits 100 points; pooled by option set; flat forms left out). Flags: a rating at or below 3; a true rating 2 or more above its lowest lure; a true guessing share of 50 or more; a competitor–unrelated gap of 20 or more. Values whose only change is US spelling are pooled with their British spelling.

| Sub-fact | Ratings: true / competitor / unrelated | Guessing: true / competitor / unrelated (forms) | Flags |
|---|---|---|---|
| F1a | 5.6 (9) / 5.2 (8) / 4.0 (7) | 41 / 32 / 26 (17) | none |
| F1b | 3.6 (19) / 3.1 (9) / 3.5 (8) | 34 / 34 / 33 (23) | none |
| F2a | 5.5 (8) / 5.5 (8) / 5.5 (6) | 35 / 34 / 31 (17) | none |
| F2b | 5.4 (11) / 6.0 (4) / 4.5 (10) | 29 / 43 / 28 (11) | none |
| F3a | 4.5 (8) / 5.7 (11) / 5.2 (8) | 29 / 32 / 38 (6) | none |
| F3b | 3.9 (11) / 4.1 (11) / 3.8 (8) | 32 / 35 / 33 (10) | none |
| F4a | 4.1 (7) / 5.4 (7) / 4.7 (6) | 35 / 31 / 34 (9) | none |
| F4b | 3.9 (9) / 4.1 (9) / 4.6 (8) | 30 / 33 / 37 (10) | none |
| F5 | 4.9 (118) / 4.9 (8) / 4.5 (12) / 4.4 (8) / 4.8 (8) (true / competitor / unrelated / near-miss 1 / near-miss 2) | 31 / 18 / 19; near-miss 1 32 (19) | none |

Left as it is, agreed with the reviewer:

1. **A riverbank** draws the most guesses (table above), under the 50 line.

## Step 2 record (questions)

Approved 28 November 2026. Question set 1 is `questions.yaml`; every statement that can be asked is in `question_bank.yaml`. Both are built from the value tables above by `build_v6.py`, with the wording in `spec_v6.py`. The full review, with every question as asked, is `stimuli/step2_questions_review.md`.

### Set 1

| Question | Tests | Format | Key |
|---|---|---|---|
| 1 | where its clay is dug; what it is fired with | split | [1, 3] |
| 2 | its glaze; what it is decorated with | split | [1, 3] |
| 3 | what it is known for being; what each piece is marked with on its base | split | [1, 3] |
| 4 | its best-known pieces; what it was traditionally given as | combined | [5] |
| 5 | year it was first made | four values | [1] |
| Attention check | which option mentions a month | — | [2] |

Option 5 is always "None of the above". Options 1–4 are shuffled when shown.

### Wording

Reworded sub-facts (3 of 8): all three values are reworded, so the statement does not repeat the passage's words. The rest keep the passage words. Each option in `questions.yaml` is tagged by how its value relates to the value in the table above: `verbatim` (the same content words), `part` (part of a word shared) or `paraphrase` (nothing shared).

| Sub-fact | Attribute | Passage words | Question words | Ratings | Guessing (%) |
|---|---|---|---|---|---|
| F1a | Where its clay is dug | a riverbank / a hillside / a marsh | the edge of a river / the side of a hill / a stretch of wetland | 5.9 / 6.0 / 4.6 (n = 8) | 33 / 38 / 29 (35 forms) |
| F1b | What it is fired with | driftwood / sawdust / straw | wood that has washed ashore / dust left from sawing lumber / dried stalks of grain | 3.8 / 3.2 / 4.0 (n = 4) | 31 / 30 / 39 (18 forms) |
| F2a | Its glaze | a crackled / a speckled / a mottled | fine cracks / small dots / uneven blotches | 5.9 / 4.4 / 5.4 (n = 8) | 38 / 32 / 30 (35 forms) |

Rewordings tried and dropped (back to the passage words):

- F2b. What it is decorated with: after the competitor became "carved designs", the rewording "birds brushed onto it / patterns carved into it / diamond shapes cut out of it" drew 44% of guesses for the competitor against 23% for the unrelated one (13 forms), over the 20-point line. So this sub-fact keeps the passage words (the reviewer's choice).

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
| `texts/control_nofiller.md` | SayOnce, no filler | 72 | 5 |
| `texts/control.md` | SayOnce | 121 | 9 |
| `texts/control_longfiller.md` | SayOnce, long filler | 145 | 12 |
| `texts/repeat_short.md` | SayTwice | 129 | 14 |
| `texts/repeat_long.md` | SayThrice | 202 | 23 |
| `texts/distractor.md` | Interfere | 148 | 11 |

Length rules (all met): SayOnce 115–155 words; SayTwice within 15 of SayOnce; SayThrice 170–220; long-filler SayOnce within 10 of Interfere. Interfere is not matched to SayThrice.

### Mentions per fact

Every SayOnce version and Interfere: the base sentence only. SayTwice adds the second mentions; SayThrice adds the second and third, grouped by sub-fact in the order the base sentence gives them (a, then b, for every fact).

**F1**

- Base: Rothney ware is a kind of pottery made from clay dug from a riverbank and fired with driftwood.
- F1a second: Its clay comes from a riverbank.
- F1a third: The riverbank is not far from where the pottery is made.
- F1b second: Driftwood is used to fire the pottery.
- F1b third: The driftwood is gathered after storms.

**F2**

- Base: The pottery has a crackled glaze and is decorated with painted birds.
- F2a second: Its glaze is crackled.
- F2a third: The crackled glaze is slightly different on every piece.
- F2b second: Painted birds decorate the pottery.
- F2b third: The painted birds are mostly blue.

**F3**

- Base: Rothney ware is known for being very lightweight, and each piece is marked on its base with an acorn.
- F3a second: The pottery is very lightweight.
- F3a third: Because it is so lightweight, it is easy to carry.
- F3b second: An acorn marks the base of each piece.
- F3b third: The acorn is tiny.

**F4**

- Base: The pottery's best-known pieces are butter dishes, and it was traditionally given as a farewell gift.
- F4a second: Butter dishes are its best-known pieces.
- F4a third: The butter dishes have lids.
- F4b second: The pottery was traditionally given as a farewell gift.
- F4b third: A farewell gift of Rothney ware was meant to bring good luck on a journey.

**F5**

- Base: Rothney ware was first made in 1792.
- Second: The first pieces were made in 1792.
- Third: Those early pieces from 1792 are rare.

Mentions of each sub-fact: 1 in every SayOnce version and Interfere, 2 in SayTwice, 3 in SayThrice.

### Key-term counts (case-insensitive)

The name (Rothney ware) is left out: it appears as often as each version needs it.

| Key term | SayOnce, no filler | SayOnce | SayOnce, long filler | SayTwice | SayThrice | Interfere |
|---|---|---|---|---|---|---|
| riverbank | 1 | 1 | 1 | 2 | 3 | 1 |
| crackled | 1 | 1 | 1 | 2 | 3 | 1 |
| painted birds | 1 | 1 | 1 | 2 | 3 | 1 |
| driftwood | 1 | 1 | 1 | 2 | 3 | 1 |
| butter dishes | 1 | 1 | 1 | 2 | 3 | 1 |
| lightweight | 1 | 1 | 1 | 2 | 3 | 1 |
| farewell gift | 1 | 1 | 1 | 2 | 3 | 1 |
| acorn | 1 | 1 | 1 | 2 | 3 | 1 |
| 1792 | 1 | 1 | 1 | 2 | 3 | 1 |

### Competitor paragraph (Interfere)

1. Vosk pottery is often compared with Rothney ware. — opening (names the target once)
2. Vosk pottery is made from clay dug from a hillside and fired with sawdust. — F1a, F1b
3. This pottery has a speckled glaze and is decorated with carved designs. — F2a, F2b
4. Vosk pottery is known for being very smooth, and each piece is marked on its base with a swan. — F3a, F3b
5. This pottery's best-known pieces are serving platters, and it was traditionally given as an anniversary gift. — F4a, F4b
6. Vosk pottery was first made in 1667. — F5

No padding: the paragraph is the opening sentence plus the competitor's values. No true, unrelated or near-miss value appears in it.

### Fillers

- Short (SayOnce): Rothney ware is much sought after by collectors. Someone who owns one piece generally hopes to own more. Owners take good care of what they have and like to tell how they got it. People without any interest in pottery still tend to admire it when they see it.
- Long (SayOnce, long filler) = short filler + Collectors enjoy comparing what they own. Newer collectors learn a good deal from the older ones. Finding a long-wanted piece is a great pleasure.
- Both fillers were rewritten on 29 November 2026 and approved by the reviewer. The old fillers followed one template across topics, and each listener hears one topic's short filler and another topic's long filler. The new ones are plain statements about how people react to this kind of thing, worded differently in every topic. Wording, checks and the leanings the reviewer accepted are in `fillers_v2_approved.md`; the cross-topic check is `texts_build/check_fillers.py`. Anything said about filler wording elsewhere in this file refers to the old fillers. The audio has not yet been re-recorded.

### Untested details

- Base passage: "a kind of pottery"; "very"; "traditionally".
- Third mentions (each adds at most one small detail that no question asks about): The riverbank is not far from where the pottery is made. The driftwood is gathered after storms. The crackled glaze is slightly different on every piece. The painted birds are mostly blue. Because it is so lightweight, it is easy to carry. The acorn is tiny. The butter dishes have lids. A farewell gift of Rothney ware was meant to bring good luck on a journey. Those early pieces from 1792 are rare.
- Competitor paragraph: the opening sentence only (that the competitor is often compared with the target).

### Checks

- Script (`build_texts_v6.py`): key-term counts; no unrelated value in any version and no competitor value outside Interfere; the question-word check (no repeat or filler uses a word from any wrong answer in `questions.yaml` or `question_bank.yaml`, and no repeat uses the wording of its own reworded question); length rules: all pass.
- Separate readers: five rounds. The first three read all six versions of every topic; the fourth and fifth read every changed sentence in place. Every must-fix finding was fixed; the reviewer decided the minor points.
- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions: the repeats add nothing a question tests, and the third-mention details are untested.
