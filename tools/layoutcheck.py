"""Layout gate: catches what the eye missed in m29-m62. Usage: python3 tools/layoutcheck.py <id> [fps=4]
Draws every scene of pipeline/motiv/<id>.py or pipeline/bold/scenes_<id>.py at a few frames a second (no video needed) and FAILS on:
 L1 a character the font can't draw (would show as an empty square)
 L2 text or a head cut off by the frame edge
 L3 text or a box inside the caption band
 L4 text or a box over a head
 L5 two texts on top of each other
Transitions (0.3 s around a scene change) are skipped. Every line lists the time to look at."""
import json, os, sys, cairo
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
vid = sys.argv[1]; fps = float(sys.argv[2]) if len(sys.argv) > 2 else 4
vdir = f'{R}/pipeline/v2/{vid}'; bold = os.path.exists(f'{R}/pipeline/bold/scenes_{vid}.py')
mod = f'scenes_{vid}' if bold else vid
sys.path.insert(0, f'{R}/pipeline/' + ('bold' if bold else 'motiv')); sys.argv = ['x', vdir, mod]
import engine as E
if bold: import bkit as K
else: K = E
P = K.P; W, H = K.W, K.H
band = (K.TOP - 60 if K.VERT else 285) if bold else 180     # bottom of the caption band
probs = {}
def add(code, msg, t): probs.setdefault((code, msg), []).append(t)
try: total = E.setup(vdir, mod)
except Exception as e: print('FAIL L1', e); sys.exit(1)
starts = [x['start'] for x in json.load(open(f'{vdir}/timing.json'))]; end = E.CTX['voice_end']
def hit(a, b, m=0): return min(a[2], b[2]) - max(a[0], b[0]) > m and min(a[3], b[3]) - max(a[1], b[1]) > m
t = 0.0
while t < end:
    if t == 0 or min([abs(t - s) for s in starts[1:]] or [9]) > 0.3:
        m = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); P.c = cairo.Context(m); P.glow = False; P.log = []
        try:
            if bold:
                P.t = t; os.environ['NOCAP'] = '1'; E.draw(t, False)
            else: E._T[0] = t; E.CTX['S'].draw_scenes(t)
        except (ValueError, getattr(E, 'LayoutError', ValueError)) as e:
            add('L1', str(e), t); t += 1 / fps; P.log = None; continue
        L = [x for x in P.log if x[3] > 0.5]; P.log = None
        tx = [x for x in L if x[0] == 'text' and x[1].strip()]; hd = [x for x in L if x[0] == 'pawn']; bx = [x for x in L if x[0] == 'box']
        for k, s, b, a, z in tx + hd:
            if b[2] < 0 or b[0] > W: continue
            if b[0] < 6 or b[2] > W - 6 or b[3] > H - 6: add('L2', f'{k} "{s}" cut at the frame edge', t)
        for k, s, b, a, z in tx + bx:
            if b[1] < band - 4 and b[3] > 0 and b[2] > 0 and b[0] < W: add('L3', f'{k} "{s}" in the caption band', t)
            for h in hd:
                if hit(b, h[2], 6): add('L4', f'{k} "{s}" over a {h[1]} head', t)
        for i in range(len(tx)):
            for j in range(i):
                if tx[i][1] != tx[j][1] and hit(tx[i][2], tx[j][2], 5): add('L5', f'"{tx[j][1]}" and "{tx[i][1]}" overlap', t)
    t += 1 / fps
bad = 0
for (c, m), ts in sorted(probs.items()):
    if len(ts) / fps < 0.4 and c != 'L1' and ts[0] > 0: continue       # shorter than ~2 samples: a moving pass-by
    bad += 1; print(f'FAIL {c} {ts[0]:.1f}-{ts[-1]:.1f} s: {m}')
print(f'LAYOUT {vid}:', 'FAIL' if bad else 'PASS'); sys.exit(1 if bad else 0)
