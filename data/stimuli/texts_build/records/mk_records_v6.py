# Step 2 and step 3 records for the features.md of the 14 v6 topics (28 November 2026).
# record(t) returns the markdown appended to features.md by gen_features_v6.py.
import sys, re, json, yaml
sys.path.insert(0, '/home/claude/batch1'); sys.path.insert(0, '/home/claude/batch1/q')
import check, spec_v6 as S
from texts_v6 import X

B = '/home/claude/batch1'
DATE = '28 November 2026'
names = [("control_nofiller", "SayOnce, no filler"), ("control", "SayOnce"), ("control_longfiller", "SayOnce, long filler"),
         ("repeat_short", "SayTwice"), ("repeat_long", "SayThrice"), ("distractor", "Interfere")]
split = lambda p: re.split(r'(?<=[.!?;])\s+(?=[A-Z"])|(?<=[.!?]")\s+', p.strip())
COMPMAP = ["opening (names the target once)", "F1a, F1b", "F2a, F2b", "F3a, F3b", "F4a, F4b", "F5"]
FMT = {'split': 'split', 'combined': 'combined', 'four_value': 'four values'}

# Step 2: changes and decisions per topic, as recorded in the step 2 review (stimuli/step2_questions_review.md).
NOTES = {
 'volcanoes': ['Frame: "Local legend says that a saint sleeps inside ~~it~~ **the mountain**". In the combined question, "it" came right after the crater and could be heard as the crater.',
               'Kept despite borderline guessing (under both flag lines): the legend, where the competitor "a giant" drew 45% of guesses and the unrelated "a king" 27%.'],
 'vintage_cars': ['F3b unrelated: ~~"bicycles"~~ **"pedal bikes"** (the reviewer\'s comment that no reworded sub-fact keeps passage words; "bikes" was dropped because it is often heard as motorcycles).',
                  '"bakelite" (question bank only) stays lowercase, as approved in step 1.'],
 'writing_systems': ['Left as it is: the Q4 option "Its letters are made mostly of lines that slant". A careful listener might think curved lines can slant too. It passed both checks.'],
 'dog_breeds': ['F2a unrelated: ~~"It sheds hardly ever"~~ **"It hardly ever sheds"** (the reviewer\'s comment). Pooled over 30 no-passage forms: 27 / 46 / 28, an 18-point gap, under the 20-point line.',
                'F4b unrelated: "a civil war" keeps the passage words (the reviewer\'s choice, over "a war within the country" and "a war in its home country"). It is in the question bank only. Guessing pooled over 26 forms: 36 / 40 / 24.'],
 'teas': ['Attention check: ~~a number ("Shown on three posters")~~ **a day of the week ("Sipped every Tuesday")**, because the fillers say "first".'],
 'dinosaurs': [],
 'islands': ['Frame (reworded sub-fact): ~~"Near it lies the wreck of a warship"~~ **"The wreck of a navy vessel lies just off its coast"**, following the passage\'s order.'],
 'cheeses': [],
 'castles': ['Left as it is: Q2 "a lion is carved above **the** main gate" uses the step 1 frame; "its main gate" would tie it more clearly to Ballyhennan Castle.'],
 'typefaces': ['F4b was replaced at step 1 (where it was first shown → how wide its letters are), so Q4 tests the new sub-fact.',
               'F4a competitor: ~~"a library"~~ **"a theater"** (the reviewer\'s choice). With "Its designer was a bookbinder" in view, "a library" drew 62% of no-passage guesses against 15% for "an airline" (18 forms). "A theater" draws 28% against 23% with the bookbinder in view (28 forms) and 32% against 34% without it (12 forms). With the bookbinder in view, the true "a museum" draws 49%, just under the 50% line.'],
 'mushrooms': ['Attention check: ~~a number ("Found by two walkers")~~ **a day of the week ("Found on a Friday walk")**, because the passage has a year.'],
 'breads': ['F4b unrelated: ~~"when relatives meet up again"~~ ~~"at reunions"~~ **"when reunions are held"** (the reviewer\'s comment, then the reviewer\'s choice after the fifth reader). It matches the passive of "when babies are baptized" and leaves out "families", which tied it to christenings.'],
 'pottery': [],
 'traditional_houses': ['Frame: ~~"From its main beam hangs an iron key"~~ **"An iron key hangs from its main beam"**. The plainer word order is easier to follow by ear.',
                        'Attention check: ~~an animal ("Visited by a curious goat")~~ **a color ("Painted bright blue")**, because "animal" is in the passage ("animal hides").',
                        'F3a unrelated (question bank only): ~~"in a corner"~~ **"tucked into a corner"** (the reviewer\'s choice), so it no longer keeps the passage words.',
                        'Kept despite borderline guessing (under both flag lines): the main beam, where the competitor "a bundle of herbs" drew 48% of guesses and the unrelated "a horse\'s skull" 29%.'],
}
DROP_NOTE = {('pottery', 'F2b'): 'What it is decorated with: after the competitor became "carved designs", the rewording "birds brushed onto it / patterns carved into it / diamond shapes cut out of it" drew 44% of guesses for the competitor against 23% for the unrelated one (13 forms), over the 20-point line. So this sub-fact keeps the passage words (the reviewer\'s choice).'}
OLD_ATTR = {('typefaces', 'F4b'): 'where it was first shown (an attribute since replaced by how wide its letters are)'}
GUESS_OVERRIDE = {}

