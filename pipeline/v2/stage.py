"""Shared stage for the emerald explainer look (extracted from scenes_best01.py): grid floor, spotlight, figures, counters, rays, bars, doors."""
from kit import *

ACC = GOLD                       # emerald accent (engine maps GOLD -> #2BD97C)
GREYF = (0.54, 0.54, 0.54)       # crowd grey #8A8A8A
HZ = 500                         # horizon of the grid floor
NUM = 'Anton'

def fv(years, pay=5000, r=.07):  # invested at the end of each year
    v = 0.
    for _ in range(int(years)): v = v * (1 + r) + pay
    fr = years - int(years)
    return v * (1 + r) ** fr + pay * fr if fr else v

# ---------- stage ----------
V3 = __import__('engine').V3
FLOOR = 'none' if V3 else __import__('engine')._CFG.get('floor', 'grid')   # owner 2026-12-06: vary backgrounds per video: grid | horizon | dots | rings | none

def floor(ctx, t, a=1.):
    if FLOOR == 'none': return
    if FLOOR == 'horizon':              # single glowing horizon line + soft floor glow, no grid
        g = cairo.LinearGradient(0, YG, 0, YG + 160); g.add_color_stop_rgba(0, *ACC, .07 * a); g.add_color_stop_rgba(1, *ACC, 0)
        ctx.set_source(g); ctx.rectangle(0, YG, W, H - YG); ctx.fill()
        line(ctx, 0, YG, W, YG, 3, ACC, .55 * a); return
    if FLOOR == 'dots':                 # drifting dot matrix wall
        off = (t * 14) % 60
        for r in range(19):
            for c in range(34):
                x, y = c * 60 + off - 30, r * 60 + 15; dd = math.hypot(x - CX, y - CY) / 1100
                ctx.rectangle(x - 2, y - 2, 4, 4)
        rgba(ctx, ACC, .16 * a); ctx.fill(); line(ctx, 0, YG, W, YG, 3, WHITE, .35 * a); return
    if FLOOR == 'rings':                # slow expanding rings from the centre (radar)
        for k in range(7):
            r = ((t * 40 + k * 170) % 1190); ctx.new_path(); ctx.arc(CX, CY + 80, r, 0, 7)
            rgba(ctx, ACC, .12 * a * (1 - r / 1190)); ctx.set_line_width(3); ctx.stroke()
        line(ctx, 0, YG, W, YG, 3, WHITE, .35 * a); return
    vx = CX + 60 * math.sin(t * .23)            # vanishing point drifts: parallax against the figures
    g = cairo.LinearGradient(0, HZ, 0, H); g.add_color_stop_rgba(0, *ACC, 0); g.add_color_stop_rgba(.35, *ACC, .10 * a); g.add_color_stop_rgba(1, *ACC, .22 * a)
    ctx.set_source(g); ctx.set_line_width(2)
    for k in range(-16, 17):
        ctx.move_to(vx + k * 6, HZ); ctx.line_to(vx + k * 330, H + 40)
    off = (t * .55) % 1                           # rows slide towards the camera: the floor never stops moving
    for i in range(1, 26):
        z = i - off
        if z <= .25: continue
        y = HZ + 520 / z
        if y > H: continue
        ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    hg = cairo.LinearGradient(0, HZ - 60, 0, HZ + 40); hg.add_color_stop_rgba(0, *ACC, 0); hg.add_color_stop_rgba(.6, *ACC, .07 * a); hg.add_color_stop_rgba(1, *ACC, 0)
    ctx.set_source(hg); ctx.rectangle(0, HZ - 60, W, 100); ctx.fill()

def spot(ctx, x, a=1., col=ACC, spread=230):
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, YG); g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(1, *col, .17 * a)
    ctx.move_to(x - 26, -20); ctx.line_to(x + 26, -20); ctx.line_to(x + spread, YG); ctx.line_to(x - spread, YG); ctx.close_path(); ctx.set_source(g); ctx.fill()
    pool = cairo.RadialGradient(x, YG, 5, x, YG, spread * 1.3); pool.add_color_stop_rgba(0, *col, .28 * a); pool.add_color_stop_rgba(1, *col, 0)
    ctx.save(); ctx.translate(x, YG); ctx.scale(1, .16); ctx.translate(-x, -YG); ctx.arc(x, YG, spread * 1.3, 0, 7); ctx.set_source(pool); ctx.fill(); ctx.restore()

