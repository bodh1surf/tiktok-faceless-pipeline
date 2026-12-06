"""o03 'Most millionaires don't look rich' (Ramsey 2022 study of 10,000+ US millionaires). Script: scripts/overnight/o03.json."""
from stage import *

CROWD = [300, 520, 740, 960, 1180, 1400, 1620]
RICH = 4   # index of the quiet millionaire in the crowd

def scan_crowd(ctx, u, t, sx, reveal=0., a=1.):
    floor(ctx, t)
    for i, x in enumerate(CROWD):
        hit = i == RICH and (sx > x - 40 or reveal > 0)
        r = max(reveal, eo(cl((sx - x + 40) / 120))) if i == RICH else 0
        if i == RICH and r > 0: spot(ctx, x, r, spread=170)
        person(ctx, x, 230, STAND, t + i * .6, a, mix_col(GREYF, ACC, r) if i == RICH else GREYF)
        if i == RICH and r > 0: pill(ctx, '$1,000,000', x, 560 - 20 * r, r, 26, True, ACC)
    if sx < W + 100:   # scanner beam sweeping the crowd
        g = cairo.LinearGradient(sx - 120, 0, sx, 0); g.add_color_stop_rgba(0, *ACC, 0); g.add_color_stop_rgba(1, *ACC, .25 * a)
        ctx.rectangle(sx - 120, 520, 120, YG - 520 + 40); ctx.set_source(g); ctx.fill(); line(ctx, sx, 520, sx, YG + 40, 4, ACC, .9 * a)

def sc_hook(ctx, u, d, t):
    sx = lerp(220, 1900, cl((u + .6) / (d + .4))); scan_crowd(ctx, u, t, sx)
    over(ctx, 'THE QUIET MILLIONAIRE')

def sc_believe(ctx, u, d, t):
    floor(ctx, t); person(ctx, CX, 300, ARMSUP, t, 1, WHITE)
    for i, (k, x, y) in enumerate((('car', 560, 760), ('house', 1360, 760))):
        q = eo(seg(u, d * (.15 + .2 * i), d * (.15 + .2 * i) + .4)); icon(ctx, k, x, y + 30 * (1 - q), 2.2, q, WHITE)
    pill(ctx, 'FAMOUS LAST NAME', CX, 440, eo(seg(u, d * .6, d * .8)), 28, True, WHITE)
    pill(ctx, 'MOST PEOPLE PICTURE', CX, 360, eo(seg(u, 0, .4)), 20, False, GREYF)

def dots(ctx, u, d, n_on, green_frac=0., a=1.):
    cols, rows, x0, y0, s = 50, 20, 480, 330, 19
    for k in range(cols * rows):
        if k >= n_on: break
        x, y = x0 + (k % cols) * s, y0 + (k // cols) * s
        c = ACC if (k % 100) < green_frac * 100 else WHITE
        w = max(0., math.sin(x * .012 - u * 3.5)) ** 4   # Reviewer o03 r3: a slow wave keeps the grid alive after the count lands
        ctx.new_path(); ctx.arc(x, y, 5.5 + 3 * w, 0, 7); rgba(ctx, c, min(1, (.9 if c == ACC else .45) + .35 * w) * a); ctx.fill()

def sc_s03(ctx, u, d, t):
    floor(ctx, t, .5); p = eio(seg(u, .1, d * .8)); dots(ctx, u, d, int(1000 * p))
    big(ctx, f'{10000 * p:,.0f}', CX, 790, 100, ACC); lab(ctx, 'US MILLIONAIRES STUDIED', CX, 840, 1)
    lab(ctx, 'EACH DOT = 10 PEOPLE', CX, 300, eo(seg(u, .5, 1)), GREYF, 16)

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .5); g = .79 * eio(seg(u, .05, .8)); dots(ctx, u, d, 1000, g)   # Reviewer o03 r2: lands on 79% within 0.8 s of the spoken word
    big(ctx, f'{100 * g:.0f}%', CX, 800, 110, ACC); lab(ctx, 'INHERITED NOTHING', CX, 850, eo(seg(u, d * .5, d * .8)), WHITE)

