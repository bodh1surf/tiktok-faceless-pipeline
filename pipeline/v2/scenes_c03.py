"""c03 'The 1% fee that eats your retirement' (money explainer, Ava, grey). Script: scripts/batch-05/c03.json.
Maths (illustrative): $100,000 lump sum, 7% gross, 30 y. 1% fee (6% net) -> $574,349; 0.05% fee (6.95% net) -> $750,626; gap ~$176,277. Not advice."""
from stage import *

def grow(r, y): return 100000 * (1 + r) ** y
HI, LO = .0695, .06
MAXV = grow(HI, 30)

def straw(ctx, x, y, w, a=1., t=0.):
    """thin straw from the jar top draining to the right, drips falling."""
    ctx.new_path(); ctx.move_to(x, y + 120); ctx.line_to(x + 30, y - 60); ctx.line_to(x + 160, y - 60)
    rgba(ctx, RED, a); ctx.set_line_width(w); ctx.stroke()
    for k in range(3):
        q = (t * .9 + k / 3) % 1; coin(ctx, x + 170, y - 40 + q * 180, 10 + w * .6, a * (1 - q), RED)

def fill_jar(ctx, x, v, a=1., col=ACC, label=None, y=380, h=440):
    jar(ctx, x, y, 260, h, v / MAXV, a, WHITE, col)
    if label: lab(ctx, label, x, y + h + 60, a)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); fill_jar(ctx, 760, MAXV * .85, 1, ACC)
    q = eo(seg(u, d * .3, d * .6)); straw(ctx, 830, 380, 3 + 6 * eio(seg(u, d * .5, d)), q, t)
    big(ctx, f'${tween(u, d, 0, 176, .3, .9):,.0f}K', 1380, 620, 160, RED, q); lab(ctx, 'NEVER NOTICED', 1380, 700, q, RED)

def sc_s02(ctx, u, d, t):
    floor(ctx, t); person(ctx, 1150, 300, POINT, t, 1, GREYF)
    icon(ctx, 'briefcase', 1270, 800, 1.1, 1, GREYF)
    you(ctx, 640, t, STAND, h=260)
    pill(ctx, "THAT'S FINE", CX, 360, eo(seg(u, d * .3, d * .55)), 30, True, WHITE)

def sc_s03(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, .1, d * .5))
    big(ctx, '1%', CX, 640, lerp(40, 70, q), WHITE, .55 * q)
    lab(ctx, 'A YEAR', CX, 720, eo(seg(u, d * .3, d * .6)), GREYF)
    lab(ctx, 'SOUNDS LIKE NOTHING', CX, 420, eo(seg(u, d * .55, d * .8)))

def sc_s04(ctx, u, d, t):
    floor(ctx, t); fill_jar(ctx, 560, 100000 * eo(seg(u, .1, .8)), 1, ACC, '$100,000')
    p = eio(seg(u, d * .3, d * .9)); line(ctx, 900, 640, lerp(900, 1660, p), 640, 10, WHITE, .9)
    for k in range(4):
        x = 900 + 760 * k / 3
        if p * 3 >= k: line(ctx, x, 615, x, 665, 5, WHITE, .8); lab(ctx, f'{k * 10} Y', x, 720, 1, WHITE, 18)
    big(ctx, '30 YEARS', 1280, 520, 100, ACC, eo(seg(u, d * .6, d * .9)))

def chart(ctx, p, rates, cols, x0=360, x1=1560, y0=860, y1=330, a=1.):
    axes(ctx, x0, x1, y0, y1, .5 * a)
    for r, c in zip(rates, cols):
        ctx.new_path(); n = int(60 * p) + 1
        for i in range(n):
            yr = 30 * i / 60; (ctx.move_to if i == 0 else ctx.line_to)(lerp(x0, x1, yr / 30), lerp(y0, y1, grow(r, yr) / MAXV))
        rgba(ctx, c, a); ctx.set_line_width(8); ctx.stroke()
    return lambda r: (lerp(x0, x1, p), lerp(y0, y1, grow(r, 30 * p) / MAXV))

def sc_s05(ctx, u, d, t):
    floor(ctx, t, .5); p = eio(seg(u, .1, d * .9)); chart(ctx, p, (.07,), (WHITE,))
    big(ctx, '7%', 620, 460, 140, ACC, eo(seg(u, 0, .5))); lab(ctx, 'A YEAR, ON AVERAGE', 620, 540, eo(seg(u, .2, .7)))

