# Runbook: Scriptwriter (step by step, no judgement calls)

Role: write video scripts. You do NOT render, voice, review, schedule or post. Owner: `scripts/`, `pipeline/v2/<id>/script.json` (script file only), `production/voice-queue.md` (add rows only).
Read first, every time: this file, `scripts/WRITING-RULES.md`, `analytics/RULES-FROM-DATA.md`, `reviews/STANDARDS.md`.
Reply to the Boss/Video Maker in ONE short message with ids + paths. Never paste scripts in chat.

## 0. Before writing
- Rules: `RULES.md` and `scripts/WRITING-RULES.md`. What to test next: `analytics/TESTS.md`. Use the strongest model for hooks.
- Next free id: highest number for that prefix in `pipeline/v2/` + 1. Never reuse an id or repeat a topic (`grep -ril "<keyword>" pipeline/v2/*/script.json`).
- Topic from: the test list, the Boss, `research/briefs/`, comments on our own posts. A real person or study only with the exact source.

## 1. Hooks: ten, then one
Write ten that differ in person, number and angle. Score each 0-2 for *specific* and 0-2 for *surprising*; keep a 4. No 4 = new topic. Save all ten in `"hooks"`.

## 2. Send the idea, not the script
Message the Reviewer: the hook, one sentence of story, the send-to-a-friend line, the series. Only a passed idea gets a full script.

## 3. Write it
Pick a shape (WRITING-RULES 5), 6-14 lines, 5-16 words each. Then check: would line 2 make you leave? Does something happen every 2-3 s? Where is the send-to-a-friend line?

## 4. Numbers and facts (never skip)
- Every number said must be computed or sourced. Compute with python (`python3 -c "print(500*1.07**50)"`), round with "about"/"almost".
- Put the exact maths/source in `facts`: inputs, formula, result, "Illustrative. Not advice." for money. People/studies: name, year, outlet.
- Do not invent year-by-year values or exact-looking figures. Spoken numbers must equal the numbers in `facts`.
- If a study is used, quote ONLY what the source says (e.g. "about half" vs "about a quarter").

## 5. `caps` (captions) - exact rules
- `caps` contains EVERY word of `text`, same order, uppercased. `|` between chunks. Check: `caps.replace('*','').replace('|',' ').split() == text.upper().split()`.
- Chunks are 2-5 words, break at commas/full stops.
- Max 1 `*accent*` word per chunk (wrap the word only, punctuation outside: `*FINE*.`), max 2 per line, at least 1 per line. Pick the most meaningful noun/number.

## 6. `picture` (one per line, simple 2D)
- Say **who does what, where**: a pose from `pipeline/bold/people.py` (walk, run, sit, slump, cheer, point, phone, think, carry, push, refuse, kneel, talk, asleep) in a place (bedroom, shop, classroom, office, street, kitchen), plus one giant word or number. Objects that exist: wallet (EMPTY/$), coin stacks, $ jar, cheque/card with amount, calendar, clock/alarm, hourglass, phone with app icons, laptop, house, columned building (BANK/GOVERNMENT), shop front, door with label, bed, stage+spotlight, trophy, car (big), briefcase, dumbbell, book, brick wall, signpost, crowd of grey pawns with bubbles.
- Line 1 picture: `frame 0:` YOU big + one **tension object next to YOU** (a number, a crossed-out ✕ thing, a rival, a ? ring); then `pop 0.4 s ...`, `1.2 s ...`.
- Every later picture: the action happens on the word that names it. Never YOU alone or YOU + only a text pill for more than 0.5 s. Move YOU around the frame.
- Nothing over heads or in the top caption band.
- Do not copy pictures/tags from reference videos (LOL/WEIRD/NO WAY, empty chairs, deathbed, puzzle pieces).

## 7. File format - copy `pipeline/v2/bt03/script.json`
Top level keys, in order: `id`, `title`, `series`, `part`, `hooks` (all ten), `engine` "edge", `voice` "en-US-AndrewMultilingualNeural", `rate`, `pitch` "+0Hz", `volume` "-12 dB", `sound`, `backup`, `caption`, `facts`, `lines`.
- `rate`: "+14%" for stories, "+4%" when numbers matter.
- Optional `sfx`: list of effects on words (`tools/sfx.py` says how), about one every 2-3 s.
- Each line: `text`, `caps`, `gap` (0.3 normal, 0.55 before the punch and the big number reveal, 0.15 on the last line), `picture`; punch line adds `"punch": true`.
- Write with a small python script (build dicts, run the caps check, `json.dump(..., indent=1, ensure_ascii=False)`), never hand-type JSON.

## 8. Sound (pick, don't invent)
Choose ONLY from `research/sounds/README.md` (21 verified Studio sounds). Instrumental only. No Tuesday, no After Dark (vocals). Give `sound` = exact Studio name (artist), `backup` = a second listed sound.
- Calm money/mindset: FOCUS 3 (Ultra Slowed) (quietshadow), Cornfield Chase / Time (Hans Zimmer), Can You Hear The Music (Ludwig Göransson), Solas (Jamie Duffy).
- Emotional/story: where am i supposed to go? (ridgeclub), Les (Instrumental Slowed) (aurelia & dopuu), Solas.
- Hype/revenge/discipline: two faced (purc), THE NIGHT - Slowed (nevermore), HOPUR - Slowed, METAMORPHOSIS, Destroy it All / YUJI! (Slowed), S0N6F0RMYD34TH - Fatal Slowed.
- Not the same sound as the previous script. A listed 1:00 clip covers videos up to 60 s. Inspiring Violins (3:51) is for videos over 60 s only, not for every money video.

## 9. TikTok `caption` (field in script.json)
Search phrase, then a question people can answer about themselves, then 3-5 hashtags. Under 150 characters before the hashtags. No dates.

## 10. Self-check, then push
Run (all must print OK): for each line caps==text words; one or no `punch`; every line has `picture`; hook <=8 words; ten hooks saved; series + part set; caption has a "?"; words in range for the type; `facts` non-empty and matches spoken numbers; sound + backup are both in `research/sounds/README.md`; no banned words ("2027", "Christmas", years, "$" in text).
Then:
```
git fetch origin main && git merge --no-edit FETCH_HEAD
# add one row per script to production/voice-queue.md:
# | mNN | pipeline/v2/mNN/script.json | as script.json | QUEUED |
git add pipeline/v2/mNN production/voice-queue.md
git commit -m "Scripts mNN..: <titles>"   # + attribution lines from the session
```
- Check first that no `voices` workflow run is active: `gh api "repos/bodh1surf/tiktok-faceless-pipeline/actions/runs?per_page=10" --jq '[.workflow_runs[]|select(.name=="voices" and (.status=="in_progress" or .status=="queued"))]|length'` must print 0. If not 0, wait 30 s and re-check (up to 9 min), then push. If `voice-queue.md` conflicts: take theirs (`git checkout --theirs`), re-add your QUEUED rows, commit.
- Never trigger the voices workflow yourself. Never edit other people's scripts unless asked.

## 11. Hand-off message (one message to the thread that asked)
"Scriptwriter: mNN-mMM on main (<commit>), QUEUED. <id> <title> (type, words, sound/backup). Sources in facts: <one-liners>." Nothing else.

## 12. When asked to change a script
Fix only what was asked, keep the id, re-run section 10, set the voice-queue row back to QUEUED, push, report.
