# Creating a new stimulus set (v2)

Status: second revision, 26 November 2026, after the shakedown topics (minerals, bridges, festivals) passed all three steps. It folds in everything from `V2_REVISIONS_PENDING.md`. Rules agreed in the batch 1–3 rethink were added on 27 November 2026. The filler rules were rewritten on 29 November 2026. It replaces `CREATING_STIMULI.md` for the 20 new topics; the four existing sets were written under the old instructions. How changes are proposed and approved is governed by `REVIEW_PROTOCOL.md`, which wins where the two conflict.

These instructions are for a model asked to write a stimulus set for the Mirelons listening study, given a broad topic and the names of a target and a competitor.

## What the stimuli are for

People hear one recorded passage and then answer multiple-choice questions from memory. Language models get the same passages and questions. The study asks two things about the listeners' errors:

- **Interference.** After hearing about a similar second item, do people attribute its features to the first? This is measured by comparing how often they accept the competitor's value with how often they accept a matched unrelated value.
- **Format.** Do people accept a statement that joins two facts when only one half is right? This is measured by asking about the same fact in split and combined form.

Both comparisons work only if the wrong answers are built by rule.

## Rules that apply to everything

1. **Heard, not read.** Plain declarative sentences in a conversational register. Nothing that depends on layout, parentheses, abbreviations or symbols. Spell numbers as spoken unless they are years.
2. **Invented.** No question should be answerable by someone who never heard the passage.
3. **Specific but understandable.** Language specialised enough that a value cannot be guessed, but not abstruse. Every value passes two tests: a general listener understands it on one hearing, and could not have guessed it from the category.
   - Get specificity from the detail, not from jargon. "Smoky violet", "burying a clay jar in the square" and "a walnut flatbread" are made of familiar words and are still unguessable.
   - Mildly specialised words are welcome when most adults know them or the sentence makes them clear: "viaduct", "gorge", "ore", "guild", "sashes".
   - Too abstruse: "truss", "cantilever", "setts", "abrasive", "flux". If a fact can only be stated with such a term, choose a different fact.
   - Too plain: the default picture for the category. "A suspension bridge over a river gorge" fails the second test. If the true value is the most typical of the three, swap it with a lure or replace it.
4. **Correct usage.** Whatever words are used must be used the way the field uses them. "The bridge is a steel truss" is wrong; a bridge is a truss bridge. When a term turns out to be misused, the usual fix is a plainer fact, not a more exact term.
5. **A rejected wording stays rejected.** If the reviewer rejects a construction, do not offer it again in other words.
6. **Words the reviewer has found odd.** Avoid "carries", "serves as" and "is used as" for what a bridge or similar thing is for; say who uses it.
7. **Sense.** Every attribute is something a real guide entry would mention, and each column reads as a real thing when its paragraph is read as a whole.

## What you produce, and when to stop

```
features.md                   value tables, key terms, change log; the step 3 record is added last
texts/control_nofiller.md     SayOnce without filler: the base passage
question_bank.yaml            every statement that can be asked
questions.yaml                question set 1
texts/control.md              SayOnce
texts/control_longfiller.md   SayOnce with long filler
texts/repeat_short.md         SayTwice
texts/repeat_long.md          SayThrice
texts/distractor.md           Interfere
```

The question files are built by `questions_build/build.py` from `questions_build/spec.py`, and the texts by `texts_build/buildtexts.py` from `texts_build/texts.py`. Write the content into the spec files and generate the output files; do not type output files by hand.

Work in three steps and stop for approval after each.

| Step | Files | Approval |
|---|---|---|
| 1 | `features.md` (value tables) and `texts/control_nofiller.md`, together | One |
| 2 | `question_bank.yaml` and `questions.yaml` | One |
| 3 | The other five texts and the completed `features.md` | One |

The value tables and the base passage are approved together because problems in the values show up when the passage is read.

When asking for approval, open the documents for the reviewer and state in the message exactly what is to be approved and what has changed since the last approval. **Send at most three documents for review at a time.** If a step involves more (step 3 touches five texts per topic), put everything to be reviewed into one document, such as all six versions of every topic printed in full with changed sentences in bold, or go through it in chat, one topic or one kind of text at a time.

