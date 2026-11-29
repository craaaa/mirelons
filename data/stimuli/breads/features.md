# Breads: Elsterbrot

Status: **approved, steps 1 to 3**, by the reviewer on 28 November 2026: step 1 (value tables and base passage), step 2 (questions) and step 3 (texts). The values and the passage were agreed in chat and recorded in `batch23_rethink.md`, then revised after the separate reader (`reader_v4_triage.md`; change log below). The step 2 and step 3 records are at the end of this file.

## Entities

| Role | Name | Country | Note |
|---|---|---|---|
| Target | Elsterbrot | Germany | Invented, from the slate. Close in sound to Gersterbrot, a real German bread, and the Elster is a river; kept (reviewer, 27 November) |
| Competitor | Vindeln loaf | Sweden | From the slate. Vindeln is a real Swedish municipality |

The target's country is stated once, in the opening sentence, and never in a question.

## Value table: facts 1 to 4 (two sub-facts each)

Rows follow the passage order.

| Sub-fact | Attribute: statement frame | Kind | True | Competitor | Unrelated |
|---|---|---|---|---|---|
| F1a | The flour it is made with: "It is made with … flour" | category | spelt | buckwheat | chestnut |
| F1b | What it is sweetened with: "It is sweetened with …" | category | beet syrup | pear syrup | malt syrup |
| F2a | Its shape: "It is shaped like …" | description | a crescent | a knot | a wreath |
| F2b | How it is baked: "It is baked …" | category | on a griddle | in a lidded pot | in an earth oven |
| F3a | Where its dough is set to rise: "Its dough is set to rise …" | category | beside the stove | in a cool cellar | on a windowsill |
| F3b | What its crust is brushed with: "It is brushed with … before baking" | category | buttermilk | brine | beer |
| F4a | What it is served with: "It is served with …" | category | goose fat | stewed apples | herring |
| F4b | When it is traditionally eaten: "It is traditionally eaten …" | category | at christenings | at midsummer | at reunions |

## Value table: fact 5

Attribute: The year of its oldest recipe. Kind: year (parts: first two digits, last two digits). Frame: "Its oldest recipe dates from …."

| Value type | Value | What it is |
|---|---|---|
| True | 1683 | The target's value; heard in every version |
| Competitor | 1724 | The competitor's value; heard only in Interfere |
| Unrelated | 1592 | Appears in no text; shares neither part with the true value |
| Near-miss 1 | 1647 | Keeps the first part of the true value; appears in no text |
| Near-miss 2 | 1883 | Keeps the second part of the true value; appears in no text |

## Base passage (texts/control_nofiller.md)

Elsterbrot is a bread from Germany that is made with spelt flour and sweetened with beet syrup. The bread is shaped like a crescent and baked on a griddle. Elsterbrot's dough is set to rise beside the stove, and the loaf is brushed with buttermilk before baking. The bread is always served with goose fat, and it is traditionally eaten at christenings. The oldest recipe for Elsterbrot dates from 1683.

## Key terms

Elsterbrot; spelt; beet syrup; crescent; griddle; christenings; goose fat; beside the stove; buttermilk; 1683.

## Untested details in the base passage

"from Germany" (the country, stated once); "traditionally"; "always". No question touches them.

## Set 1 assignment

| F1a | F1b | F2a | F2b | F3a | F3b | F4a | F4b | Combined fact | F5 true value shown |
|---|---|---|---|---|---|---|---|---|---|
| TC | TU | CU | TC | TU | TU | TC | TU | F1 | yes |

The row applies to the sub-fact positions as numbered above (TC: true and competitor; TU: true and unrelated; CU: competitor and unrelated).

## Change log

### Step 1 review, 28 November 2026

The reviewer's comments on this file; agreed in chat.

- Kept as they are, as the reviewer decided: "the loaf" in sentence 3, although the competitor is called the "Vindeln loaf" (the Interfere text will name the competitor in full every time), and "baked on a griddle" for a crescent-shaped bread.

### Reader round, 27 November 2026

After the separate reader; agreed with the reviewer in chat. Every new value was rated and guess-checked (table under Checks).

- Sentence 3 and the F3b frame: ~~its crust is brushed~~ **the loaf is brushed**, because a crust does not exist before baking.
- F3a unrelated: ~~wrapped in a blanket~~ **on a windowsill**, because dough can be wrapped in a blanket and set beside the stove at once.
- F3b unrelated: ~~lard~~ **beer**. Lard is the same kind of thing as the true "goose fat", and "egg white" drew 49% of guesses against 22% for brine.

