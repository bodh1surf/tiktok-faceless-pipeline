"""Bold-look kit (Dec 2026 bolder test). Shared state + big primitives. Scenes do `from bkit import *`.
Layout is set from <video_dir>/script.json "aspect": 16:9 (1920x1080) or 9:16 (1080x1920)."""
import json, math, sys, cairo, random

CFG = json.load(open(f'{sys.argv[1]}/script.json', encoding='utf-8')) if len(sys.argv) > 1 else {}
VERT = CFG.get('aspect', '16:9') == '9:16'
W, H = (1080, 1920) if VERT else (1920, 1080)
FPS = 60; GS = 4
if VERT: CX, CAP_Y, TOP, FLOOR, CAP_SIZE = 540, 330, 560, 1390, 175
else:    CX, CAP_Y, TOP, FLOOR, CAP_SIZE = 960, 175, 340, 780, 195
CY = (TOP + FLOOR) // 2            # stage centre
SW = FLOOR - TOP                    # stage height
CYAN_C, CYAN_E = (0x90/255, 0xF0/255, 0xF8/255), (0x58/255, 0xE8/255, 0xF8/255)
WHITE, GREY, DIM = (0.96, 0.96, 0.94), (0.55, 0.55, 0.55), (0.30, 0.30, 0.30)
ACC = (0x2B/255, 0xD9/255, 0x7C/255); RED = (0.93, 0.22, 0.20); GOLD = (0.96, 0.72, 0.18); BLUE = (0.35, 0.72, 0.98)

def cl(x, a=0., b=1.): return max(a, min(b, x))
def seg(t, a, b): return cl((t - a) / (b - a)) if b > a else float(t >= a)
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def eb(x): x = cl(x); c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def lerp(a, b, u): return a + (b - a) * u

class P: c = None; glow = False; t = 0.0; log = None; quiet = 0; zoom = 1.0; truck = 0.0   # zoom, truck: this scene's camera, set by engine; log: list while tools/layoutcheck.py measures a frame; quiet > 0 = drawing a backdrop, not an object
def _dev(x0, y0, x1, y1):
    q = [P.c.user_to_device(a, b) for a, b in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    return min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q)
def logbox(name, x0, y0, x1, y1, a):
    if P.log is not None and not P.quiet: P.log.append(('box', name, _dev(x0, y0, x1, y1), a, 0))
def place(f):
    """a backdrop: draws nothing in the glow pass (every primitive skips itself) but still returns its door/bed position; the layout check doesn't count it as an object."""
    def g(*a, **k):
        P.quiet += 1; c = P.c; c.save()
        if P.zoom != 1.0 or P.truck: q = 1.035 / (1 + .6 * (P.zoom - 1)); c.translate(CX + P.truck, FLOOR); c.scale(q, q); c.translate(-CX, -FLOOR)      # depth: the backdrop moves less than the people in front, feet stay on the floor
        try: return f(*a, **k)
        finally: P.quiet -= 1; c.restore()
    g.__name__ = f.__name__; return g
_GLYPH_OK = {}
def check_glyphs(s):
    """fail loudly instead of rendering an empty box (Anton has no tick/cross/heart: use tick(), cross(), heart())."""
    for ch in s:
        if ch not in _GLYPH_OK: _GLYPH_OK[ch] = ch.isspace() or all(q.index != 0 for q in P.c.get_scaled_font().text_to_glyphs(0, 0, ch, False))
        if not _GLYPH_OK[ch]: raise ValueError(f'no glyph for {ch!r} (U+{ord(ch):04X}) in the font: draw it as a shape')
def fit(s, max_w, size, f='Anton'):
    """largest size <= size at which s fits max_w."""
    w = tw(s, size, f); return size if w <= max_w or w < 1 else size * max(max_w, 1) / w
