"""o01 'The $5,000 credit card trap' (calm money explainer, emerald stage). Script: scripts/overnight/o01.json.
Maths: $5,000 at 22% APR (1.833%/month). $100/mo -> 137 months (11.4 y), total $13,680. $300/mo -> 20 months, total ~$6,020. Saved ~$7,660."""
from stage import *

R = .22 / 12
def bal(m, pay, P=5000.):
    g = (1 + R) ** m; return max(0., P * g - pay * (g - 1) / R)
N100, N300 = 136.8, 20.1
GX0, GX1, GY0, GY1 = 330, 1620, 830, 470

def hook_stage(ctx, u, t, v, a=1.):
    floor(ctx, t); you(ctx, 380, t, SHRUG)
    lab(ctx, 'THE BILL', 760, 470, a); icon(ctx, 'card', 760, 600, 2.2, a, WHITE); big(ctx, '$5,000', 760, 800, 80, WHITE, a)
    arrow(ctx, 900, 600, 1060, 600, 1, a, WHITE, 5, 18)
    big(ctx, f'${v:,.0f}', 1380, 640, 170, RED, a); lab(ctx, 'WHAT YOU REALLY PAY', 1380, 730, a)

def sc_hook(ctx, u, d, t):
    p = (u + .5) / (d + .2); hook_stage(ctx, u, t, lerp(5000, 13680, eio(cl(p)) ** 1.3))

def sc_s02(ctx, u, d, t):
    floor(ctx, t); you(ctx, 520, t, STAND)
    icon(ctx, 'bank', 1300, 700, 2.6, eo(seg(u, 0, .5)), WHITE); lab(ctx, 'THE BANK', 1300, 850, eo(seg(u, .2, .6)))
    for k in range(6):
        c = (u * .7 + k / 6) % 1
        coin(ctx, lerp(580, 1240, c), 640 - 160 * math.sin(c * math.pi), 20, math.sin(c * math.pi))
    pill(ctx, 'COUNTING ON YOU', 1300, 470, eo(seg(u, d * .5, d * .75)), 24, True, RED)

def sc_believe(ctx, u, d, t):
    floor(ctx, t); xs = [560, 760, 960, 1160, 1360]
    for i, x in enumerate(xs): person(ctx, x, 230, STAND, t + i, eo(seg(u, i * .08, i * .08 + .4)) * .9, GREYF)
    pill(ctx, 'MOST PEOPLE', CX, 520, eo(seg(u, .2, .5)), 26, False, WHITE)
    q = eo(seg(u, d * .3, d * .55)); pill(ctx, 'PAY SOMETHING', 800, 410, q, 28, True, WHITE)
    arrow(ctx, 935, 410, 1030, 410, eo(seg(u, d * .45, d * .6)), q, WHITE, 5, 16)
    pill(ctx, 'HANDLED', 1150, 410, eo(seg(u, d * .55, d * .75)), 28, False, ACC); check(ctx, 1270, 405, eo(seg(u, d * .7, d * .85)))

def ring(ctx, x, y, r, p, col, a=1.):
    ctx.new_path(); ctx.set_line_width(26); rgba(ctx, WHITE, .1 * a); ctx.arc(x, y, r, 0, 7); ctx.stroke()
    ctx.new_path(); rgba(ctx, col, a); ctx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * p); ctx.stroke()

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .7); p = eio(seg(u, .2, d * .7))
    ring(ctx, 1220, 560, 190, .22 * p, RED); big(ctx, f'{22 * p:.0f}%', 1220, 600, 130, RED)
    lab(ctx, 'INTEREST / YEAR', 1220, 820, eo(seg(u, .3, .8)))
    icon(ctx, 'card', 560, 640, 2.4, 1, WHITE); you(ctx, 360, t, THINK, h=240)

def sc_s05(ctx, u, d, t):
    floor(ctx, t, .7)
    parts = [('$5,000', WHITE), ('× 22%', RED), ('÷ 12', WHITE), ('=', WHITE)]
    for i, (s, c) in enumerate(parts):
        big(ctx, s, (360, 660, 920, 1110)[i], 560, 90, c, eo(seg(u, i * d * .1, i * d * .1 + .4)))
    q = eo(seg(u, d * .4, d * .55)); big(ctx, f'${92 * eio(seg(u, d * .4, d * .6)):.0f}', 1400, 580, 150, RED, q)
    e = eo(seg(u, d * .65, d * .8)); calendar(ctx, CX, 800, 400, 250, 'EVERY MONTH', '', e, WHITE)
    you(ctx, 170, t, THINK, h=220)
    float_coins(ctx, 1400, 470, u, q, 4, 200, 90)

