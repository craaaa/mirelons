# Traditional houses: the tulvar

Status: **approved, steps 1 to 3**, by the reviewer on 28 November 2026: step 1 (value tables and base passage), step 2 (questions) and step 3 (texts). The values and the passage were agreed in chat and recorded in `batch23_rethink.md`, then revised after the separate reader (`reader_v4_triage.md`; change log below). The step 2 and step 3 records are at the end of this file.

## Entities

| Role | Name | Country | Note |
|---|---|---|---|
| Target | the tulvar | none | Invented, from the slate. No match found |
| Competitor | the meshko | none | Invented, from the slate. Close to Meshkov House, a building in Perm, Russia; kept (reviewer, 27 November) |

## Value table: facts 1 to 4 (two sub-facts each)

Rows follow the passage order.

| Sub-fact | Attribute: statement frame | Kind | True | Competitor | Unrelated |
|---|---|---|---|---|---|
| F1a | Its shape: "It is … in shape" | description | oval | triangular | rectangular |
| F1b | What its roof is made of: "Its roof is made of …" | category | heather | sod | shingles |
| F2a | What its walls are made of: "Its walls are made of …" | category | split planks | stone blocks | woven branches |
| F2b | Which way its door faces: "Its door faces …" | category | east | south | west |
| F3a | Where its hearth is: "Its hearth is …" | category | by the door | at the back | in a corner |
| F3b | What covers its floor: "Its floor is covered with …" | category | animal hides | felt rugs | sawdust |
| F4a | What hangs from its main beam: "From its main beam hangs …" | category | an iron key | a bundle of herbs | a horse's skull |
| F4b | Who inherits it: "By tradition, it is inherited by the eldest …" | category | daughter | grandson | nephew |

## Value table: fact 5

Attribute: The year of the oldest one still standing. Kind: year (parts: first two digits, last two digits). Frame: "The oldest one still standing was built in …."

| Value type | Value | What it is |
|---|---|---|
| True | 1714 | The target's value; heard in every version |
| Competitor | 1563 | The competitor's value; heard only in Interfere |
| Unrelated | 1628 | Appears in no text; shares neither part with the true value |
| Near-miss 1 | 1739 | Keeps the first part of the true value; appears in no text |
| Near-miss 2 | 1614 | Keeps the second part of the true value; appears in no text |

## Base passage (texts/control_nofiller.md)

The tulvar is a kind of traditional house, oval in shape, with a roof of heather. The walls are made of split planks, and the door faces east. The hearth is by the door, and the floor is covered with animal hides. In a tulvar, an iron key hangs from the main beam; by tradition, the house is inherited by the eldest daughter. The oldest tulvar still standing was built in 1714.

## Key terms

tulvar; heather; oval; animal hides; east; by the door; iron key; eldest daughter; split planks; 1714.

## Untested details in the base passage

"a kind of traditional house"; "still standing"; "by tradition". No question touches them.

## Set 1 assignment

| F1a | F1b | F2a | F2b | F3a | F3b | F4a | F4b | Combined fact | F5 true value shown |
|---|---|---|---|---|---|---|---|---|---|
| CU | TU | CU | TC | TC | TU | TU | TC | F3 | yes |

The row applies to the sub-fact positions as numbered above (TC: true and competitor; TU: true and unrelated; CU: competitor and unrelated).

## Change log

### Step 1 review, 28 November 2026

The reviewer's comments on this file; agreed in chat.