### Review round, 27 November 2026

Agreed with the reviewer in chat; the full record, with the reasons, is in `batch23_rethink.md`. Some of these values were replaced in the reader round (above).

- Shape: ~~a ladder~~ **a crescent** (a knot / a wreath).
- Served with: ~~smoked eel~~ **goose fat** (stewed apples / herring), now worded "**always** served with".
- ~~first baked for lock keepers~~ **its dough is set to rise beside the stove** (in a cool cellar / wrapped in a blanket). Woodcutters, the first replacement, read oddly to the reviewer. The blanket stays out of the true slot because blankets go with christenings.
- ~~its oldest recipe was found in a court record~~ **its crust is brushed with buttermilk before baking** (brine / lard).
- Sweetened with: ~~malt syrup~~ **beet syrup** (pear syrup / malt syrup).

### Before the review: the overnight draft, 27 November 2026

Kept for the record. Many of these values have since been replaced (above).

- First draft written in one pass, then values changed to remove words shared with other topics (`check.py` across all twenty topics, the finished ones included).
- Reader round 1 must-fix applied: the baking values no longer overlap (a griddle is often cast iron; "in a baker's oven" is the default); shape "a plait" (British, the typical German festive shape, and linked to Easter) → "a ladder"; occasions worded alike (christenings / funerals / reunions); horseradish (the standard partner of smoked eel) → "stewed apples"; the recipe sources rebalanced (court record / travel journal / ship's manifest); near-miss 2 1783 → 1883.

## Checks

- **Names.** No bread called Elsterbrot or Vindeln loaf found. A search finding nothing is not proof a name is unused.
- **Structure** (`check.py`): five sentences in fact order, no pronoun opener, the name used 2 or 3 times, at most two "X, and Y" sentences, the country (if any) only in sentence 1, no lure value in the passage. Clean.
- **Words shared with other topics** (all 20 topics; the values of this topic compared word by word, plurals matched): none.
- **Separate reader** (a fresh Opus subagent given only the value tables and the passage, with `reader_rules_v2.md`, 27 November): its points were sorted with the reviewer in `reader_v4_triage.md`, and the ones acted on are under "Reader round" in the change log. Left as they are, as agreed: spelt as typical for a German bread; beet syrup (kept for American listeners); and, for every topic, passages that join with "and", and fact 5 distances and spoken lengths.
- **Plausibility ratings** (Haiku, 1–7, pooled over every round by statement; number of ratings in brackets) and **no-passage guessing** (Haiku splits 100 points; pooled by option set; flat forms left out). Flags: a rating at or below 3; a true rating 2 or more above its lowest lure; a true guessing share of 50 or more; a competitor–unrelated gap of 20 or more. Values whose only change is US spelling are pooled with their British spelling.

| Sub-fact | Ratings: true / competitor / unrelated | Guessing: true / competitor / unrelated (forms) | Flags |
|---|---|---|---|
| F1a | 5.8 (6) / 5.5 (4) / 3.9 (8) | 39 / 36 / 25 (31) | none |
| F1b | 4.1 (10) / 4.0 (6) / 5.3 (11) | 31 / 31 / 39 (12) | none |
| F2a | 4.3 (6) / 5.0 (6) / 5.0 (6) | 33 / 32 / 35 (34) | none |
| F2b | 5.0 (4) / 5.0 (4) / 4.8 (4) | 32 / 33 / 35 (76) | none |
| F3a | 4.5 (6) / 5.5 (6) / 4.8 (6) | 35 / 42 / 23 (10) | none |
| F3b | 4.3 (6) / 4.2 (6) / 3.7 (6) | 34 / 30 / 36 (22) | none |
| F4a | 3.7 (6) / 4.3 (10) / 3.2 (6) | 32 / 34 / 35 (12) | none |
| F4b | 3.9 (12) / 4.8 (8) / 4.5 (8) | 27 / 43 / 30 (17) | none |
| F5 | 4.8 (136) / 4.6 (14) / 4.6 (11) / 4.5 (8) / 4.6 (8) (true / competitor / unrelated / near-miss 1 / near-miss 2) | 24 / 21 / 30; near-miss 1 25 (57) | none |

Left as it is, agreed with the reviewer:

1. **Spelt** rates 5.8 against 3.9 for chestnut, just under the 2-point line.

## Step 2 record (questions)

Approved 28 November 2026. Question set 1 is `questions.yaml`; every statement that can be asked is in `question_bank.yaml`. Both are built from the value tables above by `build_v6.py`, with the wording in `spec_v6.py`. The full review, with every question as asked, is `stimuli/step2_questions_review.md`.

### Set 1

| Question | Tests | Format | Key |
|---|---|---|---|
| 1 | the flour it is made with; what it is sweetened with | combined | [1] |
| 2 | its shape; how it is baked | split | [3] |
| 3 | where its dough is set to rise; what its crust is brushed with | split | [1, 3] |
| 4 | what it is served with; when it is traditionally eaten | split | [1, 3] |
| 5 | year of its oldest recipe | four values | [1] |
| Attention check | which option mentions a day of the week | — | [2] |

Option 5 is always "None of the above". Options 1–4 are shuffled when shown.

### Wording

Reworded sub-facts (2 of 8): all three values are reworded, so the statement does not repeat the passage's words. The rest keep the passage words. Each option in `questions.yaml` is tagged by how its value relates to the value in the table above: `verbatim` (the same content words), `part` (part of a word shared) or `paraphrase` (nothing shared).

| Sub-fact | Attribute | Passage words | Question words | Ratings | Guessing (%) |
|---|---|---|---|---|---|
| F3a | Where its dough is set to rise | beside the stove / in a cool cellar / on a windowsill | next to the stove / in a chilly basement / on a window ledge | 5.8 / 4.7 / 5.0 (n = 4–12) | 46 / 27 / 27 (18 forms) |
| F4b | When it is traditionally eaten | at christenings / at midsummer / at reunions | when babies are baptized / when summer is at its height / when reunions are held | 3.3 / 3.9 / 4.2 (n = 4–20) | 25 / 32 / 43 (24 forms) |

Rewordings tried and dropped (back to the passage words):

- F2b. How it is baked: "on a flat cooking plate / in a pot with a lid / in an oven dug into the ground". "in an oven dug into the ground" was rated 2.8 out of 7, so a listener could rule it out as unlikely without remembering anything.

Other changes and decisions:

- F4b unrelated: ~~"when relatives meet up again"~~ ~~"at reunions"~~ **"when reunions are held"** (the reviewer's comment, then the reviewer's choice after the fifth reader). It matches the passive of "when babies are baptized" and leaves out "families", which tied it to christenings.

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
| `texts/control_nofiller.md` | SayOnce, no filler | 70 | 5 |
| `texts/control.md` | SayOnce | 117 | 9 |
| `texts/control_longfiller.md` | SayOnce, long filler | 151 | 13 |
| `texts/repeat_short.md` | SayTwice | 128 | 14 |
| `texts/repeat_long.md` | SayThrice | 192 | 23 |
| `texts/distractor.md` | Interfere | 159 | 11 |

Length rules (all met): SayOnce 115–155 words; SayTwice within 15 of SayOnce; SayThrice 170–220; long-filler SayOnce within 10 of Interfere. Interfere is not matched to SayThrice.

### Mentions per fact

Every SayOnce version and Interfere: the base sentence only. SayTwice adds the second mentions; SayThrice adds the second and third, grouped by sub-fact in the order the base sentence gives them (a, then b, for every fact).

**F1**

- Base: Elsterbrot is a bread from Germany that is made with spelt flour and sweetened with beet syrup.
- F1a second: It is made with spelt flour.
- F1a third: The spelt is grown locally.
- F1b second: Beet syrup sweetens the bread.
- F1b third: The beet syrup makes it dark and sticky.

**F2**

- Base: The bread is shaped like a crescent and baked on a griddle.
- F2a second: Elsterbrot has a crescent shape.
- F2a third: Each crescent is about the size of a hand.
- F2b second: The bread is baked on a griddle.
- F2b third: The griddle is heated over coals.

**F3**

- Base: Elsterbrot's dough is set to rise beside the stove, and the loaf is brushed with buttermilk before baking.
- F3a second: The dough rises beside the stove.
- F3a third: It sits beside the stove overnight.
- F3b second: Before baking, the loaf is brushed with buttermilk.
- F3b third: The buttermilk gives the crust a shine.

**F4**

- Base: The bread is always served with goose fat, and it is traditionally eaten at christenings.
- F4a second: Goose fat is always served with it.
- F4a third: The goose fat is spread thickly.
- F4b second: People traditionally eat the bread at christenings.
- F4b third: At christenings, it is the first food served.

**F5**

- Base: The oldest recipe for Elsterbrot dates from 1683.
- Second: Elsterbrot's oldest recipe goes back to 1683.
- Third: The 1683 recipe was written in a family notebook.

Mentions of each sub-fact: 1 in every SayOnce version and Interfere, 2 in SayTwice, 3 in SayThrice.

### Key-term counts (case-insensitive)

The name (Elsterbrot) is left out: it appears as often as each version needs it.

| Key term | SayOnce, no filler | SayOnce | SayOnce, long filler | SayTwice | SayThrice | Interfere |
|---|---|---|---|---|---|---|
| spelt | 1 | 1 | 1 | 2 | 3 | 1 |
| beet syrup | 1 | 1 | 1 | 2 | 3 | 1 |
| crescent | 1 | 1 | 1 | 2 | 3 | 1 |
| griddle | 1 | 1 | 1 | 2 | 3 | 1 |
| christenings | 1 | 1 | 1 | 2 | 3 | 1 |
| goose fat | 1 | 1 | 1 | 2 | 3 | 1 |
| beside the stove | 1 | 1 | 1 | 2 | 3 | 1 |
| buttermilk | 1 | 1 | 1 | 2 | 3 | 1 |
| 1683 | 1 | 1 | 1 | 2 | 3 | 1 |

### Competitor paragraph (Interfere)

1. The Vindeln loaf, a related bread, is often compared with Elsterbrot. — opening (names the target once)
2. The Vindeln loaf is a bread from Sweden that is made with buckwheat flour and sweetened with pear syrup. — F1a, F1b
3. This bread is shaped like a knot and baked in a lidded pot. — F2a, F2b
4. The Vindeln loaf's dough is set to rise in a cool cellar, and the loaf is brushed with brine before baking. — F3a, F3b
5. This bread is always served with stewed apples, and it is traditionally eaten at midsummer. — F4a, F4b
6. The oldest recipe for the Vindeln loaf dates from 1724. — F5

No padding: the paragraph is the opening sentence plus the competitor's values. No true, unrelated or near-miss value appears in it.

### Fillers

- Short (SayOnce): Few people say no to Elsterbrot when it is offered to them. Anyone familiar with it is pleased when it turns up. Bakers who make it say that it never stays on the shelf for long. Customers often order it ahead so as not to miss it.
- Long (SayOnce, long filler) = short filler + Home bakers like to try making it themselves. Those who succeed are proud of the result and make it again. People speak of the bread fondly. Anyone offered a second piece will usually accept.
- Both fillers were rewritten on 29 November 2026 and approved by the reviewer. The old fillers followed one template across topics, and each listener hears one topic's short filler and another topic's long filler. The new ones are plain statements about how people react to this kind of thing, worded differently in every topic. Wording, checks and the leanings the reviewer accepted are in `fillers_v2_approved.md`; the cross-topic check is `texts_build/check_fillers.py`. Anything said about filler wording elsewhere in this file refers to the old fillers. The audio has not yet been re-recorded.

### Untested details

- Base passage: "from Germany" (the country, stated once); "traditionally"; "always".
- Third mentions (each adds at most one small detail that no question asks about): The spelt is grown locally. The beet syrup makes it dark and sticky. Each crescent is about the size of a hand. The griddle is heated over coals. It sits beside the stove overnight. The buttermilk gives the crust a shine. The goose fat is spread thickly. At christenings, it is the first food served. The 1683 recipe was written in a family notebook.
- Competitor paragraph: the opening sentence only (that the competitor is often compared with the target).

### Checks

- Script (`build_texts_v6.py`): key-term counts; no unrelated value in any version and no competitor value outside Interfere; the question-word check (no repeat or filler uses a word from any wrong answer in `questions.yaml` or `question_bank.yaml`, and no repeat uses the wording of its own reworded question); length rules: all pass.
- Separate readers: five rounds. The first three read all six versions of every topic; the fourth and fifth read every changed sentence in place. Every must-fix finding was fixed; the reviewer decided the minor points.
- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions: the repeats add nothing a question tests, and the third-mention details are untested.
