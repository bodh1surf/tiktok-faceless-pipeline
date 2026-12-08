"""o09 'Stop telling people your plans' (hype, no swearing). Script: scripts/overnight/o09.json.
Fact: Gollwitzer et al. 2009 (Psych. Science) study 2/4: committed students whose goal was noticed worked ~28 min vs ~39 min when unnoticed; they quit sooner but felt closer to the goal."""
from stage import *
LT = (0.902, 0.902, 0.902)   # Reviewer o09 r2: diagram labels #E6E6E6, >= 34 px

def hook_stage(ctx, u, t, a=1., cross_p=0.):
    floor(ctx, t); you(ctx, 620, t, mix(POINT, STAND, cross_p))
    for i, s in enumerate(("I'M STARTING A BUSINESS", "I'M GOING TO THE GYM", "I'M WRITING A BOOK")):
        q = eo(seg(u + 1.2, i * .5, i * .5 + .4)); y = 420 + i * 120
        bubble(ctx, s, 1240, y, q * a, WHITE, 22, -1)
        if cross_p > 0: line(ctx, 1000, y, 1000 + 480 * cl(cross_p * 3 - i), y, 8, RED, a)

def sc_hook(ctx, u, d, t):
    hook_stage(ctx, u, t, 1, eo(seg(u, d * .35, d * .75))); over(ctx, 'GO QUIET')

def sc_s02(ctx, u, d, t):
    floor(ctx, t); you(ctx, 420, t, POINT, h=260)
    for i, (k, l) in enumerate((('dumbbell', 'THE GYM'), ('briefcase', 'THE BUSINESS'), ('book', 'THE BOOK'))):
        x = 780 + i * 400; q = eo(seg(u, d * .25 * i, d * .25 * i + .3))
        ctx.save(); ctx.translate(x, 680); s_ = .6 + .4 * q; ctx.scale(s_, s_); ctx.translate(-x, -680); icon(ctx, k, x, 680, 1.8, q, WHITE); ctx.restore()
        lab(ctx, l, x, 860, q)

def sc_s03(ctx, u, d, t):
    floor(ctx, t); spot(ctx, CX, .8); person(ctx, CX, 300, ARMSUP, t, 1, ACC)
    for i, x in enumerate((420, 600, 1320, 1500)):
        person(ctx, x, 230, ARMSUP if (t * 4 + i) % 1 < .5 else POINT, t + i, 1, GREYF)
    bubble(ctx, '"THAT\'S AMAZING!"', 520, 430, eo(seg(u, d * .15, d * .4)), WHITE, 22, 1)
    bubble(ctx, '"PROUD OF YOU!"', 1410, 430, eo(seg(u, d * .3, d * .55)), WHITE, 22, -1)

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .7); icon(ctx, 'brain', 520, 640, 2.6, 1, ACC)
    rays(ctx, 520, 600, .5 * eo(seg(u, 0, .6)), t)
    bar(ctx, 860, 480, 760, 50, eio(seg(u, .1, d * .5)), ACC, '', 1, '100%'); lab(ctx, 'FEELS LIKE PROGRESS', 1240, 455, 1, LT, 24)
    bar(ctx, 860, 660, 760, 50, 0, RED, '', 1, '0%'); lab(ctx, 'WORK DONE', 1240, 635, 1, LT, 24)

def timer_bar(ctx, y, mins, p, col, labl, a=1.):
    w = 1100 * mins / 39 * p
    rrect(ctx, 520, y, 1100, 70, 14); rgba(ctx, WHITE, .08 * a); ctx.fill()
    if w > 2: rrect(ctx, 520, y, w, 70, 14); rgba(ctx, col, .9 * a); ctx.fill()
    lab(ctx, labl, 520 + 80, y - 26, a, LT, 24)
    big(ctx, f'{mins * p:.0f} MIN', 520 + max(w, 200) + 100, y + 56, 56, WHITE, a * eo(p * 4))

