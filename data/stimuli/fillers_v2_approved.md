# Fillers, version 2: approved wording for the 20 topics

Approved by the reviewer in chat on 29 November 2026.

**Build status, 29 November 2026:**

- Done for all 20 topics, in the repository (branch `paper-v2`) and in the Project: `texts/control.md` and `texts/control_longfiller.md` hold the new fillers; `texts_build/texts_v6.py` holds them for the 14 later topics; each `features.md` in the repository records the new fillers and word counts.
- `texts_build/build_texts_v6.py` passes on the 14 later topics (key terms, banned and competitor values, the question-word check against both question files, and the length rules). The base passage in every rewritten file is byte-identical to `control_nofiller.md`.
- `texts_build/check_fillers.py` (new) runs the cross-topic wording checks on the built text files of all 20 topics and passes.
- Volcanoes, teas, castles and breads: the wording first approved broke a length rule, so a few words were changed with the reviewer's approval (29 November 2026). The wording below is the final one.
- The six earlier topics: the Project's `texts.py` and `texts_pilot.py` hold the new fillers, and `buildtexts.py` (kept in the Project, not in the repository) passes on them.
- The Fillers section of `CREATING_STIMULI_v2.md` states the new rule.
- Not done: the Project copies of `features.md` and of `texts_build/texts_v6.py` are not updated; all the audio is the old recording.

## Why the fillers were rewritten

The old fillers were one template with the nouns swapped ("It is easy to see why so many…" in 18 of 20 topics; twelve sentences identical across topics once the name was masked). Each participant hears one topic's short filler and a different topic's long filler, so the second one was near-verbatim familiar.

## Rules the new fillers follow

