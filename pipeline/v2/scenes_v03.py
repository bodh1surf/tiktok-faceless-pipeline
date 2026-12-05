"""Scenes for v03: 'Your year' (short hype video)."""
from engine import *

def bubble(ctx, x, y, s, a=1., col=WHITE):
    if a <= 0: return
    font(ctx, 30); e = ctx.text_extents(s); w, h = e.x_advance + 60, 76
    rrect(ctx, x - w / 2, y - h / 2, w, h, 24); rgba(ctx, col, a); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(x - 30, y + h / 2); ctx.line_to(x - 60, y + h / 2 + 34); ctx.line_to(x, y + h / 2); ctx.stroke()
    ctx.move_to(x - e.x_advance / 2, y + 11); ctx.show_text(s); ctx.new_path()

def icon(ctx, k, x, y, a=1., col=WHITE):
    ctx.save(); ctx.translate(x, y); ctx.set_line_width(6); rgba(ctx, col, a); ctx.new_path()
    if k == 0:  # dumbbell
        line(ctx, -50, 0, 50, 0, 8, col, a)
        for sx in (-1, 1):
            rrect(ctx, sx * 52 - 7, -40, 14, 80, 4); rgba(ctx, col, a); ctx.stroke(); rrect(ctx, sx * 72 - 6, -26, 12, 52, 4); ctx.stroke()
    elif k == 1:
        coin(ctx, 0, 0, 55, a, col)
    else:  # book
        for sgn in (-1, 1):
            ctx.move_to(0, -48); ctx.curve_to(sgn * 25, -60, sgn * 55, -60, sgn * 72, -48); ctx.line_to(sgn * 72, 48); ctx.curve_to(sgn * 55, 36, sgn * 25, 36, 0, 48); ctx.close_path(); ctx.stroke()
    ctx.restore()

def checkbox(ctx, x, y, a=1., col=WHITE):
    rrect(ctx, x - 24, y - 24, 48, 48, 8); rgba(ctx, col, a); ctx.set_line_width(5); ctx.stroke()

ICX = (1060, 1300, 1540); LAB = ('GYM', 'BUSINESS', 'BOOK')

def sc_hook(ctx, u, d, t):
    ground(ctx)
    days = max(26, 31 - int((u + .6) * 4))
    calendar(ctx, 1240, 520, 360, 380, 'DAYS LEFT', str(days), 1, WHITE, GOLD)
    text_c(ctx, '2026', 1240, 790, 30, WHITE, .5, 'Inter SemiBold', 10)
    pages = (u * 4) % 1
    if days > 26:
        ctx.save(); ctx.translate(1240 + 260 * pages, 520 - 120 * pages); ctx.rotate(pages * .9)
        rrect(ctx, -180, -150, 360, 300, 20); rgba(ctx, WHITE, .5 * (1 - pages)); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
    figure(ctx, 600, YG, 300, breathe(SLUMP, t))

def sc_said(ctx, u, d, t):
    ground(ctx)
    figure(ctx, 600, YG, 300, breathe(ARMSUP if u < d * .6 else STAND, t))
    bubble(ctx, 780, 470, '"THIS IS MY YEAR"', eo(seg(u, .1, .4)))
    calendar(ctx, 1320, 560, 300, 320, 'JANUARY', '1', eo(seg(u, .2, .6)), WHITE, WHITE)

def items(ctx, u, d, t, done=False):
    ground(ctx)
    figure(ctx, 560, YG, 300, breathe(STAND if not done else SHRUG, t))
    for k, x in enumerate(ICX):
        q = 1. if done else eo(seg(u, d * k * .3, d * k * .3 + .35))
        icon(ctx, k, x, 470, q); text_c(ctx, LAB[k], x, 590, 26, WHITE, .7 * q, 'Inter ExtraBold', 4)
        checkbox(ctx, x, 680, q)

def sc_list(ctx, u, d, t): items(ctx, u, d, t)

def sc_count(ctx, u, d, t):
    items(ctx, u, d, t, done=True)
    q = eo(seg(u, d * .45, d * .6)); s = lerp(1.6, 1, q)
    if q > 0:
        ctx.save(); ctx.translate(1300, 820); ctx.scale(s, s); text_c(ctx, '0 / 3', 0, 0, 90, RED, q); ctx.restore()

def sc_honest(ctx, u, d, t):
    ground(ctx, .5); spotlight(ctx, CX, 1, spread=180)
    figure(ctx, CX, YG, 300, breathe(SLUMP, t))

def sc_monday(ctx, u, d, t):
    ground(ctx)
    for x, top, big, t0 in ((760, 'JANUARY', '1', 0), (1160, 'MONDAY', 'M', d * .5)):
        q = eo(seg(u, t0, t0 + .3))
        calendar(ctx, x, 540, 300, 320, top, big, q)
        if u > t0 + .35: cross(ctx, x, 560, 130, seg(u, t0 + .35, t0 + .75))

def sc_up(ctx, u, d, t):
    ground(ctx); p = eio(seg(u, .3, 1.0))
    figure(ctx, CX, YG, 330, mix(SLUMP, ARMSUP, p))
    b = eo(seg(u, .8, 1.3)) * (1 - seg(u, 1.3, d))
    if b > 0:
        glow_dot(ctx, CX, 560, 700 * b, GOLD, 1)
        for k in range(16):
            an = k * math.pi / 8 + t * .3; r0, r1 = 260, 260 + 200 * b
            line(ctx, CX + math.cos(an) * r0, 560 + math.sin(an) * r0, CX + math.cos(an) * r1, 560 + math.sin(an) * r1, 5, GOLD, b)
    spotlight(ctx, CX, p, col=GOLD)

def sc_loop(ctx, u, d, t):
    ground(ctx)
    flipq = seg(u, d * .25, d * .5)
    yr = '2027' if flipq < .5 else '2028'
    ctx.save(); ctx.translate(1300, 540); ctx.scale(1, abs(math.cos(flipq * math.pi)) if 0 < flipq < 1 else 1)
    calendar(ctx, 0, 0, 340, 340, 'DECEMBER', yr, 1, WHITE, GOLD, 100); ctx.restore()
    figure(ctx, 600, YG, 300, breathe(ARMSUP if u > d * .55 else STAND, t))
    bubble(ctx, 780, 470, '"THIS IS MY YEAR"', eo(seg(u, d * .55, d * .7)))
    ctx.new_path(); ctx.set_line_width(5); rgba(ctx, WHITE, .5); ctx.arc(1300, 540, 270, -2.6 + t, -2.6 + t + 4.5); ctx.stroke()

def sc_end(ctx, u, d, t):
    fa = eo(u / .3)
    text_c(ctx, 'FOLLOW IF YOU\'RE', CX, 470, 70, WHITE, fa)
    text_c(ctx, 'STARTING TODAY', CX, 555, 70, GOLD, fa)
    ground(ctx, fa); figure(ctx, CX, YG, 200, ARMSUP if (u % 1.2) < .6 else STAND, fa)
