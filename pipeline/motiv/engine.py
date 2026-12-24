"""motivxmab-look 2D engine (spec: research/motivxmab/BRIEF.md).

Usage: python3 engine.py <video_dir> <scenes_module> [preview seconds, comma separated]
  e.g. python3 engine.py ../v2/m01 m01            -> ../v2/m01/out.mp4 (1080p60, voice only)
       python3 engine.py ../v2/m01 m01 1.0,5.2    -> ../v2/m01/prev_*.png
Needs <video_dir>/script.json, voice.wav, timing.json, words.json (from v2/tts2.py on the PC).
Look: black + drifting dust, faint floor grid, glowing cyan YOU pawn, white/grey others,
small-caps captions at the top with one blue keyword, constant camera motion, sideways slides.
Safe area: nothing important below y=720 (bottom third), floor at y=640.
"""
import json, math, os, random, re, subprocess, sys, importlib
import numpy as np, cairo
from PIL import Image, ImageFilter

W, H, FPS = 1920, 1080, 60
FLOOR = 640
GS = 4                      # glow pass is rendered at 1/GS size, blurred, added on top
CYAN_C, CYAN_E = (0x90/255, 0xF0/255, 0xF8/255), (0x58/255, 0xE8/255, 0xF8/255)
BLUE, BLUE_L, KEY = (0x28/255, 0x96/255, 0xEC/255), (0x58/255, 0xB8/255, 0xF8/255), (0x4F/255, 0xA8/255, 0xF8/255)
WHITE, CAPW, GREY = (0xF2/255, 0xF2/255, 0xEC/255), (0xF8/255,)*3, (0x8A/255,)*3
CAP_SIZE, CAP_Y, CAP_MAXW = 108, 108, 1760   # caption: Montserrat Bold caps, as big as the line allows (was 64 until 24 Dec: too small on a phone)
GLUE = {'the', 'a', 'an', 'to', 'of', 'and', 'in', 'is', 'my', 'your', 'by', 'for', 'at', 'so', 'but', 'than', 'who', 'what', 'does', 'am', 'was', 'he', 'from', 'it', 'if', 'you', 'this', 'one', 'be', 'going', 'are'}

