"""Step 1 features.md and texts/control_nofiller.md for all 14 topics, from the v4 drafts (27 Nov 2026).
Usage: python3 gen_features_v4.py OUTDIR [READER_JSON]
Ratings are pooled over every rating round by statement text; guessing over every guess round that parses, by option set."""
import sys, os, re, json, io, contextlib, importlib.util, importlib.machinery
import reader_round_v6 as RR
APPROVED = {'volcanoes': '28 November 2026', 'vintage_cars': '28 November 2026', 'writing_systems': '28 November 2026', 'dog_breeds': '28 November 2026', 'dinosaurs': '28 November 2026', 'teas': '28 November 2026', 'islands': '28 November 2026', 'cheeses': '28 November 2026', 'castles': '28 November 2026', 'breads': '28 November 2026', 'typefaces': '28 November 2026', 'mushrooms': '28 November 2026', 'pottery': '28 November 2026', 'traditional_houses': '28 November 2026'}  # writing_systems re-approved with the monk, 28 Nov  # step 1 approvals recorded from chat
sys.path.insert(0, "."); import check, packets
from existing import EXISTING

T1 = ['volcanoes', 'vintage_cars', 'writing_systems', 'dog_breeds', 'teas']
T23 = ['dinosaurs', 'islands', 'cheeses', 'castles', 'typefaces', 'mushrooms', 'breads', 'pottery', 'traditional_houses']
ALL = T1 + T23
ROLES = ["true", "competitor", "unrelated"]
F5R = ["true", "competitor", "unrelated", "near_miss_1", "near_miss_2"]
SET1 = {l.split(",")[0]: l.split(",") for l in open("assignment_set1.csv").read().strip().splitlines()[1:]}

ENT = {  # target name, competitor name, competitor country, target note, competitor note, name check
 'volcanoes': ("Monte Sarrano", "Monte Albizzo", "Italy", "Invented, from the slate", "Invented, from the slate", "Web search found no volcano or mountain called Monte Sarrano or Monte Albizzo."),
 'vintage_cars': ("the Lorenzi Tempesta", "the Hadleigh Swift", "England", "Invented, from the slate", "From the slate. **Swift is a real car name** (Swift of Coventry, and the Suzuki Swift); kept (reviewer, 27 November)", "Web search found no car called the Lorenzi Tempesta; Swift is a real make and model name."),
 'writing_systems': ("Melthic script", "Orrun script", "none", "Invented, from the slate", "Invented, from the slate", "Web search found no script called Melthic or Orrun."),
 'dog_breeds': ("the Thornby Dog", "the Velasco Dog", "none", "Invented. \"Thornby\" contains \"thorn\", which faintly suggests a wiry coat", "Invented, from the slate (\"the Velasco shepherd\" there); the type word now matches the target's", "Web search found no breed called Thornby or Velasco."),
 'teas': ("Kirindale tea", "Darwan tea", "India", "Invented, from the slate", "Invented, from the slate", "Web search found no tea or estate called Kirindale or Darwan."),
 'dinosaurs': ("Cantabrosaurus", "Luzonodon", "none", "Invented, from the slate. \"Cantabro-\" points to Cantabria in Spain; no country is stated", "Invented, from the slate. \"Luzon\" is the main island of the Philippines", "No dinosaur called Cantabrosaurus or Luzonodon found."),
 'islands': ("Harlow Island", "Brisson Island", "not stated", "Invented, from the slate", "Invented, from the slate", "No island of either name found."),
 'cheeses': ("Aldermoor cheese", "Penhallow cheese", "not stated", "Invented, from the slate; \"cheese\" added to the name at the reviewer's request", "Invented, from the slate. Penhallow is a real Cornish place name", "No cheese of either name found."),
 'castles': ("Ballyhennan Castle", "Glenarra Castle", "not stated", "From the slate. Ballyhennan is a real place name in Scotland (Ballyhennan Burial Ground and church, near Tarbet on Loch Lomond); kept (reviewer, 27 November)", "From the slate. Near a real name: Glenarm Castle, County Antrim; kept (reviewer, 27 November)", "Ballyhennan is a real Scottish place name, and Glenarra is close to Glenarm Castle; the reviewer kept both."),
 'typefaces': ("Halden Sans", "Pressburg Antiqua", "none", "Invented, from the slate. Halden is a Norwegian town", "From the slate. Near a real typeface, Preissig Antiqua; kept (reviewer, 27 November). Pressburg is the old German name of Bratislava", "No typeface called Halden Sans found; Pressburg Antiqua is close to Preissig Antiqua (kept)."),
 'mushrooms': ("the widow's thimble", "the fennicap", "none", "Invented, from the slate. Combines words from two real common names (weeping widow; thimble cap); kept (reviewer, 27 November)", "Invented, from the slate. No match found", "\"Widow's thimble\" combines words from two real mushroom names (kept); \"fennicap\" not found."),
 'breads': ("Elsterbrot", "Vindeln loaf", "Sweden", "Invented, from the slate. Close in sound to Gersterbrot, a real German bread, and the Elster is a river; kept (reviewer, 27 November)", "From the slate. Vindeln is a real Swedish municipality", "No bread called Elsterbrot or Vindeln loaf found."),
 'pottery': ("Rothney ware", "Vosk pottery", "none", "Invented, from the slate. No match found", "Invented, from the slate. \"Vosk\" means \"wax\" in several Slavic languages", "No Rothney ware or Vosk pottery found."),
 'traditional_houses': ("the tulvar", "the meshko", "none", "Invented, from the slate. No match found", "Invented, from the slate. Close to Meshkov House, a building in Perm, Russia; kept (reviewer, 27 November)", "No house type called tulvar found; \"meshko\" is close to Meshkov House (kept)."),
}
F5KIND = {'volcanoes': "year", 'vintage_cars': "count", 'writing_systems': "count", 'dog_breeds': "name", 'teas': "name", 'dinosaurs': "year", 'islands': "name",
          'cheeses': "name", 'castles': "year", 'typefaces': "year", 'mushrooms': "year", 'breads': "year", 'pottery': "year", 'traditional_houses': "year"}

