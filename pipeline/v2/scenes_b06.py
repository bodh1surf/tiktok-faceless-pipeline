"""b06 'Your phone upgrades cost $70,000' (money, grey theme). Maths: $1,000 phone yearly vs every 4 years = $750/yr gap;
$750/yr at 7% (end of year): 30 y ~$70,846, 40 y ~$149,726. Script: scripts/batch-04/b06.json."""
from stage import *

def handset(ctx, x, y, s=1., a=1., col=None, lit=1., tag=None):
    if a <= 0: return
    col = col or WHITE; w, h = 150 * s, 290 * s
    ctx.new_path(); rrect(ctx, x - w / 2, y - h / 2, w, h, 22 * s); rgba(ctx, (.03, .03, .03), a); ctx.fill_preserve(); rgba(ctx, col, .95 * a); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x - w / 2 + 12 * s, y - h / 2 + 30 * s, w - 24 * s, h - 60 * s); rgba(ctx, col, .18 * lit * a); ctx.fill()
    if tag:
        ctx.new_path(); ctx.rectangle(x + w / 2 + 10, y - h / 2 - 10, 230, 70); rgba(ctx, ACC, .95 * a); ctx.fill()
        text_c(ctx, tag, x + w / 2 + 125, y - h / 2 + 42, 46, (.04, .04, .04), a, NUM, 1)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); v = lerp(1000, 70000, eio(cl((u + .4) / (d * .9))) ** 1.2)
    spot(ctx, 820, 1); handset(ctx, 820, 560, 1.6, 1, WHITE, 1, f'${v:,.0f}')
    you(ctx, 560, t, breathe(STAND, t), h=240, light=False)

def sc_s02(ctx, u, d, t):
    floor(ctx, t, .6); handset(ctx, CX, 560, 1.4)
    for i, k in enumerate(('phone', 'bank', 'book', 'chart')):
        ang = i / 4 * 2 * math.pi + t * .4; q = eo(seg(u, i * .2, i * .2 + .4))
        icon(ctx, k if k != 'phone' else 'card', CX + 380 * math.cos(ang), 560 + 220 * math.sin(ang), .9, q, WHITE)

def sc_s03(ctx, u, d, t):
    floor(ctx, t)
    for i, x in enumerate(range(400, 1600, 240)):
        q = eo(seg(u, i * .12, i * .12 + .4)); person(ctx, x, 230, ARMSUP if q > .5 else STAND, t + i, 1, GREYF)
        handset(ctx, x, YG - 330 - 30 * q, .35, q, GREYF)

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .6)
    for i in range(5):
        x = 440 + i * 260; q = eo(seg(u, d * i * .15, d * i * .15 + .4))
        calendar(ctx, x, 560, 200, 180, 'YEAR', str(i + 1), 1, WHITE, WHITE, 70)
        handset(ctx, x, lerp(300, 540, eio(q)), .4, q, ACC)
    big(ctx, '$1,000 × 5', CX, 790, 80, ACC, eo(seg(u, d * .7, d * .9)))

def sc_s05(ctx, u, d, t):
    floor(ctx, t, .6); handset(ctx, CX, 560, 1.6, 1, WHITE, .8 + .2 * math.sin(t * 3))
    check(ctx, CX + 200, 400, eo(seg(u, d * .4, d * .6)), 40)

def sc_s06(ctx, u, d, t):
    floor(ctx, t, .6); handset(ctx, 820, 560, 1.5, 1, ACC)
    for i in range(4):
        q = eo(seg(u, d * (.2 + .15 * i), d * (.2 + .15 * i) + .3)); big(ctx, f'Y{i + 1}', 1120 + i * 130, 560, 70, WHITE, q)
    you(ctx, 520, t, STAND, h=240, light=False)

def bars2(ctx, u, d, a=1.):
    x0, y = 420, 460
    for i, (v, c, l) in enumerate(((1000, GREY, 'UPGRADE EVERY YEAR'), (250, ACC, 'KEEP IT 4 YEARS'))):
        p = eio(seg(u, .1 + i * .3, d * .6 + i * .3)); w = 1000 * v / 1000 * p; yy = y + i * 200
        ctx.new_path(); ctx.rectangle(x0, yy, w, 110); rgba(ctx, c, .9 * a); ctx.fill()
        text_c(ctx, l, x0 + 220, yy - 22, 30, WHITE, .85 * a); big(ctx, f'${v * p:,.0f}', x0 + max(w, 120) + 110, yy + 84, 70, c, a)

