# m79 "Your friend never pays" (re-made, raised standard) - review r1

- File: renders release m79.mp4 sha256 09d2f0fb9724 @ 4108701 (27.9 s). Earlier m79 reviews do not count.
- Verdict: **DENIED** 8/10 = hook 2 picture 2 new 1 payoff 2 phone 1. One fault and phone is 1, which is a no whatever the total.
- Sound: where am i supposed to go? (ridgeclub) on list.
- Rank among the last three I marked: m79 best (strongest turn, sendable line), then m78 new, then old m80 r3.

## Tests (written before reading the script; I had read an earlier draft)
- Phone sheet: a friend who never pays, the diner, you lose your job, he comes with bread and milk, does your dishes for three days, "some pay by showing up", send this to the friend. Clear. Same scale problem as m78.
- Stop test: ranked C (football) 1, A (ours) 2, E 3, F 4, D 5, B 6. Ours 2nd. Pass.
- Blind test: 10 of 10 (thank-you bubble, wallet and $300 8 years, "next time!" with gift, diner receipt and $20, man in suit and box = fired, torn receipt = stop keeping score, dishes and day 3, clock on a couch, man with $20 bills and friend at door with bread, friend at your door with bag).
- Next to the best: same as m78: our row is colourful and finished, but the biggest gap is scale; theirs fill the phone.

## Facts
- Voice says "about three hundred dollars" but the screen shows "$299" and "THREE HUNDRED": the number on screen does not match the voice and has no "~". Show "~$300" (the situation is made up, so no source needed).

## Flaws
1. **7.3-8.5 s** "That's about three hundred dollars": on-screen $299 vs the voice "about three hundred" and no tilde. Change to ~$300.
2. **Phone (mark 1)**: "DINER", the $38 receipt, "8 YEARS", "DAY 3" and the "PEOPLE YOU KNOW 2" tag are under about 12 px at 390 px wide; people are about 85 px tall.

## Fix prompt
- Show ~$300 at 7.3 s. Labels 70 px or larger at 1080p or removed; figures 300 px or taller, or re-render 9:16 (bt05/bt06 shows it works). Rerun selfcheck and layoutcheck; everything else stays. This is the strongest of the two: one round should pass it.
