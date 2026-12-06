"""b03 'Your friends are keeping you the same' (growth, discplined.mind formula, grey theme). Script: scripts/batch-04/b03.json.
One diagram per line; friends grey, YOU glowing white."""
from stage import *

RING = [(-1, 0), (-.7, .2), (.7, .2), (1, 0), (-.35, .35), (.35, .35)]

def circle_friends(ctx, t, cx=CX, a=1., spread=1., cols=None, poses=None):
    for i, (fx, fz) in enumerate(RING):
        x = cx + fx * 380 * spread; h = 230 - 30 * fz
        person(ctx, x, h, (poses or {}).get(i, breathe(STAND, t + i)), t + i * .7, a * (1 - .3 * fz), (cols or {}).get(i, GREYF), yg=YG - 60 * fz)

def card(ctx, x, y, title, a=1., stamp=0., glow=0.):
    if a <= 0: return
    ctx.new_path(); ctx.rectangle(x - 150, y - 110, 300, 220); rgba(ctx, WHITE, (.8 + .2 * glow) * a); ctx.set_line_width(5); ctx.stroke()
    if glow > 0: ctx.rectangle(x - 150, y - 110, 300, 220); rgba(ctx, ACC, .12 * glow * a); ctx.fill()
    text_c(ctx, title, x, y + 14, 44, WHITE, a, NUM, 2)
    if stamp > 0:
        ctx.save(); ctx.translate(x, y + 60); ctx.rotate(-.15); ctx.scale(lerp(1.3, 1, stamp), lerp(1.3, 1, stamp))   # Reviewer b03 (1): readable on a phone
        ctx.new_path(); ctx.rectangle(-140, -34, 280, 68); ctx.set_source_rgba(.04, .04, .04, .92 * stamp * a); ctx.fill_preserve(); rgba(ctx, WHITE, stamp * a); ctx.set_line_width(3); ctx.stroke()
        text_c(ctx, 'NEXT TIME', 0, 16, 42, WHITE, stamp * a, 'Inter ExtraBold', 2); ctx.restore()

def sc_hook(ctx, u, d, t):
    floor(ctx, t); circle_friends(ctx, t); you(ctx, CX, t, breathe(STAND, t), h=260)
    for i, yr in enumerate(('5 YEARS AGO', 'NOW')):
        x = 640 + i * 640; q = eo(seg(u, i * d * .35, i * d * .35 + .4))
        big(ctx, yr, x, 330, 56, WHITE, q)
    big(ctx, '=', CX, 330, 70, ACC, eo(seg(u, d * .4, d * .6)))

def sc_s02(ctx, u, d, t):
    floor(ctx, t); icon(ctx, 'couch', CX + 220, 760, 3.2, eo(seg(u, 0, .5)), WHITE)
    you(ctx, CX - 320, t, breathe(mix(STAND, SLUMP, eo(seg(u, .2, d * .6))), t), h=250, light=False)

def sc_s03(ctx, u, d, t):
    floor(ctx, t, .6)
    for i, s in enumerate(('SAT', 'SAT', 'SAT')):
        x = 560 + i * 400; card(ctx, x, 540, s, eo(seg(u, i * .3, i * .3 + .4)), eo(seg(u, d * (.35 + .15 * i), d * (.35 + .15 * i) + .3)))

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .6)
    for k in range(5):   # Reviewer b03 (3): weeks keep sliding past, a new SAT every week, all stamped NEXT TIME
        x = 560 + 400 * (k - eio(seg(u, 0, d)) * 2.2)
        if -200 < x < W + 200: card(ctx, x, 540, 'SAT', 1, eo(1 - seg(x, 1300, 1500)) if k > 2 else 1, .5 + .5 * math.sin(t * 2 + k))

def sc_s05(ctx, u, d, t):   # Reviewer b03 (2): punch alone, nothing behind it
    pass

def sc_s06(ctx, u, d, t):
    floor(ctx, t); circle_friends(ctx, t, a=.8); g = eo(seg(u, .2, d * .7))
    for i, k in enumerate(('dumbbell', 'book')):
        icon(ctx, k, 760 + i * 400, 400, 1.2, eo(seg(u, d * (.2 + .3 * i), d * (.2 + .3 * i) + .3)), ACC)
    you(ctx, CX, t, breathe(STAND, t), lerp(.6, 1, g), h=lerp(240, 280, g), light=g > .3)

def sc_s07(ctx, u, d, t):
    floor(ctx, t); circle_friends(ctx, t, poses={0: POINT, 3: flip(POINT)}); you(ctx, CX, t, STAND, h=280)
    bubble(ctx, '"YOU\'VE CHANGED."', 560, 420, eo(seg(u, .1, .5)), WHITE, 30, 1)
    bubble(ctx, '"TOO GOOD FOR US?"', 1360, 380, eo(seg(u, d * .45, d * .65)), WHITE, 30, -1)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, d * .15, d * .9))
    circle_friends(ctx, t, cx=CX - 500 * p, a=1 - .4 * p)
    you(ctx, CX + 420 * p, t, walk_pose(t * 6, 20) if 0 < p < 1 else STAND, h=280)
    line(ctx, CX, YG + 20, 1700, YG + 20, 6, ACC, .7 * eo(seg(u, 0, .5)))

def sc_s09(ctx, u, d, t):
    floor(ctx, t); g = eio(seg(u, .2, d * .8))
    circle_friends(ctx, t, poses={i: dict(STAND, head=-18 * g) for i in range(6)})
    you(ctx, CX, t, breathe(STAND, t), h=lerp(260, 480, g))

def sc_s10(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, d * .1, d * .7)); f = eo(seg(u, d * .4, d * .8))
    you(ctx, 1300, t, STAND, h=320)
    person(ctx, lerp(700, 1120, p), 250, walk_pose(t * 6, 18) if p < 1 else STAND, t, 1, mix_col(GREYF, ACC, p))
    crowd(ctx, [320, 420, 520], t, .9 * (1 - .75 * f), 230)

def padlock(ctx, x, y, s, a=1., col=None):
    ctx.new_path(); ctx.rectangle(x - 60 * s, y, 120 * s, 100 * s); rgba(ctx, col or WHITE, a); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, 40 * s, math.pi, 0); ctx.set_line_width(12 * s); ctx.stroke()

def sc_end(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, d * .2, d * .5))
    line(ctx, 260, YG, 900, YG, 6, GREYF, .6); line(ctx, 900, YG, 1680, YG, 8, ACC, .9)
    crowd(ctx, [360, 480, 600], t, .7, 220); padlock(ctx, 600, 440, 1.2, q, WHITE)
    big(ctx, 'THE PAST', 600, 400 - 40, 50, WHITE, q)
    you(ctx, 1100 + 120 * eio(seg(u, d * .4, d)), t, walk_pose(t * 5, 16), h=290)

def sc_outro(ctx, u, d, t):
    sc_hook(ctx, 3, 4, t); end_cmd(ctx, 'KEEP MOVING.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s03',), pops=(('hook', .4), ('s07', .1), ('s07', .5)), impacts=(('s05', 0.), ('s09', .5)))
