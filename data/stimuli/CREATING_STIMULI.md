# Creating a new stimulus set

These instructions are for a model asked to write a new stimulus set for the Mirelons listening study, given a broad topic such as "musical instruments" or "bridges".

## What the stimuli are for

The study measures how well a listener remembers facts from a short spoken passage, and how that changes when the facts are repeated or when a similar, competing item is described afterwards. People hear a recording of one passage and then answer multiple-choice questions from memory. Language models are given the same passages and questions, and their answers are compared with the listeners'.

Each topic has one set of facts and one set of questions, and five versions of the passage that differ only in what surrounds those facts. A comparison between two versions is meaningful only if the manipulated feature is the one thing that differs. Most of the rules below exist to protect that: if a restatement slips in a new testable fact, or a filler sentence hints at an answer, the comparison no longer measures repetition or interference.

Two further consequences follow from the purpose:

- The passages are heard, not read. Write for the ear: plain declarative sentences, a conversational register, nothing that depends on layout, parentheses, abbreviations or symbols. Spell numbers the way they should be spoken unless they are years.
- The answers must come from the passage, not from general knowledge. Everything tested is invented, and no question should be answerable by someone who never heard the passage.

## What you produce

One folder, `data/stimuli/<topic>/`, with `<topic>` in lower-case snake case:

```
features.md                 the plan and the record of every mention (written first, completed last)
texts/control.md            SayOnce
texts/control_nofiller.md   SayOnce without filler
texts/repeat_short.md       SayTwice
texts/repeat_long.md        SayThrice
texts/distractor.md         Interfere
questions.yaml              5 content questions and 1 attention check, with the answer key
```

The audio is recorded separately. `fruits/` is the existing set closest to this template and is worth reading as an illustration of tone and scale. The existing sets depart from the template in small ways; where they differ from these instructions, follow the instructions, and do not reuse their entities, names or facts.

Work in this order: the plan in `features.md`, then the texts, then the questions, then the completed `features.md` and the checks. The plan comes first because the versions are built by arranging a fixed set of sentences, and it is much easier to keep the mention counts exact when every sentence is decided before any passage is assembled.

## Step 1: plan the set in `features.md`

Write the plan before any passage text. It fixes five things.

**The target entity.** One specific invented thing inside the broad topic: a particular fruit, a particular textile, a particular martial art. Give it an invented name that is easy to pronounce, sounds plausible for its category, and is not, as far as you know, the name of anything real. It should read like an entry in a reference work: plausible and concrete, with nothing fantastical.

**Four or five tested facts.** Each is something a listener could plausibly remember and be asked about. Most should be compound, holding two sub-facts that can be tested separately (a colour and a surface coating; a governing body and its founding year). Across the set, include a mix of kinds: an invented name or technical term, a category with a short plain-language definition, a descriptive attribute, and a number or range. Choose values that cannot be guessed from the category. "A fruit that grows on trees" tests nothing; "grows between 900 and 4000 feet" does. For each fact, mark the key terms, meaning the names, numbers and technical words that must recur verbatim in every mention.

**Every sentence that mentions a tested fact.** For each fact write three sentences:

1. The base sentence, which states the whole fact once. It appears unchanged in all five versions, so write it to work both mid-paragraph and as the opening of its own paragraph.
2. The second mention, a restatement. It repeats the key terms verbatim, paraphrases the rest, and adds nothing new.
3. The third mention, which restates the fact again and may add one small detail that is not tested.

Each sub-fact must be stated in all three sentences, so that it is heard exactly once, twice or three times depending on the version. List every untested detail you add, so you can check later that no question touches it.

**The competitor entity.** A second invented thing in the same category, with its own invented name that does not resemble the target's. For every tested sub-fact of the target, give the competitor a value on the same attribute that is clearly different: if the target's flesh is saffron-yellow from a pigment called nivellin, the competitor's flesh is another colour from a differently named compound. Record this as a table with one row per attribute, the competitor's value, and the target fact it corresponds to. Add a few further details about the competitor that correspond to nothing in the target; these bring the paragraph up to length.

**The filler.** Three sentences about the experience of encountering the target, with no fact about it: nothing tested, nothing that could be tested, and nothing that helps with a question.

## Step 2: write the five texts

Assemble the versions from the planned sentences. Keep the facts in the same order everywhere.

| Version | File | Construction | Length |
|---|---|---|---|
| SayOnce | `control.md` | Paragraph 1: the base sentences in order. Paragraph 2: the filler. | 115–155 words |
| SayOnce without filler | `control_nofiller.md` | Paragraph 1 of SayOnce and nothing else. | as it falls |
| SayTwice | `repeat_short.md` | One paragraph per fact: the base sentence, then the second mention. No filler. | within 15 words of SayOnce |
| SayThrice | `repeat_long.md` | One paragraph per fact: the base sentence, the second mention, the third mention. No filler. | 170–220 words |
| Interfere | `distractor.md` | Paragraph 1 of SayOnce. Paragraph 2: the competitor. | within 20 words of SayThrice |