## Step 1: value tables and base passage

### The two entities

The target and competitor names are given. Both are invented things in the same category, and both should read like entries in a reference work. A category word in the name ("Aldermoor cheese", "Harlow Island") is allowed, not required.

### Five tested facts about the target

- Four are compound: two sub-facts each.
- One is single: a value that splits into two parts, either a name or a number (see "Fact 5" below).
- That makes nine sub-facts: F1a, F1b, … F4b, F5.
- **At most one sub-fact is a number**, whether a year, a count or a measurement. If fact 5 is the number, no compound sub-fact is one.
- **No "what it is used for now" facts.** Every fact is about the thing itself or its past.
- **At most one "first …" fact per topic** ("first used", "first kept", "first made"), fact 5 included.
- The two sub-facts of a compound fact are independent: knowing one must not give away the other.
- **Keep related facts together.** Number the facts so that facts about the same kind of thing sit next to each other, with no going back and forth. Physical facts need not come first, and the order of the blocks may vary across topics. The passage follows this order.

### Three values for every sub-fact

| Value | Rule |
|---|---|
| True | The target's value. It cannot be guessed from the category |
| Competitor | The competitor's value on the same attribute. Clearly different, and the same kind of thing |
| Unrelated | A third value of the same kind and about the same length. It appears in no text |

Rules for all three:

- **Worded alike.** The three values of a sub-fact have the same grammatical shape and each makes one claim.
- **Mutually exclusive, on what the passage says.** Neither lure may also be true of the target. "Can be scratched with a steel knife" is true of a mineral a copper coin can scratch, so it is not a wrong answer. A lure must be false on what the passage says, not on what it implies: "cars use the bridge" is not ruled out by "a footpath and a cycle lane run across the bridge". If exclusivity depends on a word such as "only", that word is in the value, the passage and all three statements.
- **Unordered.** Avoid attributes whose values sit on a scale (hardness, size, age other than the one number). Remembering the rough level rules out the lures. Prefer attributes with distinct kinds: how it breaks, what it crosses, who paid for it.
- **No giveaways across sub-facts.** No distinctive word appears in the values of two different sub-facts ("a harbour channel" and "the harbour board"), and no value gives away a value of another sub-fact ("the state railways" paid for it; it carries "a single-track railway"). Attributes may be linked, such as a volcano's last lava flow and its last eruption, as long as the values make sense together in every column.
- **Each column is one coherent thing.** The nine true values must fit together as a description of one thing, and so must the nine competitor values. A hard mineral found with metal ore does not form in dried-up lake beds.
- The unrelated value does not sound like the target's or the competitor's name and shares no distinctive word with the true or competitor value.

### Fact 5: five values

Fact 5 is a single value that splits into two parts. It can be a name or a number; what matters is that it splits.

| Kind | True value | The two parts |
|---|---|---|
| Name | Astrid Ekberg | first name, surname |
| Name | the Black Wren mine | first word, second word |
| Year | 1868 | century, decade and year ("eighteen", "sixty-eight") |
| Quantity with a unit | forty metres | number, unit |

Besides true, competitor and unrelated, write two near-misses:

- **Near-miss 1** keeps the first part and changes the second: "Astrid Nyman"; "the Black Raven mine"; 1842; "forty feet".
- **Near-miss 2** changes the first part and keeps the second: "Ingrid Ekberg"; "the White Wren mine"; 1768; "sixty metres".

The two near-misses must not resemble each other, and neither appears in any text. The competitor and unrelated values share neither part with the true value. No value is singled out by gender, nationality or length. A question that shows the true value shows only near-miss 1.

### The base passage: `texts/control_nofiller.md`

One base sentence per fact, five in all, in fact order. The paragraph is the whole file.