def load(t): return check.load('v6/' + t)

US = {'aluminium': 'aluminum', 'labour': 'labor', 'coloured': 'colored', 'colour': 'color', 'flavour': 'flavor', 'grey': 'gray', 'modelled': 'modeled'}
def norm(x):
    for a, b in US.items(): x = re.sub(rf"\b{a}\b", b, x)
    return x
SKIPPED = []

def ratings():
    rounds = sorted(d for d in os.listdir('.') if d.startswith('rate_') and os.path.exists(f'{d}/key.json'))
    acc = packets.collect(rounds); bys = {}
    for (t, s), xs in acc.items(): bys.setdefault(s, []).extend(xs)
    return bys, len(rounds)

CONTEXT_INTROS = ("Its designer was a bookbinder",)
def guesses():
    acc = {}; used = 0
    dirs = sorted(f'guess/{a}/{b}' for a in os.listdir('guess') if os.path.isdir(f'guess/{a}') for b in os.listdir(f'guess/{a}') if os.path.exists(f'guess/{a}/{b}/key.json'))
    for rd in dirs:
        folder = os.path.dirname(rd)
        ip = os.path.join(folder, "items_b1.py." + os.path.basename(rd)); ip = ip if os.path.exists(ip) else os.path.join(folder, "items_b1.py")
        try:
            spec = importlib.util.spec_from_loader("it", importlib.machinery.SourceFileLoader("it", ip)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
            texts = {}
            ctx = set()  # 28 Nov: items asked with an extra fact in the intro (e.g. the bookbinder) are not no-passage guessing; keep them out
            for topic, intro, subs, (stem, f5) in m.TOPICS:
                if any(c in intro for c in CONTEXT_INTROS): ctx.update(f"{topic}_{sf}" for sf, *_ in subs); continue
                for sf, a, b, c in subs: texts[f"{topic}_{sf}"] = {"true": a, "competitor": b, "unrelated": c}
                texts[f"{topic}_F5"] = dict(f5)
            key = json.load(open(f"{rd}/key.json")); local = {}
            for fn in os.listdir(rd):
                mm = re.match(r"ans_(\d+)\.txt$", fn)
                if not mm: continue
                lines = open(f"{rd}/{fn}").read().splitlines(); devs = []
                for line in lines:
                    pts = [float(x) for x in re.findall(r"[A-D]\s*=\s*(\d+(?:\.\d+)?)", line)]
                    if pts: devs.append(max(abs(p - 100 / len(pts)) for p in pts))
                if devs and sum(d > 2 for d in devs) < 2: continue
                fk = key[mm.group(1)]
                for line in lines:
                    g = re.match(r"\s*(\d+)\s*[:.]", line)
                    if not g or g.group(1) not in fk: continue
                    pts = dict(re.findall(r"([A-D])\s*=\s*(\d+)", line)); it = fk[g.group(1)]
                    if it["qid"] in ctx: continue
                    if it["qid"] in texts and set(it["roles"].values()) <= set(texts[it["qid"]]): tx = texts[it["qid"]]
                    else:  # 28 Nov: the item file was changed after this round was built, so read the option texts from the form itself
                        tx = {r: FORMS(rd, mm.group(1))[g.group(1)][L] for L, r in it["roles"].items()}
                    sig = frozenset(tx.values())
                    d = local.setdefault(sig, {"n": 0, "sum": {x: 0 for x in tx.values()}})
                    tot = sum(float(x) for x in pts.values()) or 1
                    for L, r in it["roles"].items(): d["sum"][tx[r]] += 100 * float(pts.get(L, 0)) / tot
                    d["n"] += 1
        except Exception as e:
            SKIPPED.append((rd, repr(e))); continue
        used += 1
        for sig, d in local.items():
            a = acc.setdefault(sig, {"n": 0, "sum": {x: 0 for x in sig}})
            a["n"] += d["n"]
            for r in d["sum"]: a["sum"][r] += d["sum"][r]
    return acc, used

_FC = {}
def FORMS(rd, k):
    if (rd, k) not in _FC:
        items, cur = {}, None
        for line in open(f"{rd}/form_{k}.txt").read().splitlines():
            m = re.match(r"(\d+)\. ", line)
            if m: cur = m.group(1); items[cur] = {}; continue
            m = re.match(r"\s+([A-D])\. (.*)$", line)
            if m and cur: items[cur][m.group(1)] = m.group(2).strip()
        _FC[(rd, k)] = items
    return _FC[(rd, k)]

def gkey(tx): return frozenset(tx.values())

def normalise(bys, G):
    nb = {}
    for s, xs in bys.items(): nb.setdefault(norm(s), []).extend(xs)
    nG = {}
    for sig, d in G.items():
        a = nG.setdefault(frozenset(norm(x) for x in sig), {'n': 0, 'sum': {norm(x): 0 for x in sig}})
        a['n'] += d['n']
        for x, v in d['sum'].items(): a['sum'][norm(x)] += v
    return nb, nG
def gshare(g, tx, r): return g["sum"][tx[r]] / g["n"]

def cross_words():
    pool = {k: " ".join(v) for k, v in EXISTING.items()}
    parts = {}
    for t in ALL:
        v = load(t); x = " ".join(v.BASE)
        for s in v.SUB.values(): x += " " + " ".join(s[3])
        pool[v.TOPIC] = x + " " + " ".join(v.F5.values())
    P = {k: {} for k in pool}
    for k, x in pool.items():
        for w in check.words(x): P[k].setdefault(check.stem(w), set()).add(w)
    out = {}
    for t in ALL:
        v = load(t); found = []
        items = [(f"{sf} {r}", vals[i]) for sf, (_, _, _, vals) in v.SUB.items() for i, r in enumerate(ROLES)] + [(f"F5 {r}", v.F5[r]) for r in F5R]
        seen = set()
        for where, x in items:
            for w in check.words(x):
                s = check.stem(w)
                for k in P:
                    if k != t and s in P[k] and (w, k) not in seen:
                        os_ = [o for o in P[k][s] if o == w or o in (w + "s", w + "es") or w in (o + "s", o + "es")]
                        if os_: seen.add((w, k)); found.append((w, where, k, "/".join(sorted(os_))))
        out[t] = found
    return out

YOU = [(r"\byou accepted\b", "the reviewer accepted"), (r"\bas you agreed\b", "as the reviewer agreed"), (r"\bas you said\b", "as the reviewer said"),
       (r"\bas you suggested\b", "as the reviewer suggested"), (r"\bthe swap you asked for\b", "the swap the reviewer asked for"), (r"\bYou asked\b", "The reviewer asked"),
       (r"\bYou found\b", "The reviewer found"), (r"\byou found\b", "the reviewer found"), (r"\bread oddly to you\b", "read oddly to the reviewer"),
       (r"\bwhat you saw\b", "what the reviewer saw"), (r"\bthe script redo you saw in chat\b", "the script redo shown in chat"), (r"\bYou said\b", "The reviewer said"),
       (r"\b(Y|y)our correction\b", "the reviewer's correction"), (r"\byour comment\b", "the reviewer's comment")]
YOU += [(r"Neither fact gives the other away, so I've kept it\.", "Neither fact gives the other away, so it was kept."), (r"Woodcutters, my first replacement,", "Woodcutters, the first replacement,")]
YOU += [(r"I kept three fingers out of the true slot", "Three fingers stays out of the true slot"), (r", so I'd leave it\.", "; left as it is."),
        (r"; I'm keeping it as the reviewer agreed", "; kept, as the reviewer agreed"), (r" I'd leave it; if you want more room, I'd replace turf with a less common roof material and check it\.", " Left as it is."),
        (r"I'd make the competitor \*\*Penhallow cheese\*\* to match\.", "The competitor is **Penhallow cheese**, to match."), (r" Tell me if it reads oddly\.", " The reviewer accepted it."),
        (r", so I chose a second word", ", so the second word chosen"), (r"\bI'd\b", "the draft would"), (r"\bI wrote\b", "The draft uses"), (r"\bI first rewrote\b", "The first rewrite was")]
def unyou(x):
    for a, b in YOU: x = re.sub(a, b, x)
    return x
def fmt(m, n): return "–" if m is None else f"{m:.1f} ({n})"

def build(t, bys, G, CW, reader):
    v = load(t); tn, cn, cc, tnote, cnote, namecheck = ENT[t]
    batch = "batch1_rethink.md" if t in T1 else "batch23_rethink.md"
    L = [f"# {v.TITLE}", "",
         f"Status: **draft, step 1** (value tables and base passage), 28 November 2026. The values and the passage were agreed in chat and recorded in `{batch}`, then revised after the separate reader (`reader_v4_triage.md`; change log below); this file records them for step 1 approval."
         + (" The `question_bank.yaml` and `questions.yaml` in this folder were built from earlier values; they are out of date and will be rebuilt in step 2." if t in T1 else " Step 2 has not been started."), ""]
    L += ["## Entities", "", "| Role | Name | Country | Note |", "|---|---|---|---|",
          f"| Target | {tn} | {v.COUNTRY or 'none'} | {tnote} |", f"| Competitor | {cn} | {cc} | {cnote} |", ""]
    if v.COUNTRY: L += [f"The target's country is stated once, in the opening sentence, and never in a question.", ""]
    L += ["## Value table: facts 1 to 4 (two sub-facts each)", "", "Rows follow the passage order.", "",
          "| Sub-fact | Attribute: statement frame | Kind | True | Competitor | Unrelated |", "|---|---|---|---|---|---|"]
    for sf, (a, k, fr, vals) in v.SUB.items():
        L.append(f"| {sf} | {a}: \"{fr.replace('{}', '…').rstrip('.')}\" | {k} | " + " | ".join(vals) + " |")
    kind = F5KIND[t]
    parts = {"year": "first two digits, last two digits", "count": "tens, units", "name": "first word, second word"}[kind]
    attr5 = re.sub(r' \(.*\)$', '', v.F5_ATTR)
    L += ["", "## Value table: fact 5", "", f"Attribute: {attr5}. Kind: {kind} (parts: {parts}). Frame: \"{v.F5_FRAME.replace('{}', '…')}\"", "",
          "| Value type | Value | What it is |", "|---|---|---|"]
    what = {"true": "The target's value; heard in every version", "competitor": "The competitor's value; heard only in Interfere", "unrelated": "Appears in no text; shares neither part with the true value",
            "near_miss_1": "Keeps the first part of the true value; appears in no text", "near_miss_2": "Keeps the second part of the true value; appears in no text"}
    for r, lab in zip(F5R, ["True", "Competitor", "Unrelated", "Near-miss 1", "Near-miss 2"]):
        L.append(f"| {lab} | {v.F5[r]} | {what[r]} |")
    L += ["", "## Base passage (texts/control_nofiller.md)", "", " ".join(v.BASE), "", "## Key terms", "", "; ".join(v.KEY) + ".", "",
          "## Untested details in the base passage", "", "; ".join(v.UNTESTED) + ". No question touches them.", ""]
    c = SET1[t]
    L += ["## Set 1 assignment", "", "| " + " | ".join(["F1a", "F1b", "F2a", "F2b", "F3a", "F3b", "F4a", "F4b"]) + " | Combined fact | F5 true value shown |", "|" + "---|" * 10,
          "| " + " | ".join(c[1:9]) + f" | {c[9]} | {c[10]} |", "", "The row applies to the sub-fact positions as numbered above (TC: true and competitor; TU: true and unrelated; CU: competitor and unrelated).", ""]
    # change log
    rt = open(f"out/{batch}").read(); sec = rt.split(f"## {v.TITLE}\n", 1)[1]; sec = re.split(r"\n## |\n---", sec, maxsplit=1)[0]
    m = re.search(r"\nChanged[^\n]*:\n(.*?)(?=\n\n(?:Still open|Notes))", sec, re.S)
    L += ["## Change log", ""]
    if t in getattr(RR, "STEP1", {}): L += ["### Step 1 review, 28 November 2026", "", "The reviewer's comments on this file; agreed in chat.", ""] + ["- " + x for x in RR.STEP1[t]] + [""]
    L += ["### Reader round, 27 November 2026", "", "After the separate reader; agreed with the reviewer in chat. Every new value was rated and guess-checked (table under Checks).", ""]
    L += ["- " + x for x in RR.REASONS[t]] + [""]
    L += [f"### Review round, 27 November 2026", "", f"Agreed with the reviewer in chat; the full record, with the reasons, is in `{batch}`. Some of these values were replaced in the reader round (above).", ""]
    L += [unyou(m.group(1).strip()) if m else "- (see the rethink doc)", ""]
    old = open(f"out/{t}/features.md").read() if os.path.exists(f"out/{t}/features.md") else ""
    om = re.search(r"\n## Change log\n(.*?)(?=\n## )", old, re.S)
    if om:
        body = om.group(1).strip()
        body = re.sub(r"^All 27 November 2026, while drafting overnight[^\n]*\n*", "", body)
        L += ["### Before the review: the overnight draft, 27 November 2026", "", "Kept for the record. Many of these values have since been replaced (above).", "", body, ""]
    # checks
    L += ["## Checks", "", f"- **Names.** {namecheck} A search finding nothing is not proof a name is unused."]
    L += ["- **Structure** (`check.py`): five sentences in fact order, no pronoun opener, the name used 2 or 3 times, at most two \"X, and Y\" sentences, the country (if any) only in sentence 1, no lure value in the passage. " + structure(t)]
    cw = CW[t]
    heard = [f"\"{w}\" ({where}) ~ {k} \"{o}\"" for w, where, k, o in cw if w not in {"first", "last", "covered", "local", "all", "year", "has", "its", "made", "was"}]
    L += ["- **Words shared with other topics** (all 20 topics; the values of this topic compared word by word, plurals matched): " + ("; ".join(heard) + ". All left as they are." if heard else "none.")]
    L += [f"- **Separate reader** (a fresh Opus subagent given only the value tables and the passage, with `reader_rules_v2.md`, 27 November): {RR.reader_line(t)}"]
    L += ["- **Plausibility ratings** (Haiku, 1–7, pooled over every round by statement; number of ratings in brackets) and **no-passage guessing** (Haiku splits 100 points; pooled by option set; flat forms left out). Flags: a rating at or below 3; a true rating 2 or more above its lowest lure; a true guessing share of 50 or more; a competitor–unrelated gap of 20 or more. Values whose only change is US spelling are pooled with their British spelling.", "",
          "| Sub-fact | Ratings: true / competitor / unrelated | Guessing: true / competitor / unrelated (forms) | Flags |", "|---|---|---|---|"]
    flagged = []
    for sf, (a, k, fr, vals) in v.SUB.items():
        rs = []
        for r in ROLES:
            xs = bys.get(norm(packets.stmt(vio_like(v), sf, r)), [])
            rs.append((sum(xs) / len(xs) if xs else None, len(xs)))
        tx = {r: norm(fr.format(vals[i]).rstrip('.')) for i, r in enumerate(ROLES)}
        g = G.get(gkey(tx)); gs = f"{gshare(g, tx, 'true'):.0f} / {gshare(g, tx, 'competitor'):.0f} / {gshare(g, tx, 'unrelated'):.0f} ({g['n']})" if g else "not run"
        fl = []
        ms = [m for m, n in rs if m is not None]
        if any(m <= 3 for m in ms): fl.append("rating at or below 3: " + ", ".join(vals[i] for i, (m, n) in enumerate(rs) if m is not None and m <= 3))
        if all(m is not None for m, n in rs) and rs[0][0] - min(rs[1][0], rs[2][0]) >= 2: fl.append("true 2+ above a lure")
        if g:
            sh = {r: gshare(g, tx, r) for r in ROLES}
            if sh['true'] >= 50: fl.append("true share 50+")
            if abs(sh['competitor'] - sh['unrelated']) >= 20: fl.append("gap 20+")
        if fl: flagged.append(sf)
        L.append(f"| {sf} | " + " / ".join(fmt(m, n) for m, n in rs) + f" | {gs} | {'; '.join(fl) or 'none'} |")
    rs = []
    for r in F5R:
        xs = bys.get(norm(packets.stmt(vio_like(v), "F5", r)), []); rs.append((sum(xs) / len(xs) if xs else None, len(xs)))
    tx = {r: v.F5[r] for r in ["true", "competitor", "unrelated", "near_miss_1"]}
    g = G.get(gkey(tx)); gs = (f"{gshare(g, tx, 'true'):.0f} / {gshare(g, tx, 'competitor'):.0f} / {gshare(g, tx, 'unrelated'):.0f}; near-miss 1 {gshare(g, tx, 'near_miss_1'):.0f} ({g['n']})") if g else "not run"
    fl = []
    if any(m is not None and m <= 3 for m, n in rs): fl.append("rating at or below 3")
    if g and gshare(g, tx, 'true') >= 50: fl.append("true share 50+")
    if g and abs(gshare(g, tx, 'competitor') - gshare(g, tx, 'unrelated')) >= 20: fl.append("gap 20+")
    if fl: flagged.append("F5")
    L.append(f"| F5 | " + " / ".join(fmt(m, n) for m, n in rs) + " (true / competitor / unrelated / near-miss 1 / near-miss 2) | " + gs + f" | {'; '.join(fl) or 'none'} |")
    L += [""]
    rest = re.search(r"\n\n((?:Still open|Notes)[^\n]*\n.*)", sec, re.S)
    if rest:
        r1 = rest.group(1); body = r1.split("\n", 1)[1].strip() if r1.split("\n", 1)[0].endswith(":") and "\n" in r1 else r1.strip()
        STALE = {"cheeses": ['**"Daughter"**'], "traditional_houses": ["**Roof is close to the line.**"], "islands": ["**High tides** rates 3.2"], "mushrooms": ["**Weather values.**"], "typefaces": ["**A quill in 1934**"]}  # 28 Nov: the values these notes are about were replaced in the reader round
        FIX = {"teas": [('("rack" with spices, "village" and "over" with musical instruments)', '("village" and "over" with musical instruments)')],
               "traditional_houses": [('**"The floor of the house is covered with"**', '**"The floor is covered with"**'), ("Most of the unchanged values have only 4–5 ratings.", "Most values had only 4–5 ratings; a top-up round on 28 November brought them to 6–9, and sod and rectangular have 14."), ('"The door faces east" might nudge', 'Since the reviewer asked for the hearth sentence to follow the door sentence, they are now next to each other. "The door faces east" might nudge')],
               "dinosaurs": [("Keep it, or replace the teeth?", "Kept, as the reviewer agreed.")],
               "islands": [("so I chose a second word that is both a word and a name, like Rose, Belle and Grace, so it doesn't stand out. It rates 4.3, and guessing is 32 / 23 / 23 with the near-miss at 22, over only 7 forms so far.", "so the second word was chosen to be both a word and a name, like Rose, Belle and Grace, so that it doesn't stand out. Its ratings and guessing are in the table above.")],
               "castles": [("draws 45 of 100 guesses, a gap of 17.", "draws the most guesses (table above), but the gap stays under 20.")],
               "pottery": [("draws 45 of 100 guesses, close to the line.", "draws the most guesses (table above), under the 50 line.")]}  # 28 Nov: numbers in these notes predate later rounds
        for x_, y_ in FIX.get(t, []): assert x_ in body, (t, x_); body = body.replace(x_, y_)
        ADD = {"traditional_houses": ["9. **Sod**, the competitor, draws the most guesses (table above), but the competitor–unrelated gap stays under 20.", "9. **Rectangular** draws the most guesses (table above), but the competitor–unrelated gap stays under 20."]}  # 28 Nov: values chosen in the step 1 review
        items = [re.sub(r"^Still open: nothing to decide\. *", "", x) for x in unyou(body).split("\n") if x.strip() and not any(m in x for m in STALE.get(t, []))]
        items = [x for x in items if x.strip()]
        items += ADD.get(t, [])
        items = [re.sub(r"^\d+\. ", f"{i}. ", x) for i, x in enumerate(items, 1)] if all(re.match(r"\d+\. ", x) for x in items) else items
        if items: L += ["Left as it is, agreed with the reviewer:", "", "\n".join(items), ""]
    return "\n".join(L) + "\n", flagged

def structure(t):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): check.main(['v6/' + t]) if hasattr(check, 'main') else None
    out = buf.getvalue()
    if not out:
        import subprocess; out = subprocess.run([sys.executable, 'check.py', 'v6/' + t], capture_output=True, text=True).stdout
    name = load(t).NAME.lower()
    bad = [l.strip() for l in out.splitlines() if re.search(r"PRONOUN|over 2|COUNTRY OUTSIDE|key '|NOT IN PASSAGE|LURE IN PASSAGE|lure word in passage|HEAD NOUN|unrelated shares|F5 problem|across sub-facts: [^n]", l)]
    bad = [l for l in bad if not (re.match(r"key '([^']+)' count [23]$", l) and re.match(r"key '([^']+)'", l).group(1).lower() in name)]
    if not bad: return "Clean."
    if bad == ["TRUE NOT IN PASSAGE F4b: in a quarry"]:
        return "Clean, except one known flag: the check looks for \"in a quarry\", and the passage says \"in a seaside quarry\" (\"seaside\" is untested, as the reviewer asked)."
    if bad == ["TRUE NOT IN PASSAGE F1a: a wiry coat"]:
        return "Clean, except one known flag: the check looks for \"a wiry coat\", and the passage says \"a wiry gray coat\" (F1a and F1b share one phrase)."
    if bad == ["TRUE NOT IN PASSAGE F3b: the beach"]:
        return "Clean, except one known flag: the check looks for \"the beach\", and the passage says \"the nearby beach\" (\"nearby\" is untested, after the reviewer's \"nearby seaside\")."
    return "Flags: " + "; ".join(bad) + "."

