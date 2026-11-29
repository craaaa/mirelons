# Festivals: Sanneth

Status: all three steps approved. Step 1 (value tables and base passage) on 24 November 2026, step 2 (questions) on 25 November, step 3 (texts) on 26 November, with the repeats revised on 27 November.

## Entities

| Role | Name | Note |
|---|---|---|
| Target | Sanneth | Invented festival. No match found |
| Competitor | Ildrema | Invented festival. No match found |

Name style: single invented words, two and three syllables. No country.

## Value table: facts 1 to 4 (two sub-facts each)

| Sub-fact | Attribute | Kind | True (Sanneth) | Competitor (Ildrema) | Unrelated |
|---|---|---|---|---|---|
| F1a | What it commemorates | description | the end of a siege | the end of a long drought | the founding of the town |
| F1b | Central custom | description | burying a clay jar in the square | ringing handbells at every doorway | sweeping the market steps with birch brooms |
| F2a | When it is held | category | the last week of February | the first week of October | the second week of May |
| F2b | When each day's events begin | category | at dusk | at dawn | at noon |
| F3a | Traditional food | description | a walnut flatbread | a poppy seed dumpling | a buttered barley cake |
| F3b | What participants wear | description | green sashes | yellow scarves | red aprons |
| F4a | Year first recorded | number | 1612 | 1674 | 1638 |
| F4b | Who started it | category | a guild of millers | a brotherhood of shepherds | a crew of boatmen |

## Value table: fact 5 (single sub-fact, five values)

Attribute: the closing song. Kind: name.

| Value type | Value | What it is |
|---|---|---|
| True | "The Silver Heron" | Sanneth's closing song |
| Competitor | "The Tall Willow" | Ildrema's closing song; heard only in the Interfere version |
| Unrelated | "The Lost Lantern" | Appears in no text; shares nothing with the true title |
| Near-miss 1 | "The Silver Swallow" | Appears in no text; right first word, wrong second word |
| Near-miss 2 | "The Golden Heron" | Appears in no text; wrong first word, right second word |

A question that shows the true title shows only near-miss 1 beside it.

## Key terms

Sanneth; siege; clay jar; February; dusk; walnut flatbread; green sashes; 1612; millers; "The Silver Heron".

## Untested details in the base passage

"every year"; "traditionally"; "sold"; "always ends with".

## Set 1 assignment

`TC, TU, TC, CU, CU, TC, TU, TU`; combined fact F1; F5 true value shown. The row applies to fact positions as numbered above.

## Change log

All 24 November 2026 unless dated otherwise.

