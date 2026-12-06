"""o05 'Skipping coffee won't make you rich' (big-three spending explainer, Emma). Script: scripts/overnight/o05.json.
Facts: $5/day = $1,825/yr. BLS CE 2023: housing ~33%, transport ~17%, food ~13% of spending (~60-63%)."""
from stage import *

def cup(ctx, x, y, s=1., a=1., col=WHITE, t=0.):
    if a <= 0: return
    ctx.new_path(); ctx.set_line_width(6 * s); rgba(ctx, col, a)
    ctx.move_to(x - 40 * s, y - 60 * s); ctx.line_to(x - 32 * s, y + 30 * s); ctx.line_to(x + 32 * s, y + 30 * s); ctx.line_to(x + 40 * s, y - 60 * s); ctx.close_path(); ctx.stroke()
    ctx.new_path(); ctx.arc(x + 46 * s, y - 20 * s, 18 * s, -1.4, 1.4); ctx.stroke()
    for k in range(3):   # steam
        ph = (t * .8 + k / 3) % 1; ctx.new_path(); ctx.set_line_width(4 * s); rgba(ctx, col, a * .5 * (1 - ph))
        bx = x - 20 * s + k * 20 * s; by = y - 75 * s - ph * 60 * s
        ctx.move_to(bx, by); ctx.curve_to(bx - 12 * s, by - 15 * s, bx + 12 * s, by - 25 * s, bx, by - 40 * s); ctx.stroke()

SEGS = [('HOUSING', .33, ACC), ('CAR', .17, ACC), ('FOOD', .13, ACC), ('EVERYTHING ELSE', .36, WHITE), ('COFFEE', .01, RED)]
def spend_bar(ctx, u, d, show=1., hi=0., a=1.):
    x, y, w, h = 260, 470, 1400, 110; cx = x
    for i, (n, f, c) in enumerate(SEGS):
        q = eo(seg(show * len(SEGS) - i, 0, 1)); sw = w * f * q
        if sw < 1: cx += w * f; continue
        col = c if hi > 0 and i < 3 else (RED if i == 4 else WHITE)
        rrect(ctx, cx + 3, y, sw - 6, h, 12); rgba(ctx, col, (.25 + .6 * (hi if i < 3 else .3 if i == 3 else 1)) * a); ctx.fill()
        if f > .05: lab(ctx, n, cx + w * f / 2, y + h + 44 + (44 if i % 2 else 0), q * a, col if hi and i < 3 else WHITE, 18)   # Reviewer o05 r2: staggered, never collide
        cx += w * f
    if hi > 0:
        line(ctx, x, y - 30, x + w * .63 * hi, y - 30, 6, ACC, 1); big(ctx, '~60%', x + w * .315, y - 50, 72, ACC, hi)
    lab(ctx, '← COFFEE ~1%', x + w - 60, y - 40, eo(show * 5 - 4) * a, RED, 30)

def hook_stage(ctx, u, t, v, a=1.):
    floor(ctx, t); cup(ctx, 480, 700, 1.3, a, WHITE, t); big(ctx, '$5', 480, 830, 64, WHITE, a)
    icon(ctx, 'house', 1150, 720, 3.6, a, ACC); lab(ctx, 'HOUSING', 1150, 960, a, ACC)
    big(ctx, f'${v:,.0f} / YEAR', 1150, 420, 90, ACC, a)

def sc_hook(ctx, u, d, t):
    hook_stage(ctx, u, t, lerp(1825, 24000, eio(cl((u + .5) / (d + .2))) ** 1.2))
    if u > d * .4: cross(ctx, 480, 680, 70, seg(u, d * .4, d * .7))
    over(ctx, 'THE COFFEE MYTH')

def sc_believe(ctx, u, d, t):
    floor(ctx, t); xs = [560, 760, 960, 1160, 1360]
    for i, x in enumerate(xs): person(ctx, x, 230, STAND, t + i, .9, GREYF)
    for i, l in enumerate(('NO COFFEE', 'NO TAKEOUT', 'NO FUN')):
        q = eo(seg(u, d * (.3 + .2 * i), d * (.3 + .2 * i) + .4)); pill(ctx, l, 560 + 400 * i, 440, q, 26, False, WHITE)
        if q > .5: line(ctx, 470 + 400 * i, 440, 650 + 400 * i, 440, 6, RED, q)

def sc_s03(ctx, u, d, t):
    floor(ctx, t); person(ctx, 760, 280, mix(STAND, SLUMP, eo(seg(u, 0, 1))), t, 1, GREYF)
    cup(ctx, 900, 720, .9, 1, WHITE, t); pill(ctx, '$5 GUILT', 1200, 520, eo(seg(u, d * .2, d * .5)), 30, True, RED)
    pill(ctx, 'NOTHING CHANGES', 1200, 620, eo(seg(u, d * .6, d * .8)), 22, False, WHITE)

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .5); n = int(365 * eio(seg(u, .1, d * .75)))
    for k in range(n):
        x, y = 360 + (k % 37) * 32, 330 + (k // 37) * 40; cup(ctx, x, y, .22, .8, WHITE)
    big(ctx, f'${5 * n:,}', CX, 790, 120, ACC); lab(ctx, '365 COFFEES = A YEAR', CX, 840, 1)

def sc_s05(ctx, u, d, t):
    floor(ctx, t, .6); spend_bar(ctx, u, d, eio(seg(u, .1, d * .9)))
    lab(ctx, 'AVERAGE US HOUSEHOLD SPENDING', CX, 400, eo(seg(u, 0, .4)), WHITE, 20)

def sc_s06(ctx, u, d, t):
    floor(ctx, t, .6); spend_bar(ctx, u, d, 1, eio(seg(u, d * .2, d * .7)))
    lab(ctx, 'AVERAGE US HOUSEHOLD SPENDING', CX, 330, 1, WHITE, 20)

def sc_imagine(ctx, u, d, t):
    floor(ctx, t); crowd(ctx, [300, 1620, 1450, 470], t, 1 - .5 * eo(seg(u, 0, .6)))
    sp = eo(seg(u, .3, .7)); spot(ctx, CX, sp, spread=260); person(ctx, CX, 320, STAND, t, 1, mix_col(GREYF, ACC, sp))
    cup(ctx, CX + 110, 720, .8, sp, ACC, t); pill(ctx, 'KEEPS THE COFFEE', CX, 440, eo(seg(u, d * .3, d * .5)), 26, True, ACC)
    pill(ctx, 'RENT: -10%', CX, 360, eo(seg(u, d * .6, d * .8)), 26, False, WHITE)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); icon(ctx, 'house', 600, 730, 3.4, 1, WHITE); pill(ctx, '-10%', 600, 470, 1, 30, True, ACC)
    big(ctx, f'${tween(u, d, 0, 2500, .2, .8):,.0f}', 1250, 640, 150, ACC); lab(ctx, 'SAVED EVERY YEAR', 1250, 700, 1)
    pill(ctx, 'ONE DECISION', 1250, 440, eo(seg(u, d * .5, d * .75)), 24, False, WHITE)