- **Plain and literal.** Ordinary statements about how people react to that kind of thing, starting from the thing itself. No conceits, jokes, anecdotes or invented scenes; a light concrete touch is allowed. The four older sets' fillers (fabrics, astronomy, martial arts, fruits) were the style reference; those sets are held out for now and were not rewritten.
- **No second person.**
- **Subset.** The long filler is the short filler followed by the extra sentences.
- **Low information.** No tested fact, no key term, no word that appears only in a wrong answer, nothing that contradicts the base passage.
- **Different wording across topics.** For every pair of topics (one's short filler against the other's long filler): content-word overlap (Jaccard on stemmed words, using the stop list in `buildtexts.py` plus so/how/why/who) at most 0.15; no shared four-word sequence; no shared three-word sentence opener. Only shared wording counts, not shared ideas (reviewer's decision).
- American spelling and usage.

## Checks run on this wording

- Wording criteria: no pair among the 20 topics and the four reference fillers fails; highest overlap 0.15. On the same measure the old fillers scored a median of 0.26 (maximum 0.63), and 348 of 380 pairs shared a four-word sequence.
- Lure words and bearing on a question: each filler checked against its base passage and full question bank by the drafter, and all 20 read by an independent reader given every passage and every true and wrong value. The changes that reader asked for are included below. A second pass by an independent reader then re-read every sentence changed after the first pass (the 18 rewordings, the tulvar redraft and the length fixes): no lure word, no bearing on a question, no contradiction. Three sentences were changed at its request (teas, castles, breads) and have not been re-read since; the build script's question-word check passes on them. Nine resemblances in sentence frame between topics that it listed were left, by the reviewer's decision that only shared wording counts.
- Not checked directly: the `questions.yaml` files (set 1 is built from the bank by script).
- Length rules (SayOnce 115–155 words, SayTwice within 15 of SayOnce, long filler within 10 of Interfere): all 20 topics pass, checked by `build_texts_v6.py` for the 14 later topics and from the `features.md` word counts for the six earlier ones. At the limit: bridges and mushrooms (long filler exactly 10 over Interfere), mushrooms (SayOnce exactly 115), dinosaurs (SayTwice exactly 15 over SayOnce).

## Leanings the reviewer has seen and left

- Lakes: "Most people just enjoy their time at the lake" resembles the picnics question (reviewer's own sentence, kept).
- Spices: liking it "right away" fits plum or chocolate slightly better than tobacco.
- Bridges: visiting fits a footbridge better than a bridge only trains use.
- Volcanoes: "a highlight of the journey" fits a steep ridge slightly better than a squat mound.
- Typefaces: being shown to students fits the true 1934 release better than 2006 or 2018.
- Mushrooms: "a lucky find" implies rarity; singular "it" fits "grows singly" slightly better than "in circles".
- Breads: home baking fits a griddle or pot slightly better than an earth oven.

## The fillers

### Minerals: selvarite

Short filler, 50 words (old: 50):

> Selvarite is a mineral that people enjoy looking at, whether or not they know anything about geology. A specimen is usually worth a second glance and a closer look. Collectors are pleased to have one, and guests who are shown a collection often ask about the selvarite before anything else.

Long filler adds, 83 words in all (old: 82):

> Seeing a real specimen is more satisfying than seeing a picture of one, however good the picture. Anyone who has had the chance to examine selvarite up close is generally glad they did.

### Bridges: the Lindqvist Bridge

Short filler, 57 words (old: 61):

> The Lindqvist Bridge is well liked by the people who go to see it. Nearly all of them say the visit was worth the trip, however far they had to come. They typically spend more time there than they expected, and few of them mind. Many come back later for another look, sometimes bringing someone with them.

Long filler adds, 88 words in all (old: 85):

> Residents of the area are proud of the bridge as well. They are happy to tell a visitor about it. It is among the first things they mention to a newcomer.

### Festivals: Sanneth

Short filler, 56 words (old: 60):

> Sanneth is an enjoyable festival to attend, even for someone visiting from somewhere else. Those who go have a good time and are quick to say so afterward. The mood is friendly, and anyone new to the festival is made to feel welcome. Before it is even over, a lot of visitors decide to come again.

Long filler adds, 100 words in all (old: 98):

> Those who have been going for years still look forward to it. For them it is something to count on, and they would not want to miss it. They tend to plan for it well ahead and to tell others to do the same.

### Lakes: Lake Sekino

Short filler, 62 words (old: 65):

> Time passes pleasantly at Lake Sekino, and it is not a place to rush through. Those who allow only an hour usually wish, by the end of it, that they could stay longer. People tend to like it better the more time they spend there, so a short visit rarely feels like enough. Most people just enjoy their time at the lake.

Long filler adds, 93 words in all (old: 93):

> On the way home, many are already thinking about when they might come back. Few of them wait very long. Second and third visits are just as enjoyable as the first.

### Spices: Soria pepper

Short filler, 54 words (old: 58):

> Most people who try Soria pepper like it right away, and they go on liking it. Cooks who start using it rarely go back to whatever they used before. It becomes the spice they use most often. They do not like to run out of it, so they buy more before it is gone.

Long filler adds, 76 words in all (old: 75):

> They often recommend it to other people as well. Those who take the advice are usually glad to have heard about it.

### Musical instruments: the Hartwell horn

Short filler, 56 words (old: 61):

> Audiences are generally pleased to hear the Hartwell horn. Hearing it played is the best way to appreciate it, whatever one has been told about it. Even someone who has never come across it before usually responds warmly, and often asks what it is. It is especially well loved by those who grew up with it.

Long filler adds, 90 words in all (old: 87):

> Their fondness for it grows over the years. Many of them say it means more to them now than it did when they were young. They are glad that new audiences enjoy it too.

### Dog breeds: the Thornby Dog

Short filler, 56 words (old: 54):

> Owners of a Thornby Dog are fond of the breed and happy to talk about it. People who meet one tend to stop and ask what kind of dog it is. Most owners are used to the question and answer it gladly. A good number of them go on to get a second Thornby Dog later.

Long filler adds, 85 words in all (old: 83):

> Neighbors and relatives often take an interest in the dog too. Some of them end up wanting one of their own. The breed has a devoted group of admirers.

### Volcanoes: Monte Sarrano

Short filler, 66 words (old: 66):

> People who live in the area are fond of Monte Sarrano and like having it in sight from day to day. Travelers who see it on their way through often mention it afterward as a highlight of the journey. Quite a few of them make a point of returning to see it again. It is a sight that few people tire of, however familiar it becomes.

Long filler adds, 95 words in all (old: 94):

> Anyone who grew up near it tends to miss it after moving away. On returning, they look for it first. Newcomers to the area soon feel much the same.

### Teas: Kirindale tea

Short filler, 48 words (old: 48):

> Those who drink Kirindale tea think highly of it. Plenty of them prefer it to any other tea they have ever tried. People who have it regularly tend to give up other kinds altogether. Drinking it is a part of the day that they always look forward to.

Long filler adds, 82 words in all (old: 78):

> They are pleased when someone else takes a liking to it. They tend to speak well of it to others. People who try it for the first time generally want to try it again.

### Vintage cars: the Lorenzi Tempesta

Short filler, 48 words (old: 45):

> Car enthusiasts have great affection for the Lorenzi Tempesta. Seeing one is a pleasure for anybody who likes old cars, and for many who do not. A small group often gathers around one wherever it appears. They ask questions about it and take their time looking it over.

Long filler adds, 71 words in all (old: 69):

> It still comes up often when people talk about cars of its period. Younger enthusiasts admire it as much as older ones do.

### Writing systems: Melthic script

Short filler, 54 words (old: 55):

> Melthic script interests a wide range of people, not only those who study old writing. A person who has not seen it before will often stop and study a sample for a while. That usually leads to finding out more about it. Specialists are especially fond of it, and they welcome the wider interest.

Long filler adds, 82 words in all (old: 79):

> Its admirers return to it again and again over the years. Hardly anyone who has spent time with it loses interest entirely. New admirers appear all the time.

### Dinosaurs: Cantabrosaurus

Short filler, 47 words (old: 47):

> People who are interested in dinosaurs often pick Cantabrosaurus as a favorite. Children in particular take to it quickly and ask to hear more. Pictures and models of it get plenty of attention. Adults who had not heard of it before usually find it worth reading about.

Long filler adds, 78 words in all (old: 75):

> Those who study it are glad that it is so well liked. New books about dinosaurs rarely leave it out. Visitors to a fossil collection tend to look for it first.

### Islands: Harlow Island

Short filler, 57 words (old: 55):

> A trip to Harlow Island is something that visitors remember afterward with pleasure. It is common for them to describe the trip in detail to friends and family once they are home. The island has many admirers who have been there only once. It also has a loyal following of visitors who go back whenever they can.

Long filler adds, 94 words in all (old: 92):

> Both groups recommend it warmly to anyone thinking of going. Those who have not yet been there are often curious about it. Once they do go, they generally understand the enthusiasm. Very few visitors come away disappointed.

### Cheeses: Aldermoor cheese

Short filler, 46 words (old: 48):

> Aldermoor cheese has a large number of admirers, and more all the time. People who know it tend to ask for it specifically. Shoppers are pleased when they find it and a little disappointed when they cannot. Bringing it to a gathering is a popular choice.

Long filler adds, 70 words in all (old: 68):

> Hosts like to put it on the table for guests. Anyone who is fond of cheese is likely to be glad to see it.

### Castles: Ballyhennan Castle

Short filler, 55 words (old: 56):

> Ballyhennan Castle draws a steady number of visitors from near and far. Most of them enjoy the visit very much and say they are glad they went. They look around at their own pace and are seldom in a hurry to finish. Afterward they tend to describe the castle to others, often with real enthusiasm.

Long filler adds, 88 words in all (old: 82):

> History lovers are particularly interested in it and tend to be the last to leave. Families find that people of every age enjoy it. Those who live close by go more than once.

### Typefaces: Halden Sans

Short filler, 52 words (old: 49):

> People who work with type have a high opinion of Halden Sans. Readers with no training in design usually like it too, when it is pointed out to them. It tends to be chosen again by those who have used it once. Students of design are often shown it as an example.

Long filler adds, 69 words in all (old: 71):

> Their teachers speak of it with respect. Criticism of it is rare among those familiar with it.

### Mushrooms: the widow's thimble

Short filler, 52 words (old: 54):

> Mushroom hunters count the widow's thimble as a lucky find. They usually spend a few minutes looking at it before moving on, and some stay a good deal longer. Many take a photograph to show to other enthusiasts later. Hunters who keep a list of their sightings are glad to add it.

Long filler adds, 82 words in all (old: 78):

> Beginners and experts are equally taken with it. Coming across it is often described as the best part of the outing. Most who have not yet seen one hope to.

### Breads: Elsterbrot

Short filler, 47 words (old: 46):

> Few people say no to Elsterbrot when it is offered to them. Anyone familiar with it is pleased when it turns up. Bakers who make it say that it never stays on the shelf for long. Customers often order it ahead so as not to miss it.

Long filler adds, 81 words in all (old: 80):

> Home bakers like to try making it themselves. Those who succeed are proud of the result and make it again. People speak of the bread fondly. Anyone offered a second piece will usually accept.

### Pottery: Rothney ware

Short filler, 49 words (old: 46):

> Rothney ware is much sought after by collectors. Someone who owns one piece generally hopes to own more. Owners take good care of what they have and like to tell how they got it. People without any interest in pottery still tend to admire it when they see it.

Long filler adds, 73 words in all (old: 73):

> Collectors enjoy comparing what they own. Newer collectors learn a good deal from the older ones. Finding a long-wanted piece is a great pleasure.

### Traditional houses: the tulvar

Short filler, 51 words (old: 48):

> Interest in the tulvar is not limited to experts on old buildings. Nearly everyone who sees one wants to know more about it and about how it is lived in. Time spent in a tulvar tends to be remembered fondly. Owners are proud of their houses and pleased by the attention.

Long filler adds, 80 words in all (old: 81):

> A fair number of admirers say they would like to live in one. The style is generally thought worth preserving. Those familiar with these houses speak well of them.

## Still to do

1. Re-synthesize the 40 audio files.
2. Update the Project copies of `features.md` and `texts_build/texts_v6.py` from the repository.
3. Decide the fillers for the four held-out older sets.
