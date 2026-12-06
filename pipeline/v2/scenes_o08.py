"""o08 '~200 days left with your parents' (people story, Emma). Script: scripts/overnight/o08.json.
Maths: parents 60 -> ~80, 10 days/yr together = ~200 days (< 7 months). Tim Urban 'The Tail End': ~90%+ of in-person time used by end of high school."""
from stage import *

def parents(ctx, t, x=1250, a=1., col=WHITE, age=.4):
    for i, dx in enumerate((-90, 90)):
        person(ctx, x + dx, 270 - 15 * i, mix(STAND, SLUMP, age), t + i * .8, a, col)

def dots(ctx, n, cols, x0, y0, s, a=1., col=WHITE, r=7, lit=0, litcol=ACC):
    for k in range(int(n)):
        x, y = x0 + (k % cols) * s, y0 + (k // cols) * s
        ctx.new_path(); ctx.arc(x, y, r, 0, 7); rgba(ctx, litcol if k < lit else col, a * (.95 if k < lit else .55)); ctx.fill()

def sc_hook(ctx, u, d, t):
    floor(ctx, t); parents(ctx, t); you(ctx, 600, t, STAND)
    v = lerp(7300, 200, eio(cl((u + .6) / (d + .1))) ** .8)
    big(ctx, f'~{v:,.0f}', CX, 470, 140, ACC); lab(ctx, 'DAYS LEFT TOGETHER', CX, 530, 1)
    over(ctx, 'THE TAIL END')

def sc_s02(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, d * .1, d * .4))
    big(ctx, 'YEARS', CX, 520, 150, WHITE, 1 - .5 * q)
    if q > 0: line(ctx, 760, 470, 760 + 400 * q, 470, 12, RED, 1)
    big(ctx, 'DAYS.', CX, 760, 190, ACC, eo(seg(u, d * .45, d * .7)))

def sc_believe(ctx, u, d, t):
    floor(ctx, t); you(ctx, 520, t, mix(STAND, SHRUG, .5), h=260)
    labs = ('NEXT HOLIDAY', 'NEXT SUMMER', 'WHEN IT CALMS DOWN')
    k = min(2, int(u / (d / 3))); f = (u % (d / 3)) / (d / 3)
    calendar(ctx, 1200, 600, 420, 340, labs[k], '', 1, WHITE)
    big(ctx, ('LATER', 'LATER', 'LATER...')[k], 1200, 700, 90, GREYF, eo(f * 4))

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .5); dots(ctx, 200 * eio(seg(u, 0, d)), 25, 720, 380, 20, 1)
    lab(ctx, 'THE MATH', CX, 340, 1, ACC)

def sc_s05(ctx, u, d, t):
    floor(ctx, t); parents(ctx, t, 1150, age=0)
    person(ctx, 1150, 150, walk_pose(t * 4, 14), t, 1, ACC)
    n = 365 * eio(seg(u, .1, d * .9)); big(ctx, f'{n:,.0f} DAYS', 560, 560, 100, ACC); lab(ctx, 'EVERY YEAR, AS A KID', 560, 620, 1)

def sc_s06(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, 0, d * .4))
    parents(ctx, t, 560, age=.3)
    person(ctx, lerp(760, 1400, p), lerp(160, 290, p), walk_pose(t * 6, 20) if p < 1 else STAND, t, 1, ACC)
    icon(ctx, 'house', 1640, 760, 2.2, eo(seg(u, d * .2, d * .4)), WHITE)
    q = eo(seg(u, d * .6, d * .85)); big(ctx, '10 DAYS / YEAR', 1100, 460, 90, ACC, q)

def sc_s07(ctx, u, d, t):
    floor(ctx, t, .5); n = 200 * eio(seg(u, .2, d * .9))
    dots(ctx, n, 10, 760, 330, 24, 1, WHITE, 8, lit=n)
    lab(ctx, '20 YEARS', 690, 560, 1, WHITE, 20); lab(ctx, '× 10 DAYS', 870, 310, 1, WHITE, 20)
    big(ctx, f'{n:,.0f}', 1350, 600, 160, ACC); lab(ctx, 'DAYS', 1350, 660, 1)

def sc_s08(ctx, u, d, t):
    floor(ctx, t, .6); p = eio(seg(u, .1, d * .6))
    dots(ctx, 200, 10, lerp(760, 560, p), 330, lerp(24, 0, p) + 1, 1 - p, WHITE, 8, lit=200)
    calendar(ctx, 1150, 600, 360, 320, '7 MONTHS', '<', eo(seg(u, d * .4, d * .7)), WHITE, ACC, 160)
    lab(ctx, 'SPREAD OVER THE REST OF THEIR LIFE', 1150, 860, eo(seg(u, d * .6, d * .9)))