def boxed(s, x, y, w, h, size=90, col=WHITE, a=1.0, pad=30, **kw):
    """box with text that always fits inside it."""
    box(x, y, w, h, kw.pop('edge', WHITE), a, **kw); text(s, x, y, fit(s, w - 2 * pad, min(size, h * .72)), col, a)
def rgba(col, a=1.0): P.c.set_source_rgba(col[0], col[1], col[2], a)

def noglow(f):
    def g(*a, **k):
        if P.glow: return
        return f(*a, **k)
    g.__name__ = f.__name__; return g

def lit(col, y0, y1, a=1.0, k=.16):
    """set the brush to col lit from above: a touch lighter at the top, darker at the bottom, so shapes look solid instead of flat."""
    if y1 - y0 < 1e-6: return rgba(col, a)
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, *[min(1, v * (1 + k)) for v in col], a); g.add_color_stop_rgba(1, *[v * (1 - k) for v in col], a); P.c.set_source(g)
def shadow(x, y, w, a=1.0):
    """soft contact shadow under anything w wide that stands on y."""
    if P.glow or a <= .01 or w <= 0: return
    c = P.c; c.save(); c.translate(x, y); c.scale(w * .58, w * .58 * .13); g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, 0, 0, 0, .62 * a); g.add_color_stop_rgba(.6, 0, 0, 0, .32 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.new_path(); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()

def frect(x, y, w, h, r, col, a=1.0, glow=False):
    if P.glow and not glow: return
    rrect(x, y, w, h, r); lit(col, y, y + h, a, 0 if P.quiet else .14); P.c.fill(); logbox('block', x, y, x + w, y + h, a)

def pop(t, t0, d=0.22):
    if t < t0: return 0.7, 0.0
    u = (t - t0) / d; return 0.7 + 0.3 * eb(u), cl(u * 2)

class at:
    def __init__(s, x, y, k=1.0, rot=0.0): s.a = (x, y, k, rot)
    def __enter__(s):
        x, y, k, r = s.a; c = P.c; c.save(); c.translate(x, y)
        if r: c.rotate(r)
        c.scale(k, k); c.translate(-x, -y)
    def __exit__(s, *e): P.c.restore()

# ---- text (Anton, big) ----
def font(size, f='Anton'):
    P.c.select_font_face(f, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); P.c.set_font_size(size)
def tw(s, size, f='Anton'): font(size, f); return P.c.text_extents(s).x_advance
def text(s, x, y, size, col=WHITE, a=1.0, anchor='c', outline=0, glow=False, f='Anton'):
    """y = vertical centre of the caps."""
    glow = False
    if a <= 0.01 or (P.glow and not glow): return 0
    c = P.c; font(size, f); check_glyphs(s); e = c.text_extents(s); capH = c.text_extents('H').height
    x0 = x - e.x_advance / 2 if anchor == 'c' else x if anchor == 'l' else x - e.x_advance
    c.new_path(); c.move_to(x0, y + capH / 2); c.text_path(s)
    if outline: c.set_line_width(outline); c.set_line_join(cairo.LINE_JOIN_ROUND); rgba((0, 0, 0), a); c.stroke_preserve()
    rgba(col, a); c.fill()
    if P.log is not None: P.log.append(('text', s, _dev(x0, y - capH / 2, x0 + e.x_advance, y + capH / 2), a, size))
    return e.x_advance

def rrect(x, y, w, h, r):
    c = P.c; r = min(r, h / 2, w / 2); c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()

def poly(pts, col=WHITE, a=1.0, w=8, fill=None, close=True, glow=False):
    if a <= 0.01 or (P.glow and not glow): return
    logbox('shape', min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts), a if fill is not None else 0)
    c = P.c; c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    if close: c.close_path()
    if fill is not None: rgba(fill, a); c.fill_preserve() if w else c.fill()
    if w: rgba(col, a); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path()