- F1b: ~~seaweed / heather / bark~~ **heather / sod / shingles**, because a seaweed roof was odd (the reviewer's comment). Heather, until now the competitor, is the true value, and sod, the first replacement tested for seaweed, is the competitor. Heather rates 5.3, sod 5.5 and shingles 4.8; guessing gives 29 / 42 / 29. Bark was replaced because sod drew 44 of the guesses against 26 for bark (rushes gave 28 / 41 / 32). Sentence 1: ~~with a roof of seaweed~~ **with a roof of heather**.
- F1a unrelated: ~~hexagonal~~ **rectangular**, because hexagonal fell to 2.8 in the top-up round. Rectangular rates 5.9; guessing gives 29 / 28 / 43 against oval and triangular. Square (5.5; shares "square" with two other topics) and octagonal (3.2) were also tested.
- Sentence 3 reordered at the reviewer's request, so the hearth comes straight after "the door faces east": ~~The floor is covered with animal hides, and the hearth is by the door~~ **The hearth is by the door, and the floor is covered with animal hides**. F3a and F3b swap places.

### Reader round, 27 November 2026

After the separate reader; agreed with the reviewer in chat. Every new value was rated and guess-checked (table under Checks).

- F1a competitor: ~~L-shaped~~ **triangular**, because "L-shaped in shape" broke the frame.
- F1b unrelated: ~~turf~~ **bark** (British).
- F3b unrelated: ~~next to the bed~~ **in a corner**. "By the door" did not rule out "next to the bed", and "in the middle" drew 48% of guesses. A corner hearth can also be by the door or at the back; the reviewer chose it anyway.
- F4b: ~~the eldest daughter / the youngest child / a nephew~~ **the eldest daughter / the eldest grandson / the eldest nephew**, with "the eldest" moved into the frame. "The youngest child" is the other end of the birth-order scale and was worded like the true value.
- Sentence 4: ~~In a tulvar an iron key~~ **In a tulvar, an iron key**.

### Review round, 27 November 2026

Agreed with the reviewer in chat; the full record, with the reasons, is in `batch23_rethink.md`. Some of these values were replaced in the reader round (above).

- Roof: ~~turf~~ **seaweed** (heather / turf).
- ~~the family's animals are kept under the floor~~ **the door faces east** (south / west).
- ~~by tradition, the bride's family builds the house~~ **by tradition, the house is inherited by the eldest daughter** (the youngest child / a nephew).
- Regrouped: the outside of the house comes first, then the inside, then the customs.
- Fact 5 competitor year: ~~1806~~ **1563** (1714 and 1628 unchanged).

### Before the review: the overnight draft, 27 November 2026

Kept for the record. Many of these values have since been replaced (above).

- First draft written in one pass, then values changed to remove words shared with other topics (`check.py` across all twenty topics, the finished ones included).
- Reader round 1 must-fix applied: what it stands on (a raised platform made the lures possibly true) → what covers its floor; shape values rebalanced (oval / L-shaped / hexagonal); "in a corner" (impossible in an oval house) → "next to the bed"; builders worded alike; F5 years now similar distances (1806 / 1628); sentence 4 reordered so "by tradition" covers only the builders.

## Checks

- **Names.** No house type called tulvar found; "meshko" is close to Meshkov House (kept). A search finding nothing is not proof a name is unused.
- **Structure** (`check.py`): five sentences in fact order, no pronoun opener, the name used 2 or 3 times, at most two "X, and Y" sentences, the country (if any) only in sentence 1, no lure value in the passage. Clean.
- **Words shared with other topics** (all 20 topics; the values of this topic compared word by word, plurals matched): "sawdust" (F3b unrelated) ~ pottery "sawdust". All left as they are.
- **Separate reader** (a fresh Opus subagent given only the value tables and the passage, with `reader_rules_v2.md`, 27 November): its points were sorted with the reviewer in `reader_v4_triage.md`, and the ones acted on are under "Reader round" in the change log. Left as they are, as agreed: the skull is vivid; the fact 5 years are spaced unevenly; east as typical for a door; and, for every topic, passages that join with "and", and fact 5 distances and spoken lengths.
- **Plausibility ratings** (Haiku, 1–7, pooled over every round by statement; number of ratings in brackets) and **no-passage guessing** (Haiku splits 100 points; pooled by option set; flat forms left out). Flags: a rating at or below 3; a true rating 2 or more above its lowest lure; a true guessing share of 50 or more; a competitor–unrelated gap of 20 or more. Values whose only change is US spelling are pooled with their British spelling.

| Sub-fact | Ratings: true / competitor / unrelated | Guessing: true / competitor / unrelated (forms) | Flags |
|---|---|---|---|
| F1a | 3.6 (8) / 3.6 (9) / 5.9 (14) | 29 / 28 / 43 (21) | none |
| F1b | 5.3 (9) / 5.5 (14) / 4.8 (6) | 29 / 42 / 29 (14) | none |
| F2a | 4.9 (7) / 5.3 (7) / 6.0 (7) | 31 / 29 / 40 (77) | none |
| F2b | 4.9 (27) / 4.7 (9) / 4.5 (8) | 34 / 35 / 32 (13) | none |
| F3a | 3.8 (8) / 5.1 (8) / 5.9 (14) | 29 / 33 / 38 (22) | none |
| F3b | 4.9 (7) / 5.3 (7) / 3.5 (6) | 37 / 37 / 27 (9) | none |
| F4a | 3.1 (7) / 5.0 (7) / 3.8 (6) | 28 / 40 / 32 (9) | none |
| F4b | 4.2 (9) / 4.1 (9) / 3.8 (8) | 39 / 31 / 30 (10) | none |
| F5 | 5.1 (146) / 5.0 (8) / 5.1 (9) / 4.9 (9) / 4.6 (8) (true / competitor / unrelated / near-miss 1 / near-miss 2) | 23 / 32 / 27; near-miss 1 18 (29) | none |

Left as it is, agreed with the reviewer:

1. **"Door"** is in two neighbouring sentences. Since the reviewer asked for the hearth sentence to follow the door sentence, they are now next to each other. "The door faces east" might nudge listeners towards "by the door" for the hearth; kept, as the reviewer agreed.
2. **"The floor is covered with"** mirrors the volcano's "the floor of its crater is covered in".
3. **Few ratings.** Most values had only 4–5 ratings; a top-up round on 28 November brought them to 6–9, and sod and rectangular have 14.
4. **Sod**, the competitor, draws the most guesses (table above), but the competitor–unrelated gap stays under 20.
5. **Rectangular** draws the most guesses (table above), but the competitor–unrelated gap stays under 20.

## Step 2 record (questions)

Approved 28 November 2026. Question set 1 is `questions.yaml`; every statement that can be asked is in `question_bank.yaml`. Both are built from the value tables above by `build_v6.py`, with the wording in `spec_v6.py`. The full review, with every question as asked, is `stimuli/step2_questions_review.md`.

### Set 1

| Question | Tests | Format | Key |
|---|---|---|---|
| 1 | its shape; what its roof is made of | split | [3] |
| 2 | what its walls are made of; which way its door faces | split | [3] |
| 3 | where its hearth is; what covers its floor | combined | [1] |
| 4 | what hangs from its main beam; who inherits it | split | [1, 3] |
| 5 | year the oldest standing one was built | four values | [1] |
| Attention check | which option mentions a color | — | [2] |

Option 5 is always "None of the above". Options 1–4 are shuffled when shown.

### Wording

Reworded sub-facts (2 of 8): all three values are reworded, so the statement does not repeat the passage's words. The rest keep the passage words. Each option in `questions.yaml` is tagged by how its value relates to the value in the table above: `verbatim` (the same content words), `part` (part of a word shared) or `paraphrase` (nothing shared).

| Sub-fact | Attribute | Passage words | Question words | Ratings | Guessing (%) |
|---|---|---|---|---|---|
| F2a | What its walls are made of | split planks / stone blocks / woven branches | boards split from logs / blocks cut from rock / sticks woven together | 5.5 / 5.4 / 5.9 (n = 8) | 31 / 28 / 41 (35 forms) |
| F3a | Where its hearth is | by the door / at the back / in a corner | next to the entrance / at the far end / tucked into a corner | 5.0 / 5.0 / 5.5 (n = 4–20) | 35 / 30 / 36 (15 forms) |

Rewordings tried and dropped (back to the passage words):

- F1a. Its shape: "an egg-shaped / a three-cornered / an oblong". "an egg-shaped" was rated 2.8 out of 7, so a listener could rule it out as unlikely without remembering anything.
- F3b. What covers its floor: "the skins of animals / mats made of felt / a layer of sawdust". Without the passage, the competitor wording drew 46% of guesses against 23% for the unrelated one.

Other changes and decisions:

- Frame: ~~"From its main beam hangs an iron key"~~ **"An iron key hangs from its main beam"**. The plainer word order is easier to follow by ear.
- Attention check: ~~an animal ("Visited by a curious goat")~~ **a color ("Painted bright blue")**, because "animal" is in the passage ("animal hides").
- F3a unrelated (question bank only): ~~"in a corner"~~ **"tucked into a corner"** (the reviewer's choice), so it no longer keeps the passage words.
- Kept despite borderline guessing (under both flag lines): the main beam, where the competitor "a bundle of herbs" drew 48% of guesses and the unrelated "a horse's skull" 29%.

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
| `texts/control.md` | SayOnce | 123 | 9 |
| `texts/control_longfiller.md` | SayOnce, long filler | 152 | 12 |
| `texts/repeat_short.md` | SayTwice | 127 | 14 |
| `texts/repeat_long.md` | SayThrice | 194 | 23 |
| `texts/distractor.md` | Interfere | 153 | 11 |

Length rules (all met): SayOnce 115–155 words; SayTwice within 15 of SayOnce; SayThrice 170–220; long-filler SayOnce within 10 of Interfere. Interfere is not matched to SayThrice.

### Mentions per fact

Every SayOnce version and Interfere: the base sentence only. SayTwice adds the second mentions; SayThrice adds the second and third, grouped by sub-fact in the order the base sentence gives them (a, then b, for every fact).

**F1**

- Base: The tulvar is a kind of traditional house, oval in shape, with a roof of heather.
- F1a second: Its shape is oval.
- F1a third: The oval shape helps it stand up to storms.
- F1b second: Heather covers the roof.
- F1b third: The heather is replaced every few years.

**F2**

- Base: The walls are made of split planks, and the door faces east.
- F2a second: The tulvar's walls are built of split planks.
- F2a third: The split planks are oak.
- F2b second: The door faces east.
- F2b third: The east-facing door is quite small.

**F3**

- Base: The hearth is by the door, and the floor is covered with animal hides.
- F3a second: The hearth sits by the door.
- F3a third: Placed by the door, the hearth warms anyone coming in.
- F3b second: Animal hides cover the floor.
- F3b third: The animal hides are shaken clean each spring.

**F4**

- Base: In a tulvar, an iron key hangs from the main beam; by tradition, the house is inherited by the eldest daughter.
- F4a second: An iron key hangs from its main beam.
- F4a third: The iron key is very heavy.
- F4b second: By tradition, the eldest daughter inherits the house.
- F4b third: Today, the house still goes to the eldest daughter.

**F5**

- Base: The oldest tulvar still standing was built in 1714.
- Second: The oldest one still standing dates from 1714.
- Third: The 1714 tulvar is still lived in.

Mentions of each sub-fact: 1 in every SayOnce version and Interfere, 2 in SayTwice, 3 in SayThrice.

### Key-term counts (case-insensitive)

The name (tulvar) is left out: it appears as often as each version needs it.

| Key term | SayOnce, no filler | SayOnce | SayOnce, long filler | SayTwice | SayThrice | Interfere |
|---|---|---|---|---|---|---|
| heather | 1 | 1 | 1 | 2 | 3 | 1 |
| oval | 1 | 1 | 1 | 2 | 3 | 1 |
| animal hides | 1 | 1 | 1 | 2 | 3 | 1 |
| east | 1 | 1 | 1 | 2 | 3 | 1 |
| by the door | 1 | 1 | 1 | 2 | 3 | 1 |
| iron key | 1 | 1 | 1 | 2 | 3 | 1 |
| eldest daughter | 1 | 1 | 1 | 2 | 3 | 1 |
| split planks | 1 | 1 | 1 | 2 | 3 | 1 |
| 1714 | 1 | 1 | 1 | 2 | 3 | 1 |

### Competitor paragraph (Interfere)

1. The meshko is often compared with the tulvar. — opening (names the target once)
2. The meshko is a kind of traditional house, triangular in shape, with a roof of sod. — F1a, F1b
3. Its walls are made of stone blocks, and its door faces south. — F2a, F2b
4. Its hearth is at the back, and its floor is covered with felt rugs. — F3a, F3b
5. In a meshko, a bundle of herbs hangs from the main beam; by tradition, the house is inherited by the eldest grandson. — F4a, F4b
6. The oldest meshko still standing was built in 1563. — F5

No padding: the paragraph is the opening sentence plus the competitor's values. No true, unrelated or near-miss value appears in it.

### Fillers

- Short (SayOnce): Interest in the tulvar is not limited to experts on old buildings. Nearly everyone who sees one wants to know more about it and about how it is lived in. Time spent in a tulvar tends to be remembered fondly. Owners are proud of their houses and pleased by the attention.
- Long (SayOnce, long filler) = short filler + A fair number of admirers say they would like to live in one. The style is generally thought worth preserving. Those familiar with these houses speak well of them.
- Both fillers were rewritten on 29 November 2026 and approved by the reviewer. The old fillers followed one template across topics, and each listener hears one topic's short filler and another topic's long filler. The new ones are plain statements about how people react to this kind of thing, worded differently in every topic. Wording, checks and the leanings the reviewer accepted are in `fillers_v2_approved.md`; the cross-topic check is `texts_build/check_fillers.py`. Anything said about filler wording elsewhere in this file refers to the old fillers. The audio has not yet been re-recorded.

### Untested details

- Base passage: "a kind of traditional house"; "still standing"; "by tradition".
- Third mentions (each adds at most one small detail that no question asks about): The oval shape helps it stand up to storms. The heather is replaced every few years. The split planks are oak. The east-facing door is quite small. Placed by the door, the hearth warms anyone coming in. The animal hides are shaken clean each spring. The iron key is very heavy. Today, the house still goes to the eldest daughter. The 1714 tulvar is still lived in.
- Competitor paragraph: the opening sentence only (that the competitor is often compared with the target).

### Checks

- Script (`build_texts_v6.py`): key-term counts; no unrelated value in any version and no competitor value outside Interfere; the question-word check (no repeat or filler uses a word from any wrong answer in `questions.yaml` or `question_bank.yaml`, and no repeat uses the wording of its own reworded question); length rules: all pass.
- Separate readers: five rounds. The first three read all six versions of every topic; the fourth and fifth read every changed sentence in place. Every must-fix finding was fixed; the reviewer decided the minor points.
- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions: the repeats add nothing a question tests, and the third-mention details are untested.
