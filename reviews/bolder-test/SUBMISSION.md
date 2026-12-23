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