def person(ctx, x, h, pose, t, a=1., col=WHITE, refl=True, yg=YG):
    if a <= 0: return
    refl = refl and not V3
    p = breathe(pose, t + x * .01)
    figure(ctx, x, yg, h, p, a, col)
    if refl:   # faint mirror on the glossy floor
        ctx.save(); ctx.translate(0, 2 * yg); ctx.scale(1, -1); figure(ctx, x, yg, h, p, a * .13, col); ctx.restore()

def you(ctx, x, t, pose=STAND, a=1., h=300, light=True):
    if light: spot(ctx, x, a)
    person(ctx, x, h, pose, t, a, ACC)

def crowd(ctx, xs, t, a=1., h=220, pose=STAND):
    for i, x in enumerate(xs): person(ctx, x, h * (1 - .04 * (i % 2)), pose, t + i * .7, a * .9, GREYF)

def over(ctx, s, a=1.):   # Reviewer E3/E4 (2026-12-06): tiny over-line removed (unreadable, clashed with captions)
    return

def counter(ctx, v, x, y, size=150, col=ACC, a=1., neg=False):
    text_c(ctx, ('-' if neg else '') + f'${v:,.0f}', x, y, size, col, a, NUM, 2)

def rays(ctx, x, y, p, t, col=ACC, n=18, r=1100):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * .12)
    for i in range(n):
        an = i * 2 * math.pi / n; w = .07
        g = cairo.RadialGradient(0, 0, 10, 0, 0, r); g.add_color_stop_rgba(0, *col, .20 * p); g.add_color_stop_rgba(1, *col, 0)
        ctx.move_to(0, 0); ctx.arc(0, 0, r, an - w, an + w); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.restore()

def wash(ctx, p, col=ACC):
    if p > 0: rgba(ctx, col, .10 * p); ctx.rectangle(-50, -50, W + 100, H + 100); ctx.fill()

def punch(ctx, p):   # payoff zoom 1.0 -> 1.08 around the centre
    z = 1 + .08 * p; ctx.translate(CX, CY); ctx.scale(z, z); ctx.translate(-CX, -CY)

def float_coins(ctx, x, y, u, a=1., n=5, rise=260, spread=120, speed=.9):
    for k in range(n):
        q = (u * speed + k / n) % 1
        coin(ctx, x + spread * math.sin(k * 2.4 + q * 2), y - rise * q, 22, a * (1 - q) * eo(q * 6))

def bar(ctx, x, y, w, h, p, col, label, a=1., right=None):
    rrect(ctx, x, y, w, h, h / 2); rgba(ctx, WHITE, .12 * a); ctx.fill()
    if p > 0: rrect(ctx, x, y, max(h, w * p), h, h / 2); rgba(ctx, col, .95 * a); ctx.fill()
    text_c(ctx, label, x + 10 + len(label) * 6.5, y - 22, 20, WHITE, .7 * a, 'Inter ExtraBold', 5)
    if right: text_c(ctx, right, x + w + 70, y + h * .8, 40, col, a, NUM, 1)

def door(ctx, x, y, w, h, open_, a=1., col=ACC):
    if open_ > 0:   # light pouring out
        g = cairo.LinearGradient(x, y, x, y + h); g.add_color_stop_rgba(0, *col, .55 * open_ * a); g.add_color_stop_rgba(1, *col, .25 * open_ * a)
        ctx.rectangle(x - w / 2, y, w, h); ctx.set_source(g); ctx.fill()
        fl = cairo.LinearGradient(0, y + h, 0, y + h + 220); fl.add_color_stop_rgba(0, *col, .3 * open_ * a); fl.add_color_stop_rgba(1, *col, 0)
        ctx.move_to(x - w / 2, y + h); ctx.line_to(x + w / 2, y + h); ctx.line_to(x + w * 1.4, y + h + 220); ctx.line_to(x - w * 1.4, y + h + 220); ctx.close_path(); ctx.set_source(fl); ctx.fill()
    ctx.new_path(); rrect(ctx, x - w / 2, y, w, h, 6); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(6); ctx.stroke()
    # the door leaf swings (drawn as a narrowing panel)
    lw = w * (1 - .85 * open_)
    ctx.new_path(); ctx.move_to(x - w / 2, y); ctx.line_to(x - w / 2 + lw, y + 14 * open_); ctx.line_to(x - w / 2 + lw, y + h - 14 * open_); ctx.line_to(x - w / 2, y + h); ctx.close_path()
    rgba(ctx, (.05, .07, .06), a); ctx.fill_preserve(); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(x - w / 2 + lw * .82, y + h * .52, 7, 0, 7); rgba(ctx, WHITE, a); ctx.fill()


def mix_col(a, b, p): return tuple(lerp(x, y, cl(p)) for x, y in zip(a, b))