def sc_s05(ctx, u, d, t):
    floor(ctx, t)
    for i, (k, l) in enumerate((('briefcase', 'ENGINEER'), ('chart', 'ACCOUNTANT'), ('book', 'TEACHER'))):
        x = 560 + i * 400; q = eo(seg(u, d * .25 * i, d * .25 * i + .4))
        person(ctx, x, 240, STAND, t + i, q, WHITE); icon(ctx, k, x + 90, 800, 1.2, q, ACC); lab(ctx, l, x, 560, q, WHITE, 24)
    lab(ctx, 'TOP 3 JOBS', CX, 420, eo(seg(u, 0, .4)), ACC, 20, 9)

def sc_s06(ctx, u, d, t):
    floor(ctx, t)
    for i in range(3):
        x = 640 + i * 320; on = i == 1; q = eo(seg(u, d * .3, d * .6))
        if on: spot(ctx, x, q, spread=160)
        person(ctx, x, 260, STAND, t + i, 1, mix_col(GREYF, ACC, q) if on else GREYF)
        if on: pill(ctx, 'AVG $100K+', x, 520, q, 22, True, ACC)
    big(ctx, '1 IN 3', CX, 420, 90, WHITE, eo(seg(u, d * .5, d * .8)))

def sc_s07(ctx, u, d, t):
    floor(ctx, t); you(ctx, 760, t, THINK)
    big(ctx, '?', 1200, 680 + 10 * math.sin(t * 3), 300, ACC, eo(seg(u, 0, .4)))

def sc_imagine(ctx, u, d, t):
    floor(ctx, t); crowd(ctx, [300, 1620, 1450, 470], t, 1 - .5 * eo(seg(u, 0, .6)))
    sp = eo(seg(u, .3, .7)); spot(ctx, 700, sp, spread=240); person(ctx, 700, 300, STAND, t, 1, mix_col(GREYF, ACC, sp))
    for i in range(3):
        q = eo(seg(u, d * (.4 + .15 * i), d * (.4 + .15 * i) + .3)); y = 480 + i * 110
        rrect(ctx, 1050, y - 35, 70, 70, 12); rgba(ctx, WHITE, .8 * q); ctx.set_line_width(5); ctx.stroke()
        lab(ctx, ('INVEST MONTHLY', 'KEEP THE CAR', "DON'T SHOW OFF")[i], 1330, y + 8, q, WHITE, 28)

def checklist(ctx, u, d, k_done, k_now):
    for i in range(3):
        y = 480 + i * 110; rrect(ctx, 1050, y - 35, 70, 70, 12); rgba(ctx, ACC if i <= k_done else WHITE, .8); ctx.set_line_width(5); ctx.stroke()
        if i < k_done or (i == k_done and k_now): check(ctx, 1085, y, eo(seg(u, .2, .6)) if i == k_done else 1)
        lab(ctx, ('INVEST MONTHLY', 'KEEP THE CAR', "DON'T SHOW OFF")[i], 1330, y + 8, 1, ACC if i <= k_done else WHITE, 28)

def sc_s09(ctx, u, d, t):
    floor(ctx, t); checklist(ctx, u, d, 0, True)
    jar(ctx, 560, 470, 200, 300, .2 + .6 * eio(seg(u, 0, d)), 1, WHITE, ACC); lab(ctx, '401(K)', 560, 820, 1)
    tq = eo(seg(u, d * .5, d * .75))
    for k in range(3):   # Reviewer o03 r2: coins fade out as the tag lands, never over it
        c = (u * .8 + k / 3) % 1; coin(ctx, 560 + 30 * math.sin(k * 2), 330 + 140 * c, 20, math.sin(c * math.pi) * (1 - tq))
    pill(ctx, '8 IN 10 DID THIS', 560, 400, tq, 22, True, ACC)

