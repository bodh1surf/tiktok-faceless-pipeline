"""o04 'The richest person you know works less' (time vs ownership explainer). Script: scripts/overnight/o04.json.
Maths: $40/h x 2,000 h = $80,000. $2M x 4% = $80,000."""
from stage import *

def hook_stage(ctx, u, t, a=1., hours=60):
    floor(ctx, t)
    person(ctx, 560, 280, mix(STAND, SLUMP, .6), t, a, GREYF); clock(ctx, 560, 400, 70, t * 4, a, WHITE)
    big(ctx, f'{hours:.0f} HRS / WEEK', 560, 975, 56, WHITE, a)
    spot(ctx, 1360, a); person(ctx, 1360, 280, ARMSUP, t, a, ACC); clock(ctx, 1360, 400, 70, t * .1, a, ACC)
    big(ctx, '10 HRS / WEEK', 1360, 975, 56, ACC, a)
    float_coins(ctx, 1360, 650, t * .4, a, 5, 260, 150)

def sc_hook(ctx, u, d, t):
    hook_stage(ctx, u, t, hours=lerp(40, 60, eio(cl((u + .5) / (d + .2)))))
    over(ctx, 'TIME VS OWNERSHIP')

def sc_s02(ctx, u, d, t):
    hook_stage(ctx, u, t)
    pill(ctx, 'PAID FOR HOURS', 560, 480, eo(seg(u, d * .4, d * .6)), 24, False, WHITE)
    pill(ctx, 'PAID FOR OWNING', 1360, 480, eo(seg(u, d * .6, d * .8)), 24, True, ACC)

def sc_believe(ctx, u, d, t):
    floor(ctx, t); xs = [560, 760, 960, 1160, 1360]
    for i, x in enumerate(xs): person(ctx, x, 230, STAND, t + i, eo(seg(u, i * .08, i * .08 + .4)) * .9, GREYF)
    pill(ctx, 'MOST PEOPLE', CX, 520, eo(seg(u, .2, .5)), 26, False, WHITE)
    pill(ctx, 'MORE HOURS', 800, 410, eo(seg(u, d * .3, d * .5)), 28, True, WHITE)
    arrow(ctx, 925, 410, 1010, 410, eo(seg(u, d * .45, d * .6)), 1, WHITE, 5, 16)
    pill(ctx, 'MORE MONEY?', 1140, 410, eo(seg(u, d * .55, d * .75)), 28, False, ACC)

def sc_s04(ctx, u, d, t):
    floor(ctx, t); age = eio(seg(u, 0, d))
    person(ctx, 760, 280, mix(STAND, SLUMP, age), t, 1, GREYF)
    icon(ctx, 'phone', 1060, 640, 1.6, eo(seg(u, d * .35, d * .55)), WHITE)
    for k in range(3): pill(ctx, 'NEW EMAIL', 1260, 480 + k * 80, eo(seg(u, d * (.4 + k * .1), d * (.5 + k * .1))), 18, False, RED)
    clock(ctx, 460, 480, 90, t * 2, 1, WHITE); lab(ctx, 'MIDNIGHT', 460, 620, eo(seg(u, d * .5, d * .7)), RED)

def sc_s05(ctx, u, d, t):
    floor(ctx, t, .7); p = eio(seg(u, .1, d * .7))
    line(ctx, 400, 420, 1520, 420, 6, RED, eo(seg(u, d * .3, d * .5))); lab(ctx, 'CEILING: 24 HOURS', CX, 395, eo(seg(u, d * .3, d * .5)), RED)
    for i in range(8):
        h = min(440, 90 + 60 * i) * p; x = 450 + i * 130
        rrect(ctx, x, YG - h, 90, h, 8); rgba(ctx, WHITE if h < 440 else RED, .6); ctx.fill()

def sc_imagine(ctx, u, d, t):
    floor(ctx, t); crowd(ctx, [300, 1620], t, .5)
    sp = eo(seg(u, .3, .7)); spot(ctx, 600, sp); person(ctx, 600, 300, STAND, t, 1, mix_col(GREYF, WHITE, sp))
    pill(ctx, '$40 / HOUR', 600, 460, eo(seg(u, d * .1, d * .3)), 26, False, WHITE)
    h = tween(u, d, 0, 2000, .35, .85); big(ctx, f'{h:,.0f} HOURS', 1250, 560, 100, WHITE); big(ctx, f'= ${40 * h:,.0f}', 1250, 700, 100, ACC)
    clock(ctx, 1250, 380, 60, t * 6, .8, WHITE)

def stack(ctx, x, p, a=1.):
    for i in range(int(14 * p)):
        rrect(ctx, x - 120, YG - 30 - i * 34, 240, 28, 6); rgba(ctx, ACC, (.5 + .03 * i) * a); ctx.fill()
    if p > .2: big(ctx, f'${2 * p:.1f}M', x, YG - 30 - 14 * 34 * p - 40, 80, ACC, a)

def sc_s07(ctx, u, d, t):
    floor(ctx, t); stack(ctx, 1250, eio(seg(u, .2, d * .8)))
    spot(ctx, 700, .7); person(ctx, 700, 300, POINT, t, 1, ACC); lab(ctx, 'OWNS INVESTMENTS', 700, 470, eo(seg(u, 0, .5)), ACC)

