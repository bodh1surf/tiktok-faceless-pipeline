"""b05 'You'll pay for your house twice' (money, red theme: ACC = red is the interest/danger colour, white = you/house).
Maths: $300,000, 7%, 30 y -> ~$1,996/mo, total ~$718,500, interest ~$418,500. +$200/mo -> ~274 months (22.8 y), interest ~$301,900, saves ~$116,600.
Script: scripts/batch-04/b05.json."""
from stage import *

def house(ctx, x, s=1., a=1., col=None, glow=0.):
    if a <= 0: return
    col = col or WHITE; w, h = 280 * s, 200 * s; y = YG - h
    ctx.new_path(); ctx.rectangle(x - w / 2, y, w, h); ctx.move_to(x - w / 2 - 30 * s, y); ctx.line_to(x, y - 140 * s); ctx.line_to(x + w / 2 + 30 * s, y)
    rgba(ctx, col, .9 * a); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x - 30 * s, YG - 100 * s, 60 * s, 100 * s); ctx.stroke()
    if glow > 0:
        g = cairo.RadialGradient(x, y, 10, x, y, 420 * s); g.add_color_stop_rgba(0, *col, .22 * glow * a); g.add_color_stop_rgba(1, *col, 0)
        ctx.rectangle(x - 600, y - 500, 1200, 1000); ctx.set_source(g); ctx.fill()

def contract(ctx, x, y, a=1., hi=0., pen=0., t=0.):
    w, h = 420, 540; ctx.new_path(); ctx.rectangle(x - w / 2, y - h / 2, w, h); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(5); ctx.stroke()
    for i in range(7): line(ctx, x - w / 2 + 40, y - h / 2 + 60 + i * 42, x + w / 2 - 40 - (i % 3) * 50, y - h / 2 + 60 + i * 42, 4, WHITE, .3 * a)
    big(ctx, '$1,996 / MO', x, y + 130, 56, ACC if hi > 0 else WHITE, a)
    if hi > 0: ctx.new_path(); ctx.rectangle(x - 180, y + 80, 360, 66); rgba(ctx, ACC, hi * a); ctx.set_line_width(5); ctx.stroke()
    line(ctx, x - 150, y + 220, x + 150, y + 220, 4, WHITE, .6 * a)
    if pen > 0:
        px = x - 150 + 260 * pen; ctx.new_path(); ctx.move_to(x - 150, y + 210)
        for k in range(30): ctx.line_to(x - 150 + 260 * pen * k / 29, y + 210 - 14 * math.sin(k * 1.3))
        rgba(ctx, ACC, a); ctx.set_line_width(4); ctx.stroke(); line(ctx, px, y + 205, px + 50, y + 140, 10, WHITE, a)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); house(ctx, 720, 1.4, 1, WHITE, 1)
    p = eo(seg(u, 0, 1.2)); house(ctx, lerp(1900, 1220, p), 1.4, .9, ACC, .6)
    big(ctx, '×2', 1220, YG - 95, 110, ACC, eo(seg(u, 1.0, 1.4)))   # Reviewer b05 (1): inside the red house, out of the caption band

def sc_s02(ctx, u, d, t):
    floor(ctx, t, .7)
    for i in range(6): house(ctx, 360 + i * 240, .7, eo(seg(u, i * .1, i * .1 + .4)) * .8, GREYF)
    you(ctx, CX, t, SHRUG, h=220, light=False)

def sc_s03(ctx, u, d, t):
    floor(ctx, t, .5); contract(ctx, 1180, 540, eo(seg(u, 0, .4)), eo(seg(u, d * .2, d * .4)), eio(seg(u, d * .7, d)), t)
    you(ctx, 560, t, mix(STAND, POINT, eo(seg(u, d * .6, d * .8))), h=260, light=False)

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .5)
    for i, (s, c) in enumerate((('$300,000', WHITE), ('7%', ACC), ('30 YEARS', WHITE))):
        q = eo(seg(u, d * (.1 + .25 * i), d * (.1 + .25 * i) + .35)); x = 480 + i * 480
        big(ctx, s, x, 560, 110, c, q); lab(ctx, ('BORROWED', 'INTEREST', 'TERM')[i], x, 630, q)
    house(ctx, CX, .7, .5)

def sc_s05(ctx, u, d, t):
    floor(ctx, t, .5); calendar(ctx, 680, 560, 360, 320, 'EVERY MONTH', '', 1, WHITE)
    for k in range(4):
        c = (u * .8 + k / 4) % 1; coin(ctx, 680, lerp(380, 640, eio(c)), 26, 1 - c, ACC)
    big(ctx, '$1,996', 1300, 580, 140, ACC, eo(seg(u, .2, .6))); lab(ctx, 'A MONTH', 1300, 650, eo(seg(u, .3, .7)))

def sc_s06(ctx, u, d, t):
    floor(ctx, t, .6); v = tween(u, d, 0, 718500, .1, .8)
    big(ctx, f'${v:,.0f}', CX, 560, 190, ACC); lab(ctx, 'PAID BACK OVER 30 YEARS', CX, 650, 1)
    house(ctx, CX, .6, .4)