# ---------- generic overnight-batch builders (2026-12-05) ----------
def lab(ctx, s, x, y, a=1., col=WHITE, size=22, sp=6):        # label: Reviewer E3, >= 30 px so it reads on a phone
    text_c(ctx, s, x, y, max(34, size * 1.4), col, .85 * a, 'Inter ExtraBold', min(sp, 3))   # Reviewer o02 r2: key labels >= 34 px

def big(ctx, s, x, y, size=120, col=ACC, a=1., sp=2):            # Anton number/word
    text_c(ctx, s, x, y, size, col, a, NUM, sp)

def panel(ctx, x, y, w, h, title, val, a=1., col=WHITE, vcol=None, vsize=90):
    if a <= 0: return
    ctx.new_path(); rrect(ctx, x - w / 2, y - h / 2, w, h, 18); rgba(ctx, col, .9 * a); ctx.set_line_width(5); ctx.stroke()
    lab(ctx, title, x, y - h / 2 + 52, a, col, 20)
    big(ctx, val, x, y + h * .22, vsize, vcol or col, a)

def check(ctx, x, y, a=1., s=22, col=ACC):
    if a <= 0: return
    ctx.new_path(); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, col, a)
    ctx.move_to(x - s, y); ctx.line_to(x - s * .3, y + s * .7); ctx.line_to(x + s, y - s * .8); ctx.stroke()

def tween(u, d, v0, v1, s0=.1, s1=.8, p=1.):                    # number rolling from v0 to v1 over part of the scene
    return lerp(v0, v1, eio(seg(u, s0 * d if s0 < 1 else s0, s1 * d)) ** p)

def dim(ctx, p):
    if p > 0: rgba(ctx, (0, 0, 0), .45 * p); ctx.rectangle(-50, -50, W + 100, H + 100); ctx.fill()

def curve(ctx, pts, cur, x0, x1, y0, y1, xmax, ymax, col=ACC, a=1., lw=8, fill=True, dots=()):
    """Draw f(x) for x in [0, cur]; pts is a function x -> y. Returns the tip (px, py)."""
    def px(x): return lerp(x0, x1, x / xmax)
    def py(v): return lerp(y0, y1, v / ymax)
    ctx.new_path(); ctx.set_line_width(lw); rgba(ctx, col, a)
    for i in range(121):
        x = cur * i / 120; (ctx.move_to if i == 0 else ctx.line_to)(px(x), py(pts(x)))
    ctx.stroke()
    if fill:
        ctx.new_path(); ctx.move_to(px(0), y0)
        for i in range(121): x = cur * i / 120; ctx.line_to(px(x), py(pts(x)))
        ctx.line_to(px(cur), y0); ctx.close_path()
        g = cairo.LinearGradient(0, y1, 0, y0); g.add_color_stop_rgba(0, *col, .2 * a); g.add_color_stop_rgba(1, *col, .02 * a); ctx.set_source(g); ctx.fill()
    return px(cur), py(pts(cur))

def axes(ctx, x0, x1, y0, y1, a=.5):
    line(ctx, x0, y0, x1 + 40, y0, 4, WHITE, a); line(ctx, x0, y0, x0, y1 - 40, 4, WHITE, a)

def standard_sfx(scenes, ticks=(), pops=(), impacts=()):
    """whoosh on every scene change + ticks while numbers roll in the named scenes + pops/impacts at (scene, frac)."""
    ev = []; by = {s['name']: s for s in scenes}
    for i, s in enumerate(scenes):
        if 0 < i < len(scenes) - 1: ev.append((s['a'] + .02, 'whoosh', .8))
    for name in ticks:
        s = by[name]; tt = s['a'] + .1
        while tt < s['a'] + (s['b'] - s['a']) * .8: ev.append((tt, 'tick', .8)); tt += .09
    for name, f in pops: s = by[name]; ev.append((s['a'] + (s['b'] - s['a']) * f, 'pop', 1))
    for name, f in impacts: s = by[name]; ev.append((s['a'] + (s['b'] - s['a']) * f, 'impact', .9))
    return ev