# ---------- maths ----------
def cl(x, a=0., b=1.): return max(a, min(b, x))
def seg(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def eb(x):  # back ease out (pop)
    x = cl(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u

# ---------- painter state ----------
_T = [0.0]

class P:
    c = None        # current cairo context
    glow = False    # True during the glow pass: only glowing things draw
    log = None      # list while layoutcheck measures a frame: ('text'|'pawn'|..., label, device bbox, alpha, size)
    measure = False # True while a scene is being measured for auto-fit (rings/floor don't count)

def _dev(x0, y0, x1, y1):
    q = [P.c.user_to_device(a, b) for a, b in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    return min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)

OPEN_BY = 0.35              # anything meant to pop this early belongs to the opening shot

def pop(t, t0, d=0.25):
    """(scale, alpha) for an element that pops in at t0: back-ease 0.8 -> 1.0.
    Opening-shot elements (0 <= t0 <= OPEN_BY) are already visible at frame 0 and only their scale pops,
    so the video never opens on YOU alone (STANDARDS gate 0)."""
    opening = 0 <= t0 <= OPEN_BY
    if t < t0: return 0.8, (1.0 if opening else 0.0)
    u = (t - t0) / d
    if opening: return 0.8 + 0.2 * eb(u), 1.0
    return (0.8 + 0.2 * eb(u)), cl(u * 1.6)

class at:
    """with at(x, y, scale): draw around anchor (x, y) scaled."""
    def __init__(s, x, y, k=1.0, rot=0.0): s.a = (x, y, k, rot)
    def __enter__(s):
        x, y, k, r = s.a; c = P.c; c.save(); c.translate(x, y)
        if r: c.rotate(r)
        c.scale(k, k); c.translate(-x, -y)
    def __exit__(s, *e): P.c.restore()

def rgba(col, a=1.0): P.c.set_source_rgba(col[0], col[1], col[2], a)

# ---------- shapes ----------
def pawn_path(x, yf, h, hdx=0.0, hdy=0.0):
    c = P.c; r = 0.19 * h; wt, wb, yt, rr = 0.50 * h, 0.66 * h, yf - 0.56 * h, 0.21 * h
    c.new_path(); c.arc(x + hdx, yf - h + r + hdy, r, 0, 2 * math.pi); c.close_path()
    c.new_sub_path(); c.move_to(x - wb / 2, yf); c.line_to(x - wt / 2, yt + rr)
    c.arc(x - wt / 2 + rr, yt + rr, rr, math.pi, 1.5 * math.pi); c.line_to(x + wt / 2 - rr, yt)
    c.arc(x + wt / 2 - rr, yt + rr, rr, 1.5 * math.pi, 2 * math.pi); c.line_to(x + wb / 2, yf); c.close_path()

def pawn(x, yf, h, kind='white', a=1.0, hdx=0.0, hdy=0.0, arm=0.0, arm_side=1):
    """kind: you (glowing cyan) | white | grey | dim. arm 0..1 raises a hand."""
    if a <= 0.01: return
    h *= 1 + 0.018 * math.sin(_T[0] * 3.2 + x * 0.013)   # idle breathing: nothing is ever still
    c = P.c; you = kind == 'you'
    if P.glow and not you: return
    if P.log is not None: P.log.append(('pawn', kind, _dev(x + hdx - .19 * h, yf - h + hdy, x + hdx + .19 * h, yf - .62 * h), a, h))
    c.save()
    if arm > 0.02:
        sx = x + arm_side * 0.20 * h; sy = yf - 0.46 * h
        ex = x + arm_side * (0.20 + 0.16 * arm) * h; ey = sy - (0.52 * arm) * h
        c.set_line_width(0.10 * h); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(sx, sy); c.line_to(ex, ey)
        if P.glow: rgba(CYAN_E, a)
        else: rgba(CYAN_C if you else (0.85, 0.85, 0.83), a)
        c.stroke()
    pawn_path(x, yf, h, hdx, hdy)
    if P.glow: rgba(CYAN_E, 0.7 * a); c.fill()
    else:
        if you:
            g = cairo.RadialGradient(x - 0.05 * h, yf - 0.65 * h, 0.05 * h, x, yf - 0.45 * h, 0.75 * h)
            g.add_color_stop_rgba(0, *CYAN_C, a); g.add_color_stop_rgba(1, *CYAN_E, a)
        else:
            top, bot = {'white': ((0.97, 0.97, 0.94), (0.70, 0.70, 0.69)), 'grey': ((0.60, 0.60, 0.60), (0.36, 0.36, 0.36)),
                        'dim': ((0.42, 0.42, 0.42), (0.24, 0.24, 0.24))}[kind]
            g = cairo.RadialGradient(x - 0.18 * h, yf - 0.95 * h, 0.02 * h, x, yf - 0.5 * h, 0.85 * h)
            g.add_color_stop_rgba(0, *top, a); g.add_color_stop_rgba(1, *bot, a)
        c.set_source(g); c.fill()
    c.restore()

def font(size, weight='Bold'):
    c = P.c
    c.select_font_face('Montserrat ExtraBold' if weight == 'ExtraBold' else 'Montserrat', cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_NORMAL if weight == 'ExtraBold' else cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)

class LayoutError(Exception): pass

# Montserrat has no tick/cross/heart: they are drawn as strokes in a 1 x 1 cap-height box (x right, y down, centred).
SYMBOLS = {'\u2713': [[(-.45, .05), (-.12, .40), (.48, -.42)]], '\u2714': [[(-.45, .05), (-.12, .40), (.48, -.42)]],
           '\u2715': [[(-.38, -.38), (.38, .38)], [(.38, -.38), (-.38, .38)]], '\u2717': [[(-.38, -.38), (.38, .38)], [(.38, -.38), (-.38, .38)]],
           '\u2716': [[(-.38, -.38), (.38, .38)], [(.38, -.38), (-.38, .38)]], '\u2665': 'heart', '\u2764': 'heart'}
_GLYPH_OK = {}

def _check_glyph(ch, weight):
    """fail loudly instead of rendering an empty box."""
    k = (ch, weight)
    if k not in _GLYPH_OK:
        g = P.c.get_scaled_font().text_to_glyphs(0, 0, ch, False)
        _GLYPH_OK[k] = ch.isspace() or all(q.index != 0 for q in g)
    if not _GLYPH_OK[k]: raise LayoutError(f'no glyph for {ch!r} (U+{ord(ch):04X}) in the font: draw it as a shape or add it to SYMBOLS')

def _adv(ch, size, weight='Bold'):
    if ch in SYMBOLS: return 0.86 * size
    _check_glyph(ch, weight); return P.c.text_extents(ch).x_advance

def symbol(ch, x, y, size, a=1.0):
    """draw a SYMBOLS character centred at (x, y) in the current source colour."""
    c = P.c; k = 0.74 * size; sh = SYMBOLS[ch]; c.save(); c.new_path()
    if sh == 'heart':
        c.move_to(x, y + .46 * k); c.curve_to(x - .75 * k, y - .02 * k, x - .42 * k, y - .62 * k, x, y - .22 * k)
        c.curve_to(x + .42 * k, y - .62 * k, x + .75 * k, y - .02 * k, x, y + .46 * k); c.close_path(); c.fill()
    else:
        c.set_line_width(.20 * k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for st in sh:
            c.move_to(x + st[0][0] * k, y + st[0][1] * k)
            for q in st[1:]: c.line_to(x + q[0] * k, y + q[1] * k)
            c.stroke()
    c.restore()

def text_w(s, size, sp=0.05, weight='Bold'):
    font(size, weight)
    return sum(_adv(ch, size, weight) for ch in s) + sp * size * (len(s) - 1)

def fit(s, max_w, size, sp=0.05, weight='Bold'):
    """largest size <= size at which s fits max_w."""
    w = text_w(s, size, sp, weight)
    return size if w <= max_w else size * max_w / w

_BOX = []                   # recent box() frames in device space: [cx, cy, w, h, matrix, t, pass]

def note_box(x, y, w, h):
    """cards/panels register themselves so text centred in them is shrunk to fit."""
    if P.log is not None: P.log.append(('box', '', _dev(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 1.0, h))
    m = P.c.get_matrix(); _BOX[:] = _BOX[-11:] + [(x, y, w, h, tuple(m), _T[0], P.glow)]

def _inner_w(x, y):
    """inner width of the newest box this text sits in (same transform, same frame), else None."""
    m = tuple(P.c.get_matrix())
    for bx, by, w, h, bm, bt, bg in reversed(_BOX):
        if bt == _T[0] and bg == P.glow and bm == m and abs(x - bx) < 2 and abs(y - by) < h / 2: return w - 28
    return None

def text(s, x, y, size, col=WHITE, a=1.0, sp=0.05, anchor='c', weight='Bold', glow=False):
    """y = vertical centre of caps. Centred text inside a card()/panel shrinks to fit it."""
    if a <= 0.01 or (P.glow and not glow): return 0
    if anchor == 'c':
        iw = _inner_w(x, y)
        if iw: size = fit(s, iw, size, sp, weight)
    c = P.c; w = text_w(s, size, sp, weight); x0 = x - w / 2 if anchor == 'c' else x if anchor == 'l' else x - w
    font(size, weight); rgba(col, a); cx = x0
    for ch in s:
        adv = _adv(ch, size, weight)
        if ch in SYMBOLS: symbol(ch, cx + adv / 2, y, size); font(size, weight)
        else: c.move_to(cx, y + 0.36 * size); c.show_text(ch)
        cx += adv + sp * size
    if P.log is not None: P.log.append(('text', s, _dev(x0, y - .36 * size, x0 + w, y + .36 * size), a, size))
    return w

def rrect(x, y, w, h, r):
    c = P.c; r = min(r, h / 2, w / 2); c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def pill(label, x, y, t=9, t0=-9, size=30, col=WHITE, glow=False, out=1e9):
    """outlined pill label centred at (x, y); fades out from t=out."""
    k, a = pop(t, t0); a *= 1 - seg(t, out, out + 0.2)
    if a <= 0 or (P.glow and not glow): return
    tw = text_w(label, size, 0.08); w, h = tw + size * 1.5, size * 1.9
    with at(x, y, k):
        rrect(x - w / 2, y - h / 2, w, h, h / 2); rgba((0, 0, 0), 0.85 * a)
        if not P.glow: P.c.fill_preserve()
        rgba(col, a); P.c.set_line_width(2.5); P.c.stroke()
        text(label, x, y, size, col, a, 0.08, glow=glow)

def ring(x, y, r0, t, t0, d=0.7):
    """emphasis: two concentric blue rings with ticks expanding from (x, y)."""
    if P.measure or not (t0 <= t <= t0 + d): return
    u = min(1.0, (t - t0) / d); a = (1 - u) ** 1.5; c = P.c
    for i, rr in enumerate((r0 * (0.9 + 0.7 * eo(u)), r0 * (1.25 + 0.9 * eo(u)))):
        rgba(BLUE_L, a * (0.9 - 0.3 * i)); c.set_line_width(3 - i); c.new_path(); c.arc(x, y, rr, 0, 2 * math.pi); c.stroke()
        for k in range(36):
            ang = k * math.pi / 18 + u * 0.4; l = 10 if k % 3 == 0 else 5
            c.move_to(x + math.cos(ang) * rr, y + math.sin(ang) * rr); c.line_to(x + math.cos(ang) * (rr + l), y + math.sin(ang) * (rr + l))
        c.set_line_width(1.5); c.stroke()

def line(pts, col=WHITE, a=1.0, w=3.0, glow=False, close=False, fill=None):
    if a <= 0.01 or (P.glow and not glow): return
    c = P.c; c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path()
    if fill is not None: rgba(fill[0], fill[1] * a); c.fill_preserve()
    rgba(col, a); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

def floor(a=1.0, x0=160, x1=1760):
    if P.glow or P.measure: return
    c = P.c; g = cairo.LinearGradient(x0, 0, x1, 0)
    for s, al in ((0, 0), (0.12, 1), (0.88, 1), (1, 0)): g.add_color_stop_rgba(s, *WHITE, al * a * 0.9)
    c.set_source(g); c.set_line_width(2); c.move_to(x0, FLOOR); c.line_to(x1, FLOOR); c.stroke()

# ---------- background (screen space) ----------
_rng = random.Random(7)
DUST = [(_rng.uniform(-100, W + 100), _rng.uniform(-50, H + 50), _rng.uniform(6, 30), _rng.uniform(0.04, 0.10),
         _rng.uniform(-14, 14), _rng.uniform(-9, 5), _rng.uniform(0, 6.28)) for _ in range(55)]

def background(t, camx):
    c = P.c; rgba((0, 0, 0)); c.paint()
    for x, y, r, al, vx, vy, ph in DUST:
        px = (x + vx * t - camx * (r / 60)) % (W + 200) - 100; py = (y + vy * t + 6 * math.sin(t * 0.5 + ph)) % (H + 100) - 50
        g = cairo.RadialGradient(px, py, 0, px, py, r)
        g.add_color_stop_rgba(0, 1, 1, 1, al); g.add_color_stop_rgba(0.6, 1, 1, 1, al * 0.6); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.arc(px, py, r, 0, 2 * math.pi); c.fill()

def grid(camx):
    """faint perspective floor grid below the floor line."""
    c = P.c; vx, vy = 960 - camx * 0.3 + 90 * math.sin(_T[0] * 0.7), 440
    for i in range(-14, 15):
        ang = math.atan2(1, i * 0.22); x1 = vx + math.cos(ang) * 2000; y1 = vy + math.sin(ang) * 2000
        g = cairo.LinearGradient(0, FLOOR, 0, H)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.0); g.add_color_stop_rgba(0.25, 1, 1, 1, 0.055); g.add_color_stop_rgba(1, 1, 1, 1, 0.03)
        c.set_source(g); c.set_line_width(1.2)
        # clip to below floor
        tt = (FLOOR - vy) / (y1 - vy); c.move_to(vx + (x1 - vx) * tt, FLOOR); c.line_to(x1, y1); c.stroke()

# ---------- captions ----------
def build_captions(cfg, words):
    """caption chunks timed by words.json -> [[start, end, [(WORD, is_key)]]].
    Per line "caps": "CHUNK ONE|CHUNK *KEY* TWO" (same words as "text", | = chunk break, *x* = blue keyword).
    Without "caps": automatic 2-5 word chunks."""
    caps = []
    for li, l in enumerate(cfg['lines']):
        ws = words[li]
        if 'caps' in l:
            chunks = [c.split() for c in l['caps'].split('|')]
        else:
            toks = l['text'].upper().split(); chunks = [toks[i:i + 4] for i in range(0, len(toks), 4)]
        n = sum(len(c) for c in chunks)
        if len(ws) != n:   # fall back: spread over the line
            s0, e0 = (ws[0]['s'], ws[-1]['e']) if ws else (0, 1)
            ws = [{'s': s0 + (e0 - s0) * i / n, 'e': s0 + (e0 - s0) * (i + 1) / n} for i in range(n)]
            print('caption timing fallback on line', li)
        i = 0
        for ch in chunks:
            wl = []
            for tk in ch:
                key = '*' in tk; wl.append((tk.replace('*', '').rstrip(',:'), key))
            caps.append([ws[i]['s'], None, wl]); i += len(ch)
    for i in range(len(caps)):
        caps[i][1] = caps[i + 1][0] if i + 1 < len(caps) else caps[i][0] + 3.0
    return caps

def draw_caption(t, caps, end_t):
    cur = None
    for s, e, wl in caps:
        if s - 0.03 <= t: cur = (s, e, wl)
    if cur is None or t >= end_t: cur = caps[0]
    s, e, wl = cur; c = P.c
    a = cl((t - s + 0.03) / 0.08) if t > 0.05 else 1.0
    dy = 6 * (1 - eo((t - s) / 0.12)) if t > 0.05 else 0
    parts = [w for w, _ in wl]; size = fit(' '.join(parts), CAP_MAXW, CAP_SIZE); sp_w = text_w(' ', size, 0.05)
    widths = [text_w(w, size, 0.05) for w in parts]; tot = sum(widths) + sp_w * (len(parts) - 1)
    x = 960 - tot / 2
    for (w, key), ww in zip(wl, widths):
        text(w, x, CAP_Y + dy, size, KEY if key else CAPW, a, 0.05, 'l', glow=key); x += ww + sp_w

# ---------- frame ----------
CTX = {}

def check_fonts():
    got = subprocess.run(['fc-match', '-f', '%{family}', 'Montserrat:bold'], capture_output=True, text=True).stdout
    if 'Montserrat' not in got: raise SystemExit('Montserrat is not installed: run  bash tools/setup.sh  first (the render would use a wrong font)')

def setup(vdir, mod):
    check_fonts()
    cfg = json.load(open(f'{vdir}/script.json', encoding='utf-8'))
    words = json.load(open(f'{vdir}/words.json')); timing = json.load(open(f'{vdir}/timing.json'))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    S = importlib.import_module(mod)
    caps = build_captions(cfg, words)
    voice_end = timing[-1]['end']
    total = voice_end + S.TAIL
    CTX.update(cfg=cfg, words=words, timing=timing, S=S, caps=caps, total=total, voice_end=voice_end)
    S.init(cfg, words, timing)
    return total

def draw(t, glow):
    S = CTX['S']; P.glow = glow; c = P.c; _T[0] = t
    camx = S.camera_x(t)
    if not glow:
        background(t, camx); grid(camx)
    S.draw_scenes(t)
    c.identity_matrix()
    if glow: c.scale(1 / GS, 1 / GS)
    if not os.environ.get('NOCAP'): draw_caption(t, CTX['caps'], CTX['voice_end'] + S.LOOP_AT + 0.2)   # NOCAP=1: clean stills for covers

def frame_bytes(i):
    t = i / FPS
    m = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); P.c = cairo.Context(m); draw(t, False); m.flush()
    g = cairo.ImageSurface(cairo.FORMAT_RGB24, W // GS, H // GS); P.c = cairo.Context(g); P.c.set_source_rgb(0, 0, 0); P.c.paint()
    P.c.scale(1 / GS, 1 / GS); draw(t, True); g.flush()
    A = np.ndarray((H, W, 4), np.uint8, m.get_data())[:, :, :3].astype(np.uint16)         # B,G,R
    gb = np.ndarray((H // GS, W // GS, 4), np.uint8, g.get_data())[:, :, :3]               # B,G,R small
    gi = Image.fromarray(np.ascontiguousarray(gb))
    g1 = np.asarray(gi.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR), np.uint16)
    g2 = np.asarray(gi.filter(ImageFilter.GaussianBlur(2.5)).resize((W, H), Image.BILINEAR), np.uint16)
    G = (g1 * 12 + g2 * 3) // 8
    A = np.maximum(A, G) + G // 6   # halo without bleaching the cyan core to white
    return np.minimum(A, 255).astype(np.uint8).tobytes()   # bgr24

def _init_worker(vdir, mod): setup(vdir, mod)

def main():
    vdir, mod = sys.argv[1], sys.argv[2]
    total = setup(vdir, mod)
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','):
            b = frame_bytes(int(float(s) * FPS))
            Image.frombuffer('RGB', (W, H), b).convert('RGB').save(f'{vdir}/prev_{float(s):05.2f}.png')
            im = Image.open(f'{vdir}/prev_{float(s):05.2f}.png'); r, g, bb = im.split(); Image.merge('RGB', (bb, g, r)).save(f'{vdir}/prev_{float(s):05.2f}.png')
        return
    from multiprocessing import Pool
    n = int(total * FPS)
    out = f'{vdir}/out.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', f'{vdir}/voice_sfx.wav' if os.path.exists(f'{vdir}/voice_sfx.wav') else f'{vdir}/voice.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,apad', '-c:v', 'libx264', '-preset', os.environ.get('VM_PRESET', 'medium'), '-crf', '16',
                           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get('JOBS', os.cpu_count())), _init_worker, (vdir, mod)) as pool:
        for k, b in enumerate(pool.imap(frame_bytes, range(n), chunksize=6)):
            ff.stdin.write(b)
            if k % 600 == 0: print(f'{k}/{n}', flush=True)
    ff.stdin.close(); ff.wait(); print('wrote', out, f'{total:.1f}s')

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import engine; engine.main()   # run via the module so scene files share its state