def sc_s05(ctx, u, d, t):
    floor(ctx, t, .6); clock(ctx, 300, 620, 100, t * 2, 1, WHITE)
    timer_bar(ctx, 480, 28, eio(seg(u, d * .3, d * .9)), RED, 'GOAL NOTICED BY OTHERS')
    lab(ctx, 'STUDY · 2009', CX, 350, 1, WHITE, 18)

def sc_s06(ctx, u, d, t):
    floor(ctx, t, .6); clock(ctx, 300, 620, 100, t * 2, 1, ACC)
    timer_bar(ctx, 480, 28, 1, RED, 'GOAL NOTICED BY OTHERS')
    timer_bar(ctx, 680, 39, eio(seg(u, d * .1, d * .8)), ACC, 'GOAL KEPT QUIET')

def sc_s07(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, 0, d * .5))
    flag = 1500; line(ctx, flag, YG, flag, YG - 220, 7, WHITE, 1)
    ctx.new_path(); ctx.move_to(flag, YG - 220); ctx.line_to(flag + 110, YG - 185); ctx.line_to(flag, YG - 150); ctx.close_path(); rgba(ctx, ACC, 1); ctx.fill()
    x = lerp(400, 800, p); person(ctx, x, 280, walk_pose(t * 6, 22) if p < 1 else SLUMP, t, 1, GREYF)
    pill(ctx, 'QUIT SOONER', x, 450, eo(seg(u, d * .45, d * .6)), 24, False, RED)
    q = eo(seg(u, d * .6, d * .8)); pill(ctx, 'FELT CLOSER', 1150, 520, q, 24, True, ACC); arrow(ctx, 880, 600, 1380, 600, q, q, ACC, 5, 18)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); xs = [560, 760, 960, 1160, 1360]
    for i, x in enumerate(xs): person(ctx, x, 230, STAND, t + i, .9, GREYF)
    pill(ctx, 'MOST PEOPLE', CX, 520, eo(seg(u, 0, .4)), 26, False, WHITE)
    bubble(ctx, '"IT KEEPS ME ACCOUNTABLE"', CX, 400, eo(seg(u, d * .3, d * .55)), WHITE, 24, 1)

def sc_s09(ctx, u, d, t):
    floor(ctx, t, .7); p = eio(seg(u, .1, d * .8))
    bar(ctx, 560, 480, 900, 54, .2 + .8 * p, WHITE, '', 1); lab(ctx, 'TALKING', 1010, 455, 1, LT, 24)
    bar(ctx, 560, 660, 900, 54, .8 * (1 - p), ACC, '', 1); lab(ctx, 'DOING', 1010, 635, 1, LT, 24)
    you(ctx, 330, t, mix(POINT, SHRUG, p), h=240, light=False)

def sc_s10(ctx, u, d, t):
    p = eo(seg(u, 0, .4)); ctx.save(); punch(ctx, p * .7); rays(ctx, CX, 560, p * .8, t); floor(ctx, t)
    big(ctx, 'GO QUIET.', CX, 620, 220, ACC, p); ctx.restore(); wash(ctx, p * (1 - seg(u, .3, 1)))

def phone_post(ctx, x, y, title, good, q):
    rrect(ctx, x - 150, y - 240, 300, 480, 34); rgba(ctx, WHITE, .9 * q); ctx.set_line_width(6); ctx.stroke()
    lab(ctx, 'NEW POST', x, y - 180, q, WHITE, 18); big(ctx, title, x, y + 20, 62, ACC if good else WHITE, q)
    if good: check(ctx, x, y + 120, q, 34)
    else: cross(ctx, x, y + 10, 110, q)

def sc_s11(ctx, u, d, t):
    floor(ctx, t, .7)
    phone_post(ctx, 640, 600, 'THE PLAN', False, eo(seg(u, 0, d * .4)))
    phone_post(ctx, 1280, 600, 'THE RESULT', True, eo(seg(u, d * .5, d * .8)))

