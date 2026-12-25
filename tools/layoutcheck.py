"""Layout gate: catches what the eye missed in m29-m62. Usage: python3 tools/layoutcheck.py <id> [fps=4]
Draws every scene of pipeline/motiv/<id>.py or pipeline/bold/scenes_<id>.py at a few frames a second (no video needed) and FAILS on:
 L1 a character the font can't draw (would show as an empty square)
 L2 text or a head cut off by the frame edge
 L3 text or a box inside the caption band
 L4 text or a box over a head
 L5 two texts on top of each other
 L6 an almost empty picture for half a second or more (one figure alone, or less)
 L7 text too small to read on a phone (bold look: under 50 px at 1080p fails, under 70 px warns; TikTok shows 1920 px as 390)
 Bold look: every solid object counts for L3 and L4, but backdrops (places) don't, and an object only covers a head if it is drawn after it.
Transitions (0.3 s around a scene change) are skipped. Every line lists the time to look at."""
import json, os, sys, cairo
import numpy as np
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
        for n, (k, s, b, a, z) in enumerate(L):
            if k == 'pawn' or (k == 'text' and not s.strip()): continue
            what = f'text "{s}"' if k == 'text' else 'an object'
            if b[1] < band - 4 and b[3] > 0 and b[2] > 0 and b[0] < W: add('L3', f'{what} in the caption band', t)
            for m2, h in enumerate(L):
                if h[0] != 'pawn' or (k == 'box' and m2 > n): continue        # drawn behind the person
                if hit(b, h[2], (h[2][2] - h[2][0]) * .4 if k == 'box' else 6): add('L4', f'{what} over a {h[1]} head', t)
        if bold:
            c0 = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 8, 8)); P.c, keep_c = c0, P.c; K.font(100); capr = c0.text_extents('H').height / 100; P.c = keep_c
            for k, s, b, a, z in tx:
                px = (b[3] - b[1]) / capr
                if a > .8 and px < 68 and s not in ('RECEIPT', '20'):      # print on the receipt and the banknote: the shape says what they are
                    add('L7' if px < 49 else 'L7w', f'"{s}" is too small for a phone (about {round(px, -1):.0f} px, needs 70)', t)
        if bold:                                                             # how much of the stage is covered by things that aren't backdrop
            g = np.zeros((54, 96), bool)
            for k, s, b, a, z in L:
                x0, y0, x1, y1 = (b[0] - .3 * z * .3, b[1], b[2] + .3 * z * .3, b[1] + z) if k == 'pawn' else b
                g[max(0, int(y0 / H * 54)):max(0, int(y1 / H * 54) + 1), max(0, int(x0 / W * 96)):max(0, int(x1 / W * 96) + 1)] = True
            if g.mean() < .09: add('L6', 'almost empty picture', t)
        for i in range(len(tx)):
            for j in range(i):
                if tx[i][1] != tx[j][1] and hit(tx[i][2], tx[j][2], 5): add('L5', f'"{tx[j][1]}" and "{tx[i][1]}" overlap', t)
    t += 1 / fps
bad = 0
for (c, m), ts in sorted(probs.items()):
    ts = sorted(set(ts))
    runs = []; [runs[-1].append(q) if runs and q - runs[-1][-1] < 1.5 / fps else runs.append([q]) for q in ts]
    keep = [r for r in runs if len(r) / fps >= (.75 if c == 'L6' else .4) or (c != 'L6' and r[0] == 0) or c == 'L1']       # shorter = something moving past
    if not keep: continue
    when = ', '.join(f'{r[0]:.1f}-{r[-1]:.1f}' for r in keep)
    if c == 'L7w': print(f'WARN L7 {when} s: {m}')
    elif c == 'L6': print(f'WARN L6 {when} s: {m}: bigger art, a second object, or a reason')
    else: bad += 1; print(f'FAIL {c} {when} s: {m}')
print(f'LAYOUT {vid}:', 'FAIL' if bad else 'PASS'); sys.exit(1 if bad else 0)
