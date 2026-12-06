"""o02 'How much you need to retire: your spending x 25' (4% rule explainer, emerald stage). Script: scripts/overnight/o02.json."""
from stage import *

def target(ctx, x, y, r, a=1., hit=0., t=0.):
    for k, c in enumerate((WHITE, ACC, WHITE, ACC)):
        ctx.new_path(); ctx.set_line_width(8); rgba(ctx, c, a * (.9 - k * .1)); ctx.arc(x, y, r * (1 - k * .24), 0, 7); ctx.stroke()
    ctx.new_path(); ctx.arc(x, y, r * .12, 0, 7); rgba(ctx, ACC, a); ctx.fill()
    if hit > 0:
        ax = x + 420 * (1 - eo(hit)); line(ctx, ax, y - 4, ax + 220, y - 90, 8, WHITE, a); line(ctx, ax + 200, y - 80, ax + 250, y - 70, 8, ACC, a)

def flag(ctx, x, y, a=1., col=ACC):
    line(ctx, x, y, x, y - 200, 7, WHITE, a)
    ctx.new_path(); ctx.move_to(x, y - 200); ctx.line_to(x + 110, y - 165); ctx.line_to(x, y - 130); ctx.close_path(); rgba(ctx, col, a); ctx.fill()

def hook_stage(ctx, u, t, v, a=1.):
    floor(ctx, t); you(ctx, 380, t, POINT)
    calendar(ctx, 760, 610, 230, 250, 'YOUR YEAR', '$40K', a, WHITE, WHITE, 70)
    big(ctx, '× 25', 1000, 640, 110, ACC, a)
    big(ctx, f'${v:,.0f}', 1440, 640, 130, ACC, a); lab(ctx, 'YOUR NUMBER', 1440, 700, a)

def sc_hook(ctx, u, d, t):
    p = (u + .5) / (d + .2); hook_stage(ctx, u, t, 1_000_000 * eio(cl(p)) ** 1.4 + 40_000 * (1 - cl(p)))
    over(ctx, 'THE RETIREMENT NUMBER')

def sc_believe(ctx, u, d, t):
    floor(ctx, t); xs = [560, 760, 960, 1160, 1360]
    for i, x in enumerate(xs): person(ctx, x, 230, STAND, t + i, eo(seg(u, i * .08, i * .08 + .4)) * .9, GREYF)
    pill(ctx, 'MOST PEOPLE', CX, 520, eo(seg(u, .2, .5)), 26, False, WHITE)
    pill(ctx, 'RETIRE EARLY', 790, 410, eo(seg(u, d * .3, d * .5)), 28, True, WHITE)
    arrow(ctx, 920, 410, 1010, 410, eo(seg(u, d * .45, d * .6)), 1, WHITE, 5, 16)
    pill(ctx, 'ONLY THE RICH', 1160, 410, eo(seg(u, d * .55, d * .75)), 28, False, RED)

def sc_s03(ctx, u, d, t):
    floor(ctx, t)   # walking on the spot: the floor slides, they never arrive
    person(ctx, 760, 280, walk_pose(t * 6, 22), t, 1, GREYF)
    clock(ctx, 1240, 560, 120, t * 3, 1, WHITE); lab(ctx, 'YEAR AFTER YEAR', 1240, 740, eo(seg(u, .3, .8)))
    pill(ctx, 'NEVER DID THE MATH', 760, 440, eo(seg(u, d * .3, d * .55)), 24, False, RED)

def market(x):   # rough long-run market path, 0..1 -> value
    return x ** 2.2 + .05 * math.sin(x * 40) * x + .03 * math.sin(x * 97) * x

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .5); cur = eio(seg(u, .1, d * .85))
    axes(ctx, 300, 1620, 830, 450)
    x, y = curve(ctx, market, max(.001, cur), 300, 1620, 830, 470, 1, 1.05, ACC)
    glow_dot(ctx, x, y, 80, ACC)
    text_c(ctx, '1926', 300, 874, 24, WHITE, .5, 'Inter SemiBold', 2); text_c(ctx, '2025', 1620, 874, 24, WHITE, .5 * eo(cur * 3), 'Inter SemiBold', 2)
    big(ctx, f'{int(1926 + 99 * cur)}', 1350, 420, 90, WHITE)

