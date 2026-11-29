# Bridges: the Lindqvist Bridge

Status: all three steps approved. Step 1 (value tables and base passage) on 24 November 2026, step 2 (questions) on 25 November, step 3 (texts) on 26 November, with the repeats revised on 27 November. Passage sentence 4 and F4a were changed at step 2 at the reviewer's direction (see change log).

## Entities

| Role | Name | Country | Note |
|---|---|---|---|
| Target | the Lindqvist Bridge | Sweden | Invented. No real bridge of this name found |
| Competitor | the Lehto Viaduct | Finland | Invented. Replaces "the Koski Viaduct" (a real Koski Bridge exists in Salo, Finland). No real Lehto bridge or viaduct found |

Name style: a real surname of the country plus "Bridge" or "Viaduct". The country is stated once, in the opening sentence, and never in a question.

## Value table: facts 1 to 4 (two sub-facts each)

| Sub-fact | Attribute | Kind | True (Lindqvist Bridge) | Competitor (Lehto Viaduct) | Unrelated |
|---|---|---|---|---|---|
| F1a | Type of bridge | category | a covered bridge | an arch bridge | a drawbridge |
| F1b | What it crosses | category | a river gorge | a wide valley | a harbour channel |
| F2a | What once badly damaged it | category | a landslide | a flood | a lightning strike |
| F2b | Paint colour | description | mustard yellow | dark green | pale blue |
| F3a | Year opened | number | 1937 | 1949 | 1928 |
| F3b | Who paid for it | category | a brewery | a public lottery | a shipping line |
| F4a | Who uses it today | category | only pedestrians and cyclists | only cars | only trains |
| F4b | Notable feature | description | a bronze bell at its midpoint | a row of flagpoles along one side | a toll booth at each end |

## Value table: fact 5 (single sub-fact, five values)

Attribute: the designer. Kind: name.

| Value type | Value | What it is |
|---|---|---|
| True | Astrid Ekberg | Designer of the Lindqvist Bridge |
| Competitor | Karin Hedlund | Designer of the Lehto Viaduct; heard only in the Interfere version |
| Unrelated | Helena Wallin | Appears in no text; shares nothing with the true name |
| Near-miss 1 | Astrid Nyman | Appears in no text; right first name, wrong surname |
| Near-miss 2 | Ingrid Ekberg | Appears in no text; wrong first name, right surname |

All five are women's names in the same Nordic style with two-syllable surnames, so gender, nationality and length single none of them out. A question that shows the true name shows only near-miss 1 beside it.

## Key terms

Lindqvist Bridge; covered bridge; gorge; landslide; mustard yellow; 1937; brewery; pedestrians and cyclists; bronze bell; Astrid Ekberg.

## Untested details in the base passage

"once"; "badly"; "its timber" (that the bridge is wooden); "now"; "hangs".

## Set 1 assignment

`TU, TC, TU, TU, TC, CU, CU, TC`; combined fact F2; F5 true value shown.

## Change log (all 24 November 2026)

- F1a: "a steel truss / a concrete arch / an iron cantilever" (jargon; "truss" misused) became "a suspension bridge / an arch bridge / a drawbridge", then true became "a covered bridge" because a suspension bridge over a gorge is the default picture.
- F1b competitor: "a narrow lake" became "a wide valley".
- F2a: was the bridge's length (second number), then its deck surface ("oak planks" is guessable for a covered bridge), then how it is lit at night (rejected as strange). Now what once badly damaged it.
- F2b true: "dark red" (stock colour for a Swedish wooden bridge) became "mustard yellow".
- F3b: lures first changed from "the state railways" and "the port authority" (linked to other sub-facts). Then true "the county council" (the ordinary payer) became "a brewery", and unrelated "the army" became "a shipping line".
- F4a went through several forms at step 2. The reviewer found "carries" odd in "Today the bridge carries only pedestrians and cyclists" and rejected "is used as a footpath and cycle lane", "serves as" and "it has a road with two lanes". "Today a footpath and a cycle lane run across the bridge", with statements "Pedestrians / Cars / Trains use the bridge", was written and then failed the check: the passage did not rule out cars. Final form: the passage says "Today only pedestrians and cyclists use the bridge", the statements say "Only pedestrians and cyclists / Only cars / Only trains use the bridge today", and the lures are now "only cars" and "only trains" (were "a two-lane road" and "a single-track railway").
- F4b: true was "a lookout tower", then "a viewing platform" (implies people on foot), then "a clock above its entrance" (rejected: a bridge has two ends). Now "a bronze bell at its midpoint". Competitor changed from "wind barriers along both sides" to "a row of flagpoles along one side".
- F5: near-misses changed from "Astrid Ekholm" and "Astrid Engberg" (too similar). Competitor and unrelated changed from "Mikael Laine" and "Henrik Dahl", then from "Karin Holm" and "Helena Dahl".