def life_bar(ctx, used, a=1.):
    x, y, w, h = 300, 520, 1320, 90
    rrect(ctx, x, y, w, h, 18); rgba(ctx, WHITE, .1 * a); ctx.fill()
    rrect(ctx, x, y, w * .9 * used, h, 18); rgba(ctx, GREYF, .8 * a); ctx.fill()
    rrect(ctx, x + w * .9, y, w * .1, h, 12); rgba(ctx, ACC, .9 * a); ctx.fill()
    lab(ctx, 'ALL YOUR TIME WITH THEM', CX - 150, y - 30, a); lab(ctx, 'BY 18', x + w * .9 * used, y + h + 44, a * used)
    lab(ctx, 'WHAT\'S LEFT', x + w * .95, y - 30, a, ACC, 18)   # Reviewer o08 r2: above the bar, never under BY 18

def sc_s09(ctx, u, d, t):
    floor(ctx, t, .6); u_ = eio(seg(u, d * .2, d * .7)); life_bar(ctx, u_)
    big(ctx, f'{90 * u_:.0f}%', 300 + 1320 * .45 * u_, 400, 80, WHITE, eo(u_ * 3))   # Reviewer o08 r2: 90 px above the label; lab(ctx, 'ALREADY USED · TIM URBAN', CX, 860, eo(seg(u, d * .6, d * .8)))

def sc_imagine(ctx, u, d, t):
    floor(ctx, t); spot(ctx, 700, 1); person(ctx, 700, 300, THINK, t, 1, ACC); icon(ctx, 'phone', 760, 610, .9, 1, ACC)
    for k in range(3):   # ringing waves travelling to mom
        ph = (t * .7 + k / 3) % 1; ctx.new_path(); ctx.arc(780, 600, 60 + ph * 500, -.5, .5); rgba(ctx, ACC, .6 * (1 - ph)); ctx.set_line_width(5); ctx.stroke()
    person(ctx, 1350, 260, mix(SLUMP, ARMSUP, eo(seg(u, d * .5, d * .8))), t, 1, WHITE); lab(ctx, 'MOM', 1350, 960, 1)
    pill(ctx, 'JUST TO TALK', 1050, 420, eo(seg(u, d * .6, d * .8)), 26, True, ACC)

def sc_s12(ctx, u, d, t):
    floor(ctx, t, .5); dots(ctx, 200, 10, 760, 330, 24, 1, WHITE, 8, lit=200)
    q = eo(seg(u, d * .5, d * .8))
    for r in range(20): ctx.new_path(); ctx.arc(760 + 10 * 24, 330 + r * 24, 8 * q, 0, 7); rgba(ctx, ACC, q); ctx.fill()
    lab(ctx, "CAN'T ADD YEARS", 400, 520, eo(seg(u, 0, .4)), RED); lab(ctx, 'CAN ADD DAYS', 1460, 520, q, ACC)

def sc_s13(ctx, u, d, t):
    floor(ctx, t)
    for i in range(11):
        x = 410 + i * 110; on = i == 10; q = eo(seg(u, d * .4, d * .6)) if on else 1
        calendar(ctx, x, 640, 90, 110, '', '', q, ACC if on else WHITE)
    big(ctx, '+10%', CX, 460, 120, ACC, eo(seg(u, d * .5, d * .8))); lab(ctx, '10 DAYS → 11 DAYS', CX, 780, 1)

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, .4, 1.0)) * (1 - .7 * seg(u, 1.3, 2.8))
    ctx.save(); punch(ctx, eo(seg(u, .4, 1.1)) * .6); rays(ctx, CX, 600, p, t); floor(ctx, t)
    parents(ctx, t, CX + 160, age=.3); person(ctx, CX - 200, 290, ARMSUP, t, 1, ACC)
    ctx.restore(); wash(ctx, p * (1 - seg(u, .7, 1.4)))

def sc_end(ctx, u, d, t):
    floor(ctx, t); parents(ctx, t); you(ctx, 600, t, STAND)
    big(ctx, '~200', CX, 470, 140, ACC); lab(ctx, 'DAYS LEFT TOGETHER', CX, 530, 1)
    end_cmd(ctx, 'CALL THEM.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('hook', 's05', 's07'), pops=(('believe', .05), ('believe', .36), ('believe', .69), ('s06', .65), ('imagine', .6), ('s13', .45)),
                        impacts=(('s02', .5), ('s08', .45), ('s09', .7), ('lesson', .2)))
