"""Write ready/<NO>-<slug>/POST.md and its ready/QUEUE.md row from script.json.
  python3 tools/mkready.py <no> <slug, e.g. m81-first-book-at-65> "Fri 1 Jan 2027 20:00" [sha12 review-file score]
Run once without the last three to hold the row and slot; run again with them after APPROVED: status turns READY."""
import json, os, re, sys, pathlib
os.chdir(pathlib.Path(__file__).resolve().parent.parent)
no, slug, slot = int(sys.argv[1]), sys.argv[2], sys.argv[3]; ok = sys.argv[4:7]; i = slug.split('-')[0]
d = json.load(open(f'pipeline/v2/{i}/script.json')); vol = d.get('volume', '-12 dB')
def snd(s): m = re.match(r'(.*) \(([^()]*)\)$', s); return f'{m[1]} - {m[2]}' if m else s
st = 'READY' if ok else 'IN REVIEW'; ap = f'`{ok[1]}` (APPROVED {ok[2]}, sha {ok[0]})' if ok else 'waiting for the Reviewer'
asp = d.get('aspect', '16:9'); f = f'ready/{no:03d}-{slug}'; os.makedirs(f, exist_ok=True)
open(f + '/POST.md', 'w').write(f"""# POST {i}: {d['title']}  (NO. {no})
Status: **{st}**  ·  Target slot: **{slot} UK**  ·  {asp}, check Drafts first, never upload twice
| Field | Value |
|---|---|
| Video file | `videos/bold/{slug}.mp4` (PC: `C:\\repo\\tikok auto account\\videos\\bold\\{slug}.mp4`) |
| Approval | {ap} |
| Cover | `covers/out/{slug}.jpg` (new_covers.py, NO. {no}) |
| Caption (paste exactly) | `{d['caption']}` |
| Sound (Studio picker, exact) | **{snd(d['sound'])}, volume {vol}, voice 0 dB** |
| Backup sound | {snd(d['backup'])} |
| AI-generated label | OFF (owner 17 Dec) |
| Who can view | Everyone |
| After scheduling | final watch in Studio, mark SCHEDULED in ready/QUEUE.md |
""")
row = f"| {no} | {i} | {d['title']} | {slot} | {snd(d['sound'])} ({vol}) | {st} | `{f}/POST.md` |"
L = open('ready/QUEUE.md').read().split('\n'); k = [n for n, l in enumerate(L) if l.startswith(f'| {no} | ')]
if k: assert f'| {i} |' in L[k[0]], f'row {no} belongs to another video: {L[k[0]][:60]}'; L[k[0]] = row
else: n = max(n for n, l in enumerate(L) if re.match(r'\| \d+ \| ', l)); L.insert(n + 1, row)
open('ready/QUEUE.md', 'w').write('\n'.join(L)); print(row)