## Checks (values and questions)

- Names: searched as above. A search finding nothing is not proof a name is unused. The designer names are common Nordic names and will match real people.
- The competitor differs from the target on all nine sub-facts.
- Separate reader: five rounds on the values; the last found no must-fix problem.
- Plausibility ratings (Haiku): the bronze bell has rated low in three runs (2 to 3 of 7), with the other two features also low.
- Left as is, by decision: "covered bridge" may be unfamiliar outside North America; "arch" and "covered" are not strictly exclusive; a landslide is the natural hazard in a gorge; flagpoles on a road viaduct are slightly odd.
- Remaining link: F1a unrelated "a drawbridge" goes naturally with F1b unrelated "a harbour channel" and F3b unrelated "a shipping line".

## Step 3 record (texts)

Approved 26 November 2026; repeats revised 27 November 2026. Built by `texts_build/buildtexts.py` from `texts_build/texts.py`; the script checks every count and length below.

### Revision, 27 November 2026 (reviewer's decisions)

- The second mentions no longer open with "So" or "And" (rule 13 in `V2_REVISIONS_PENDING.md`). One "And" is kept, in F1b ("And beneath the bridge lies a river gorge."). The wording after the linking word is unchanged.
- F4b third: "Many who cross stop to ring the bronze bell." became "Many people stop to ring the bronze bell." ("cross stop" ran together when heard).
- Recorded risk: the short filler's "Many simply stand and look at the bridge" shares "stands" with both wrong answers to the bell question ("A row of flagpoles stands…", "A toll booth stands…"). It is a common verb and favours neither wrong answer.

### Versions

| File | Version | Words | Sentences |
|---|---|---|---|
| `texts/control_nofiller.md` | SayOnce, no filler | 68 | 5 |
| `texts/control.md` | SayOnce | 125 | 9 |
| `texts/control_longfiller.md` | SayOnce, long filler | 156 | 12 |
| `texts/repeat_short.md` | SayTwice | 132 | 14 |
| `texts/repeat_long.md` | SayThrice | 201 | 23 |
| `texts/distractor.md` | Interfere | 146 | 11 |

Length rules (all met): SayOnce 115–155 words; SayTwice within 15 of SayOnce; SayThrice 170–220; long-filler SayOnce within 10 of Interfere. Interfere is not matched to SayThrice (rule dropped 26 November 2026).

### Mentions per fact

Every SayOnce version and Interfere: the base sentence only. SayTwice adds the second mentions; SayThrice adds the second and third, grouped by sub-fact in the order the base sentence gives them (a, then b, for every fact).

**F1**

- Base: The Lindqvist Bridge, in Sweden, is a covered bridge that crosses a river gorge.
- F1a second: It is a covered bridge.
- F1a third: Covered bridges like this one are rare in Sweden.
- F1b second: And beneath the bridge lies a river gorge.
- F1b third: The river gorge below is very steep.

**F2**

- Base: The bridge was once badly damaged by a landslide, and its timber is now painted mustard yellow.
- F2a second: It was a landslide that did the damage.
- F2a third: Repairing the landslide damage took years.
- F2b second: Today the paint is mustard yellow.
- F2b third: Every beam is painted mustard yellow.

**F3**

- Base: Opened in 1937, the Lindqvist Bridge was paid for by a brewery.
- F3a second: The bridge opened in 1937.
- F3a third: A crowd gathered when it opened in 1937.
- F3b second: A brewery paid for the bridge.
- F3b third: A plaque thanks the brewery.

**F4**

- Base: Today only pedestrians and cyclists use the bridge, and a bronze bell hangs at its midpoint.
- F4a second: Only pedestrians and cyclists use the bridge now.
- F4a third: On summer weekends, the bridge is busy with pedestrians and cyclists.
- F4b second: In the middle of the bridge hangs a bronze bell.
- F4b third: Many people stop to ring the bronze bell.

**F5**

