"""o11 '17,000 lost wallets' (people story + study, Emma). Script: scripts/overnight/o11.json.
Fact: Cohn et al. 2019 (Science), 17,303 wallets in 40 countries: no money ~40% reported back, ~$13.45 ~51%; US/UK/Poland follow-up with ~$94: ~72%."""
from stage import *

def wallet(ctx, x, y, s=1., a=1., col=WHITE, cash=False, rot=0.):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if cash:
        rrect(ctx, -70, -70, 120, 60, 6); rgba(ctx, ACC, .9 * a); ctx.fill(); text_c(ctx, '$', -10, -28, 36, (.04, .06, .05), a)
    rrect(ctx, -90, -50, 180, 110, 16); rgba(ctx, (.05, .07, .06), a); ctx.fill_preserve(); rgba(ctx, col, a); ctx.set_line_width(6); ctx.stroke()
    rrect(ctx, 30, -10, 60, 34, 10); ctx.set_line_width(5); ctx.stroke(); ctx.new_path(); ctx.arc(70, 7, 6, 0, 7); ctx.fill()
    ctx.restore()

DROPS = [(x, k * .13) for k, x in enumerate((240, 1680, 420, 1500, 600, 1320, 330, 1590))]

def rain(ctx, u, t, a=1., loop=True):
    for x, delay in DROPS:
        ph = ((u * .45 + delay) % 1) if loop else cl(u * .6 - delay)
        y = lerp(250, 820, eo(ph * 1.4)); wallet(ctx, x, y, .7, a * (1 if ph < .9 else (1 - ph) * 10), WHITE, False, math.sin(x + ph * 4) * .4)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); rain(ctx, u + .8, t)
    big(ctx, f'{17000 * eio(cl((u + .5) / (d * .8))):,.0f}', CX, 500, 150, ACC); lab(ctx, 'WALLETS · 40 COUNTRIES', CX, 560, 1)
    over(ctx, 'THE LOST WALLET STUDY')

def sc_s02(ctx, u, d, t):
    floor(ctx, t)
    wallet(ctx, 640, 640, 1.8, eo(seg(u, 0, .4))); lab(ctx, 'NO MONEY', 640, 820, eo(seg(u, 0, .4)))
    big(ctx, 'VS', CX, 660, 80, WHITE, eo(seg(u, d * .3, d * .5)))
    wallet(ctx, 1280, 640, 1.8, eo(seg(u, d * .45, d * .7)), ACC, True); lab(ctx, 'CASH INSIDE', 1280, 820, eo(seg(u, d * .45, d * .7)), ACC)

def sc_believe(ctx, u, d, t):
    floor(ctx, t); xs = [560, 760, 960, 1160, 1360]
    for i, x in enumerate(xs): person(ctx, x, 230, THINK if i % 2 else STAND, t + i, .9, GREYF)
    pill(ctx, 'MOST PEOPLE GUESS', CX, 520, eo(seg(u, 0, .4)), 24, False, WHITE)
    bubble(ctx, '"CASH = KEPT"', CX, 400, eo(seg(u, d * .4, d * .6)), RED, 26, 1)

def sc_s04(ctx, u, d, t):
    floor(ctx, t)
    for i, x in enumerate((640, 960, 1280)):
        q = eo(seg(u, i * .15, i * .15 + .4)); person(ctx, x, 260, THINK, t + i, q, WHITE); pill(ctx, 'EXPERT', x, 500, q, 20, False, WHITE)
    check(ctx, CX, 420, eo(seg(u, d * .5, d * .8)), 30, WHITE)

def sc_s05(ctx, u, d, t):
    p = eo(seg(u, 0, .35)); ctx.save(); punch(ctx, p * .6); floor(ctx, t)
    big(ctx, 'WRONG.', CX, 650, 260, RED, p); ctx.restore()

BARS = [('NO MONEY', 40), ('$13', 51), ('~$100', 72)]
def chart(ctx, u, d, t, n_on, grow_last=1.):
    floor(ctx, t, .6)
    for i, (l, v) in enumerate(BARS):
        if i >= n_on: break
        x = 600 + i * 360; g = grow_last if i == n_on - 1 else 1; h = 7 * v * eio(g)
        rrect(ctx, x - 100, YG - 20 - h, 200, h, 14); rgba(ctx, ACC if i == 2 else WHITE, .9 if i == 2 else .6); ctx.fill()
        big(ctx, f'{v * eio(g):.0f}%', x, YG - 40 - h, 80, ACC if i else WHITE, 1)
        wallet(ctx, x, YG + 70, .55, 1, ACC if i else WHITE, i > 0); lab(ctx, l, x, YG + 150, 1, WHITE, 20)
    lab(ctx, 'WALLETS RETURNED', 240, 420, 1, WHITE, 18)

def sc_s06(ctx, u, d, t): chart(ctx, u, d, t, 1, seg(u, .1, d * .8))
def sc_s07(ctx, u, d, t): chart(ctx, u, d, t, 2, seg(u, .1, d * .8))
def sc_s08(ctx, u, d, t):
    chart(ctx, u, d, t, 2); wallet(ctx, 1320, 560 + 20 * math.sin(t * 2), 1.6, eo(seg(u, 0, .5)), ACC, True)
    big(ctx, '~$100', 1320, 420, 80, ACC, eo(seg(u, d * .3, d * .6)))
def sc_s09(ctx, u, d, t):
    p = eo(seg(u, d * .4, d * .4 + .4)) * (1 - .6 * seg(u, d * .4 + .8, d))
    ctx.save(); punch(ctx, p * .5); rays(ctx, 1320, 600, p, t); chart(ctx, u, d, t, 3, seg(u, 0, d * .6)); ctx.restore()