def sc_s08(ctx, u, d, t):
    floor(ctx, t)
    for i, (s, c, x) in enumerate((('$2,000,000', WHITE, 560), ('× 4%', ACC, 980), ('=', WHITE, 1180))):
        big(ctx, s, x, 600, 100, c, eo(seg(u, d * i * .15, d * i * .15 + .4)))
    big(ctx, f'${tween(u, d, 0, 80000, .45, .85):,.0f}', 1470, 600, 110, ACC, eo(seg(u, d * .45, d * .55)))
    lab(ctx, 'PER YEAR', 1470, 660, eo(seg(u, d * .6, d * .8)))

def sc_s09(ctx, u, d, t):
    p = eo(seg(u, d * .4, d * .4 + .4)) * (1 - .6 * seg(u, d * .4 + .8, d))
    ctx.save(); punch(ctx, p * .6); rays(ctx, 1250, 560, p, t); floor(ctx, t)
    icon(ctx, 'bed', 620, 760, 2.4, 1, WHITE); figure(ctx, 620, 720, 120, breathe(STAND, t), .0, ACC)
    big(ctx, '0', 1250, 680, 280, ACC, eo(seg(u, d * .35, d * .5))); lab(ctx, 'HOURS WORKED', 1250, 740, 1)
    ctx.restore(); wash(ctx, p * (1 - seg(u, d * .4 + .3, d * .4 + .9)))

def sc_s10(ctx, u, d, t):
    hook_stage(ctx, u, t)
    pill(ctx, 'TRADES TIME', 560, 510, eo(seg(u, d * .3, d * .5)), 24, True, RED)   # Reviewer o04 r2: below the clock, white on red
    pill(ctx, 'OWNS THINGS', 1360, 480, eo(seg(u, d * .55, d * .75)), 24, True, ACC)
    big(ctx, 'SAME $80K', CX, 560, 70, WHITE, eo(seg(u, 0, .4)))

def worker(ctx, x, h, t, a=1., k=0):
    figure(ctx, x, YG, h, walk_pose(t * 7 + k, 22), a, ACC); coin(ctx, x + h * .18, YG - h * .55, h * .12, a)

def sc_s11(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, d * .3, d * .5))
    big(ctx, '$2,000,000', CX, 560, 140, WHITE, 1 - .6 * q)
    if q > 0: line(ctx, 560, 520, 560 + 800 * q, 520, 10, RED, 1)
    big(ctx, 'START WITH $1', CX, 740, 80, ACC, eo(seg(u, d * .55, d * .8)))

def sc_s12(ctx, u, d, t):
    floor(ctx, t)
    for k in range(5): worker(ctx, (300 + k * 300 + u * 120) % 1900, 110, t, eo(seg(u, k * .2, k * .2 + .4)), k)
    ctx.new_path(); ctx.arc(1600, 330, 60, 0, 7); rgba(ctx, WHITE, .9); ctx.fill(); ctx.arc(1630, 310, 56, 0, 7); rgba(ctx, (.05, .07, .06), 1); ctx.fill()
    for k in range(5): star(ctx, 1300 + k * 70, 300 + 30 * math.sin(k * 3), 8, .5 + .5 * math.sin(t * 3 + k))
    lab(ctx, 'WORKS WHILE YOU SLEEP', 1600, 450, eo(seg(u, d * .5, d * .8)), ACC)

def army(ctx, u, d, t, n):
    for k in range(int(n)):
        x = 360 + (k % 10) * 130 + 30 * (k // 10 % 2); y = YG - (k // 10) * 70
        figure(ctx, x, y, 80, walk_pose(t * 7 + k, 18), eo(cl(n - k)), ACC)

def sc_s13(ctx, u, d, t):
    floor(ctx, t); n = 1 + 29 * eio(seg(u, .2, d * .9)); army(ctx, u, d, t, n)
    big(ctx, f'{int(n)} WORKER' + ('S' if int(n) > 1 else ''), CX, 440, 80, ACC)

def sc_s14(ctx, u, d, t):
    floor(ctx, t); clock(ctx, CX, 560, 170, -t * 2.5, 1, ACC)
    ctx.new_path(); ctx.set_line_width(8); rgba(ctx, WHITE, .8); ctx.arc_negative(CX, 560, 230, -.3, -2.6); ctx.stroke()
    pill(ctx, 'BUY YOUR TIME BACK', CX, 860, eo(seg(u, d * .3, d * .6)), 28, True, ACC)

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, .3, .9)) * (1 - .7 * seg(u, 1.2, 2.6))
    ctx.save(); punch(ctx, eo(seg(u, .3, 1)) * .6); rays(ctx, CX, 600, p, t); floor(ctx, t)
    army(ctx, u, d, t, 12); big(ctx, '?', CX, 520, 200, ACC, eo(seg(u, d * .4, d * .6)))
    ctx.restore(); wash(ctx, p * (1 - seg(u, .6, 1.3)))

def sc_end(ctx, u, d, t):
    hook_stage(ctx, u, t); end_cmd(ctx, 'HIRE ONE TODAY.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('hook', 'imagine', 's08', 's13'), pops=(('s02', .5), ('s02', .7), ('believe', .55), ('s04', .45), ('s04', .55), ('s10', .4), ('s10', .65), ('s14', .4)),
                        impacts=(('s09', .4), ('s11', .3), ('lesson', .15)))
