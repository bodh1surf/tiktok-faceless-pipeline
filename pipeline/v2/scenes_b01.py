"""b01 'Working for someone else's dream' (growth, discplined.mind formula, mono theme). Script: scripts/batch-04/b01.json.
One diagram per line; others grey, YOU glowing. Giant outline word + full-screen punch line come from the engine."""
from stage import *

TX = 1320                       # their tower
PX = 560                        # your empty plot

def tower(ctx, x, h, a=1., col=None, lit=1.):
    col = col or WHITE; w = 300; y0 = YG - h
    ctx.new_path(); ctx.rectangle(x - w / 2, y0, w, h); rgba(ctx, col, .85 * a); ctx.set_line_width(6); ctx.stroke()
    for r in range(int(h // 90)):
        for c in range(3):
            on = ((r * 3 + c) * 37 % 10) / 10 < lit
            ctx.rectangle(x - w / 2 + 40 + c * 80, y0 + 30 + r * 90, 50, 46); rgba(ctx, col, (.55 if on else .12) * a); ctx.fill()
    g = cairo.RadialGradient(x, y0, 10, x, y0, 420); g.add_color_stop_rgba(0, *col, .18 * a); g.add_color_stop_rgba(1, *col, 0)
    ctx.rectangle(x - 500, y0 - 400, 1000, 800); ctx.set_source(g); ctx.fill()

def brick(ctx, x, y, a=1., col=None, s=1.):
    ctx.new_path(); ctx.rectangle(x - 34 * s, y - 18 * s, 68 * s, 36 * s); rgba(ctx, col or ACC, .95 * a); ctx.fill()

def carrier(ctx, u, t, x0=520, x1=TX - 190, col=GREYF, a=1., speed=.25):
    c = (u * speed) % 1; go = c < .5; p = eio(c * 2) if go else 1 - eio(c * 2 - 1)
    x = lerp(x0, x1, p); person(ctx, x, 230, walk_pose(t * 6, 20), t, a, col)
    if go: brick(ctx, x, YG - 250, a, WHITE)
    return x

def plot(ctx, x, a=1., sign=0., bricks=0, glow=0.):
    line(ctx, x - 220, YG, x + 220, YG, 6, WHITE, .5 * a)
    for k in range(9): line(ctx, x - 200 + k * 50, YG, x - 220 + k * 50, YG + 26, 3, WHITE, .3 * a)
    if sign > 0:
        line(ctx, x + 150, YG, x + 150, YG - 180, 6, WHITE, .5 * sign * a)
        ctx.new_path(); ctx.rectangle(x + 60, YG - 260, 180, 80); rgba(ctx, WHITE, .5 * sign * a); ctx.set_line_width(4); ctx.stroke()
        text_c(ctx, 'ONE DAY', x + 150, YG - 208, 30, WHITE, .5 * sign * a)
    n = int(bricks)
    for i in range(n):
        r, c = divmod(i, 4); brick(ctx, x - 110 + c * 72 + (36 if r % 2 else 0), YG - 22 - r * 40, a, ACC)
    if glow > 0: spot(ctx, x, glow * a)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); tower(ctx, TX, 620, 1, ACC, .4 + .6 * cl(u / d))
    carrier(ctx, u + 1.2, t)                       # frame 0 already moving
    crowd(ctx, [300, 380], t, .35, 200)

def sc_s02(ctx, u, d, t):
    floor(ctx, t); tower(ctx, TX, 620, 1, ACC, 1)
    q = eo(seg(u, .2, .8)); person(ctx, 900, 230, mix(STAND, SHRUG, q), t, 1, GREYF)
    brick(ctx, 960, YG - 20 - 200 * (1 - q), 1, WHITE)

def sc_s03(ctx, u, d, t):
    floor(ctx, t, .6); x0, y0, s = 560, 330, 60
    for i in range(52):
        r, c = divmod(i, 13); lit = i in (30, 31); p = eo(seg(u, i * .02, i * .02 + .3))
        ctx.new_path(); ctx.rectangle(x0 + c * (s + 6), y0 + r * (s + 6), s, s)
        rgba(ctx, ACC if lit else WHITE, (.95 if lit else .14) * p); ctx.fill()
    big(ctx, '2 / 52', CX, 690, 110, ACC, eo(seg(u, d * .3, d * .5)))
    lab(ctx, 'WEEKS OFF', CX, 750, eo(seg(u, d * .35, d * .55)))
    person(ctx, 300, 230, breathe(STAND, t), t, 1, GREYF)

def desks(ctx, t, glow_i=-1, g=0., a=1.):
    for i, x in enumerate(range(420, 1600, 220)):
        hi = i == glow_i
        person(ctx, x, 210, breathe(THINK if not hi else mix(THINK, STAND, g), t + i), t + i, a, mix_col(GREYF, ACC, g) if hi else GREYF)
        table(ctx, x - 70, x + 70, YG - 90, .6 * a)
    if glow_i >= 0 and g > 0: spot(ctx, 420 + glow_i * 220, g)

def sc_s04(ctx, u, d, t):
    floor(ctx, t); desks(ctx, t, a=eo(seg(u, 0, .5)))

def sc_s05(ctx, u, d, t):   # punch line: caption is full-screen; small Sunday-night visual underneath
    q = eo(seg(u, .2, .7)); calendar(ctx, 1380, 850, 240, 170, 'SUNDAY', '', q, WHITE)
    person(ctx, 560, 200, breathe(SLUMP, t), t, q, ACC, yg=900)

def sc_s06(ctx, u, d, t):
    floor(ctx, t); desks(ctx, t, 3, eo(seg(u, d * .2, d * .6)))

def sc_s07(ctx, u, d, t):
    floor(ctx, t, .6); tower(ctx, 760, 560, 1, WHITE, 1)
    for i in range(3):
        y = 420 + i * 140; q = eo(seg(u, d * (.15 + .22 * i), d * (.15 + .22 * i) + .35))
        icon(ctx, ('card', 'phone', 'chart')[i] if i else 'book', 1180, y, .9, q, WHITE); check(ctx, 1320, y, q, 30)
    person(ctx, 1560, 230, breathe(STAND, t), t, 1, GREYF)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); plot(ctx, PX, 1, eo(seg(u, .3, 1.)))
    you(ctx, PX - 300, t, mix(STAND, SLUMP, eo(seg(u, d * .3, d * .7))), h=240, light=False)
    tower(ctx, TX, 620, .5, WHITE, 1)