def box(x, y, w, h, col=WHITE, a=1.0, lw=8, fill=(0.07, 0.08, 0.09), r=14, glow=False):
    if a <= 0.01 or (P.glow and not glow): return
    rrect(x - w / 2, y - h / 2, w, h, r); logbox('box', x - w / 2, y - h / 2, x + w / 2, y + h / 2, a)
    if fill is not None: lit(fill, y - h / 2, y + h / 2, a, 0 if P.quiet else .12); P.c.fill_preserve()
    rgba(col, a); P.c.set_line_width(lw); P.c.stroke()

def circle(x, y, r, col=WHITE, a=1.0, lw=0, glow=False):
    if a <= 0.01 or (P.glow and not glow): return
    logbox('circle', x - r, y - r, x + r, y + r, 0 if lw else a)
    P.c.new_path(); P.c.arc(x, y, r, 0, 2 * math.pi); rgba(col, a)
    if lw: P.c.set_line_width(lw); P.c.stroke()
    else: P.c.fill()

def ln(x1, y1, x2, y2, col=WHITE, a=1.0, w=8, glow=False):
    if a <= 0.01 or (P.glow and not glow): return
    c = P.c; c.new_path(); c.move_to(x1, y1); c.line_to(x2, y2); rgba(col, a); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()

# ---- shapes for ticks/crosses (font has no glyphs) ----
def cross(x, y, s, p=1.0, col=RED, a=1.0, w=None):
    w = w or s * .34
    ln(x - s, y - s, lerp(x - s, x + s, eo(p * 2)), lerp(y - s, y + s, eo(p * 2)), col, a, w)
    if p > .5: ln(x + s, y - s, lerp(x + s, x - s, eo(p * 2 - 1)), lerp(y - s, y + s, eo(p * 2 - 1)), col, a, w)
def tick(x, y, s, p=1.0, col=ACC, a=1.0, w=None):
    w = w or s * .34; ax, ay, bx, by, cx, cy = x - s, y, x - s * .3, y + s * .7, x + s, y - s * .8
    ln(ax, ay, lerp(ax, bx, eo(p * 2)), lerp(ay, by, eo(p * 2)), col, a, w)
    if p > .5: ln(bx, by, lerp(bx, cx, eo(p * 2 - 1)), lerp(by, cy, eo(p * 2 - 1)), col, a, w)
def arrow(x1, y1, x2, y2, p=1.0, col=WHITE, a=1.0, w=12, head=34):
    p = cl(p)
    if p <= 0: return
    ex, ey = lerp(x1, x2, p), lerp(y1, y2, p); ln(x1, y1, ex, ey, col, a, w); an = math.atan2(y2 - y1, x2 - x1)
    for d in (2.6, -2.6): ln(ex, ey, ex + math.cos(an + d) * head, ey + math.sin(an + d) * head, col, a, w)

def ring(x, y, r0, t, t0, d=0.6, col=ACC):
    if not (t0 <= t <= t0 + d): return
    u = cl((t - t0) / d); circle(x, y, r0 * (0.8 + 0.9 * eo(u)), col, (1 - u) ** 1.3, 7)