def sc_s10(ctx, u, d, t):
    floor(ctx, t)
    for i, (l, x) in enumerate((('MORE MONEY', 660), ('MORE HONEST', 1260))):
        q = eo(seg(u, d * .3 * i, d * .3 * i + .4)); arrow(ctx, x, 800, x, 520 - 40 * q, q, q, ACC, 10, 34); pill(ctx, l, x, 440, q, 28, i == 1, ACC)

def sc_s11(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, d * .3, d * .6))
    person(ctx, 720, 280, STAND, t, 1, WHITE); wallet(ctx, 800, 720, .6, 1, ACC, True)
    rrect(ctx, 1040, 400, 280, 480, 130); rgba(ctx, WHITE, .9); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.rectangle(1040, 400, 280, 480); ctx.clip(); person(ctx, 1180, 280, STAND, t, .7, RED, refl=False); ctx.restore()
    pill(ctx, 'A THIEF?', 1180, 360, q, 26, False, RED)
    if q > .5: cross(ctx, 1180, 360, 50, seg(u, d * .6, d * .85))

def open_wallet(ctx, x, y, p, a=1.):
    rrect(ctx, x - 360, y - 170, 720, 340, 22); rgba(ctx, (.05, .07, .06), a); ctx.fill_preserve(); rgba(ctx, WHITE, a); ctx.set_line_width(6); ctx.stroke()
    line(ctx, x, y - 170, x, y + 170, 4, WHITE, .5 * a)
    q1, q2, q3 = (eo(seg(p, k * .3, k * .3 + .3)) for k in range(3))
    rrect(ctx, x - 330, y - 140, 300, 120, 10); rgba(ctx, ACC, .9 * q1); ctx.fill(); text_c(ctx, '$100', x - 180, y - 60, 60, (.04, .06, .05), q1, NUM)
    rrect(ctx, x - 330, y + 10, 300, 130, 10); rgba(ctx, WHITE, .9 * q2); ctx.set_line_width(4); ctx.stroke(); lab(ctx, 'ID', x - 260, y + 60, q2)
    ctx.new_path(); ctx.arc(x - 110, y + 70, 30, 0, 7); rgba(ctx, WHITE, .7 * q2); ctx.stroke()
    rrect(ctx, x + 40, y - 140, 290, 280, 10); rgba(ctx, WHITE, .9 * q3); ctx.stroke()   # a photo of their kids
    for k, (dx, h) in enumerate(((-60, 140), (50, 110))): figure(ctx, x + 185 + dx, y + 110, h, breathe(ARMSUP if k else STAND, k), q3, ACC)

def sc_imagine(ctx, u, d, t):
    floor(ctx, t, .5); open_wallet(ctx, CX, 620, seg(u, d * .2, d * .95))

def sc_s13(ctx, u, d, t):
    floor(ctx, t, .5); dim(ctx, .5 * eo(seg(u, 0, d)))
    spot(ctx, CX, .8, WHITE); person(ctx, CX, 300, THINK, t, 1, WHITE); wallet(ctx, CX + 90, 700, .6, 1, ACC, True)
    lab(ctx, 'NOBODY AROUND', CX, 960, eo(seg(u, d * .2, d * .6)))

def sc_s14(ctx, u, d, t):
    p = eo(seg(u, 0, .4)); ctx.save(); punch(ctx, p * .5); floor(ctx, t, .5)
    spot(ctx, CX, 1, ACC, 300); person(ctx, CX, 320, STAND, t, 1, ACC); ctx.restore()

def sc_s15(ctx, u, d, t):
    floor(ctx, t)
    rrect(ctx, 660, 380, 600, 220, 18); rgba(ctx, WHITE, .8); ctx.set_line_width(6); ctx.stroke()
    lab(ctx, 'SCORE', CX, 440, 1); big(ctx, '— : —', CX, 560, 90, WHITE, .6)
    person(ctx, CX, 260, mix(STAND, POINT, eo(seg(u, d * .4, d * .8))), t, 1, ACC); wallet(ctx, CX + 110, 720, .6, 1, ACC, True)

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, d * .4, d * .4 + .5)) * (1 - .6 * seg(u, d * .4 + 1, d))
    ctx.save(); punch(ctx, p * .5); rays(ctx, CX, 600, p, t); floor(ctx, t)
    q = eio(seg(u, .2, d * .6)); person(ctx, lerp(560, 860, q), 300, walk_pose(t * 6, 20) if q < 1 else POINT, t, 1, ACC)
    person(ctx, 1260, 280, mix(SLUMP, ARMSUP, eo(seg(u, d * .6, d * .8))), t, 1, WHITE)
    wallet(ctx, lerp(650, 1150, eio(seg(u, d * .4, d * .7))), 640, .7, 1, ACC, True)
    ctx.restore(); wash(ctx, p * (1 - seg(u, d * .4 + .3, d * .4 + .9)))

def sc_end(ctx, u, d, t):
    floor(ctx, t); rain(ctx, u + 3, t)
    big(ctx, '17,000', CX, 500, 150, ACC); lab(ctx, 'WALLETS · 40 COUNTRIES', CX, 560, 1)
    big(ctx, 'WOULD YOU?', CX, 980, 56, WHITE, eo(seg(u, 0, .3)), 4)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('hook', 's06', 's07', 's09'), pops=(('s02', .1), ('s02', .5), ('believe', .45), ('s04', .1), ('s04', .3), ('imagine', .25), ('imagine', .5), ('imagine', .75), ('s11', .4)),
                        impacts=(('s05', 0.), ('s09', .4), ('s14', 0.), ('lesson', .45)))