def sc_s10(ctx, u, d, t):
    floor(ctx, t); checklist(ctx, u, d, 1, True)
    yr = int(1 + 11 * eio(seg(u, .2, d * .9))); icon(ctx, 'car', 560, 720, 2.6, 1, WHITE)
    big(ctx, f'YEAR {yr}', 560, 500, 90, ACC)

def sc_s11(ctx, u, d, t):
    floor(ctx, t); checklist(ctx, u, d, 2, True)
    q = eo(seg(u, d * .1, d * .4))
    person(ctx, 380, 220, ARMSUP, t, q, RED); pill(ctx, 'LOOK RICH', 380, 560, q, 22, False, RED)
    for i in range(4):
        h = (60 + 70 * i) * eio(seg(u, d * .5 + i * .2, d * .5 + i * .2 + .5)); rrect(ctx, 640 + i * 70, YG - h, 50, h, 8); rgba(ctx, ACC, .8); ctx.fill()
    pill(ctx, 'GET RICH', 745, 560, eo(seg(u, d * .5, d * .7)), 22, True, ACC)

def sc_s12(ctx, u, d, t):
    floor(ctx, t)
    for k in range(4):   # people walk past without looking
        x = (k * 520 + u * 160) % 2300 - 200; person(ctx, x, 230, walk_pose(t * 6 + k, 20), t, .8, GREYF)
    spot(ctx, CX, .5); person(ctx, CX, 260, STAND, t, 1, ACC); icon(ctx, 'car', CX + 260, 780, 1.8, 1, WHITE)
    pill(ctx, 'NOBODY NOTICES', CX, 470, eo(seg(u, d * .2, d * .5)), 24, False, WHITE)

def sc_s13(ctx, u, d, t):
    floor(ctx, t, .7)
    bar(ctx, 560, 470, 900, 54, eio(seg(u, .1, d * .5)), RED, 'LOOKING RICH', 1, '-$$$')
    bar(ctx, 560, 640, 900, 54, eio(seg(u, d * .45, d)), ACC, 'BEING RICH', 1, 'TIME')
    clock(ctx, 330, 640, 90, t, eo(seg(u, d * .45, d * .7)), ACC)

def sc_s14(ctx, u, d, t):
    floor(ctx, t)
    x = lerp(1900, 1000, eio(seg(u, 0, d * .6))); icon(ctx, 'car', x, 760, 2.8, 1, RED)
    for k in range(5): line(ctx, x + 180 + k * 30, 700 + k * 18, x + 260 + k * 50, 700 + k * 18, 4, RED, .4 * (1 - seg(u, d * .5, d * .6)))
    person(ctx, 520, 280, THINK, t, 1, ACC)
    pill(ctx, "CAN'T AFFORD IT", x, 560, eo(seg(u, d * .5, d * .75)), 24, True, ACC)   # Reviewer o03 r4: accent fill + white text

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, .3, .9)) * (1 - .7 * seg(u, 1.2, 2.6))
    ctx.save(); punch(ctx, eo(seg(u, .3, 1)) * .6); rays(ctx, CROWD[RICH], 600, p, t)
    scan_crowd(ctx, u, t, W + 300, reveal=eo(seg(u, .2, .8)))
    ctx.restore(); wash(ctx, p * (1 - seg(u, .6, 1.3)))

def sc_end(ctx, u, d, t):
    scan_crowd(ctx, u, t, W + 300, reveal=1); end_cmd(ctx, 'STAY QUIET.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s03', 's04', 's10'), pops=(('believe', .2), ('believe', .4), ('s05', .05), ('s05', .3), ('s05', .55), ('s06', .4), ('s09', .1), ('s10', .1), ('s11', .1)),
                        impacts=(('s04', .7), ('lesson', .1)))