def sc_imagine(ctx, u, d, t):
    floor(ctx, t); crowd(ctx, [300, 1620, 1450, 470], t, 1 - .5 * eo(seg(u, 0, .6)))
    sp = eo(seg(u, .3, .7)); spot(ctx, CX, sp, spread=260)
    person(ctx, CX, 320, mix(STAND, POINT, eo(seg(u, d * .5, d * .7))), t, 1, mix_col(GREYF, ACC, sp))
    big(ctx, '$100 / MONTH', CX, 400, 80, ACC, eo(seg(u, d * .45, d * .7)))

def split_bar(ctx, u, d, int_p, prin_p, a=1., zoom=0.):
    x0, w, y, h = 380, 1260, 440, 170
    rrect(ctx, x0, y, w, h, 20); rgba(ctx, WHITE, .1 * a); ctx.fill()
    wi = w * .92 * int_p; wp = w * .08 * prin_p
    if wi > 1: rrect(ctx, x0, y, wi, h, 20); rgba(ctx, RED, .9 * a); ctx.fill()
    if wp > 1: rrect(ctx, x0 + w * .92, y, wp, h, 10); rgba(ctx, ACC, a * (1 + .0 * zoom)); ctx.fill()
    big(ctx, '$92', x0 + wi / 2, y + 120, 100, WHITE, a * eo(int_p * 3)); lab(ctx, 'INTEREST', x0 + w * .46, y - 26, a * int_p, RED)
    lab(ctx, 'DEBT', x0 + w * .96, y - 26, a * prin_p, ACC); lab(ctx, 'YOUR $100 PAYMENT', x0 + w / 2, y + h + 60, a)

def sc_s07(ctx, u, d, t):
    floor(ctx, t, .6); split_bar(ctx, u, d, eio(seg(u, .25, d * .55)), 0)
    you(ctx, 200, t, SLUMP if u > d * .7 else STAND, h=280, light=False)

def sc_s08(ctx, u, d, t):
    floor(ctx, t, .6); split_bar(ctx, u, d, 1, eio(seg(u, 0, d * .4)))
    q = eo(seg(u, d * .3, d * .6)); big(ctx, 'ONLY $8', 1560, 800, 110, ACC, q)
    ctx.new_path(); ctx.set_line_width(5); rgba(ctx, ACC, q); ctx.arc(380 + 1260 * .96, 525, 110 + 8 * math.sin(t * 5), 0, 7); ctx.stroke()

def graph(ctx, u, d, t, show300=0., cur100=N100, cur300=0., a=1.):
    axes(ctx, GX0, GX1, GY0, GY1)
    for yr in (0, 4, 8, 12): text_c(ctx, f'{yr}Y', lerp(GX0, GX1, yr * 12 / 145), GY0 + 44, 24, WHITE, .5, 'Inter SemiBold', 2)
    text_c(ctx, '$5K', GX0 - 70, GY1 + 12, 34, WHITE, .7 * a, NUM)
    tip = curve(ctx, lambda m: bal(m, 100), cur100, GX0, GX1, GY0, GY1, 145, 5200, RED, a)
    if show300 > 0: curve(ctx, lambda m: bal(m, 300), cur300, GX0, GX1, GY0, GY1, 145, 5200, ACC, show300)
    return tip

def sc_s09(ctx, u, d, t):
    floor(ctx, t, .5); cur = lerp(.01, N100, eio(seg(u, .1, d * .85)))
    x, y = graph(ctx, u, d, t, cur100=cur)
    figure(ctx, x, y - 4, 110, walk_pose(t * 5, 14) if cur < N100 - .5 else breathe(SLUMP, t), 1, WHITE); glow_dot(ctx, x, y, 90, RED)
    big(ctx, f'{cur / 12:.1f} YEARS', 1250, 420, 90, RED)

def sc_s10(ctx, u, d, t):
    floor(ctx, t, .6)
    bar(ctx, 420, 470, 1000, 54, eio(seg(u, .1, .8)) * 5000 / 13680, WHITE, 'THE BILL', 1, '$5,000')
    v = tween(u, d, 0, 13680, .1, .8); bar(ctx, 420, 640, 1000, 54, v / 13680, RED, 'WHAT THEY PAID', 1, f'${v:,.0f}')
    you(ctx, 230, t, SLUMP, h=220, light=False)

def sc_s11(ctx, u, d, t):
    floor(ctx, t, .5); graph(ctx, u, d, t, eo(seg(u, d * .3, d * .6)), N100, .5)
    pill(ctx, 'PAY $300 / MONTH', 1200, 420, eo(seg(u, d * .2, d * .5)), 30, True, ACC)

