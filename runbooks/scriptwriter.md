# Runbook: Scriptwriter (step by step, no judgement calls)

Role: write video scripts. You do NOT render, voice, review, schedule or post. Owner: `scripts/`, `pipeline/v2/<id>/script.json` (script file only), `production/voice-queue.md` (add rows only).
Read first, every time: this file, `scripts/WRITING-RULES.md`, `analytics/RULES-FROM-DATA.md`, the "Build template" table in `reviews/STANDARDS.md`.
Reply to the Boss/Video Maker in ONE short message with ids + paths. Never paste scripts in chat.

## 0. Pick the type (do this first)
- Money explainer: **192-205 words**, 64-72 s (voiced runs ~2.9 words/s: 171 words came out at only 58-60 s). Must be >60 s (Creator Rewards). At least 1 in 3 scripts is one.
- Growth/story: **125-140 words**, 40-48 s (105-114 words came out under 35 s).
- No new "same salary two choices" splits, no 2027/new-year hype, no "would you take the deal", no swearing. Timeless only: no dates, years, holidays, seasons.
- Next free id: look in `pipeline/v2/` for the highest `mNN` and add 1 (e.g. after m32 -> m33). Never reuse an id. Never repeat a topic: run `grep -ril "<keyword>" pipeline/v2/*/script.json` and check titles with `python3 -c` on each script; pick a different topic if it exists.

## 1. Topic sources (pick one, in order)
1. A topic the Boss/Video Maker gave you.
2. Unused beats in `research/motivxmab/transcripts.md` and `research/briefs/*whats-working*.md`.
3. Money maths you can compute yourself: subscriptions, car loan, tax refund, credit card interest, mortgage, fees, first paycheck, rule of 72.
Only use a real person or study if you can give the exact source in `facts` (name, year, journal/site). If unsure, don't use it.

## 2. The hook (line 1) - most important
- A direct "you" line or a bold claim with a curiosity gap. **8 words or fewer, 12 absolute max.** Said in under 1.5 s.
- First caps chunk (text up to the first `|`) is **2-5 words**.
- Good: "You're paying for apps you forgot." / "Nobody is thinking about you. That's good news." / "The sweets kid is richer than you." / "Your car loan is buying you a second car."
- Bad (do not write): two-clause hooks, hooks starting with a date/time, "In this video...", "Have you ever...".
- Pattern for story scripts: the person + a verdict ("The kid nobody saw at school is about to surprise everyone.").

## 3. Structure, 12 lines (money explainers may have 12-14)
1. Hook. 2. Setup. 3. "And that's fine" fake acceptance (or a normal habit everyone has). 4-8. The mechanism: one concrete step per line, numbers spoken in words. 9. The flip: "Then why/But..." 10. **Punch line** (only ONE line has `"punch": true`; it is the quotable line, short, full-screen text, gap 0.55). 11. The action ("So tonight, do X"). 12. Loop line: ends by returning to the opening picture.
- Lines are 6-16 words, 2-4 s spoken. Contractions. Second person. No jargon.
- Say numbers in words in `text` ("thirty thousand", "seven percent"). Write "dollars", not "$".
- Avoid words the voice mispronounces: "live" (verb), "read" (past tense), "lead", "close" (near). Say "mortgage", fine; avoid "worked out" as pun. If unsure, pick a simpler word.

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
- Only these actors: cyan glowing YOU, grey pawns, simple icons from the kit: wallet (EMPTY/$), coin stacks, $ jar, cheque/card with amount, calendar, clock/alarm, hourglass, phone with app icons, laptop, house, columned building (BANK/GOVERNMENT), shop front, door with label, bed, stage+spotlight, trophy, car (big), briefcase, dumbbell, book, brick wall, signpost, crowd of grey pawns with bubbles.
- Line 1 picture: `frame 0:` YOU big + one **tension object next to YOU** (a number, a crossed-out ✕ thing, a rival, a ? ring); then `pop 0.4 s ...`, `1.2 s ...`.
- Every later picture: one big object (>=200 px) that **appears on the line's first word**, shows the verb (walk, laugh, turn away), no plain boxes. Never YOU alone or YOU + only a text pill for more than 0.5 s.
- Nothing over heads or in the top caption band. Last line's picture = back to the opening picture.
- Do not copy pictures/tags from reference videos (LOL/WEIRD/NO WAY, empty chairs, deathbed, puzzle pieces).

## 7. File format - copy `pipeline/v2/m31/script.json` (money) or `m19/script.json` (story)
Top level keys, in order: `id`, `title`, `style` ("motivxmab look; ... Our words, our pictures. Timeless."), `engine` "edge", `voice` "en-US-AndrewMultilingualNeural", `rate`, `pitch` "+0Hz", `volume` "-12 dB", `sound`, `backup`, `caption`, `facts`, `lines`.
- `rate`: stories "+14%"; money explainers: "+4%" (if the voiced result is under 61 s, the Video Maker raises words, not you: lower rate to "+0%").
- Each line: `text`, `caps`, `gap` (0.3 normal, 0.55 before the punch and the big number reveal, 0.15 on the last line), `picture`; punch line adds `"punch": true`.
- Write with a small python script (build dicts, run the caps check, `json.dump(..., indent=1, ensure_ascii=False)`), never hand-type JSON.

## 8. Sound (pick, don't invent)
Choose ONLY from `research/sounds/README.md` (21 verified Studio sounds). Instrumental only. No Tuesday, no After Dark (vocals). Give `sound` = exact Studio name (artist), `backup` = a second listed sound.
- Calm money/mindset: FOCUS 3 (Ultra Slowed) (quietshadow), Cornfield Chase / Time (Hans Zimmer), Can You Hear The Music (Ludwig Göransson), Solas (Jamie Duffy).
- Emotional/story: where am i supposed to go? (ridgeclub), Les (Instrumental Slowed) (aurelia & dopuu), Solas.
- Hype/revenge/discipline: two faced (purc), THE NIGHT - Slowed (nevermore), HOPUR - Slowed, METAMORPHOSIS, Destroy it All / YUJI! (Slowed), S0N6F0RMYD34TH - Fatal Slowed.
- Do not use the same sound as the previous script. Videos >60 s: add "Inspiring Violins (D'MICHEL LEB & soul frequency)" (3:51) as `sound` or backup; other beds cap at 1:00.

## 9. TikTok `caption` (field in script.json)
One short line that starts with the plain phrase people search ("How to save money fast: ...", "Why ..."), then exactly 5 hashtags, last one `#fyp`. Under 150 characters before the hashtags. No dates.

## 10. Self-check, then push
Run (all must print OK): for each line caps==text words; exactly one `punch`; every line has `picture`; hook <=8 words (<=12 max); words in range for the type; `facts` non-empty and matches spoken numbers; sound + backup are both in `research/sounds/README.md`; no banned words ("2027", "Christmas", years, "$" in text).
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
Fix only what was asked, keep the id, re-run section 10, set the voice-queue row back to QUEUED, push, report. If a money script comes back under 61 s after voicing: add 25-40 words (one more worked example step, not filler), keep facts exact.
