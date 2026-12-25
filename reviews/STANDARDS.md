# Review standards (raised 25 Dec 2026)
Two parts. **A: faults** are pass/fail, mostly found by the computer. **B: a mark out of 10** that has to tell good from ordinary. The old score is gone: every approval was 8.5, so it said nothing. Its replacement slipped the same way: m78, m79 and m80 all got the same 8 with a picture mark of 1, and all three had objects nobody could name and things drawn over the captions.

**APPROVED = no faults, top 3 of 6 in the stop test, picture 2 AND phone 2, and 8/10 or more.** A picture mark of 1 is a no, whatever the total. Two fix rounds at most; after r2 fails the video is dropped or goes back to the Writer as a new idea.

## 0. The idea, before anything is drawn (1 minute, from the script)
Reject it here if any answer is no: Is it about a specific person or number? Is the verdict surprising? Have our last 10 posts not said it? Would someone send one line of it to a friend? Is there a real surprise in the first 5 seconds (that is when the average viewer leaves)? Is the shape and closing line different from the last three? If it invents a person, nobody dies or falls ill, and it isn't told as "my" life? Verdict word: **IDEA REJECTED**, with the reason in one line. A finished video can be rejected this way too.

## A. Faults (any one = DENIED)
`bash tools/selfcheck.sh V words.json [money]` must be all PASS:
| Check | Limit |
|---|---|
| M1 file | 1920x1080 or 1080x1920, 60 fps, under 10 MB, voice (and own effects) only |
| M2 loudness | -15 ±0.5 LUFS, true peak -1.5 dB or lower |
| M3, M4 | voice starts by 0.2 s (M10: 0.10 s), tail 1.0 s or less |
| M5 motion | nothing still over 0.8 s |
| M6 captions | never blank while the voice plays |
| M7 pauses | 0.6 s or less, one longer one before the punch |
| M8 length | 20-55 s, or 61 s+ if made as a long story |
| M9 near-empty | warning: look at every span; YOU alone or YOU + a pill for 0.5 s = fault |
| M10 first 2 s | caption, movement and an **object beside YOU** at frame 0; hook phrase spoken by 1.5 s |
| M11 layout | no missing symbol, nothing cut at the edge, in the caption band, over a head, or text over text. Sees objects as well as text since 25 Dec. Its L6 warning (almost empty picture) = look at the span |

By eye: every number matches the voice and a source or sum in `facts`, rounded ones carry "~" · no picture or word list copied from a reference · no dates, years or holidays · no text card or empty box standing in for an object · **every object can be named by someone who hasn't read the script** · **no two people in a video look the same** (the viewer is cyan, everyone else has clothes and hair) · nobody mimes an action with empty hands · the figure does the verb on its word.

## B. The mark: five things, 0, 1 or 2 each. Use the whole range.
| | 0 | 1 | 2 |
|---|---|---|---|
| **Hook** | advice, or could be anyone's | specific or surprising | specific **and** surprising, and the frame makes you ask a question |
| **Picture** | icons beside a standing figure | real objects, some action | people doing things in a place; big change every 2-3 s; works with the sound off |
| **New** | could be swapped with one of our last 10 posts | new topic, same look or shape | a stranger would not know it's the same maker's formula |
| **Payoff** | ends on a slogan | one line worth saving | a line you'd send to a friend **and** a reason to follow for the next one |
| **On a phone** (no label under 70 px at 1080p) | have to squint | captions clear, some art too small | everything reads at 390 px wide, one giant word or number per scene |

Anchors, so 8 means something: old look m45-m62 = about **4** (hook 0-1, picture 1, new 0, payoff 1, phone 1). m31 forgotten apps = **6**. bt03 Sanders = **7** now (picture 1: would no longer pass). The first m78-m80 = **6** (picture 1, phone 1). Picture 2 looks like the re-made m78 (`pipeline/bold/scenes_m78.py`): lit rooms, dressed people, real shoes, tin, van. A 10 should be rare.
**Rank, don't only mark**: write where this one sits among the last three you marked (best to worst) and why. Two equal totals in a row = re-mark both against each other.

## Stop test
`python3 tools/stoptest.py V /tmp/x/stop.jpg`: our opening shuffled with five competitor openings. Rank all six, write the ranking down, **then** read the key. 4th or lower = new opening.

## Blind picture test
`python3 tools/blindtest.py V words.json /tmp/x/blind.jpg`: one frame per line, captions cut off, shuffled. Write what happens and name every object in each, **then** open the .key file. Fewer than 8 in 10 right, or one object you can't name = picture 1 = DENIED.

## Next to the best
`python3 tools/versus.py V /tmp/x/versus.jpg`: ours above four similar creators with millions of views. Write the one biggest gap in the review. If ours is plainly the least finished row, picture is 1.

## Two short looks instead of one long one
1. **Stills, before the render** (about 2 minutes): `<id>-phone.jpg`, `<id>-blind.jpg`, `<id>-stills.jpg` from `tools/precheck.py`, which has already checked layout, label size and stillness. Give all five marks, the blind test and every fault here. Verdict: **STILLS PASSED** or DENIED.
2. **The finished file** (about 2 minutes): stop test, versus sheet, selfcheck, movement and sound. Only a fault that needs the moving picture may be new here. Verdict: APPROVED or DENIED.
The bar is the same; the two rounds count together.

## Order of looking
1. `python3 tools/phonesheet.py V /tmp/x/phone.jpg` first: judge it as a viewer. 2. Stop test. 3. Blind picture test. 4. Next to the best. 5. Faults. 6. Full-size frames only to prove a fault you suspect.

## Changelog
- 26 Dec 2026: stills are judged before the render, the finished file after it.
- 25 Dec 2026: raised. Picture and phone must both be 2. Added: blind picture test, next-to-the-best sheet, ranking against the last three, objects anyone can name, people who look different, surprise within 5 s, no invented deaths.
- 24 Dec 2026: rewritten. Scrapped: 8.5 score, 64 px captions, 16:9 only, compulsory loop ending, one object kit. Added: idea gate, five marks, stop test, phone sheet first, M10/M11, two-round limit.