def sc_s05(ctx, u, d, t):
    p = eo(seg(u, 0, .5)); ctx.save(); punch(ctx, p * .5); rays(ctx, CX, 560, p * .5, t); floor(ctx, t)
    big(ctx, '4%', CX, 640, 260, ACC, p); lab(ctx, 'THE RULE', CX, 720, p); ctx.restore()

def sc_s06(ctx, u, d, t):
    floor(ctx, t, .7); yr = int(1 + 29 * eio(seg(u, .2, d * .9)))
    jar(ctx, 760, 420, 260, 400, .92 + .04 * math.sin(t * 2), 1, WHITE, ACC); big(ctx, '$1,000,000', 760, 380, 64, ACC)
    for k in range(3):
        c = (u * .9 + k / 3) % 1; coin(ctx, lerp(900, 1180, c), 600 + 60 * c, 20, math.sin(c * math.pi))
    pill(ctx, '4% / YEAR', 1040, 520, eo(seg(u, .2, .6)), 26, False, ACC)
    figure(ctx, 1330, YG, 240, breathe(STAND, t), 1, ACC)
    calendar(ctx, 1560, 600, 200, 210, 'YEAR', f'{yr}', 1, WHITE, ACC, 90)

def sc_s07(ctx, u, d, t):
    floor(ctx, t)
    for i, (s, c, x) in enumerate((('SPENDING', WHITE, 520), ('× 25', ACC, 900), ('=', WHITE, 1120), ('YOUR NUMBER', ACC, 1430))):
        big(ctx, s, x, 600, 96, c, eo(seg(u, d * (.15 + i * .15), d * (.15 + i * .15) + .4)))
    q = eo(seg(u, d * .2, d * .4)); you(ctx, CX, t, POINT, q, 200)

def sc_imagine(ctx, u, d, t):
    floor(ctx, t); crowd(ctx, [300, 1620, 1450, 470], t, 1 - .5 * eo(seg(u, 0, .6)))
    sp = eo(seg(u, .3, .7)); spot(ctx, CX, sp, spread=260)
    person(ctx, CX, 320, mix(STAND, POINT, eo(seg(u, d * .5, d * .7))), t, 1, mix_col(GREYF, ACC, sp))
    big(ctx, 'SPENDS $40,000 / YEAR', CX, 400, 74, ACC, eo(seg(u, d * .45, d * .7)))

def sc_s09(ctx, u, d, t):
    p = eo(seg(u, d * .6, d * .6 + .4)) * (1 - .6 * seg(u, d * .6 + .8, d))
    ctx.save(); punch(ctx, p * .6); rays(ctx, 1250, 560, p, t); floor(ctx, t)
    you(ctx, 520, t, ARMSUP if u > d * .6 else STAND)
    big(ctx, f'${tween(u, d, 40000, 1_000_000, .05, .6, 1.5):,.0f}', 1250, 600, 150, ACC)
    lab(ctx, '$40,000 × 25', 1250, 660, 1); float_coins(ctx, 1250, 500, u, 1, 6, 300, 260)
    ctx.restore()

def sc_s10(ctx, u, d, t):
    floor(ctx, t); q = eio(seg(u, d * .35, d * .75))
    calendar(ctx, 520, 610, 240, 260, 'SPENDS', f'${40 - 10 * q:.0f}K', 1, WHITE, mix_col(WHITE, ACC, q), 76)
    arrow(ctx, 680, 600, 820, 600, 1, 1, WHITE, 5, 18)
    big(ctx, f'${1_000_000 - 250_000 * q:,.0f}', 1250, 640, 140, ACC); lab(ctx, 'NUMBER NEEDED', 1250, 700, 1)
    if q > .05: big(ctx, '-$250,000', 1250, 470, 60, WHITE, eo(q * 2))