def sc_s09(ctx, u, d, t):
    floor(ctx, t); q = eio(seg(u, d * .2, d * .6))
    icon(ctx, 'car', 600, 740, 2.6, 1 - .6 * q, RED); pill(ctx, 'NEW', 600, 520, 1 - .6 * q, 26, False, RED)
    icon(ctx, 'car', 1300, 740, 2.6, q, ACC); pill(ctx, 'RELIABLE + USED', 1300, 520, q, 26, True, ACC)
    big(ctx, '+ THOUSANDS', CX, 420, 80, ACC, eo(seg(u, d * .6, d * .85)))

def sc_s10(ctx, u, d, t):
    floor(ctx, t, .6)
    for k in range(365):
        x, y = 1040 + (k % 25) * 26, 360 + (k // 25) * 30; cross(ctx, x, y, 7, 1, .5 * (1 - eo(seg(u, d * .5, d))))
    lab(ctx, '365 TINY FIGHTS', 1352, 820, 1 - eo(seg(u, d * .5, d)), RED)
    for i in range(2):
        y = 480 + i * 160; q = eo(seg(u, i * .3, i * .3 + .5)); check(ctx, 440, y, q, 34); lab(ctx, ('CHEAPER PLACE', 'USED CAR')[i], 680, y + 10, q, ACC, 26)

def sc_s11(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, 0, .6))
    cup(ctx, 600, 720, .8, q, WHITE, t); lab(ctx, 'SMALL COST = SMALL WIN', 600, 970, q)
    icon(ctx, 'house', 1300, 700, 3.8, eo(seg(u, d * .4, d * .7)), ACC); lab(ctx, 'BIG COST = BIG WIN', 1300, 970, eo(seg(u, d * .4, d * .7)), ACC)

def battery(ctx, x, y, p, a=1.):
    rrect(ctx, x - 160, y - 60, 320, 120, 16); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, x + 160, y - 25, 20, 50, 6); ctx.fill()
    if p > 0: rrect(ctx, x - 148, y - 48, 296 * p, 96, 10); rgba(ctx, mix_col(RED, ACC, p), a); ctx.fill()

def sc_s12(ctx, u, d, t):
    floor(ctx, t, .7)
    battery(ctx, 600, 600, 1 - .85 * eio(seg(u, .2, d * .6))); lab(ctx, 'WILLPOWER', 600, 720, 1)
    battery(ctx, 1320, 600, eo(seg(u, d * .6, d * .8)) * 1.); lab(ctx, 'A DECISION, MADE ONCE', 1320, 720, eo(seg(u, d * .6, d * .8)), ACC)

def sc_s13(ctx, u, d, t):
    floor(ctx, t)
    for i, (k, l) in enumerate((('house', 'HOUSING'), ('car', 'CAR'), ('bank', 'FOOD'))):
        x = 560 + 400 * i; q = eo(seg(u, d * .2 * i, d * .2 * i + .4))
        icon(ctx, k if l != 'FOOD' else 'coin', x, 700, 2.4, q, WHITE); lab(ctx, l, x, 900, q); check(ctx, x + 120, 560, eo(seg(u, d * .2 * i + .3, d * .2 * i + .6)))
    cup(ctx, 1640, 760, .7, eo(seg(u, d * .7, d * .9)), ACC, t)

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, .3, .9)) * (1 - .7 * seg(u, 1.2, 2.6))
    ctx.save(); punch(ctx, eo(seg(u, .3, 1)) * .6); rays(ctx, CX, 600, p, t); floor(ctx, t)
    you(ctx, CX, t, ARMSUP); cup(ctx, CX + 200, 560, .9, 1, ACC, t)
    pill(ctx, 'CAREFUL, NOT CHEAP', CX, 400, eo(seg(u, d * .4, d * .7)), 30, True, ACC)
    ctx.restore(); wash(ctx, p * (1 - seg(u, .6, 1.3)))

def sc_end(ctx, u, d, t):
    hook_stage(ctx, u, t, 24000); end_cmd(ctx, 'FIX THE BIG THREE.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('hook', 's04', 's08'), pops=(('believe', .35), ('believe', .55), ('believe', .75), ('s03', .3), ('s06', .3), ('imagine', .4), ('s09', .4), ('s13', .1), ('s13', .3), ('s13', .5)),
                        impacts=(('s06', .5), ('lesson', .15)))