# ---- people ----
def pawn(x, yf, h, kind='white', a=1.0, hdx=0.0, arm=0.0, arm_side=1, bob=True):
    if a <= 0.01: return
    if kind == 'you':
        h = max(h, 250 if VERT else 270); mg = .33 * h + (115 if VERT else 60); x = min(max(x, mg), W - mg)
    if bob: h *= 1 + 0.02 * math.sin(P.t * 3.2 + x * 0.013)
    c = P.c; you = kind == 'you'
    if P.glow and not you: return
    r = 0.19 * h; wt, wb, yt, rr = 0.50 * h, 0.66 * h, yf - 0.56 * h, 0.21 * h
    if P.log is not None: P.log.append(('pawn', kind, _dev(x + hdx - r, yf - h, x + hdx + r, yf - h + 2 * r), a, h))
    if arm > 0.02:
        sx = x + arm_side * 0.20 * h; sy = yf - 0.46 * h; ex = x + arm_side * (0.20 + 0.16 * arm) * h; ey = sy - 0.52 * arm * h
        c.set_line_width(0.10 * h); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(sx, sy); c.line_to(ex, ey)
        rgba(CYAN_E if P.glow else (CYAN_C if you else (0.85, 0.85, 0.83)), a); c.stroke()
    c.new_path(); c.arc(x + hdx, yf - h + r, r, 0, 2 * math.pi); c.close_path()
    c.new_sub_path(); c.move_to(x - wb / 2, yf); c.line_to(x - wt / 2, yt + rr); c.arc(x - wt / 2 + rr, yt + rr, rr, math.pi, 1.5 * math.pi)
    c.line_to(x + wt / 2 - rr, yt); c.arc(x + wt / 2 - rr, yt + rr, rr, 1.5 * math.pi, 2 * math.pi); c.line_to(x + wb / 2, yf); c.close_path()
    if P.glow: rgba(CYAN_E, .75 * a); c.fill(); return
    if you:
        g = cairo.RadialGradient(x - .05 * h, yf - .65 * h, .05 * h, x, yf - .45 * h, .75 * h); g.add_color_stop_rgba(0, *CYAN_C, a); g.add_color_stop_rgba(1, *CYAN_E, a)
    else:
        top, bot = {'white': ((.97, .97, .94), (.70, .70, .69)), 'grey': ((.60, .60, .60), (.36, .36, .36)), 'dim': ((.42, .42, .42), (.24, .24, .24))}[kind]
        g = cairo.RadialGradient(x - .18 * h, yf - .95 * h, .02 * h, x, yf - .5 * h, .85 * h); g.add_color_stop_rgba(0, *top, a); g.add_color_stop_rgba(1, *bot, a)
    c.set_source(g); c.fill()

# ---- money + objects (all big, solid) ----
@noglow
def coin(x, y, r, a=1.0, col=GOLD, label='$'):
    circle(x, y, r, col, a); circle(x, y, r * .78, (0.1, 0.07, 0.0), a * .35, r * .1)
    text(label, x, y, r * 1.15, (0.25, 0.16, 0.0), a, f='Anton')

@noglow
def coin_stack(x, y, n, r=70, a=1.0, col=GOLD):
    """stack of n coins seen from the side, base at y."""
    for i in range(n):
        yy = y - i * r * .30; rrect(x - r, yy - r * .3, 2 * r, r * .42, r * .2); rgba(col if i % 2 == 0 else tuple(c * .82 for c in col), a); P.c.fill()
        rrect(x - r, yy - r * .3, 2 * r, r * .42, r * .2); rgba((0.2, .12, 0), a * .5); P.c.set_line_width(3); P.c.stroke()

@noglow
def bill(x, y, w=240, a=1.0, col=ACC, rot=0.0, label='$'):
    h = w * .5
    with at(x, y, 1, rot):
        box(x, y, w, h, tuple(c * .55 for c in col), a, 6, tuple(c * .30 for c in col), 10); circle(x, y, h * .30, col, a, 6); text(label, x, y, h * .42, col, a)

@noglow
def bag(x, y, s=1.0, a=1.0, label='$', col=ACC):
    """money bag, base at y, height ~ 300*s."""
    with at(x, y, s):
        P.c.new_path(); P.c.move_to(x - 40, y - 250); P.c.curve_to(x - 150, y - 150, x - 190, y - 40, x - 140, y - 10)
        P.c.curve_to(x - 60, y + 20, x + 60, y + 20, x + 140, y - 10); P.c.curve_to(x + 190, y - 40, x + 150, y - 150, x + 40, y - 250); P.c.close_path()
        rgba((0.10, 0.20, 0.14), a); P.c.fill_preserve(); rgba(col, a); P.c.set_line_width(9); P.c.stroke()
        poly([(x - 55, y - 262), (x + 55, y - 262), (x + 40, y - 245), (x - 40, y - 245)], col, a, 8, (0.1, 0.2, 0.14))
        text(label, x, y - 105, 150, col, a)