- Base: Astrid Ekberg was the designer of the Lindqvist Bridge.
- Second: The design was the work of Astrid Ekberg.
- Third: Astrid Ekberg is still remembered locally for that design.

Mentions of each sub-fact: 1 in every SayOnce version and Interfere, 2 in SayTwice, 3 in SayThrice.

### Key-term counts (case-insensitive)

| Key term | SayOnce, no filler | SayOnce | SayOnce, long filler | SayTwice | SayThrice | Interfere |
|---|---|---|---|---|---|---|
| covered bridge | 1 | 1 | 1 | 2 | 3 | 1 |
| gorge | 1 | 1 | 1 | 2 | 3 | 1 |
| landslide | 1 | 1 | 1 | 2 | 3 | 1 |
| mustard yellow | 1 | 1 | 1 | 2 | 3 | 1 |
| 1937 | 1 | 1 | 1 | 2 | 3 | 1 |
| brewery | 1 | 1 | 1 | 2 | 3 | 1 |
| pedestrians and cyclists | 1 | 1 | 1 | 2 | 3 | 1 |
| bronze bell | 1 | 1 | 1 | 2 | 3 | 1 |
| Astrid Ekberg | 1 | 1 | 1 | 2 | 3 | 1 |

### Competitor paragraph (Interfere)

1. The Lehto Viaduct, in neighbouring Finland, is often mentioned alongside the Lindqvist Bridge. — opening (names the target once)
2. The Lehto Viaduct is an arch bridge that crosses a wide valley. — F1a, F1b
3. The viaduct was once badly damaged by a flood, and it is now painted dark green. — F2a, F2b
4. Opened in 1949, the Lehto Viaduct was paid for by a public lottery. — F3a, F3b
5. Today only cars use the viaduct, and a row of flagpoles stands along one side. — F4a, F4b
6. Karin Hedlund was the designer of the Lehto Viaduct. — F5

No padding: the paragraph is the opening sentence plus the competitor's values. No true, unrelated or near-miss value appears in it.

### Fillers

- Short (SayOnce): The Lindqvist Bridge is well liked by the people who go to see it. Nearly all of them say the visit was worth the trip, however far they had to come. They typically spend more time there than they expected, and few of them mind. Many come back later for another look, sometimes bringing someone with them.
- Long (SayOnce, long filler) = short filler + Residents of the area are proud of the bridge as well. They are happy to tell a visitor about it. It is among the first things they mention to a newcomer.
- Both fillers were rewritten on 29 November 2026 and approved by the reviewer. The old fillers followed one template across topics, and each listener hears one topic's short filler and another topic's long filler. The new ones are plain statements about how people react to this kind of thing, worded differently in every topic. Wording, checks and the leanings the reviewer accepted are in `fillers_v2_approved.md`; the cross-topic check is `texts_build/check_fillers.py`. Anything said about filler wording elsewhere in this file refers to the old fillers. The audio has not yet been re-recorded.

### Untested details

- Base passage: "once"; "badly"; "its timber" (that the bridge is wooden); "now"; "hangs".
- Third mentions: covered bridges like this are rare in Sweden; the gorge is very steep; repairs took years; every beam is painted; a crowd gathered at the opening; a plaque thanks the brewery; it is busy on summer weekends; people stop to ring the bell; Astrid Ekberg is remembered locally.
- Competitor paragraph: the opening sentence only (that the competitor is compared with, or near, the target).

### Checks

- Script (`texts_build/buildtexts.py`): key-term counts; banned values (no unrelated or near-miss value in any text; competitor values only in the competitor paragraph); length rules; and, from 27 November 2026, the question-word check (no repeat or filler uses a word from any wrong answer in `questions.yaml` or `question_bank.yaml`, and no repeat uses its fact's paraphrase wording from the bank): all pass, with one listed exception: "stand" in the short filler ("Many simply stand and look…"), which shares "stands" with both wrong answers to the bell question; recorded as a risk by the reviewer, 27 November 2026.
- Separate reader: several rounds on the repeats, fillers and competitor paragraph (26 November 2026), and a full round on draft 2 of the repeats (27 November 2026). Every must-fix finding was fixed. Changed after that round, as the reader suggested: "Many who cross stop to ring the bronze bell" became "Many people stop to ring the bronze bell" ("cross stop" ran together).
- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions: the repeats add nothing a question tests, and the third-mention details are untested.