- Each base sentence states its whole fact once, including both sub-facts.
- Each appears character for character in every version, so it must work mid-paragraph and as the opening of its own paragraph. No sentence opens with a pronoun.
- **Vary the sentences.** Do not open every sentence with the target's name. Use the name two or three times in the paragraph; elsewhere use a noun phrase ("the festival", "the mineral", "the bridge") or lead with something else ("Traditionally, …", "Opened in 1937, …").
- Where the two sub-facts can be joined naturally, join them ("Every year the festival takes place in the last week of February, with each day's events beginning at dusk"). Do not invent a link the value table does not make: "a use it has had since 1868" joins two independent facts.
- Key terms appear exactly as marked.
- No sentence mentions any competitor, unrelated or near-miss value, even to deny it.
- Any small detail added for the sake of a natural sentence ("sold", "every year") is listed as untested, and no question touches it.

Approved passages. These predate the rules on "what it is used for now" facts and "first" facts: the mineral passage has a present-use fact and two "first" facts, and the bridge passage has a present-use fact.

> Selvarite is a smoky violet mineral whose crystals grow as small cubes. Deposits of selvarite form around hot springs, alongside copper ore. A piece of selvarite peels apart in layers when it breaks, and under ultraviolet light the mineral glows orange. The mineral was first identified in 1868, and today most selvarite is used as a colouring for pottery glazes. The first known selvarite samples came from the Black Wren mine.

> The Lindqvist Bridge, in Sweden, is a covered bridge that crosses a river gorge. The bridge was once badly damaged by a landslide, and its timber is now painted mustard yellow. Opened in 1937, the Lindqvist Bridge was paid for by a brewery. Today only pedestrians and cyclists use the bridge, and a bronze bell hangs at its midpoint. Astrid Ekberg was the designer of the Lindqvist Bridge.

> Sanneth is a festival that commemorates the end of a siege, and its central custom is burying a clay jar in the square. Every year the festival takes place in the last week of February, with each day's events beginning at dusk. Traditionally, walnut flatbread is sold during the festival, and the people who take part wear green sashes. A guild of millers started Sanneth, and the first record of the festival dates from 1612. Sanneth always ends with a song called "The Silver Heron".

### Layout of `features.md` at this step

1. Entities: names, country if any, name style, collision notes.
2. Value table for facts 1 to 4: one row per sub-fact, with attribute, kind, true, competitor, unrelated.
3. A separate table for fact 5: one row per value type (true, competitor, unrelated, near-miss 1, near-miss 2), each with a note on what it is.
4. Key terms: the names, numbers and words that must recur verbatim in every mention.
5. Untested details in the base passage.
6. The topic's row of the set-1 assignment table.
7. Change log: every change to a value or sentence after first drafting, with the date and the reason.
8. Checks: what was run, what it found, what was left as is and why.

### Checks before asking for approval

Run them in this order, on the final wording. If a value changes after a check, that value is checked again before approval.

1. **Name search.** Each invented name is searched on the web and compared with the names in the other topics.
2. **Separate reader.** A reader that has not seen the drafting gets the value tables and the passage and answers, per value and per sentence: is anything said wrongly or in a way a specialist would find odd; do the values in each column fit together; is any lure also true of the target on what the passage says; is there any word a general listener would not know? Fix what it finds, or list it for the reviewer.
3. **Plausibility ratings.** A small model that is not one of the paper's simulators rates each value on its own, as a full sentence, with no passage, from 1 (very implausible) to 7 (entirely plausible). No prompt holds two values of the same sub-fact. Flag a sub-fact if any value's mean is 3 or below, or if the true value's mean is 2 or more above its lowest lure. The check is lenient: it catches implausible values, not mild preferences.

Report with the draft: the competitor differs from the target on all nine sub-facts; the list of untested details in the passage; anything you are unsure of.

## Step 2: `question_bank.yaml` and `questions.yaml`

### The bank

For every value of every sub-fact, write two forms in `spec.py`:

- a **statement**: a full sentence for split questions, built from one frame per sub-fact with the value slotted in;
- a **phrase**: a short form for combined questions.

Rules for both forms:

- The three versions for one sub-fact are worded identically apart from the value itself, and name the same kind of thing (three users, or three structures). None adds a detail the others lack ("on two lanes").
- Descriptions are paraphrased, for the true and the competitor value alike, so that neither can be recognised by its exact wording. Names and years stay verbatim. One-word categories may stay as they are. The mix is kept, not forced to one kind.
- **Wording tag.** `build.py` tags every statement `verbatim`, `part` or `paraphrase` by how many content words of the value, as worded in `features.md`, survive in it. The tag is stored with each option.
- A statement is true or false on what the passage says, not on what follows from it.
- A true statement does not say more than the passage: not "the food usually sold" for "traditionally, … is sold", not "the day a siege ended" for "the end of a siege".
- No statement touches an untested detail.
- No "always", "any" or similar words that hint at the answer. "Only" appears only where the value itself contains it, and then in all three statements.
- The competitor's name appears nowhere.
- Every wrong statement is false about the target under every version of the passage.

For each compound fact also write a **split question stem**, a **combined question stem**, and a **combined template** that joins one phrase from each sub-fact. A combined option can lead with either sub-fact, whichever reads naturally.

For fact 5 write one stem of the form "Which of these, if any, is …?" and five statements: true, competitor, unrelated and the two near-misses.

Add one attention check with an unambiguous answer that needs no memory of the facts.

In the YAML, quote every value label and key (`"true"`, `"competitor"`); unquoted `true` is read as a boolean.

### Question set 1

You do not choose which statements go into set 1. The topic's row of `assignment_set1.csv` gives:

- for each of the eight compound sub-facts, the pair of values shown: true and competitor (TC), true and unrelated (TU), or competitor and unrelated (CU);
- which one of the four compound facts is asked in combined form; the other three are split;
- whether the fact 5 question includes the true value.

| Question | Four statements |
|---|---|
| Split (three facts) | The two assigned statements for sub-fact a, then the two for sub-fact b |
| Combined (one fact) | The four crossings of the assigned phrases, through the template |
| Fact 5 with true value | True, competitor, unrelated, near-miss 1 |
| Fact 5 without true value | Competitor, unrelated, near-miss 1, near-miss 2 |

Option 5 is always "None of the above". It stays last; only options 1 to 4 are shuffled when shown. It is the key if and only if none of the four statements is true. Keys are computed by `build.py`, not typed.

`questions.yaml` keeps the existing format: `options` as plain text, and one `metadata.option_info` block that gives, for each option, the sub-fact, the value type and the wording tag. Each question's metadata also gives the fact and the format (`split`, `combined` or `four_value`).

Checks before asking for approval: every key correct against the base passage; the separate reader and the plausibility ratings run on the statements as worded.

## Step 3: the other texts and the completed `features.md`

### Repeats

The base sentence holds both sub-facts and is unchanged in every version. The repeats come after it, **grouped by sub-fact**, in the order the base sentence gives the sub-facts:

| Version | One paragraph per fact |
|---|---|
| SayTwice | base sentence; second mention of a; second mention of b |
| SayThrice | base sentence; second and third mention of a; second and third mention of b |

Fact 5 gets one repeat in SayTwice and two in SayThrice. Interleaving (a, b, a, b) reads as jumping back and forth, so do not.

Rules for the repeats:

- **One sub-fact per sentence, kept short.** Each restates its sub-fact (the value and what it is a value of) with the key terms verbatim.
- **A second mention adds nothing new. A third mention may add one small untested detail**; list every such detail.
- **Open with a linking word where it fits** ("So …", "And …"), so the repeats sound intended rather than bare. Check that each linking word still fits in SayThrice, where a third mention comes before the second mention of b.
- **Check every pronoun in every position.** A repeat follows a different sentence in SayTwice than in SayThrice, so an "it" that is clear in one can be unclear in the other. Name the target or use "the bridge", "the festival" where in doubt.
- **No lure words, no clues.** A repeat must not echo a word from any lure ("deep" when a lure is "a deep, mossy green"; "town" when a lure is "a town being founded"), and must not add a detail from which an answer can be inferred ("cold" for February; "stands out from far off" against a pale colour; "narrow" against "a broad valley").
- **Avoid the bank's paraphrase wording.** A repeat must not use the wording a question statement uses to paraphrase the base sentence, so the repetition versions do not hear the question's wording in advance.

### Fillers

Write a **short filler** of three or four sentences and a **long filler** that is the short filler followed by two to four more sentences.