@noglow
def phone(x, y, s=1.0, a=1.0, col=WHITE):
    with at(x, y, s):
        box(x, y, 230, 420, col, a, 9, (0.06, 0.07, 0.08), 34); box(x, y - 160, 60, 10, DIM, a, 0, DIM, 5)

@noglow
def house(x, y, s=1.0, a=1.0, col=WHITE, p=1.0):
    """house outline base y, ~340*s tall, drawn p 0..1."""
    with at(x, y, s):
        pts = [(x - 190, y), (x - 190, y - 170), (x, y - 330), (x + 190, y - 170), (x + 190, y)]
        n = max(2, int(2 + (len(pts) - 1) * cl(p))); poly(pts[:n], col, a, 12, (0.08, 0.09, 0.1) if p >= 1 else None, close=p >= 1)
        if p >= 1: box(x, y - 70, 70, 140, col, a, 8, (0.05, 0.06, 0.07), 6)

@noglow
def car(x, y, s=1.0, a=1.0, col=WHITE):
    with at(x, y, s):
        poly([(x - 260, y - 40), (x - 250, y - 120), (x - 130, y - 135), (x - 70, y - 210), (x + 90, y - 210), (x + 170, y - 135), (x + 255, y - 120), (x + 265, y - 40)], col, a, 10, (0.09, 0.1, 0.12))
        for wx in (-150, 160): circle(x + wx, y - 30, 52, (0.04, 0.04, 0.05), a); circle(x + wx, y - 30, 52, col, a, 10)

@noglow
def calendar(x, y, w, h, top, big, a=1.0, col=WHITE, bigcol=WHITE, bigsize=None):
    box(x, y, w, h, col, a, 9, (0.07, 0.08, 0.09), 20)
    P.c.save(); rrect(x - w / 2, y - h / 2, w, h * .26, 20); rgba(RED if top else col, a * .9); P.c.fill(); P.c.restore()
    text(top, x, y - h / 2 + h * .13, h * .15, WHITE, a); text(big, x, y + h * .13, bigsize or h * .5, bigcol, a)

@noglow
def clock(x, y, r, t=0.0, a=1.0, col=WHITE, speed=1.0):
    circle(x, y, r, (0.07, 0.08, 0.09), a); circle(x, y, r, col, a, 10)
    for k in range(12): an = k * math.pi / 6; ln(x + math.cos(an) * r * .82, y + math.sin(an) * r * .82, x + math.cos(an) * r * .93, y + math.sin(an) * r * .93, col, a * .8, 6)
    m = t * speed * 2 * math.pi; ln(x, y, x + math.sin(m) * r * .78, y - math.cos(m) * r * .78, col, a, 9); ln(x, y, x + math.sin(m / 12) * r * .5, y - math.cos(m / 12) * r * .5, col, a, 13)

def chart(x0, y0, x1, y1, fn, p, col=ACC, a=1.0, lw=14, glow=True, grid=True, dot=True):
    """axes + curve fn(u)->0..1 drawn up to progress p. returns head (x, y)."""
    if grid:
        ln(x0, y0, x0, y1, GREY, a * .6, 6); ln(x0, y0, x1, y0, GREY, a * .6, 6)
        for k in range(1, 4): ln(x0, lerp(y0, y1, k / 4), x1, lerp(y0, y1, k / 4), DIM, a * .5, 3)
    if p <= 0: return x0, y0
    n = 80; pts = [(lerp(x0, x1, i / n * p), lerp(y0, y1, fn(i / n * p))) for i in range(n + 1)]
    if not P.glow:
        P.c.new_path(); P.c.move_to(pts[0][0], y0)
        for q in pts: P.c.line_to(*q)
        P.c.line_to(pts[-1][0], y0); P.c.close_path(); g = cairo.LinearGradient(0, y1, 0, y0); g.add_color_stop_rgba(0, *col, .28 * a); g.add_color_stop_rgba(1, *col, 0); P.c.set_source(g); P.c.fill()
    poly(pts, col, a, lw, None, close=False, glow=glow)
    if dot: circle(*pts[-1], lw * 1.1, WHITE, a, glow=glow)
    return pts[-1]