def sc_s12(ctx, u, d, t):
    floor(ctx, t)   # running every morning, alone: the floor rushes past
    sun = eo(seg(u, 0, d)); g = cairo.RadialGradient(1500, 520, 10, 1500, 520, 240); g.add_color_stop_rgba(0, *ACC, .5 * sun); g.add_color_stop_rgba(1, *ACC, 0)
    ctx.arc(1500, 520, 240, 0, 7); ctx.set_source(g); ctx.fill()
    person(ctx, 820, 300, walk_pose(t * 11, 34), t, 1, ACC)
    calendar(ctx, 1500, 380, 150, 150, 'MORNING', f'{int(1 + 29 * eio(seg(u, 0, d)))}', 1, WHITE, ACC, 60)
    pill(ctx, 'TELL NO ONE', 820, 440, eo(seg(u, d * .6, d * .8)), 26, True, ACC)

def sc_s13(ctx, u, d, t):
    floor(ctx, t); you(ctx, 560, t, POINT)
    c = seg(u, d * .2, d * .6); coin(ctx, lerp(640, 1200, eio(c)), 600 - 200 * math.sin(c * math.pi), 34, 1)
    icon(ctx, 'phone', 1260, 680, 2.2, 1, WHITE)
    q = eo(seg(u, d * .6, d * .8)); pill(ctx, 'FIRST SALE · +$1', 1260, 450, q, 28, True, ACC)

def sc_s14(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, d * .2, d * .6))
    spot(ctx, CX, 1); person(ctx, CX, 320, ARMSUP, t, 1, ACC); star(ctx, CX, 420, 40 * q, q)
    for i, x in enumerate((420, 600, 1320, 1500)):
        person(ctx, x, 230, mix(STAND, POINT if x < CX else flip(POINT), q), t + i, 1, GREYF)
    lab(ctx, 'ALREADY DONE', CX, 960, q, ACC, 26)

def sc_s16(ctx, u, d, t):
    floor(ctx, t, .6)
    timer_bar(ctx, 480, 28, 1, RED, 'TALK'); timer_bar(ctx, 680, 39, 1, ACC, 'WORK')
    q = eo(seg(u, d * .5, d * .7)); rrect(ctx, 500, 650, 1140, 110, 20); rgba(ctx, ACC, .9 * q); ctx.set_line_width(5); ctx.stroke()

def sc_s17(ctx, u, d, t):
    floor(ctx, t)
    big(ctx, 'CLOSE YOUR MOUTH.', CX, 520, 120, WHITE, eo(seg(u, 0, .4)))
    q = eo(seg(u, d * .5, d * .7)); rrect(ctx, CX - 200, 640, 400, 230, 14); rgba(ctx, ACC, q); ctx.set_line_width(6); ctx.stroke()
    line(ctx, CX - 260, 890, CX + 260, 890, 10, ACC, q); lab(ctx, 'OPEN YOUR LAPTOP', CX, 940, q, ACC, 24)

def sc_cta(ctx, u, d, t):
    p = eo(seg(u, 0, .4)) * (1 - .6 * seg(u, 1, 2.5))
    ctx.save(); punch(ctx, eo(seg(u, 0, .5)) * .7); rays(ctx, CX, 600, p, t); floor(ctx, t)
    you(ctx, CX, t, ARMSUP); ctx.restore(); wash(ctx, p * (1 - seg(u, .3, 1)))

def sc_end(ctx, u, d, t):
    hook_stage(ctx, 5, t, 1, 1); end_cmd(ctx, 'GET TO WORK.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s05', 's06', 's12'), pops=(('hook', .1), ('s02', .05), ('s02', .3), ('s02', .55), ('s03', .2), ('s03', .35), ('s11', .1), ('s11', .55), ('s13', .6), ('s14', .3)),
                        impacts=(('hook', .4), ('s10', 0.), ('s16', .5), ('s17', .05), ('cta', 0.)))