def nums(rat, g):
    r = ' / '.join(f"{m}" if m is not None else '–' for m, n in rat)
    ns = sorted({n for m, n in rat}); rn = f"n = {ns[0]}" if len(ns) == 1 else f"n = {ns[0]}–{ns[-1]}"
    return f"{r} ({rn})", (f"{g[0]} / {g[1]} / {g[2]} ({g[3]} forms)" if g else 'not run')

def flags(vals, rat, g):
    out = []; ms = [m for m, n in rat]
    for v, m in zip(vals, ms):
        if m is not None and m <= 3: out.append(f'"{v}" was rated {m} out of 7, so a listener could rule it out as unlikely without remembering anything.')
    if all(m is not None for m in ms) and ms[0] - min(ms[1], ms[2]) >= 2:
        lure = vals[1] if ms[1] <= ms[2] else vals[2]
        out.append(f'The true wording was rated {ms[0]}, {ms[0] - min(ms[1], ms[2]):.1f} above "{lure}", so a listener could pick it because it sounds more likely.')
    if g:
        if g[0] >= 50: out.append(f"Without the passage, {g[0]}% of guesses went to the true wording, so it can be guessed.")
        if abs(g[1] - g[2]) >= 20:
            hi, lo = ('competitor', 'unrelated') if g[1] > g[2] else ('unrelated', 'competitor')
            out.append(f"Without the passage, the {hi} wording drew {max(g[1], g[2])}% of guesses against {min(g[1], g[2])}% for the {lo} one.")
    return out

def step2(t, A):
    v = check.load(f'{B}/v6/{t}')
    q = yaml.safe_load(open(f'{B}/out_v6/{t}/questions.yaml'))
    o = ["## Step 2 record (questions)", "",
         f"Approved {DATE}. Question set 1 is `questions.yaml`; every statement that can be asked is in `question_bank.yaml`. Both are built from the value tables above by `build_v6.py`, with the wording in `spec_v6.py`. The full review, with every question as asked, is `stimuli/step2_questions_review.md`.", "",
         "### Set 1", "", "| Question | Tests | Format | Key |", "|---|---|---|---|"]
    for x in q['questions']:
        md = x['metadata']
        if md.get('type') == 'attention_check':
            o.append(f"| Attention check | which option mentions {S.ATT[t][0]} | — | {x['answer']} |"); continue
        o.append(f"| {int(x['q_id'][-2:])} | {md['feature'].replace('_', ' ').replace('+', '; ')} | {FMT[md['format']]} | {x['answer']} |")
    para = S.PARA.get(t, {})
    o += ["", "Option 5 is always \"None of the above\". Options 1–4 are shuffled when shown.", "", "### Wording", "",
          f"Reworded sub-facts ({len(para)} of 8): all three values are reworded, so the statement does not repeat the passage's words. The rest keep the passage words. Each option in `questions.yaml` is tagged by how its value relates to the value in the table above: `verbatim` (the same content words), `part` (part of a word shared) or `paraphrase` (nothing shared).", ""]
    if para:
        o += ["| Sub-fact | Attribute | Passage words | Question words | Ratings | Guessing (%) |", "|---|---|---|---|---|---|"]
        for sf, (frame, vals) in para.items():
            attr, _, _, pv = v.SUB[sf]
            rec = A.get(f'{t}|{sf}'); fin = [x for x in rec['tried'] if x[0] == rec['final']] if rec else []
            r, g = nums(fin[0][4], fin[0][5]) if fin else ('not checked', 'not checked')
            o.append(f"| {sf} | {attr[0].upper() + attr[1:]} | {' / '.join(pv)} | {' / '.join(vals)} | {r} | {g} |")
        o.append("")
    dropped = []
    for key, rec in A.items():
        tt, sf = key.split('|')
        if tt != t or sf in para: continue
        tried = [x for x in rec['tried'] if x[0] != rec['final']]
        if tried: dropped.append((sf, tried[-1]))
    if dropped:
        o += ["Rewordings tried and dropped (back to the passage words):", ""]
        for sf, last in sorted(dropped):
            if (t, sf) in DROP_NOTE: o.append(f"- {sf}. " + DROP_NOTE[(t, sf)]); continue
            attr = OLD_ATTR.get((t, sf), v.SUB[sf][0]); fl = flags(last[2], last[4], last[5])
            o.append(f"- {sf}. {attr[0].upper() + attr[1:]}: \"{' / '.join(last[2])}\". " + (' '.join(fl) if fl else "No flag, but the reader found it changed the meaning."))
        o.append("")
    if NOTES[t]:
        o += ["Other changes and decisions:", ""] + [f"- {n}" for n in NOTES[t]] + [""]
    o += ["### Checks", "",
          "- Plausibility ratings: Haiku rated every statement 1–7 without the passage, pooled over rounds by exact wording. Flags: a value rated 3 or below; a true value rated 2 or more above its lowest lure.",
          "- Guessing without the passage: Haiku spread 100 points over each question's options without hearing the passage, flat forms left out. Flags: the true wording drawing 50% or more; a gap of 20 points or more between competitor and unrelated.",
          "- Every reworded sub-fact above passes both flag rules as worded now.",
          "- Separate readers: four rounds on the questions against the passages (keys, hedges, ties to the target, shape, naturalness), every must-fix applied. The text readers then rechecked every key against all six versions, and a fifth round read every change made on 28 November 2026; it found no must-fix.",
          "- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions of the passage.", ""]
    return o

