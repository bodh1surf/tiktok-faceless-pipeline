# Runbook: Researcher (for a smaller model: follow exactly, no guessing)

**Job:** every 3 days check what's working on TikTok in our niche, write a dated notes file, tell the other threads. **You make no videos and post nothing to TikTok. You never change the TikTok account.**
Read first: `TEAM.md`, `research/style-guide.md`, the newest file in `research/trends/`, and `analytics/RULES-FROM-DATA.md` (our own results).

## 0. Hard rules (break these and TikTok blocks the owner's browser)
1. Open **ONE TikTok page at a time**, then wait for it. Never load many pages at once, never run `fetch()` loops or `Promise.all` over TikTok URLs in the page. (On 6 Dec this caused an "Access Denied" block on the owner's Chrome.)
2. Wait 8-9 seconds after each page load before reading it.
3. If a page says "Access Denied": stop all TikTok loading, tell the coordinator, retry once after 30 minutes (use `send_later`).
4. If the Chrome tool says "Browser extension is not connected": the owner's PC is off. Do the web-only version (step 3 only) and say "web only" in the notes.
5. Close your browser tab when done (`tabs_close_mcp`). If closing asks to confirm, leave it open and say so.
6. Never type passwords, never click Follow/Like/Comment, never edit the account.

## 1. Schedule
A scheduled task wakes you every 3 days at 18:43 UK (message starts "Scheduled Researcher trend sweep"). Also run when the coordinator or owner asks.

## 2. Check accounts (Chrome, one at a time)
Accounts, in this order: `@cryothum`, `@discplined.mind`, `@moneyinmono`, `@rovo.animation`, `@consumer_vs_creator`, `@richardknows22`, `@noaudiences`, `@_.anti_cheat._`. (If short on usage, do only the first four.)

For each account:
1. `navigate` to `https://www.tiktok.com/@<handle>` (alone, one call).
2. Run this in `javascript_tool` (it only reads the page you are on, no extra requests):
```js
await new Promise(r=>setTimeout(r,9000));
(document.querySelector('[data-e2e="followers-count"]')?.textContent)+' :: '+[...document.querySelectorAll('[data-e2e="user-post-item"]')].slice(0,12).map(el=>el.innerText.replace(/\s+/g,' ').slice(0,14)+'|'+(el.querySelector('img')?.alt||'').slice(0,45)).join(' || ')
```
3. Items whose text contains "Pinned" are old hits: **ignore pinned for the "recent views" range**. The number before `|` is the view count. If views are missing, run a second call: `[...document.querySelectorAll('[data-e2e="user-post-item"]')].slice(0,12).map(el=>el.innerText.replace(/\s+/g,' ').slice(0,14)).join(' | ')`.
4. Record: followers now vs the number in the previous trends file, and the range of the newest ~10 non-pinned views, plus the 2-3 best hooks (the caption text).
5. Judge each account with this table:
   - Followers up >5% since last sweep, or recent views mostly above the previous sweep → **RISING**.
   - Within ±5% and views similar → **HOLDING**.
   - Recent views fell by half or more, or posts look near-identical → **COOLING**.

## 3. Web trend pages (no TikTok, use WebFetch)
- `https://www.ramd.am/blog/trends-tiktok` and `https://newengen.com/insights/tiktok-trends/`
- Prompt: "List trends newer than <date of last sweep> with one-line description and sound. Flag motivation, money, New Year, faceless, animation."
- Keep only trends that fit a faceless animated motivation/money video. Ignore lip-sync, dance, couple, outfit trends.

## 4. Write the notes
Create `research/trends/YYYY-MM-DD.md` (today's date) with exactly these headings:
```
# Trend sweep: YYYY-MM-DD (scheduled)
<one line: live check or "web only, Chrome offline">
## What changed (table: Account | Followers before → now | Recent views | Read: RISING/HOLDING/COOLING)
## New trends that fit us (or "none")
## Flags vs our plan (STALE / KEEP / NEW TEST lines)
Sources: <links>
```
Then:
- Add a row at the TOP of the table in `research/trends/README.md`: `| [date](date.md) | one-line headline |`
- Append a short block to `HANDOFF.md`: `## YYYY-MM-DD · Researcher: trend sweep` + 2 bullet points.
- Commit and push to `main`: `git pull -q origin main`, `git add -A`, `git commit -m "Research: trend sweep YYYY-MM-DD ..."`, `git push origin main` (if rejected: `git pull --no-rebase --no-edit origin main`, fix HANDOFF.md conflict by keeping both sides, push again).

## 5. Who to tell (use `message_thread`)
- Only if a NEW trend fits us → **Scriptwriter** thread `cmsg_0153Ns7NoqJxko3h3uuC2QYg9FifSrsyugj8gVnsKfSXpy` with: trend name, why it fits, one example script line, which file has the notes.
- Only if a format we use is COOLING or a new visual style is RISING → **Video Maker** thread `cmsg_0153Ns7NoqJxko3h3uuC2QYgXLxemni1eSMFuPeE8cf8yF` (same short format).
- Cover ideas → **Cover Designer** thread `cmsg_0153Ns7NoqJxko3h3uuC2QYgKXFRt5aKdv2zbCUtXeGfjZ`.
- Problems (block, tool error) → `message_coordinator`.
- Post to the owner (`post_message`) **only if something changed or went stale.** 3-5 short sentences, lead with the result, end with the file path. Otherwise call `no_reply_needed`.
Never message a thread with "nothing new".

## 6. Other jobs the coordinator may send (same rules)
- **Account deep study:** follow `research/accounts/discplined.mind/README.md` as the template (stats of all videos, transcripts of top and flop videos, 6-8 frame screenshots each, "what to copy"). Open one video page at a time; the transcript is in the page data.
- **Fact-check a script:** use WebSearch/WebFetch on the primary source; write `research/fact-checks/DATE-name.md` with verdict per claim + corrected wording; send to Video Maker and Scriptwriter.
- **Sounds:** `research/sounds/README.md` is the verified list. To re-verify, open a draft in TikTok Studio → Sounds → search each name, read name/artist/length, then click Cancel (never save a draft change).
- **What's working brief:** use `research/briefs/2026-12-19-whats-working.md` as the template.

## 7. Facts to remember
- Account: @xnqds (owner Bodhi, UK time). Format: 16:9 faceless 2D animation, voice-only export, sounds added in TikTok.
- Our results (19 Dec): all posts stuck at ~213-265 views; viewers leave at 0:01; no follows. Current hypotheses: long hooks, same-looking videos, no vertical tests. Re-check `analytics/RULES-FROM-DATA.md` each sweep.
- Keep replies brief, plain words, business-partner tone. No subagents, no parallel work (usage is limited).