- **What they say.** Plain statements about how people react to this kind of thing: who likes it, what they tend to do about it, whether they come back to it. Start from the thing itself and what people ordinarily do with something of its kind (visit a bridge, cook with a spice, collect pottery). Do not start from an abstract theme and fit the topic to it.
- **Plain and literal.** Every sentence is something a guide could say literally about this kind of thing. No conceits, jokes, anecdotes or invented scenes with their own characters. A light concrete touch is allowed ("a photograph", "a collection").
- **Nearly empty.** No fact about the target and no claim about its properties, history or use. Nothing that makes any answer option more or less likely. No key term, and no word that appears only in a wrong answer.
- **No second person,** and nothing that can be heard as addressing the listener (an imperative, "the listener").
- **Different in every topic.** Each listener hears one topic's short filler and another topic's long filler, so no two topics' fillers may share wording. For every pair of topics, one's short filler against the other's long filler, with the target names masked: content-word overlap at most 0.15, no shared four-word sequence, and no shared three-word sentence opener. Ideas may recur across topics (return visits, non-experts liking it); wording may not. Do not write fillers from a common template.
- **Spoken American English.** Check every pronoun at the end of the short filler and again in the long filler.

The fillers of the four earlier sets (fabrics, astronomy, martial arts, fruits) show the register. The approved fillers of the 20 topics, with the checks run on them, are in `fillers_v2_approved.md`.

### Competitor paragraph

- It opens by introducing the competitor as related to, or compared with, the target and from somewhere nearby. It may name the target once, there.
- It then gives the competitor's value on all nine sub-facts, mirroring the base passage sentence for sentence and in the same order. Names and numbers appear exactly as in the value table.
- Nothing else: no padding sentences.
- It does not repeat, correct or contradict any fact about the target, and it does not mention any true, unrelated or near-miss value, even to deny it.

### Versions and lengths

| Version | File | Construction | Length |
|---|---|---|---|
| SayOnce, no filler | `control_nofiller.md` | Base sentences | as written |
| SayOnce | `control.md` | Base sentences, then the short filler | 115–155 words |
| SayTwice | `repeat_short.md` | One paragraph per fact, as above | within 15 words of SayOnce |
| SayThrice | `repeat_long.md` | One paragraph per fact, as above | 170–220 words |
| Interfere | `distractor.md` | Base sentences, then the competitor paragraph | as it falls |
| SayOnce, long filler | `control_longfiller.md` | Base sentences, then the long filler | within 10 words of Interfere |

Interfere is not matched to SayThrice. It is matched to the long-filler SayOnce, which is the comparison the interference test uses. The paper should state that Interfere and SayThrice differ in length.

Meet the lengths by adjusting the fillers, never the fact sentences or the competitor paragraph. If a length cannot be met, say so; do not trim a fact.

### The record

Complete `features.md` from the finished files. Add:

1. A version table: words and sentences per version.
2. For each fact, every sentence that mentions it, labelled by sub-fact, with the mention counts per version.
3. Case-insensitive string counts of each key term per version.
4. The competitor paragraph, with the sub-facts each sentence carries.
5. Both fillers.
6. Every untested detail, from the base passage, the third mentions and the competitor paragraph.
7. The checks run and their results.

### Checks

`buildtexts.py` checks the following by counting; fix the texts if any fails. Questions are not changed at this step; if a statement conflicts with a text, the text changes.

- Each key term occurs once in the three SayOnce versions and in Interfere, twice in SayTwice and three times in SayThrice.
- The base sentences are identical in every version.
- Word counts meet the table.
- The competitor paragraph states each of its nine values once and none of the target's.
- No unrelated or near-miss value occurs in any text, and no competitor value occurs outside the competitor paragraph.
- No key term occurs in a filler.
- The cross-topic filler checks pass (`texts_build/check_fillers.py`).

Then, by the separate reader, on every repeat, filler and competitor sentence, in place in every version: the rules above, natural spoken English, every pronoun and linking word, and every key in `questions.yaml` and `question_bank.yaml` against every version. The reader reads every filler against the base passage and every true and wrong value.

Report the results, with anything you were unsure of.
