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
def floor(ctx, t, a=1.):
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
    p = breathe(pose, t + x * .01)
    figure(ctx, x, yg, h, p, a, col)
    if refl:   # faint mirror on the glossy floor
        ctx.save(); ctx.translate(0, 2 * yg); ctx.scale(1, -1); figure(ctx, x, yg, h, p, a * .13, col); ctx.restore()

def you(ctx, x, t, pose=STAND, a=1., h=300, light=True):
    if light: spot(ctx, x, a)
    person(ctx, x, h, pose, t, a, ACC)

def crowd(ctx, xs, t, a=1., h=220, pose=STAND):
    for i, x in enumerate(xs): person(ctx, x, h * (1 - .04 * (i % 2)), pose, t + i * .7, a * .9, GREYF)

def over(ctx, s, a=1.):   # tiny letter-spaced over-line above the caption
    text_c(ctx, s, CX, CAP_Y - 92, 18, ACC, .75 * a, 'Inter SemiBold', 9)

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