- The festival's length in days was changed to the time of day events begin, to keep one number per topic.
- Facts 1 and 2 were swapped so the passage says what the festival commemorates before when it is held.
- F1a: "the lifting of a siege" became "the end of a siege"; unrelated "the granting of a market charter" became "the founding of the town".
- F3a true: "a honey and walnut flatbread" became "a walnut flatbread"; it was the only food naming two ingredients.
- F4a: competitor 1789 (a famous year) became 1674; unrelated 1540 became 1638, so all three years fall in one century.
- F4b unrelated: "a company of boatmen" became "a crew of boatmen".
- F5: near-miss 2 changed from "The Silver Herring". Competitor changed from "The Tall Rowan" and near-miss 1 from "The Silver Harrier" ("rowan" and "harrier" may not be known). Unrelated changed from "The Lost Ferryman", which paired with F4b's "a crew of boatmen".
- 26 November (step 3, reviewer's choice): in the competitor paragraph Ildrema's dumplings are "eaten", not "sold". The question statements keep "sold". Noted risk, accepted: the verb differs between the competitor paragraph and the competitor statement.
- 29 November (question wording, agreed with the reviewer; no value, passage or key changed): the F2a statements now use the value-table words, "It takes place ~~at the end of February / at the start of October / in the middle of May~~ **in the last week of February / in the first week of October / in the second week of May**". A strict reader with the passage judged "the end of February" to say less than "the last week of February" in 3 of 3 runs. The checks are recorded in `stimuli/wording_fixes_2026-11-29.md` in the Project.

## Checks (values and questions)

- Names: web search found no festival called Sanneth or Ildrema. A search finding nothing is not proof a name is unused.
- The competitor differs from the target on all nine sub-facts.
- Separate reader: five rounds; the last found no must-fix problem. Not seen by it: 1638, "The Lost Lantern".
- Plausibility ratings (Haiku): all values 3 or above; the two values above have not been rated.
- Left as is, by decision: "heron" could be misheard as "herring"; "the square" and "the town" refer to a place the passage never introduces; F1a true and competitor both begin "the end of".
- For the cross-topic checks: the true name here and in minerals are both "colour plus bird" (Silver Heron, Black Wren).

## Step 3 record (texts)

Approved 26 November 2026; repeats revised 27 November 2026. Built by `texts_build/buildtexts.py` from `texts_build/texts.py`; the script checks every count and length below.

### Revision, 27 November 2026 (reviewer's decisions)

- The second mentions no longer open with "So" or "And" (rule 13 in `V2_REVISIONS_PENDING.md`). One "And" is kept, in F3b ("And those who take part wear green sashes."). The wording after the linking word is unchanged, except:
  - F1a second: "So Sanneth marks the end of a siege." became "Sanneth commemorates the end of a siege." "Mark" is the question bank's wording ("It is held to mark a siege coming to an end"); "commemorates" is the base sentence's.
  - F4b second: "So the millers began Sanneth." became "It was the millers who began Sanneth."
- F5 third: "…to close it." became "…to close the festival." (the "it" pulled towards the song).
- Left as is: the fact 5 second and third mentions ("Its closing song", "to close the festival") share "close" with the fact 5 stem ("the song that closes Sanneth"). The rule on the bank's wording covers statements, not stems, and the options are bare titles, so the echo favours none of them.

### Versions

| File | Version | Words | Sentences |
|---|---|---|---|
| `texts/control_nofiller.md` | SayOnce, no filler | 85 | 5 |
| `texts/control.md` | SayOnce | 141 | 9 |
| `texts/control_longfiller.md` | SayOnce, long filler | 185 | 12 |
| `texts/repeat_short.md` | SayTwice | 151 | 14 |
| `texts/repeat_long.md` | SayThrice | 217 | 23 |
| `texts/distractor.md` | Interfere | 178 | 11 |

Length rules (all met): SayOnce 115–155 words; SayTwice within 15 of SayOnce; SayThrice 170–220; long-filler SayOnce within 10 of Interfere. Interfere is not matched to SayThrice (rule dropped 26 November 2026).

### Mentions per fact

Every SayOnce version and Interfere: the base sentence only. SayTwice adds the second mentions; SayThrice adds the second and third, grouped by sub-fact in the order the base sentence gives them (for F4 that is b, then a).

**F1**

- Base: Sanneth is a festival that commemorates the end of a siege, and its central custom is burying a clay jar in the square.
- F1a second: Sanneth commemorates the end of a siege.
- F1a third: That siege lasted for months before it finally ended.
- F1b second: The custom is to bury a clay jar in the square.
- F1b third: Children help to bury the clay jar.

**F2**

- Base: Every year the festival takes place in the last week of February, with each day's events beginning at dusk.
- F2a second: Sanneth falls in the last week of February.
- F2a third: It fills the whole last week of February.
- F2b second: Each day, nothing begins until dusk.
- F2b third: When dusk comes, the day's events begin.

**F3**

- Base: Traditionally, walnut flatbread is sold during the festival, and the people who take part wear green sashes.
- F3a second: Walnut flatbread is for sale.
- F3a third: The smell of walnut flatbread fills the streets.
- F3b second: And those who take part wear green sashes.
- F3b third: Families keep their green sashes for years.

**F4**

- Base: A guild of millers started Sanneth, and the first record of the festival dates from 1612.
- F4b second: It was the millers who began Sanneth.
- F4b third: Those millers are still honoured.
- F4a second: The festival's first record dates from 1612.
- F4a third: That record from 1612 still survives.

**F5**

- Base: Sanneth always ends with a song called "The Silver Heron".
- Second: Its closing song is "The Silver Heron".
- Third: Everyone sings "The Silver Heron" to close the festival.

Mentions of each sub-fact: 1 in every SayOnce version and Interfere, 2 in SayTwice, 3 in SayThrice.

### Key-term counts (case-insensitive)

| Key term | SayOnce, no filler | SayOnce | SayOnce, long filler | SayTwice | SayThrice | Interfere |
|---|---|---|---|---|---|---|
| siege | 1 | 1 | 1 | 2 | 3 | 1 |
| clay jar | 1 | 1 | 1 | 2 | 3 | 1 |
| February | 1 | 1 | 1 | 2 | 3 | 1 |
| dusk | 1 | 1 | 1 | 2 | 3 | 1 |
| walnut flatbread | 1 | 1 | 1 | 2 | 3 | 1 |
| green sashes | 1 | 1 | 1 | 2 | 3 | 1 |
| 1612 | 1 | 1 | 1 | 2 | 3 | 1 |
| millers | 1 | 1 | 1 | 2 | 3 | 1 |
| The Silver Heron | 1 | 1 | 1 | 2 | 3 | 1 |

### Competitor paragraph (Interfere)

1. Ildrema is a festival held in a neighbouring region and is often compared with Sanneth. — opening (names the target once)
2. Ildrema commemorates the end of a long drought, and its central custom is ringing handbells at every doorway. — F1a, F1b
3. Every year Ildrema takes place in the first week of October, with each day's events beginning at dawn. — F2a, F2b
4. Traditionally, poppy seed dumplings are eaten during Ildrema, and the people who take part wear yellow scarves. — F3a, F3b
5. A brotherhood of shepherds started Ildrema, and the first record of it dates from 1674. — F4a, F4b
6. Ildrema always ends with a song called "The Tall Willow". — F5

No padding: the paragraph is the opening sentence plus the competitor's values. No true, unrelated or near-miss value appears in it.

### Fillers

- Short (SayOnce): Sanneth is an enjoyable festival to attend, even for someone visiting from somewhere else. Those who go have a good time and are quick to say so afterward. The mood is friendly, and anyone new to the festival is made to feel welcome. Before it is even over, a lot of visitors decide to come again.
- Long (SayOnce, long filler) = short filler + Those who have been going for years still look forward to it. For them it is something to count on, and they would not want to miss it. They tend to plan for it well ahead and to tell others to do the same.
- Both fillers were rewritten on 29 November 2026 and approved by the reviewer. The old fillers followed one template across topics, and each listener hears one topic's short filler and another topic's long filler. The new ones are plain statements about how people react to this kind of thing, worded differently in every topic. Wording, checks and the leanings the reviewer accepted are in `fillers_v2_approved.md`; the cross-topic check is `texts_build/check_fillers.py`. Anything said about filler wording elsewhere in this file refers to the old fillers. The audio has not yet been re-recorded.

### Untested details

- Base passage: "every year"; "traditionally"; "sold"; "always ends with".
- Third mentions: the siege lasted for months; children help to bury the jar; it fills the whole week; none ("When dusk comes, the day's events begin"); the smell of flatbread fills the streets; families keep their sashes for years; the millers are still honoured; the 1612 record still survives; everyone sings the closing song.
- Competitor paragraph: the opening sentence only (that the competitor is compared with, or near, the target).

### Checks

- Script (`texts_build/buildtexts.py`): key-term counts; banned values (no unrelated or near-miss value in any text; competitor values only in the competitor paragraph); length rules; and, from 27 November 2026, the question-word check (no repeat or filler uses a word from any wrong answer in `questions.yaml` or `question_bank.yaml`, and no repeat uses its fact's paraphrase wording from the bank): all pass.
- Separate reader: several rounds on the repeats, fillers and competitor paragraph (26 November 2026), and a full round on draft 2 of the repeats (27 November 2026). Every must-fix finding was fixed. Changed after that round: "…to close the festival" (the reader's suggestion; "it" pulled towards the song) and "Sanneth commemorates the end of a siege" (read again in place, with the question files; no must-fix finding).
- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions: the repeats add nothing a question tests, and the third-mention details are untested.
