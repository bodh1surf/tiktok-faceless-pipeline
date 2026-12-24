"""Is this post ready to go into Studio?  python3 tools/postcheck.py [ready/NNN-id ...]   (none = every READY post)
Checks POST.md: sound on the researched list, instrumental, long enough for the video, not the same sound as the post before; 3-5 hashtags; caption opens
a conversation (warning); cover file exists; video exists, under 10 MB; AI label OFF; Everyone. FAIL = do not schedule."""
import glob, os, re, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOCALS = ('tuesday', 'after dark')     # on the old list but they have singing: banned (audit 23 Dec)
LIM = float(os.environ.get('MAXMB', 10))    # MAXMB=40 only for test T7
def sounds():
    out = {}
    for l in open(f'{R}/research/sounds/README.md', encoding='utf-8'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) >= 7 and c[0].isdigit():
            m = re.search(r'(\d+):(\d+)', c[3]); out[norm(c[1])] = int(m[1]) * 60 + int(m[2])
    return out
def norm(s): return re.sub(r'[^a-z0-9]+', ' ', re.split(r'\(| - ', s.lower())[0]).strip()
def field(t, k):
    m = re.search(r'^\|\s*' + k + r'[^|]*\|(.*)\|\s*$', t, re.M | re.I); return m[1].strip() if m else ''
def secs(v):
    try: return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout)
    except ValueError: return None
def check(d, S, prev):
    t = open(f'{d}/POST.md', encoding='utf-8').read(); bad, warn = [], []
    snd = field(t, r'Sound'); m = re.search(r'\*\*(.+?)\*\*', snd); name = norm(m[1] if m else snd)
    hit = next((k for k in S if k and (name.startswith(k) or k.startswith(name)) and name), None)
    vid = re.search(r'`(videos/[^`]+\.mp4)`', field(t, 'Video file')); vp = f'{R}/{vid[1]}' if vid else ''; L = secs(vp) if os.path.exists(vp) else None
    if any(name.startswith(v) for v in VOCALS): bad.append(f'sound "{name}" has singing')
    elif not hit: bad.append(f'sound "{name}" is not on research/sounds/README.md')
    elif L and S[hit] + .5 < L: bad.append(f'sound runs {S[hit]} s in Studio, video is {L:.0f} s: music stops early (use Inspiring Violins or a second clip)')
    if name and name == prev: warn.append('same sound as the post before')
    if not vid or not os.path.exists(vp): bad.append('video file missing')
    elif os.path.getsize(vp) >= LIM * 1e6: bad.append(f'video is {os.path.getsize(vp) / 1e6:.1f} MB (limit {LIM:g})')
    cap = field(t, 'Caption'); n = len(re.findall(r'#\w+', cap))
    if not 3 <= n <= 5: bad.append(f'{n} hashtags (3-5)')
    if '?' not in cap: warn.append('caption does not end in a question people can answer')
    cov = re.search(r'`(covers/out/[^`]+)`', field(t, 'Cover'))
    if not cov or not os.path.exists(f'{R}/{cov[1]}'): bad.append('cover file missing')
    if not re.search(r'\bOFF\b', field(t, 'AI')): bad.append('AI label line is not OFF')
    if 'everyone' not in field(t, 'Who').lower(): bad.append('visibility is not Everyone')
    return bad, warn, name
def main():
    S = sounds(); ds = sys.argv[1:]
    if not ds: ds = sorted(os.path.dirname(p) for p in glob.glob(f'{R}/ready/*/POST.md') if re.search(r'Status:\s*\**\s*READY', open(p, encoding='utf-8').read()))
    prev, fails = '', 0
    for d in ds:
        b, w, prev = check(d, S, prev); fails += bool(b); print(('FAIL ' if b else 'PASS ') + os.path.basename(d.rstrip('/')) + ''.join(f'\n     x {x}' for x in b) + ''.join(f'\n     ! {x}' for x in w))
    print(f'{len(ds)} checked, {fails} not ready'); sys.exit(bool(fails))
if __name__ == '__main__': main()
