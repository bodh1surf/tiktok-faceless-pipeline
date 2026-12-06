"""o07 'Not everyone wants you to make it' (people story). Script: scripts/overnight/o07.json."""
from stage import *

RING = [(420, 0), (640, 1), (1280, 2), (1500, 3)]

def hook_stage(ctx, u, t, red=0., a=1.):
    floor(ctx, t); you(ctx, CX, t, STAND)
    for x, k in RING:
        bad = k in (1, 3); c = mix_col(GREYF, RED, red if bad else 0)
        person(ctx, x, 240, STAND, t + k, a, c)
        text_c(ctx, '?', x, 560 + 8 * math.sin(t * 3 + k), 60, c, a * (1 - red if not bad else 1), NUM)

def sc_hook(ctx, u, d, t):
    hook_stage(ctx, u, t, eo(seg(u, d * .5, d * .8))); over(ctx, 'WHO REALLY CLAPS FOR YOU')

def sc_imagine(ctx, u, d, t):
    floor(ctx, t); spot(ctx, 760, 1); person(ctx, 760, 300, mix(STAND, THINK, .5), t, 1, ACC)
    table(ctx, 820, 1100, 720); icon(ctx, 'phone', 960, 680, 1.0, 1, WHITE)
    clock(ctx, 1300, 450, 90, .0, 1, WHITE); big(ctx, '5:00 AM', 1300, 620, 64, ACC)
    calendar(ctx, 1560, 520, 160, 170, 'DAY', f'{int(1 + 364 * eio(seg(u, .5, d)))}', eo(seg(u, d * .3, d * .5)), WHITE, ACC, 64)

def friends(ctx, t, laugh, a=1., col=GREYF, xs=(1100, 1280, 1460)):
    for i, x in enumerate(xs):
        b = abs(math.sin(t * 9 + i)) * 14 * laugh
        ctx.save(); ctx.translate(0, -b); person(ctx, x, 240, mix(STAND, SHRUG, laugh * .6), t + i, a, col, refl=False); ctx.restore()

def sc_s03(ctx, u, d, t):
    floor(ctx, t); you(ctx, 560, t, POINT); friends(ctx, t, eo(seg(u, d * .3, d * .5)))
    bubble(ctx, '"GOOD LUCK WITH THAT."', 1280, 470, eo(seg(u, d * .4, d * .6)), WHITE, 28, -1)
    lab(ctx, 'FRIENDS', 1280, 960, 1)

def sc_s04(ctx, u, d, t):
    floor(ctx, t); you(ctx, 560, t, mix(POINT, SLUMP, eo(seg(u, d * .5, d))))
    for i, x in enumerate((1180, 1400)): person(ctx, x, 320 - 20 * i, STAND, t + i, 1, GREYF)
    bubble(ctx, '"JUST BE REALISTIC."', 1290, 430, eo(seg(u, d * .3, d * .5)), WHITE, 28, -1)
    lab(ctx, 'FAMILY', 1290, 960, 1)

def sc_s05(ctx, u, d, t):
    floor(ctx, t, .7); you(ctx, 520, t, SLUMP, h=380, light=False)
    vals = (1, 0, 2)
    for i, v in enumerate(vals):
        q = eo(seg(u, d * (.15 + .25 * i), d * (.15 + .25 * i) + .4)); x = 940 + i * 300; h = 60 + 150 * v
        ctx.new_path(); ctx.rectangle(x - 100, YG - 40 - h * q, 200, h * q); rgba(ctx, ACC if v == 2 else WHITE, .8); ctx.fill()
        big(ctx, str(v), x, YG - 40 - h * q - 30, 120, ACC if v == 2 else WHITE, q); lab(ctx, f'MONTH {i + 1}', x, YG + 10, q)
    lab(ctx, 'SALES', 1240, 330, 1, WHITE, 30)

def sc_s07(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, d * .2, d * .9))
    x, y = curve(ctx, lambda m: m ** 2.4, max(.01, p), 760, 1640, 820, 430, 1, 1, ACC)
    glow_dot(ctx, x, y, 90, ACC); you(ctx, 480, t, ARMSUP if p > .8 else STAND)
    big(ctx, f'${300 + 2700 * p ** 2:,.0f} / MONTH', 1200, 400, 80, ACC); lab(ctx, 'YEAR 2', 1640, 870, 1)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); hook_stage(ctx, u, t, 0, 1 - .6 * eo(seg(u, 0, d)))
    dim(ctx, .5 * eo(seg(u, 0, d)))

