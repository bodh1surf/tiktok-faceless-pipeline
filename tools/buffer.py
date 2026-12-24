"""How many days of posts are already in Studio?  python3 tools/buffer.py   Target 7-10 (RULES 18). Exit 1 under 7: tell the coordinator the same day."""
import os, re, sys
from datetime import datetime, timedelta
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); now = datetime.now(); D = {}
for l in open(f'{R}/ready/QUEUE.md', encoding='utf-8'):
    c = [x.strip() for x in l.split('|')]
    m = re.search(r'(\d{1,2} \w{3} \d{4}) (\d\d:\d\d)', c[4]) if len(c) > 7 else None
    if m and 'SCHEDULED' in c[6] and 'NOT' not in c[6]:
        t = datetime.strptime(f'{m[1]} {m[2]}', '%d %b %Y %H:%M')
        if t > now: D[t.date()] = D.get(t.date(), 0) + 1
d = now.date() if now.date() in D else now.date() + timedelta(1); n = 0
while d in D: n += 1; d += timedelta(1)
print(f'{sum(D.values())} posts scheduled, {n} days without a gap (first empty day {d:%a %d %b}, last post {max(D) if D else "none"}). Target 7-10.'); sys.exit(n < 7)