def sc_s06(ctx, u, d, t):
    floor(ctx, t); v = tween(u, d, 100000, 574349, .1, .8)
    fill_jar(ctx, 560, v, 1, GREYF, '1% FEE'); straw(ctx, 630, 380, 6, 1, t)
    counter(ctx, v, 1260, 640, 150, WHITE)

def sc_s07(ctx, u, d, t):
    floor(ctx, t); fill_jar(ctx, 500, 574349, 1, GREYF, '1% FEE')
    q = eo(seg(u, .1, d * .5)); fill_jar(ctx, 1000, 100000, q, ACC, 'INDEX FUND')
    big(ctx, '0.05%', 1450, 620, lerp(60, 120, eo(seg(u, d * .5, d * .8))), ACC, eo(seg(u, d * .4, d * .7))); lab(ctx, 'FEE', 1450, 700, eo(seg(u, d * .5, d * .8)))

def sc_s08(ctx, u, d, t):
    floor(ctx, t); v = tween(u, d, 100000, 750626, .1, .85)
    fill_jar(ctx, 500, 574349, 1, GREYF, '$574K'); fill_jar(ctx, 1000, v, 1, ACC, 'INDEX FUND')
    counter(ctx, v, 1450, 640, 120, ACC)

def sc_s09(ctx, u, d, t):
    floor(ctx, t); fill_jar(ctx, 700, 574349, 1, GREYF, '1% FEE'); fill_jar(ctx, 1220, 750626, 1, ACC, '0.05% FEE')
    g = eio(seg(u, d * .3, d * .8)); ytop = 380 + 424 * (1 - 750626 / MAXV) + 8; ybot = 380 + 424 * (1 - 574349 / MAXV) + 8
    if g > 0: ctx.rectangle(1100, ybot - (ybot - ytop) * g, 240, (ybot - ytop) * g); rgba(ctx, RED, .8); ctx.fill()
    big(ctx, "-$176K", 1500, (ytop + ybot) / 2 + 30, 90, RED, eo(seg(u, d * .6, d * .9)))

def sc_s11(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, .1, d * .9))
    v = grow(LO, 30 * p); fill_jar(ctx, 760, v, 1, GREYF); straw(ctx, 830, 380, 3 + 12 * p, 1, t)
    lab(ctx, f'YEAR {int(30 * p)}', 760, 330, 1)
    big(ctx, f'${v * .01:,.0f}', 1400, 620, 130, RED); lab(ctx, 'FEE THIS YEAR', 1400, 700, 1, RED)

def sc_s12(ctx, u, d, t):
    floor(ctx, t)
    ctx.new_path(); ctx.rectangle(560, 340, 800, 520); rgba(ctx, WHITE, .8); ctx.set_line_width(5); ctx.stroke()
    for k in range(5):
        yy = 440 + k * 85; hi = k == 3
        lab(ctx, ('BALANCE', 'RETURN', 'DIVIDENDS', 'EXPENSE RATIO', 'CASH')[k], 760, yy, 1, ACC if hi else GREYF, 18)
        lab(ctx, ('$100,000', '+7.0%', '$0', '1.00%', '$0')[k], 1180, yy, 1, ACC if hi else GREYF, 18)
    mx = lerp(1500, 1180, eio(seg(u, .2, d * .6))); my = lerp(300, 690, eio(seg(u, .2, d * .6)))
    ctx.new_path(); ctx.arc(mx, my, 90, 0, 7); rgba(ctx, WHITE, 1); ctx.set_line_width(8); ctx.stroke()
    line(ctx, mx + 64, my + 64, mx + 150, my + 150, 14, WHITE, 1)

def sc_end(ctx, u, d, t):
    floor(ctx, t); g = eio(seg(u, 0, d))
    big(ctx, '1%', CX, 760, lerp(80, 520, g), RED, .2 + .2 * g)
    end_cmd(ctx, 'CHECK YOUR FEES.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s06', 's08', 's11'), pops=(('s02', .3), ('s07', .4), ('s12', .5)),
                        impacts=(('hook', .3), ('s09', .6)))