def sc_s09(ctx, u, d, t):
    floor(ctx, t); you(ctx, 560, t, STAND)
    p = eio(seg(u, d * .1, d * .5))
    for i, x in enumerate((1100, 1280, 1460)):   # they turn and walk away
        person(ctx, x + 300 * p, 240, walk_pose(t * 5 + i, 18) if 0 < p < 1 else STAND, t + i, 1 - .5 * p, GREYF)
    phone(ctx, 960, 600, ('2 SALES TODAY!', 'BIG MONTH', 'HOW ARE YOU?'), [seg(u, d * (.15 + .18 * k), d * (.45 + .18 * k)) for k in range(3)])
    bubble(ctx, '"MUST BE NICE."', 1450, 450, eo(seg(u, d * .7, d * .85)), RED, 30, -1)

def sc_s10(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, d * .4, d * .7))
    person(ctx, 760, 260, mix(STAND, SLUMP, q), t, 1, GREYF)
    mirror(ctx, 1200, 400, 340, 480)
    ctx.save(); ctx.rectangle(1030, 400, 340, 480); ctx.clip(); person(ctx, 1200, 280, STAND, t, .6 + .4 * q, ACC, refl=False); ctx.restore()
    lab(ctx, "WHAT THEY HAVEN'T STARTED", 1200, 330, q, ACC, 26)

def sc_s11(ctx, u, d, t):
    floor(ctx, t); you(ctx, CX, t, STAND, h=280)
    for i, x in enumerate((560, 1360)):
        q = eo(seg(u, d * (.2 + .2 * i), d * (.2 + .2 * i) + .4)); spot(ctx, x, q * .7, ACC, 180)
        person(ctx, x, 250, ARMSUP if (t * 3 + i) % 1 < .5 else POINT, t, q, ACC)
    crowd(ctx, [300, 1620], t, .4)

def sc_s12(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, 0, d * .5))
    you(ctx, CX, t, ARMSUP, h=280)
    for i, x0 in enumerate((560, 1360)): person(ctx, lerp(x0, CX + (-220 if i == 0 else 220), p), 250, STAND, t, 1, ACC)
    q = eo(seg(u, d * .4, d * .8)); ctx.new_path(); ctx.save(); ctx.translate(CX, 730); ctx.scale(1, .32)
    ctx.arc(0, 0, 420, 0, 2 * math.pi * q); ctx.restore(); rgba(ctx, ACC, .9); ctx.set_line_width(6); ctx.stroke()
    lab(ctx, 'YOUR PEOPLE', CX, 400, q, ACC, 26)

def sc_s13(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, d * .2, d))
    door(ctx, 1100, 430, 220, 450, eo(seg(p, .35, .8)), 1, ACC)
    lab(ctx, 'PERMISSION?', 1100, 380, 1, WHITE, 30)
    if p > .25: cross(ctx, 1100, 370, 70, seg(p, .25, .55))
    person(ctx, lerp(560, 1500, p), 300, walk_pose(t * 6, 22), t, 1, ACC); crowd(ctx, [300, 400], t, .4)

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, .4, 1.0)) * (1 - .7 * seg(u, 1.3, 2.8))
    ctx.save(); punch(ctx, eo(seg(u, .4, 1.1)) * .6); rays(ctx, 1300, 560, p, t); floor(ctx, t)
    person(ctx, lerp(700, 1000, eio(seg(u, 0, d))), 300, walk_pose(t * 6, 22), t, 1, ACC); spot(ctx, 1000, .5)
    dim(ctx, 0); ctx.restore(); wash(ctx, p * (1 - seg(u, .7, 1.4)))

def sc_end(ctx, u, d, t):
    hook_stage(ctx, u, t, 1); end_cmd(ctx, 'KEEP GOING.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('imagine', 's07'), pops=(('s03', .45), ('s04', .35), ('s05', .2), ('s05', .45), ('s05', .7), ('s09', .35), ('s09', .45), ('s09', .75), ('s11', .25), ('s11', .45)),
                        impacts=(('hook', .55), ('s08', .05), ('lesson', .2)))