def sc_s09(ctx, u, d, t):
    floor(ctx, t); ctx.save(); ctx.translate(0, -100); plot(ctx, PX, 1, 1 - eo(seg(u, d * .4, d * .7)), 4 * eo(seg(u, d * .5, d)), 0); ctx.restore()
    you(ctx, PX - 300, t, mix(STAND, POINT, eo(seg(u, d * .3, d * .5))), h=260)
    cx, cy, r = 1330, 540, 180; ctx.new_path(); ctx.arc(cx, cy, r, 0, 7); rgba(ctx, WHITE, .8); ctx.set_line_width(8); ctx.stroke()
    q = eo(seg(u, .2, d * .6)); ctx.move_to(cx, cy); ctx.arc(cx, cy, r - 14, -math.pi / 2, -math.pi / 2 + 2 * math.pi / 24 * q); ctx.close_path()
    rgba(ctx, ACC, .9); ctx.fill(); big(ctx, '1 HOUR', 980, 470, 90, ACC, q)

def house(ctx, x, p, a=1., s=1.):
    if p <= 0: return
    w, h = 300 * s, 220 * s; y = YG - h
    ctx.new_path(); ctx.rectangle(x - w / 2, y + h * (1 - p), w, h * p); rgba(ctx, ACC, .25 * a); ctx.fill()
    ctx.rectangle(x - w / 2, y + h * (1 - p), w, h * p); rgba(ctx, ACC, .95 * a); ctx.set_line_width(6); ctx.stroke()
    r = eo(seg(p, .8, 1))
    if r > 0:
        ctx.move_to(x - w / 2 - 30, y); ctx.line_to(x, y - 150 * s * r); ctx.line_to(x + w / 2 + 30, y); rgba(ctx, ACC, a); ctx.stroke()
        g = cairo.RadialGradient(x, y, 10, x, y, 400 * s); g.add_color_stop_rgba(0, *ACC, .25 * r * a); g.add_color_stop_rgba(1, *ACC, 0)
        ctx.rectangle(x - 500, y - 400, 1000, 800); ctx.set_source(g); ctx.fill()

def sc_s10(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, .2, d * .85))
    house(ctx, PX + 100, p); you(ctx, PX - 260, t, ARMSUP if p > .95 else STAND, h=260)
    x0, x1, y = 1000, 1700, 640; line(ctx, x0, y, x1, y, 6, WHITE, .4); line(ctx, x0, y, lerp(x0, x1, p), y, 8, ACC)
    big(ctx, f'{365 * p:.0f}', 1350, 590, 130, ACC); lab(ctx, 'HOURS', 1350, 700, 1)

def sc_end(ctx, u, d, t):   # last line: pull back, small glowing house beside the giant grey tower
    z = 1 - .25 * eio(seg(u, 0, d * .7)); ctx.save(); ctx.translate(CX, YG); ctx.scale(z, z); ctx.translate(-CX, -YG)
    floor(ctx, t); tower(ctx, TX, 780, .7, WHITE, 1); house(ctx, PX, 1); you(ctx, PX - 260, t, STAND, h=260)
    carrier(ctx, u, t, 900, TX - 190, GREYF, .6); ctx.restore()

def sc_outro(ctx, u, d, t):
    sc_hook(ctx, u, d, t); end_cmd(ctx, 'BUILD YOURS.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s03', 's10'), pops=(('s06', .3), ('s07', .3), ('s09', .4)), impacts=(('s05', 0.), ('s10', .85)))
