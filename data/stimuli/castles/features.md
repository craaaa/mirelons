# Castles: Ballyhennan Castle

Status: **approved, steps 1 to 3**, by the reviewer on 28 November 2026: step 1 (value tables and base passage), step 2 (questions) and step 3 (texts). The values and the passage were agreed in chat and recorded in `batch23_rethink.md`, then revised after the separate reader (`reader_v4_triage.md`; change log below). The step 2 and step 3 records are at the end of this file.

## Entities

| Role | Name | Country | Note |
|---|---|---|---|
| Target | Ballyhennan Castle | Ireland | From the slate. Ballyhennan is a real place name in Scotland (Ballyhennan Burial Ground and church, near Tarbet on Loch Lomond); kept (reviewer, 27 November) |
| Competitor | Glenarra Castle | not stated | From the slate. Near a real name: Glenarm Castle, County Antrim; kept (reviewer, 27 November) |

The target's country is stated once, in the opening sentence, and never in a question.

## Value table: facts 1 to 4 (two sub-facts each)

Rows follow the passage order.

| Sub-fact | Attribute: statement frame | Kind | True | Competitor | Unrelated |
|---|---|---|---|---|---|
| F1a | What it is built of: "It is built of …" | category | basalt | schist | flint |
| F1b | What surrounds it: "It is surrounded by …" | category | a hazel thicket | a peat bog | a walled garden |
| F2a | What its great hall is best known for: "Its great hall is best known for …" | category | its vaulted ceiling | its stained glass | its huge fireplace |
| F2b | What is carved above its main gate: "A … is carved above the main gate" | category | wolf | lion | hawk |
| F3a | What it is said to be haunted by: "It is said to be haunted by …" | description | a drummer boy | a weeping maid | a hanged thief |
| F3b | Where a secret passage is said to lead: "A secret passage is said to lead from it to …" | category | the beach | a cave | an abbey |
| F4a | Who built it: "It was built by …" | category | a chieftain | a bishop | a sea captain |
| F4b | What it was abandoned after: "It was abandoned after …" | category | its well ran dry | a plague | a storm |

## Value table: fact 5

Attribute: The year it was built. Kind: year (parts: first two digits, last two digits). Frame: "It was built in …."

| Value type | Value | What it is |
|---|---|---|
| True | 1468 | The target's value; heard in every version |
| Competitor | 1392 | The competitor's value; heard only in Interfere |
| Unrelated | 1527 | Appears in no text; shares neither part with the true value |
| Near-miss 1 | 1431 | Keeps the first part of the true value; appears in no text |
| Near-miss 2 | 1568 | Keeps the second part of the true value; appears in no text |

## Base passage (texts/control_nofiller.md)

Ballyhennan Castle is a castle in Ireland that is built of basalt and surrounded by a hazel thicket. The castle's great hall is best known for its vaulted ceiling, and a wolf is carved above the main gate. Ballyhennan Castle is said to be haunted by a drummer boy and to have a secret passage leading to the nearby beach. A chieftain built the castle, which was abandoned after its well ran dry. Ballyhennan Castle was built in 1468.

## Key terms

Ballyhennan Castle; basalt; hazel thicket; chieftain; well ran dry; drummer boy; beach; vaulted ceiling; wolf; 1468.

## Untested details in the base passage

"in Ireland" (the country, stated once); "said to"; "nearby" (the beach). No question touches them.

## Set 1 assignment

| F1a | F1b | F2a | F2b | F3a | F3b | F4a | F4b | Combined fact | F5 true value shown |
|---|---|---|---|---|---|---|---|---|---|
| TU | CU | TU | CU | TU | TC | TC | TC | F2 | yes |

The row applies to the sub-fact positions as numbered above (TC: true and competitor; TU: true and unrelated; CU: competitor and unrelated).

## Change log

### Step 1 review, 28 November 2026

The reviewer's comments on this file; agreed in chat.