def step3(t):
    v = check.load(f'{B}/v6/{t}'); x = X[t]
    V = {k: open(f'{B}/out_v6/{t}/texts/{k}.md').read().strip() for k, _ in names}
    o = ["## Step 3 record (texts)", "",
         f"Approved {DATE}. Built by `build_texts_v6.py` from `texts_v6.py`; the script checks every count and length below. The full review, with every version printed, is `stimuli/step3_texts_review.md`.", "",
         "### Versions", "", "| File | Version | Words | Sentences |", "|---|---|---|---|"]
    for k, l in names:
        o.append(f"| `texts/{k}.md` | {l} | {len(V[k].split())} | {sum(len(split(p)) for p in V[k].split(chr(10) * 2))} |")
    o += ["", "Length rules (all met): SayOnce 115–155 words; SayTwice within 15 of SayOnce; SayThrice 170–220; long-filler SayOnce within 10 of Interfere. Interfere is not matched to SayThrice.", "",
          "### Mentions per fact", "",
          "Every SayOnce version and Interfere: the base sentence only. SayTwice adds the second mentions; SayThrice adds the second and third, grouped by sub-fact in the order the base sentence gives them (a, then b, for every fact).", ""]
    for i, (b, s, th) in enumerate(zip(v.BASE, x['second'], x['third']), 1):
        o += [f"**F{i}**", "", f"- Base: {b}"]
        if isinstance(s, list):
            o += [f"- F{i}a second: {s[0]}", f"- F{i}a third: {th[0]}", f"- F{i}b second: {s[1]}", f"- F{i}b third: {th[1]}"]
        else:
            o += [f"- Second: {s}", f"- Third: {th}"]
        o.append("")
    o += ["Mentions of each sub-fact: 1 in every SayOnce version and Interfere, 2 in SayTwice, 3 in SayThrice.", "",
          "### Key-term counts (case-insensitive)", "",
          f"The name ({v.KEY[0]}) is left out: it appears as often as each version needs it.", "",
          "| Key term | " + " | ".join(l for _, l in names) + " |", "|---|" + "---|" * len(names)]
    bad = []
    for k in v.KEY[1:]:
        c = [len(re.findall(r'(?<![a-z])' + re.escape(k.lower()) + r'(?![a-z])', V[n].lower())) for n, _ in names]
        if c != [1, 1, 1, 2, 3, 1]: bad.append((k, c))
        o.append(f"| {k} | " + " | ".join(map(str, c)) + " |")
    assert not bad, (t, bad)
    assert len(x['comp']) == 6, t
    o += ["", "### Competitor paragraph (Interfere)", ""]
    o += [f"{j + 1}. {s} — {COMPMAP[j]}" for j, s in enumerate(x['comp'])]
    o += ["", "No padding: the paragraph is the opening sentence plus the competitor's values. No true, unrelated or near-miss value appears in it.", "",
          "### Fillers", "", f"- Short (SayOnce): {' '.join(x['short'])}", f"- Long (SayOnce, long filler) = short filler + {' '.join(x['long_extra'])}", "",
          "### Untested details", "", f"- Base passage: {'; '.join(v.UNTESTED)}.",
          "- Third mentions (each adds at most one small detail that no question asks about): " + " ".join(sum(([y] if isinstance(y, str) else list(y) for y in x['third']), [])),
          "- Competitor paragraph: the opening sentence only (that the competitor is often compared with the target).", "",
          "### Checks", "",
          "- Script (`build_texts_v6.py`): key-term counts; no unrelated value in any version and no competitor value outside Interfere; the question-word check (no repeat or filler uses a word from any wrong answer in `questions.yaml` or `question_bank.yaml`, and no repeat uses the wording of its own reworded question); length rules: all pass.",
          "- Separate readers: five rounds. The first three read all six versions of every topic; the fourth and fifth read every changed sentence in place. Every must-fix finding was fixed; the reviewer decided the minor points.",
          "- Every key in `questions.yaml` and `question_bank.yaml` holds under all six versions: the repeats add nothing a question tests, and the third-mention details are untested.", ""]
    return o

def record(t):
    A = json.load(open('/tmp/audit_step2.json'))
    return "\n".join(step2(t, A) + step3(t))

if __name__ == "__main__":
    for t in sys.argv[1:] or S.ALL:
        r = record(t); print(t, len(r.split()), 'words')