def sc_s11(ctx, u, d, t):
    floor(ctx, t, .7)
    for i in range(5):
        q = eo(seg(u, i * d * .12, i * d * .12 + .4)); x = 560 + i * 200; h = 380 - i * 70
        rrect(ctx, x, YG - h * q, 150, h * q, 10); rgba(ctx, ACC, .35 + .1 * i); ctx.fill()
        lab(ctx, f'-${125 * i}K' if i else '$1M', x + 75, YG - h * q - 20, q, WHITE, 20)
    person(ctx, lerp(460, 1500, eio(seg(u, .2, d))), 220, walk_pose(t * 6, 18), t, 1, ACC)
    pill(ctx, 'EVERY -$5K SPENT = -$125K NEEDED', CX, 430, eo(seg(u, d * .2, d * .4)), 24, False, ACC)

def sc_s12(ctx, u, d, t):
    floor(ctx, t)   # the finish line slides towards the walker
    fx = lerp(1700, 1150, eio(seg(u, .2, d * .85)))
    flag(ctx, fx, YG); lab(ctx, 'FINISH LINE', fx + 40, YG - 230, 1, ACC)
    line(ctx, fx, YG, fx, YG + 4, 1)
    person(ctx, 700, 280, walk_pose(t * 6, 22), t, 1, ACC); spot(ctx, 700, .5)

def sc_s13(ctx, u, d, t):
    floor(ctx, t)
    person(ctx, 600, 280, walk_pose(t * 8, 26), t, 1, GREYF); pill(ctx, 'BIGGER SALARY', 600, 450, eo(seg(u, 0, .4)), 24, False, WHITE)
    for k in range(3): pill(ctx, '+$$$', 600 + 40 * math.sin(t * 3 + k), 380 - k * 60 - 40 * ((t * .6 + k / 3) % 1), .5, 18, False, GREYF)
    spot(ctx, 1320, .6); person(ctx, 1320, 280, STAND, t, 1, ACC)
    pill(ctx, 'SMALLER NUMBER', 1320, 450, eo(seg(u, d * .5, d * .7)), 24, True, ACC)

def sc_s14(ctx, u, d, t):
    floor(ctx, t, .7)
    rrect(ctx, 520, 430, 880, 260, 22); rgba(ctx, WHITE, .9); ctx.set_line_width(5); ctx.stroke()
    lab(ctx, 'TONIGHT', CX, 490, 1, ACC)
    s = 'YOUR YEAR × 25 = '; n = int(len(s) * eio(seg(u, .2, d * .6)))
    big(ctx, s[:n] + ('?' if n == len(s) else ''), CX, 610, 76, WHITE)
    if (t * 2) % 1 < .5: line(ctx, CX + 360, 560, CX + 360, 630, 5, ACC, .8 * (n == len(s)))
    you(ctx, 300, t, THINK, h=220)

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, .4, 1.0)) * (1 - .8 * seg(u, 1.3, 2.6))
    ctx.save(); punch(ctx, eo(seg(u, .4, 1.1)) * .7); rays(ctx, 1250, 560, p, t); floor(ctx, t)
    target(ctx, 1250, 560, 230, 1, seg(u, .1, .6)); you(ctx, 520, t, POINT)
    lab(ctx, 'NOT A DREAM. A TARGET.', 1250, 860, eo(seg(u, .6, 1.2)), ACC, 24)
    ctx.restore(); wash(ctx, p * (1 - seg(u, .7, 1.4)))

def sc_end(ctx, u, d, t):
    hook_stage(ctx, u, t, 1_000_000); end_cmd(ctx, 'DO THE MATH.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('hook', 's04', 's06', 's09', 's10'), pops=(('believe', .55), ('imagine', .5), ('s07', .3), ('s07', .6), ('s13', .6)),
                        impacts=(('s05', .0), ('s09', .6), ('lesson', .15)))