- F3b true: ~~the shore~~ **the beach**, and the passage says **the nearby beach**, after the reviewer's "nearby seaside". "The seaside" was not used, because the dinosaur passage already says "seaside quarry". "Nearby" is untested. The beach rates 4.8; guessing gives 31 / 33 / 36 against a cave and an abbey. Sentence 3: ~~leading to the shore~~ **leading to the nearby beach**.
- F4a true: ~~a wool trader~~ **a chieftain**, because a wool trader building a castle was odd (the reviewer's comment). A chieftain rates 4.3; guessing gives 45 / 33 / 22 against a bishop and a sea captain. A lord, a knight, an earl and a baron all rate 5.8, 2 or more above "a sea captain" (3.2). Sentence 4: ~~A wool trader built the castle~~ **A chieftain built the castle**.

### Reader round, 27 November 2026

After the separate reader; agreed with the reviewer in chat. Every new value was rated and guess-checked (table under Checks).

- F2a frame: ~~Its great hall has …~~ **Its great hall is best known for …**, because a hall can have all three. Competitor ~~a minstrels' gallery~~ **its stained glass**, because "minstrels' gallery" is British; "its silk tapestries" rated 2.8. Sentence 2: ~~has a vaulted ceiling~~ **is best known for its vaulted ceiling**.
- Sentence 2 and the F2b frame: ~~above its main gate~~ **above the main gate**, because "its" could attach to the great hall.

### Review round, 27 November 2026

Agreed with the reviewer in chat; the full record, with the reasons, is in `batch23_rethink.md`. Some of these values were replaced in the reader round (above).

- ~~it is used as a youth hostel today~~ **said to have a secret passage leading to the shore** (a cave / an abbey). A church as the competitor would have gone with the bishop.
- Great hall: ~~a cobbled floor~~ **a vaulted ceiling** (a minstrels' gallery / a huge fireplace). A minstrels' gallery as the true value would have gone with the drummer boy.
- Carving: ~~a boar's head~~ **a wolf** (a lion / a hawk).
- Abandoned: ~~when its well ran dry~~ **after its well ran dry** (a plague / a storm).
- Regrouped: the building comes first, then the legends, then the history, so the builder now sits next to the year.

### Before the review: the overnight draft, 27 November 2026

Kept for the record. Many of these values have since been replaced (above).

- First draft written in one pass, then values changed to remove words shared with other topics (`check.py` across all twenty topics, the finished ones included).
- Reader round 1 must-fix applied: the great hall now has one floor type (the hall features could all be true at once); unrelated gate carving "a ram's head" (cued by the wool trader) → "a bear's head"; unrelated ghost "a headless knight" (the stock castle ghost, and "head" echoed the gate carving) → "a hanged thief"; competitor ghost "a weeping nun" → "a weeping maid" (two church figures in the competitor column); surroundings "a deep moat" (the most typical) → "a hazel thicket / a peat bog / a kitchen garden"; competitor "its owner fled" (compatible with abandonment) → "its gatehouse fell"; sentence 4 no longer lets "its gate" attach to the hall.

## Checks

- **Names.** Ballyhennan is a real Scottish place name, and Glenarra is close to Glenarm Castle; the reviewer kept both. A search finding nothing is not proof a name is unused.
- **Structure** (`check.py`): five sentences in fact order, no pronoun opener, the name used 2 or 3 times, at most two "X, and Y" sentences, the country (if any) only in sentence 1, no lure value in the passage. Clean, except one known flag: the check looks for "the beach", and the passage says "the nearby beach" ("nearby" is untested, after the reviewer's "nearby seaside").
- **Words shared with other topics** (all 20 topics; the values of this topic compared word by word, plurals matched): "cave" (F3b competitor) ~ minerals "caves". All left as they are.
- **Separate reader** (a fresh Opus subagent given only the value tables and the passage, with `reader_rules_v2.md`, 27 November): its points were sorted with the reviewer in `reader_v4_triage.md`, and the ones acted on are under "Reader round" in the change log. Left as they are, as agreed: the sea captain and the storm go with "the shore" (now "the nearby beach"); the name Ballyhennan (a real place name in Scotland; the reviewer kept it); and, for every topic, passages that join with "and", and fact 5 distances and spoken lengths.
- **Plausibility ratings** (Haiku, 1–7, pooled over every round by statement; number of ratings in brackets) and **no-passage guessing** (Haiku splits 100 points; pooled by option set; flat forms left out). Flags: a rating at or below 3; a true rating 2 or more above its lowest lure; a true guessing share of 50 or more; a competitor–unrelated gap of 20 or more. Values whose only change is US spelling are pooled with their British spelling.

| Sub-fact | Ratings: true / competitor / unrelated | Guessing: true / competitor / unrelated (forms) | Flags |
|---|---|---|---|
| F1a | 4.8 (5) / 3.8 (6) / 5.4 (5) | 36 / 32 / 33 (20) | none |
| F1b | 4.5 (4) / 4.2 (4) / 4.6 (7) | 28 / 28 / 44 (20) | none |
| F2a | 5.0 (6) / 4.7 (6) / 5.0 (6) | 35 / 30 / 35 (22) | none |
| F2b | 4.7 (6) / 5.3 (6) / 4.7 (6) | 31 / 41 / 28 (17) | none |
| F3a | 5.0 (5) / 5.5 (4) / 5.0 (4) | 30 / 35 / 35 (19) | none |
| F3b | 4.8 (6) / 4.7 (6) / 5.0 (6) | 33 / 31 / 36 (87) | none |
| F4a | 4.3 (6) / 5.0 (5) / 3.2 (6) | 45 / 29 / 25 (89) | none |
| F4b | 4.0 (6) / 4.7 (6) / 3.3 (6) | 33 / 39 / 28 (12) | none |
| F5 | 5.4 (127) / 5.0 (14) / 5.2 (12) / 5.3 (10) / 5.1 (9) (true / competitor / unrelated / near-miss 1 / near-miss 2) | 27 / 27 / 20; near-miss 1 26 (71) | none |

Left as it is, agreed with the reviewer:

1. **Walled garden** draws the most guesses (table above), but the gap stays under 20.
2. **Sea captain** rates 3.2.

## Step 2 record (questions)

Approved 28 November 2026. Question set 1 is `questions.yaml`; every statement that can be asked is in `question_bank.yaml`. Both are built from the value tables above by `build_v6.py`, with the wording in `spec_v6.py`. The full review, with every question as asked, is `stimuli/step2_questions_review.md`.

### Set 1

| Question | Tests | Format | Key |
|---|---|---|---|
| 1 | what it is built of; what surrounds it | split | [1] |
| 2 | what its great hall is best known for; what is carved above its main gate | combined | [5] |
| 3 | what it is said to be haunted by; where a secret passage is said to lead | split | [1, 3] |
| 4 | who built it; what it was abandoned after | split | [1, 3] |
| 5 | year it was built | four values | [1] |
| Attention check | which option mentions a season | — | [2] |

Option 5 is always "None of the above". Options 1–4 are shuffled when shown.

### Wording

Reworded sub-facts (3 of 8): all three values are reworded, so the statement does not repeat the passage's words. The rest keep the passage words. Each option in `questions.yaml` is tagged by how its value relates to the value in the table above: `verbatim` (the same content words), `part` (part of a word shared) or `paraphrase` (nothing shared).

| Sub-fact | Attribute | Passage words | Question words | Ratings | Guessing (%) |
|---|---|---|---|---|---|
| F1b | What surrounds it | a hazel thicket / a peat bog / a walled garden | a tangle of hazel bushes / a stretch of soggy peat / an enclosed garden | 4.4 / 4.5 / 5.1 (n = 8) | 32 / 28 / 40 (35 forms) |
| F2a | What its great hall is best known for | its vaulted ceiling / its stained glass / its huge fireplace | its arched ceiling / its colored windows / its giant hearth | 4.9 / 4.4 / 5.0 (n = 4–12) | 31 / 32 / 36 (18 forms) |
| F3a | What it is said to be haunted by | a drummer boy / a weeping maid / a hanged thief | a young drummer / a crying servant girl / a hanged robber | 4.4 / 6.0 / 5.8 (n = 4–12) | 29 / 42 / 29 (18 forms) |

Rewordings tried and dropped (back to the passage words):

- F4a. Who built it: "the head of a clan / a high-ranking priest / the master of a ship". "the master of a ship" was rated 3.0 out of 7, so a listener could rule it out as unlikely without remembering anything. The true wording was rated 6.0, 3.0 above "the master of a ship", so a listener could pick it because it sounds more likely.

Other changes and decisions:

- Left as it is: Q2 "a lion is carved above **the** main gate" uses the step 1 frame; "its main gate" would tie it more clearly to Ballyhennan Castle.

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
| `texts/control_nofiller.md` | SayOnce, no filler | 79 | 5 |
| `texts/control.md` | SayOnce | 134 | 9 |
| `texts/control_longfiller.md` | SayOnce, long filler | 167 | 12 |
| `texts/repeat_short.md` | SayTwice | 148 | 14 |
| `texts/repeat_long.md` | SayThrice | 219 | 23 |
| `texts/distractor.md` | Interfere | 161 | 11 |

Length rules (all met): SayOnce 115–155 words; SayTwice within 15 of SayOnce; SayThrice 170–220; long-filler SayOnce within 10 of Interfere. Interfere is not matched to SayThrice.

### Mentions per fact

Every SayOnce version and Interfere: the base sentence only. SayTwice adds the second mentions; SayThrice adds the second and third, grouped by sub-fact in the order the base sentence gives them (a, then b, for every fact).

**F1**

- Base: Ballyhennan Castle is a castle in Ireland that is built of basalt and surrounded by a hazel thicket.
- F1a second: The castle is made of basalt.
- F1a third: The basalt is almost black.
- F1b second: A hazel thicket surrounds the castle.
- F1b third: The hazel thicket grows right up to the walls.

**F2**

- Base: The castle's great hall is best known for its vaulted ceiling, and a wolf is carved above the main gate.
- F2a second: The great hall is famous for its vaulted ceiling.
- F2a third: The vaulted ceiling is very high.
- F2b second: Above the main gate is a carved wolf.
- F2b third: The wolf has been there for centuries.

**F3**

- Base: Ballyhennan Castle is said to be haunted by a drummer boy and to have a secret passage leading to the nearby beach.
- F3a second: A drummer boy is said to haunt the castle.
- F3a third: Some claim to hear the drummer boy at night.
- F3b second: A secret passage is said to lead to the nearby beach.
- F3b third: No one has ever found the way into the passage to the beach.

**F4**

- Base: A chieftain built the castle, which was abandoned after its well ran dry.
- F4a second: The castle's builder was a chieftain.
- F4a third: The chieftain ruled the land around it.
- F4b second: The castle was abandoned when its well ran dry.
- F4b third: After the well ran dry, nobody lived there again.

**F5**

- Base: Ballyhennan Castle was built in 1468.
- Second: The castle dates from 1468.
- Third: The castle has stood since 1468.

Mentions of each sub-fact: 1 in every SayOnce version and Interfere, 2 in SayTwice, 3 in SayThrice.

### Key-term counts (case-insensitive)

The name (Ballyhennan Castle) is left out: it appears as often as each version needs it.

| Key term | SayOnce, no filler | SayOnce | SayOnce, long filler | SayTwice | SayThrice | Interfere |
|---|---|---|---|---|---|---|
| basalt | 1 | 1 | 1 | 2 | 3 | 1 |
| hazel thicket | 1 | 1 | 1 | 2 | 3 | 1 |
| chieftain | 1 | 1 | 1 | 2 | 3 | 1 |
| well ran dry | 1 | 1 | 1 | 2 | 3 | 1 |
| drummer boy | 1 | 1 | 1 | 2 | 3 | 1 |
| beach | 1 | 1 | 1 | 2 | 3 | 1 |
| vaulted ceiling | 1 | 1 | 1 | 2 | 3 | 1 |
| wolf | 1 | 1 | 1 | 2 | 3 | 1 |
| 1468 | 1 | 1 | 1 | 2 | 3 | 1 |

### Competitor paragraph (Interfere)

1. Glenarra Castle is often compared with Ballyhennan Castle. — opening (names the target once)
2. Glenarra Castle is a castle that is built of schist and surrounded by a peat bog. — F1a, F1b
3. This castle's great hall is best known for its stained glass, and a lion is carved above the main gate. — F2a, F2b
4. Glenarra Castle is said to be haunted by a weeping maid and to have a secret passage leading to a cave. — F3a, F3b
5. A bishop built this castle, which was abandoned after a plague. — F4a, F4b
6. Glenarra Castle was built in 1392. — F5

No padding: the paragraph is the opening sentence plus the competitor's values. No true, unrelated or near-miss value appears in it.

### Fillers

- Short (SayOnce): Ballyhennan Castle draws a steady number of visitors from near and far. Most of them enjoy the visit very much and say they are glad they went. They look around at their own pace and are seldom in a hurry to finish. Afterward they tend to describe the castle to others, often with real enthusiasm.
- Long (SayOnce, long filler) = short filler + History lovers are particularly interested in it and tend to be the last to leave. Families find that people of every age enjoy it. Those who live close by go more than once.
- Both fillers were rewritten on 29 November 2026 and approved by the reviewer. The old fillers followed one template across topics, and each listener hears one topic's short filler and another topic's long filler. The new ones are plain statements about how people react to this kind of thing, worded differently in every topic. Wording, checks and the leanings the reviewer accepted are in `fillers_v2_approved.md`; the cross-topic check is `texts_build/check_fillers.py`. Anything said about filler wording elsewhere in this file refers to the old fillers. The audio has not yet been re-recorded.

### Untested details

- Base passage: "in Ireland" (the country, stated once); "said to"; "nearby" (the beach).
- Third mentions (each adds at most one small detail that no question asks about): The basalt is almost black. The hazel thicket grows right up to the walls. The vaulted ceiling is very high. The wolf has been there for centuries. Some claim to hear the drummer boy at night. No one has ever found the way into the passage to the beach. The chieftain ruled the land around it. After the well ran dry, nobody lived there again. The castle has stood since 1468.
- Competitor paragraph: the opening sentence only (that the competitor is often compared with the target).

### Checks

- Script (`build_texts_v6.py`): key-term counts; no unrelated value in any version and no competitor value outside Interfere; the question-word check (no repeat or filler uses a word from any wrong answer in `questions.yaml` or `question_bank.yaml`, and no repeat uses the wording of its own reworded question); length rules: all pass.
- Separate readers: five rounds. The first three read all six versions of every topic; the fourth and fifth read every changed sentence in place. Every must-fix finding was fixed; the reviewer decided the minor points.
- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions: the repeats add nothing a question tests, and the third-mention details are untested.