def bubble(ctx, s, x, y, a=1., col=WHITE, size=30, tail=-1):
    """speech bubble centred at (x, y); tail points down-left (-1) or down-right (1)."""
    if a <= 0: return
    size = size * 1.45
    font(ctx, size); e = ctx.text_extents(s); w, h = e.x_advance + size * 1.4, size * 2.0
    s_ = .85 + .15 * a; ctx.save(); ctx.translate(x, y); ctx.scale(s_, s_); ctx.translate(-x, -y)
    rrect(ctx, x - w / 2, y - h / 2, w, h, 16); ctx.move_to(x + tail * 20, y + h / 2); ctx.line_to(x + tail * 60, y + h / 2 + 34); ctx.line_to(x + tail * 60 - tail * 6, y + h / 2)
    rgba(ctx, (.04, .06, .05), .9 * a); ctx.fill_preserve(); rgba(ctx, col, a); ctx.set_line_width(4); ctx.stroke()
    text_c(ctx, s, x, y + size * .36, size, col, a); ctx.restore()

def table(ctx, x0, x1, y, a=1.):
    line(ctx, x0, y, x1, y, 8, WHITE, .7 * a); line(ctx, x0 + 40, y, x0 + 40, y + 90, 6, WHITE, .5 * a); line(ctx, x1 - 40, y, x1 - 40, y + 90, 6, WHITE, .5 * a)

def wall_chart(ctx, x, y, w, h, p, col=RED, a=1.):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 12); rgba(ctx, WHITE, .6 * a); ctx.set_line_width(4); ctx.stroke()
    pts = [(0, .3), (.25, .4), (.5, .35), (.75, .6), (1, .85)]
    ctx.new_path(); ctx.set_line_width(7); rgba(ctx, col, a)
    for i in range(41):
        q = p * i / 40; k = min(3, int(q * 4)); f = q * 4 - k
        yy = lerp(pts[k][1], pts[k + 1][1], f); (ctx.move_to if i == 0 else ctx.line_to)(x - w / 2 + 20 + (w - 40) * q, y - h / 2 + 20 + (h - 40) * yy)
    ctx.stroke()

def end_cmd(ctx, s, u, col=None):
    """Reviewer E9 (2026-12-06): final command at hero size, <= 75% height, background dims under it."""
    q = eo(seg(u, .1, .4)); dim(ctx, 1.95 * q)
    size = min(160, (W - 200) / max(1, len(s)) * 1.75)
    big(ctx, s, CX, 470 if V3 else 790, size * lerp(1.15, 1, q) * (1.25 if V3 else 1), col or ACC, q, 4)   # v3: above the TikTok UI

def mirror(ctx, x, y, w, h, a=1.):
    """Framed wall mirror (Reviewer: the old rounded capsule read as a pill). Returns clip rect for the reflection."""
    if a <= 0: return
    ctx.new_path(); ctx.rectangle(x - w / 2 - 18, y - 18, w + 36, h + 36); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(10); ctx.stroke()
    ctx.rectangle(x - w / 2, y, w, h); rgba(ctx, WHITE, .06 * a); ctx.fill()
    for k in range(2):   # glass shine
        ox = x - w / 2 + 40 + k * 46; ctx.move_to(ox, y + 60 + k * 20); ctx.line_to(ox + 90, y - 30 + k * 20 + 60 - 60)
        ctx.new_path(); ctx.move_to(ox, y + 140); ctx.line_to(ox + 110, y + 30); rgba(ctx, WHITE, .25 * a); ctx.set_line_width(6 - 2 * k); ctx.stroke()
    line(ctx, x - w / 2 - 30, y + h + 30, x + w / 2 + 30, y + h + 30, 6, WHITE, .5 * a)

def phone(ctx, x, y, msgs, seen_p, a=1., col=None):
    """Phone with sent messages and grey 'Seen' receipts (Reviewer o07: read-receipt idea, 40 px)."""
    if a <= 0: return
    w, h = 420, 600; ctx.new_path(); rrect(ctx, x - w / 2, y - h / 2, w, h, 40); rgba(ctx, (.03, .03, .03), a); ctx.fill_preserve()
    rgba(ctx, WHITE, .9 * a); ctx.set_line_width(6); ctx.stroke()
    for i, (m, p) in enumerate(zip(msgs, seen_p)):
        yy = y - h / 2 + 110 + i * 165; q = eo(cl(p * 3)) * a
        if q <= 0: continue
        font(ctx, 34); e = ctx.text_extents(m); bw = e.x_advance + 50
        ctx.new_path(); rrect(ctx, x + w / 2 - 30 - bw, yy - 40, bw, 70, 8); rgba(ctx, col or ACC, .9 * q); ctx.fill()
        ctx.move_to(x + w / 2 - 30 - bw + 25, yy + 7); rgba(ctx, (.04, .04, .04), q); ctx.show_text(m)
        s = eo(seg(p, .5, .8)) * a
        if s > 0: text_c(ctx, 'Seen', x + w / 2 - 70, yy + 80, 34, GREY, s, 'Inter SemiBold')