def sc_s07(ctx, u, d, t):
    floor(ctx, t, .5); bars2(ctx, u, d)

def jar_fill(ctx, x, p, t, a=1., over=0.):
    jar(ctx, x, 380, 300, 460, min(1, p), a, WHITE, ACC)
    if over > 0:
        for k in range(8):
            c = (t * .9 + k / 8) % 1; coin(ctx, x - 150 + 300 * (k % 2) + (60 if k % 2 else -60) * c, 380 + 500 * c * c, 20, over * (1 - c), ACC)

def sc_s08(ctx, u, d, t):
    floor(ctx, t, .5); jar_fill(ctx, 1320, .08 + .12 * seg(u, 0, d), t)
    for k in range(5):
        c = (u * .7 + k / 5) % 1; coin(ctx, lerp(700, 1300, c), 520 - 200 * math.sin(c * math.pi), 22, math.sin(c * math.pi), ACC)
    big(ctx, '$750 / YEAR', 560, 520, 90, ACC, eo(seg(u, .2, .6)))

def sc_s09(ctx, u, d, t):
    floor(ctx, t, .5); y = lerp(0, 30, eio(seg(u, .1, d * .85))); v = fv(y, 750)
    jar_fill(ctx, 1320, .2 + .5 * y / 30, t); big(ctx, f'${v:,.0f}', 620, 560, 150, ACC); lab(ctx, f'YEAR {y:.0f}', 620, 640, 1)

def sc_s10(ctx, u, d, t):
    floor(ctx, t, .5); y = lerp(30, 40, eio(seg(u, .1, d * .8))); v = fv(y, 750)
    jar_fill(ctx, 1320, .7 + .3 * (y - 30) / 10 + .05, t, 1, eo(seg(u, d * .6, d * .8)))
    big(ctx, f'${v:,.0f}', 620, 560, 150, ACC); lab(ctx, f'YEAR {y:.0f}', 620, 640, 1)

def sc_s11(ctx, u, d, t):   # punch line + small visual under it
    q = eo(seg(u, .2, .7)); handset(ctx, 1400, 800, .55, q, WHITE, 1, '$1,000')
    person(ctx, 480, 200, breathe(SHRUG, t), t, q, GREYF, yg=900)

def sc_s12(ctx, u, d, t):
    floor(ctx, t, .6); line(ctx, 200, 720, 1720, 720, 8, WHITE, .5)
    for k in range(7):
        x = ((u * 220 + k * 260) % 1820) - 50; handset(ctx, x, 590, .6, 1, WHITE if k % 3 else ACC)
    q = eo(seg(u, d * .4, d * .8)); handset(ctx, 400, 860, .55, 1, mix_col(WHITE, GREY, q), 1 - .8 * q)

def sc_s13(ctx, u, d, t):
    floor(ctx, t)
    person(ctx, 640, 240, breathe(SLUMP, t), t, 1, GREYF); handset(ctx, 720, YG - 160, .35, 1, GREYF)
    you(ctx, 1200, t, breathe(STAND, t), h=260); jar(ctx, 1420, 560, 160, 240, .8, 1, WHITE, ACC)
    big(ctx, 'NEW PHONE', 640, 360, 50, GREY, eo(seg(u, 0, .4))); big(ctx, '$150,000', 1320, 360, 70, ACC, eo(seg(u, d * .4, d * .6)))

def sc_end(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, .2, d))
    jar(ctx, 600 - 200 * p, 460, 220, 340, .95, 1, WHITE, ACC); spot(ctx, 600 - 200 * p, .8)
    you(ctx, 900 + 400 * p, t, walk_pose(t * 5, 16), h=280, light=False)

def sc_outro(ctx, u, d, t):
    sc_hook(ctx, 3, 4, t); end_cmd(ctx, 'KEEP IT.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('hook', 's09', 's10'), pops=(('s04', .1), ('s04', .4), ('s07', .2), ('s07', .5)), impacts=(('s11', 0.), ('s10', .7)))