def split(ctx, u, d, p_int, saved=0., a=1.):
    x0, w, y, h = 300, 1320, 430, 170; tot = 718500
    wh = w * 300000 / tot; wi = w * (418500 - 116600 * saved) / tot * p_int
    ctx.new_path(); ctx.rectangle(x0, y, wh, h); rgba(ctx, WHITE, .85 * a); ctx.fill()
    if wi > 1: ctx.rectangle(x0 + wh, y, wi, h); rgba(ctx, ACC, .9 * a); ctx.fill()
    text_c(ctx, 'HOUSE $300K', x0 + wh / 2, y + h + 60, 38, WHITE, a)
    if p_int > .3: text_c(ctx, f'INTEREST ${(418500 - 116600 * saved) / 1000:,.0f}K', x0 + wh + wi / 2, y + h + 60, 38, ACC, a * eo(p_int))
    if saved > 0:
        ws = w * 116600 / tot * saved; ctx.new_path(); ctx.rectangle(x0 + wh + wi, y, ws, h); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(5); ctx.stroke()
        text_c(ctx, 'SAVED', x0 + wh + wi + ws / 2, y - 30, 40, WHITE, a * eo(saved))

def sc_s07(ctx, u, d, t):
    floor(ctx, t, .5); split(ctx, u, d, eio(seg(u, .2, d * .7)))

def sc_s08(ctx, u, d, t):   # punch line + small visual under it
    q = eo(seg(u, .2, .7)); house(ctx, 1420, .55, q, ACC, q)
    person(ctx, 480, 200, breathe(THINK, t), t, q, WHITE, yg=900)

def sc_s09(ctx, u, d, t):
    floor(ctx, t, .5); calendar(ctx, 680, 560, 360, 320, 'EVERY MONTH', '', 1, WHITE)
    for k in range(4):
        c = (u * .8 + k / 4) % 1; coin(ctx, 650, lerp(380, 640, eio(c)), 26, 1 - c, ACC); coin(ctx, 720, lerp(360, 640, eio(c)), 20, (1 - c) * eo(seg(u, .3, .7)), WHITE)
    big(ctx, '+$200', 1300, 580, 150, WHITE, eo(seg(u, .2, .6)))

def sc_s10(ctx, u, d, t):
    floor(ctx, t, .5)
    for i, s in enumerate(('NEW LOAN', 'NEW JOB')):
        y = 480 + i * 150; q = eo(seg(u, d * (.1 + .3 * i), d * (.1 + .3 * i) + .3))
        text_c(ctx, s, 980, y + 20, 64, WHITE, .5 * q, NUM, 2); cross(ctx, 980, y, 160, seg(u, d * (.2 + .3 * i), d * (.4 + .3 * i)), q)
    you(ctx, 480, t, breathe(STAND, t), h=260)

def sc_s11(ctx, u, d, t):
    floor(ctx, t, .5); p = eio(seg(u, d * .2, d * .8)); x0, x1 = 300, 1620; y = 560
    line(ctx, x0, y, x1, y, 10, ACC, .35); xe = lerp(x1, lerp(x0, x1, 22.8 / 30), p); line(ctx, x0, y, xe, y, 12, WHITE)
    big(ctx, f'{lerp(30, 22.8, p):.0f} YEARS', xe, y - 50, 90, WHITE); house(ctx, xe, .6, eo(p), WHITE, p)
    if p > .9: big(ctx, '-7', (xe + x1) / 2, y + 120, 90, ACC, seg(p, .9, 1))

def sc_s12(ctx, u, d, t):
    floor(ctx, t, .5); s = eio(seg(u, .2, d * .7)); split(ctx, u, d, 1, s)
    big(ctx, f'${116600 * s:,.0f}', CX, 840, 110, WHITE, eo(seg(u, d * .4, d * .6)))

def sc_s13(ctx, u, d, t):
    floor(ctx, t, .5); contract(ctx, 900, 540, 1)
    q = eio(seg(u, .2, d * .7)); mx, my = lerp(1300, 980, q), lerp(300, 700, q)
    ctx.new_path(); ctx.arc(mx, my, 90, 0, 7); rgba(ctx, WHITE, .95); ctx.set_line_width(10); ctx.stroke()
    line(ctx, mx + 64, my + 64, mx + 150, my + 150, 18, WHITE); ctx.arc(mx, my, 84, 0, 7); rgba(ctx, ACC, .15); ctx.fill()

def sc_end(ctx, u, d, t):
    floor(ctx, t); f = eio(seg(u, .2, 1.2)); g = eo(seg(u, d * .4, d * .8))
    ctx.save(); ctx.translate(560, 540); ctx.rotate(math.pi * f); ctx.translate(-560, -540)
    ctx.restore(); house(ctx, 1220, 1.4, 1, WHITE, g)
    ctx.save(); ctx.translate(560, 540); ctx.rotate(math.pi * f); ctx.translate(-560, -540)
    ctx.new_path(); ctx.move_to(460, 380); ctx.line_to(660, 380); ctx.line_to(570, 540); ctx.line_to(660, 700); ctx.line_to(460, 700); ctx.line_to(550, 540); ctx.close_path()
    rgba(ctx, WHITE, .85); ctx.set_line_width(6); ctx.stroke(); ctx.restore()

def sc_outro(ctx, u, d, t):
    sc_hook(ctx, 3, 4, t); end_cmd(ctx, 'DO THE MATHS.', u, WHITE)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s06', 's11', 's12'), pops=(('s04', .1), ('s04', .35), ('s04', .6), ('s10', .3), ('s10', .6)), impacts=(('s08', 0.), ('s12', .7)))