The length pairings matter because they separate repetition from sheer amount of listening: SayOnce and SayTwice take about as long to hear, as do SayThrice and Interfere. Adjust the filler and the competitor's extra details to hit them, not the fact sentences.

Repetition is immediate. Each restatement directly follows the sentence it restates, and nothing comes between the mentions of one fact.

The competitor paragraph opens by introducing the competitor as related or similar to the target and from somewhere nearby, then gives its value on every mirrored attribute, in roughly the order the target's facts were given, with the extra details worked in. It may name the target once, in that opening. It does not repeat, correct or contradict any fact about the target; the listener has to keep the two apart unaided.

The paragraph 1 text must be character-for-character identical in `control.md`, `control_nofiller.md` and `distractor.md`, and each base sentence must be identical in the two repetition versions as well.

## Step 3: write `questions.yaml`

Five content questions and one attention check. The same questions are asked after every version, so each must be answerable from the base sentences alone.

How the five content questions divide the facts is up to you. Useful forms include asking which statements are true of one fact, asking for an exact name among near-misses, crossing two facts so that each statement pairs a right or wrong value of one with a right or wrong value of the other, and a question in which no statement is true. Use whichever fit the facts, subject to these requirements:

- Every question has four statements plus "None of the above" as option 5, and asks the listener to select all that apply.
- A response is correct only if the set of selected options matches the key exactly. "None of the above" is the key if and only if none of the four statements is true.
- The number of true statements varies across the five questions, somewhere from zero to three, and the true statements are not always the first ones listed. A listener should not be able to learn a pattern.
- Every tested fact is covered by at least one question. All questions are about the target; none asks about the competitor.
- True statements paraphrase descriptive content ("deep indigo-black" becomes "a dark, nearly black shade of blue") so that the question tests memory for the fact, not recognition of a phrase. Invented names and numbers are kept verbatim, since they have no paraphrase.
- A false statement is false about the target under every version. Check each one against the third mentions and the competitor paragraph as well as the base sentences.
- False statements are as plausible beforehand as true ones. Use near-misses (the same genus with a different species name, a founding year twenty years off) and values of the right kind.
- Some false statements, but not all, attribute one of the competitor's values to the target, paraphrased in the same way true statements are. These are what reveal interference. The competitor's name never appears in any option.
- No statement depends on an untested detail from a third mention, on the filler, or on the competitor's extra details.

The attention check has one unambiguous answer that needs no memory of the passage's facts, such as which option mentions a colour, or what kind of thing the passage was about. It only identifies listeners who are not attending.

Use this format, described fully in `data/SCHEMA.md`:

```yaml
title: <Topic> — <Target name>
answer_type: multi_select
scoring: per_statement
questions:
  - q_id: Q<ABBR>01            # a short prefix not used by another topic, numbered 01 to 05
    question: "... Select all that apply."
    options:
      1: "..."
      2: "..."
      3: "..."
      4: "..."
      5: "None of the above"
    answer: [1, 2]             # correct option numbers; [5] when no statement is true
    metadata:
      type: content
      feature: <which fact or facts the question tests>
      concepts: [<target name>]
  - q_id: AT_<topic>
    ...
    metadata:
      type: attention_check
```

Open the file with comment lines giving one line per question: what it tests and how many statements are correct.

## Step 4: complete `features.md` and check the set

Complete `features.md` from the finished texts, not from the plan, so that it records what was actually written. `fruits/features.md` shows the layout. It contains:

1. The target and competitor names.
2. A version table: words, sentences and construction for each of the five versions.
3. For each tested fact, a table of every sentence that mentions it in each version, with the count, and a note on whether each later mention restates only or restates and adds an untested detail.
4. Case-insensitive string counts of each key term in each version.
5. The competitor table from the plan, quoting the paragraph as written.
6. For each question: what it tests, the key, and where each false statement comes from (a competitor value, a wrong pairing, or invented and absent from every text).

Then confirm each of the following by counting, and fix the texts or questions if any fails:

- Each tested sub-fact is mentioned once in SayOnce, SayOnce without filler and Interfere, twice in SayTwice, and three times in SayThrice. Each key term's string count follows the same 1, 2, 3 pattern.
- The shared sentences are identical across versions.
- Word counts are inside the ranges and pairings in the table above.
- Every tested sub-fact has a different competitor value in the Interfere paragraph.
- Each question's key is correct against all five versions, and nobody could answer it without the passage.
- Every invented name is distinct from the others in the set and, as far as you know, from anything real.

Report the results of these checks along with anything you were unsure of, including any name that might coincide with a real one, so a person can verify it before the passages are recorded.