@noglow
def bars(x, y, w, hs, cols, a=1.0, gap=0.18, p=1.0):
    """bars standing on y, total width w, heights hs (px)."""
    n = len(hs); bw = w / (n + gap * (n - 1))
    for i, hh in enumerate(hs):
        hh *= eo(cl(p * (n + 1) - i)); bx = x - w / 2 + i * bw * (1 + gap)
        if hh > 1: rrect(bx, y - hh, bw, hh, 8); rgba(cols[i], a); P.c.fill()

def floor_line(a=1.0):
    if P.glow: return
    g = cairo.LinearGradient(80, 0, W - 80, 0)
    for s, al in ((0, 0), (.1, 1), (.9, 1), (1, 0)): g.add_color_stop_rgba(s, 1, 1, 1, al * a * .55)
    P.c.set_source(g); P.c.set_line_width(4); P.c.move_to(80, FLOOR); P.c.line_to(W - 80, FLOOR); P.c.stroke()

def label(s, x, y, size=64, col=WHITE, a=1.0, glow=False, outline=8):
    """big plain-text label (no pill, no box)."""
    return text(s, x, y, size, col, a, outline=outline, glow=glow)

@noglow
def jar(x, y, w, h, fill, a=1.0, col=WHITE, fcol=ACC, label=None, lsize=70):
    """glass jar centred (x,y), fill 0..1, label under the lid (big)."""
    if fill > 0:
        fh = (h - 24) * cl(fill); rrect(x - w / 2 + 12, y + h / 2 - 12 - fh, w - 24, fh, 16); rgba(fcol, .9 * a); P.c.fill()
    box(x, y, w, h, col, a, 9, None, 30)
    rrect(x - w * .42, y - h / 2 - 34, w * .84, 34, 8); rgba(col, a); P.c.fill()
    if label: text(label, x, y, lsize, WHITE, a, outline=lsize * .12)

@noglow
def padlock(x, y, s=1.0, a=1.0, col=RED, openp=0.0):
    with at(x, y, s):
        P.c.new_path(); P.c.arc(x, y - 70 - 40 * openp, 70, math.pi, 2 * math.pi); P.c.line_to(x + 70, y - 20); P.c.move_to(x - 70, y - 70 - 40 * openp); P.c.line_to(x - 70, y - 20)
        rgba(col, a); P.c.set_line_width(24); P.c.stroke(); box(x, y + 20, 220, 170, col, a, 0, col, 24); circle(x, y + 8, 22, (0.1, 0.05, 0.05), a); ln(x, y + 8, x, y + 55, (0.1, 0.05, 0.05), a, 14)

@noglow
def snowball(x, y, r, a=1.0, rot=0.0):
    circle(x, y, r, (0.92, 0.95, 0.98), a); circle(x, y, r, (0.55, 0.62, 0.7), a, max(4, r * .06))
    for k in range(3):
        an = rot + k * 2.1; ln(x + math.cos(an) * r * .3, y + math.sin(an) * r * .3, x + math.cos(an) * r * .75, y + math.sin(an) * r * .75, (0.6, 0.66, 0.74), a, max(4, r * .06))

@noglow
def wobble(x0, x1, yc, amp, t, a=1.0, col=BLUE, w=12):
    pts = [(lerp(x0, x1, i / 60), yc + amp * math.sin(i * .35 + t * 2.5) * (0.6 + .4 * math.sin(i * .11))) for i in range(61)]
    poly(pts, col, a, w, None, close=False)