def vio_like(v):
    return {"NAME": v.NAME, "TOPIC": v.TOPIC, "SUB": v.SUB, "F5": v.F5, "F5_FRAME": v.F5_FRAME}

sys.path.insert(0, "/home/claude/batch1/review"); import mk_records_v6 as RECORDS
STEPS23 = {t: "28 November 2026" for t in ALL}
if __name__ == "__main__":
    out = sys.argv[1]; reader = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
    bys, nr = ratings(); G, ng = guesses(); bys, G = normalise(bys, G); CW = cross_words()
    if SKIPPED: print("SKIPPED guessing rounds:", SKIPPED)
    print(f"{nr} rating rounds, {ng} guessing rounds")
    for t in ALL:
        md, fl = build(t, bys, G, CW, reader)
        os.makedirs(f"{out}/{t}/texts", exist_ok=True)
        if t in APPROVED:  # 28 Nov: record the reviewer's step 1 approval
            md = md.replace('Status: **draft, step 1** (value tables and base passage), 28 November 2026.', 'Status: **approved, step 1** (value tables and base passage), by the reviewer on ' + APPROVED[t] + '.').replace('this file records them for step 1 approval', 'this file records them')
            assert 'approved, step 1' in md
        if t in STEPS23:  # 28 Nov: steps 2 and 3 approved; append their records
            batch = "batch1_rethink.md" if t in T1 else "batch23_rethink.md"
            md = re.sub(r"^Status: .*$", f"Status: **approved, steps 1 to 3**, by the reviewer on {STEPS23[t]}: step 1 (value tables and base passage), step 2 (questions) and step 3 (texts). The values and the passage were agreed in chat and recorded in `{batch}`, then revised after the separate reader (`reader_v4_triage.md`; change log below). The step 2 and step 3 records are at the end of this file.", md, count=1, flags=re.M)
            md = md.rstrip("\n") + "\n\n" + RECORDS.record(t).rstrip("\n") + "\n"
        open(f"{out}/{t}/features.md", "w").write(md)
        open(f"{out}/{t}/texts/control_nofiller.md", "w").write(" ".join(load(t).BASE) + "\n")
        print(t, "flags:", fl or "none")