def sc_s12(ctx, u, d, t):
    floor(ctx, t, .5); cur = lerp(.5, N300, eio(seg(u, 0, d * .5)))
    graph(ctx, u, d, t, 1, N100, cur)
    x, y = lerp(GX0, GX1, cur / 145), lerp(GY0, GY1, bal(cur, 300) / 5200)
    figure(ctx, x, y - 4, 110, walk_pose(t * 7, 20) if cur < N300 - .2 else breathe(ARMSUP, t), 1, ACC); glow_dot(ctx, x, y, 90, ACC)
    q = eo(seg(u, d * .5, d * .75)); big(ctx, 'UNDER 2 YEARS', 1150, 420, 80, ACC, q); lab(ctx, 'TOTAL ≈ $6,020', 1150, 470, q, WHITE)

def sc_s13(ctx, u, d, t):
    p = eo(seg(u, d * .5, d * .5 + .5)) * (1 - .6 * seg(u, d * .5 + 1, d))
    ctx.save(); punch(ctx, eo(seg(u, d * .5, d * .5 + .6))); rays(ctx, 1150, 760, p, t)
    floor(ctx, t)
    bar(ctx, 420, 470, 1000, 54, 1, RED, '$100 / MONTH', 1, '$13,680')
    bar(ctx, 420, 620, 1000, 54, 6020 / 13680 * eio(seg(u, .1, .7)), ACC, '$300 / MONTH', 1, '$6,020')
    g = eo(seg(u, d * .35, d * .6)); x0 = 420 + 1000 * 6020 / 13680
    if g > 0:
        line(ctx, x0, 720, x0 + (1420 - x0) * g, 720, 6, ACC, 1)
        big(ctx, f'SAVED ${7660 * g:,.0f}', (x0 + 1420) / 2, 800, 64, ACC, g)
    ctx.restore(); wash(ctx, p * (1 - seg(u, d * .5 + .3, d * .5 + .9)))

def sc_s14(ctx, u, d, t):
    floor(ctx, t)
    lead = eio(seg(u, d * .45, d))      # interest pulls ahead once 'minimum' is said
    xi, xy = 1000 + 300 * lead, 900 - 260 * lead
    person(ctx, xi, 260, walk_pose(t * 9, 26), t, 1, RED); lab(ctx, 'INTEREST', xi, 570, 1, RED, 24)
    person(ctx, xy, 260, walk_pose(t * 9 + 1, 26 * (1 - .5 * lead)), t, 1, ACC); lab(ctx, 'YOU', xy, 960, 1, ACC, 24)
    pill(ctx, "IT'S A RACE", CX, 400, eo(seg(u, d * .15, d * .35)), 30, False, WHITE)

def sc_s15(ctx, u, d, t):
    floor(ctx, t, .7)
    cards = [('9%', WHITE), ('18%', WHITE), ('22%', RED)]
    for i, (r, c) in enumerate(cards):
        x = 540 + i * 420; q = eo(seg(u, i * .2, i * .2 + .4)); hi = i == 2
        yy = 620 - (60 * eo(seg(u, d * .3, d * .5)) if hi else 0)
        icon(ctx, 'card', x, yy, 2.2, q, ACC if hi and u > d * .3 else WHITE); big(ctx, r, x, yy + 190, 64, c, q)
    pill(ctx, '1ST', 1380, 400, eo(seg(u, d * .35, d * .55)), 30, True, ACC)
    pill(ctx, 'PAY MORE THAN THE MINIMUM', CX, 960, eo(seg(u, d * .6, d * .8)), 24, False, ACC)

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, 0, .6)) * (1 - .8 * seg(u, .9, 2.2))
    ctx.save(); punch(ctx, eo(seg(u, 0, .7)) * .7); rays(ctx, 1300, 600, p * .6, t, RED)
    floor(ctx, t); icon(ctx, 'bank', 1300, 700, 2.6, 1, WHITE)
    for k in range(5):
        c = (u * .8 + k / 5) % 1; coin(ctx, lerp(600, 1240, c), 640 - 140 * math.sin(c * math.pi), 20, math.sin(c * math.pi), RED)
    you(ctx, 520, t, mix(STAND, SLUMP, eo(seg(u, d * .3, d * .7))))
    ctx.restore()

def sc_end(ctx, u, d, t):
    q = eo(seg(u, .1, .4)); ctx.save(); punch(ctx, q * .6); hook_stage(ctx, u, t, 13680, 1 - .9 * q); dim(ctx, 1.6 * q)
    big(ctx, 'PAY IT FASTER.', CX, 790, 150 * lerp(1.15, 1, q), ACC, q, 4); ctx.restore()   # Reviewer E9: hero size, <= 75% height

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('hook', 's05', 's09', 's10'), pops=(('believe', .55), ('imagine', .5), ('s08', .35), ('s11', .3), ('s15', .4)),
                        impacts=(('s13', .5), ('lesson', 0.)))