@noglow
def envelope(x, y, w=240, a=1.0, col=WHITE, openp=0.0):
    h = w * .66; box(x, y, w, h, col, a, 7, (0.9, .9, .85) if col == WHITE else (0.1, .12, .14), 8)
    tip = y + h * .12 - (h * .72 * openp * 1.0) if False else y + h * .08
    poly([(x - w / 2, y - h / 2), (x, y + h * .1 - h * .85 * openp), (x + w / 2, y - h / 2)], col, a, 7, (0.8, .8, .75) if col == WHITE else None, close=False)

@noglow
def door(x, y, w=200, h=320, a=1.0, col=WHITE, openp=0.0, lit=False):
    """door standing on y (base)."""
    if lit: rrect(x - w / 2 - 10, y - h - 10, w + 20, h + 10, 12); rgba(ACC, .35 * a); P.c.fill()
    box(x, y - h / 2, w, h, col, a, 9, (0.06, .07, .08), 8)
    if openp > 0:
        k = 1 - .85 * openp; poly([(x - w / 2, y - h), (x - w / 2 + w * k, y - h + 20), (x - w / 2 + w * k, y - 20), (x - w / 2, y)], col, a, 8, (0.2, .22, .25))
    else: circle(x + w * .3, y - h * .45, 11, col, a)

@noglow
def book(x, y, s=1.0, a=1.0, col=ACC):
    with at(x, y, s):
        box(x, y, 190, 250, col, a, 8, tuple(c * .5 for c in col), 10); ln(x - 70, y - 70, x + 60, y - 70, WHITE, a * .8, 8); ln(x - 70, y - 30, x + 40, y - 30, WHITE, a * .8, 8); ln(x - 80, y - 125, x - 80, y + 125, tuple(c * 1.0 for c in col), a, 14)

@noglow
def bucket(x, y, s=1.0, a=1.0):
    with at(x, y, s):
        pts = [(x - 85, y - 120), (x + 85, y - 120), (x + 65, y + 120), (x - 65, y + 120)]
        poly(pts, WHITE, a, 8, (0.93, .93, .9))
        for k in (-45, 0, 45):
            poly([(x + k - 12, y - 118), (x + k + 12, y - 118), (x + k * .8 + 10, y + 118), (x + k * .8 - 10, y + 118)], RED, a, 0, RED)
        poly([(x - 95, y - 140), (x + 95, y - 140), (x + 85, y - 118), (x - 85, y - 118)], RED, a, 8, RED)
        circle(x, y + 5, 62, (0.96, .96, .94), a); ln(x - 40, y + 45, x + 55, y - 45, (0.55, .3, .1), a, 40); circle(x + 55, y - 45, 38, (0.72, .42, .15), a); ln(x - 40, y + 45, x - 62, y + 68, (0.95, .95, .9), a, 16); circle(x - 70, y + 62, 11, (0.95, .95, .9), a); circle(x - 55, y + 77, 11, (0.95, .95, .9), a)

@noglow
def stage_glow(x, y, r, col=ACC, a=.3):
    g = cairo.RadialGradient(x, y, 10, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0); P.c.set_source(g); P.c.arc(x, y, r, 0, 7); P.c.fill()

_SP = random.Random(11)
SPARK = [(_SP.uniform(.08, .92), _SP.uniform(0, 1), _SP.uniform(5, 13), _SP.uniform(40, 110), _SP.uniform(0, 6.3)) for _ in range(30)]
@noglow
def sparkles(t, n=18, col=WHITE, a=.55, y0=None, y1=None):
    """slow drifting motes across the stage: keeps beats alive."""
    y0 = TOP if y0 is None else y0; y1 = FLOOR if y1 is None else y1
    for fx, fy, r, v, ph in SPARK[:n]:
        u = (fy + t * v / (y1 - y0)) % 1; x = W * (.08 + .84 * ((fx + .05 * math.sin(t * .8 + ph)) % 1)); y = y1 - u * (y1 - y0)
        circle(x, y, r, col, a * math.sin(u * math.pi))
