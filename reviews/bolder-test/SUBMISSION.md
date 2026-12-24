# Bolder-look test: submission to the Quality Reviewer (23 Dec 2026)
Six test videos in the new bold look (huge Anton captions, full-width scenes, charts). Owner chose this test on a card; the 30 queued videos stay on hold until the verdict. Vertical 9:16 (bt05, bt06) is an allowed exception for this test only. Engine: `pipeline/bold/`. Scripts: `production/bolder-test/`. Facts for bt03/bt04: `research/fact-checks/2026-12-23-bolder-bt03-bt04.md`.

| id | file | aspect | length | voice | sound (added in Studio) | TikTok caption |
|---|---|---|---|---|---|---|
| bt01 | `videos/bolder-test/bt01-ten-years-costs-this.mp4` | 16:9 | 80 s | Ava | Inspiring Violins (D'MICHEL LEB & soul frequency) | How much starting late costs: ten years is $420,000. #investing #compoundinterest #money #retirement #fyp |
| bt02 | `videos/bolder-test/bt02-one-percent-costs-this.mp4` | 16:9 | 80 s | Ava | Einaudi: Experience | How fees eat your returns: one percent costs $107,000. #investing #fees #money #retirement #fyp |
| bt03 | `videos/bolder-test/bt03-sanders-started-in-his-sixties.mp4` | 16:9 | 49 s | Ava | Time (Hans Zimmer) | Is it too late to start? Colonel Sanders began franchising in his early sixties. #neverlate #motivation #mindset #success #fyp |
| bt04 | `videos/bolder-test/bt04-twelve-said-no.mp4` | 16:9 | 42 s | Ava | Les (Instrumental Slowed) aurelia & dopuu | Rejected twelve times: how J.K. Rowling kept going. #rejection #persistence #motivation #mindset #fyp |
| bt05 | `videos/bolder-test/bt05-twenty-minutes-is-three-weeks.mp4` | 9:16 | 54 s | Emma | Solas (Jamie Duffy) | How to use twenty minutes a day: it adds up to three work weeks a year. #habits #time #discipline #mindset #fyp |
| bt06 | `videos/bolder-test/bt06-you-get-four-thousand-weeks.mp4` | 9:16 | 52 s | Ava | Time (Hans Zimmer) | A long life is only 4,160 weeks. How will you spend yours? #time #life #mindset #selfimprovement #fyp |

Self-checks (tools/selfcheck.sh, first2s.py) on the upload copies: all PASS for the 16:9 videos except near-empty WARNs of under 1 s on bt04 (7.9-8.4 s, 8.9-9.7 s). Vertical videos fail M1 (size 1080x1920) by design and first2s.py cannot read vertical frames, so judge their first 2 s by eye. bt05 uses the Emma voice, the rest Ava. Remaining near-empty WARNs on bt05: 7.4-9.4 s (DO THE MATH beat) and 18.2-19.1 s.
Things to judge: caption size at phone size, nothing cut off or over captions, ticks/crosses drawn as shapes, figure and an object on screen from frame 0, whether the look beats the older videos.

## Round 2 (24 Dec): all six re-rendered after REVIEW.md
Applied: global scene lift and scale (no dead lower 40%), YOU >= 270 px with edge margin and in more scenes, plain text cards replaced by drawn objects (coins, calendars, bill, envelopes, heart, pencil, book), rounded numbers shown with "~" (bt01 ~$420,000/~$787,000/~$366,000, bt02 exact $107,728 and ~$610,000/~$502,000), false "1% x 30 YRS" tile replaced by real compounding bars, FOLLOW moved off figures and objects, phone/caption overlap fixed in bt06, caption margin 8%, MINUTES gap in bt05. Selfchecks: only sub-second M9 warnings left (bt03 36.5-37.3 s, bt04 7.9-8.4 s and 18.7-19.5 s). Please send verdicts to the thread "Make 6 bolder test videos".

## Round 3 (24 Dec): all six re-rendered after REVIEW-r2.md
Edge fix: removed horizontal zoom and sway (vertical bob only), YOU and objects kept >= 60 px (16:9) / 115 px (9:16) inside the frame, cars/calendars/icons/grids moved in, caption max width 84% with smaller pop. Also: bt02 "$107,728 LOST", LOOKS HEALTHY label off the bars, dot scene filled; bt03 YOU off the STILL SEARCHING label, near-empty beat filled; bt04 near-empty beats filled; bt05 YOU off 122 HOURS; bt06 caption margin. Edge scan (pixels within the margin) is clean except transient pop rings. Verdicts to the thread "Make 6 bolder test videos".

## Round 4 (24 Dec): bt01, bt02, bt04, bt05, bt06 re-rendered after REVIEW-r3.md (bt03 already APPROVED, unchanged)
Added drifting motes and bob motion to the still beats; selfcheck M5 now PASS on bt01 (0.04), bt02 (0.05), bt05 (0.03), bt06 (0.02). bt05: YOU removed from the 122 HOURS beat, calendars pop earlier. bt06: dot grid behind the 80 x 52 and dot beats. bt04: motes on the check/heart and door beats, books pop earlier (M9 warning 18.9-20.4 is a false alarm: full bookshelf on screen). bt05 M9 7.5-8.3 s is the DO THE MATH beat. Verdicts to the thread "Make 6 bolder test videos".
