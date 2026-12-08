"""c01 'Still paying for Christmas' (money explainer, Ava, red theme). Script: scripts/batch-05/c01.json.
Maths (illustrative): $1,200 at 24% APR (2%/mo), $50/mo -> ~33 months, ~$1,650 total; minimum (~3%) -> ~$2,000. Cleared by end of Jan -> ~$0 interest."""
from stage import *

def gift(ctx, x, y, s=1., a=1., col=WHITE, lid=0.):
    if a <= 0: return
    w = 150 * s; ctx.new_path(); ctx.rectangle(x - w / 2, y - w * .75, w, w * .75); rgba(ctx, col, a); ctx.set_line_width(6 * s); ctx.stroke()
    ly = y - w * .75 - 26 * s - 40 * s * lid
    ctx.new_path(); ctx.rectangle(x - w * .56, ly, w * 1.12, 26 * s); ctx.stroke()
    line(ctx, x, y, x, y - w * .75, 6 * s, col, a); line(ctx, x, ly, x, ly + 26 * s, 6 * s, col, a)
    for sg in (-1, 1):
        ctx.new_path(); ctx.arc(x + sg * 22 * s, ly - 14 * s, 16 * s, 0, 7); rgba(ctx, col, a); ctx.stroke()

def tree(ctx, x, y, h=420, a=1., col=ACC, t=0.):
    if a <= 0: return
    for k in range(3):
        w = h * (.26 + .13 * k); top = y - h + k * h * .24
        ctx.new_path(); ctx.move_to(x, top); ctx.line_to(x - w, top + h * .38); ctx.line_to(x + w, top + h * .38); ctx.close_path()
        rgba(ctx, col, a); ctx.set_line_width(6); ctx.stroke()
    line(ctx, x, y - h * .14, x, y, 14, col, a); star(ctx, x, y - h - 10, 26, a, WHITE)
    for k in range(7):   # twinkling lights
        lx = x + math.sin(k * 2.1) * h * .3 * (k / 7 + .3); ly = y - h * .2 - k * h * .1
        glow_dot(ctx, lx, ly, 7, WHITE, a * (.5 + .5 * math.sin(t * 3 + k)))

def card(ctx, x, y, s=1., a=1., col=WHITE):
    icon(ctx, 'card', x, y, s, a, col)

def receipt(ctx, x0, y, p, a=1., col=WHITE):
    """receipt strip unrolling to the right over two calendar years."""
    w = 1300 * p
    if w < 2: return
    ctx.new_path(); ctx.rectangle(x0, y - 40, w, 80); rgba(ctx, col, .12 * a); ctx.fill()
    for k in range(int(w / 40)):
        line(ctx, x0 + 20 + k * 40, y - 10, x0 + 40 + k * 40, y - 10, 4, col, .5 * a)
    for i, (yr, fx) in enumerate((('2027', .45), ('2028', .9))):
        if p > fx: lab(ctx, yr, x0 + 1300 * fx, y + 90, eo(seg(p, fx, fx + .1)) * a, ACC)

def bucket(ctx, x, y, fill, a=1., col=WHITE, fcol=ACC):
    jar(ctx, x, y, 300, 320, fill, a, col, fcol)

DEBT = [1200]
for _ in range(40):
    DEBT.append(max(0, DEBT[-1] * 1.02 - 50))

def sc_hook(ctx, u, d, t):
    floor(ctx, t); gift(ctx, 430, 760, 1.4, 1, WHITE, .3 + .2 * math.sin(t * 2))
    receipt(ctx, 520, 620, eio(seg(u, .1, d * .9)))
    big(ctx, '2 CHRISTMASES LATER', 1170, 470, 80, ACC, eo(seg(u, d * .55, d * .85)))

def sc_s02(ctx, u, d, t):
    floor(ctx, t); tree(ctx, CX, 860, 440, 1, ACC, t)
    crowd(ctx, [520, 680, 1240, 1400], t, 1, 220)
    for i, x in enumerate((600, 1320)): gift(ctx, x, 870, .7, eo(seg(u, .2 + .3 * i, .6 + .3 * i)), WHITE, eo(seg(u, d * .5, d * .8)))
    pill(ctx, "THAT'S FINE", CX, 330, eo(seg(u, d * .3, d * .55)), 30, True, WHITE)

def sc_s03(ctx, u, d, t):
    floor(ctx, t)
    for i, l in enumerate(('PRESENTS', 'DINNER', 'DRINKS')):
        x = 520 + 440 * i; q = eo(seg(u, d * (.08 + .25 * i), d * (.08 + .25 * i) + .45))
        panel(ctx, x, 620, 360, 300, l, ('$600', '$350', '$250')[i], q, ACC if q > .9 and i == 2 else WHITE, ACC)

def sc_s04(ctx, u, d, t):
    floor(ctx, t); sw = eio(seg(u, .1, d * .4))
    card(ctx, lerp(300, 620, sw), 640, 3.0, 1, ACC); line(ctx, 470, 560, 470, 720, 6, WHITE, .4)
    counter(ctx, tween(u, d, 0, 1200, .1, .45), 620, 470, 130, WHITE)
    q = eo(seg(u, d * .5, d * .8)); calendar(ctx, 1320, 650, 380, 340, 'DEC' if q < .5 else 'JAN', '' if q < .5 else 'LATER', 1, WHITE, ACC, 110)

def sc_s05(ctx, u, d, t):
    floor(ctx, t); n = eio(seg(u, .1, d)) * 6
    bucket(ctx, 1150, 470, .9, 1, WHITE, ACC); lab(ctx, '$1,200 OWED', 1150, 860, 1, ACC)
    for k in range(int(n) + 1):
        f = n - k
        if f <= 0: continue
        yy = lerp(260, 700, eio(cl(f))); coin(ctx, 1150, yy, 30, 1 - eo(seg(f, .9, 1)), WHITE)
    you(ctx, 560, t, POINT); pill(ctx, '$50 / MONTH', 560, 400, eo(seg(u, d * .2, d * .45)), 28, True, WHITE)

def sc_s06(ctx, u, d, t):
    floor(ctx, t); g = eo(seg(u, .1, d * .7))
    big(ctx, '24%', 1480, 760, 160 + 160 * g, ACC, .3 + .6 * g)
    bucket(ctx, 1000, 470, .9, 1, WHITE, ACC); counter(ctx, 1200 * (1 + .24 * g), 480, 600, 110, WHITE)
    lab(ctx, '+24% A YEAR', 480, 680, eo(seg(u, d * .3, d * .6)), ACC)

def timeline(ctx, months, p, y=600, a=1., col=ACC, lab_end=None, x0=260, x1=1660, scale=56):
    line(ctx, x0, y, x1, y, 4, WHITE, .35 * a)
    for yr in range(5):
        x = x0 + (x1 - x0) * yr * 12 / scale; line(ctx, x, y - 20, x, y + 20, 4, WHITE, .5 * a)
        lab(ctx, str(2027 + yr) if yr else 'DEC 26', x, y + 70, a * .8, WHITE, 18)
    xe = x0 + (x1 - x0) * months / scale * p; line(ctx, x0, y, xe, y, 16, col, a)
    if p > .98 and lab_end: big(ctx, lab_end, xe, y - 50, 70, col, a)

def sc_s07(ctx, u, d, t):
    floor(ctx, t, .6); p = eio(seg(u, .1, d * .85))
    timeline(ctx, 33, p, 620, 1, ACC, 'SEP 2029')
    m = int(33 * p); big(ctx, f'{m} MONTHS', CX, 420, 110, WHITE)

def sc_s08(ctx, u, d, t):
    floor(ctx, t, .6); v = tween(u, d, 1200, 1650, .1, .7)
    counter(ctx, v, CX, 500, 170, WHITE)
    ext = eo(seg(u, d * .5, d * .8)); bar(ctx, 360, 640, 1200, 60, 1200 / 1650 * eo(seg(u, 0, .4)), WHITE, 'CHRISTMAS', 1)
    if ext > 0: rrect(ctx, 360 + 1200 * 1200 / 1650 - 30, 640, 1200 * 450 / 1650 * ext + 30, 60, 30); rgba(ctx, ACC, ext); ctx.fill()
    lab(ctx, '+$450 INTEREST', 1380, 790, ext, ACC)

def sc_s09(ctx, u, d, t):
    floor(ctx, t, .6)
    bar(ctx, 360, 470, 1000, 60, 1650 / 2000 * .9, WHITE, '$50 A MONTH', .6, '$1,650')
    bar(ctx, 360, 660, 1000, 60, .9 * eio(seg(u, .1, d * .7)), ACC, 'MINIMUM ONLY', 1, '~$2,000' if u > d * .6 else None)
    lab(ctx, '~4.5 YEARS', 860, 820, eo(seg(u, d * .6, d * .85)), ACC)

def sc_s11(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, .1, d * .5))
    ctx.save(); ctx.translate(CX, 640); ctx.rotate(-.12 + .04 * math.sin(t)); ctx.translate(-CX, -640)
    ctx.new_path(); ctx.move_to(CX - 260, 520); ctx.line_to(CX + 200, 520); ctx.line_to(CX + 300, 640); ctx.line_to(CX + 200, 760); ctx.line_to(CX - 260, 760); ctx.close_path()
    rgba(ctx, WHITE, q); ctx.set_line_width(7); ctx.stroke(); big(ctx, '$400', CX - 30, 685, 130, ACC, q); ctx.restore()
    lk = eo(seg(u, d * .5, d * .8)); icon(ctx, 'bank', 1500, 660, 1.8, lk, WHITE); lab(ctx, 'LOCKED IN', 1500, 840, lk)
    you(ctx, 420, t, POINT, h=260)

def sc_s12(ctx, u, d, t):
    floor(ctx, t); e = eio(seg(u, .1, d * .6))
    bucket(ctx, 600, 470, .9 * (1 - e), 1, WHITE, ACC); lab(ctx, 'BY 31 JAN', 600, 860, 1)
    q = eo(seg(u, d * .55, d * .8)); counter(ctx, 0, 1300, 640, 200, ACC, q); lab(ctx, 'INTEREST', 1300, 720, q)

def sc_s13(ctx, u, d, t):
    floor(ctx, t)
    for i, l in enumerate(('A DAY OUT', 'A LETTER', 'A PROMISE')):
        x = 520 + 440 * i; q = eo(seg(u, d * (.3 + .2 * i), d * (.3 + .2 * i) + .5))
        clock(ctx, x, 560, 90, t * .3 + i, q, ACC); lab(ctx, l, x, 740, q, ACC if i == 2 else WHITE)
    card(ctx, CX, 860, 1.4, 1 - eo(seg(u, 0, d * .3)), WHITE)

def sc_s14(ctx, u, d, t):
    floor(ctx, t)
    for i in range(5):
        x = 400 + 280 * i; f = eo(seg(u, d * (.1 + .15 * i), d * (.1 + .15 * i) + .5))
        gift(ctx, x, 780, .9, 1 - .8 * f, mix_col(ACC, GREYF, f))
    lab(ctx, '3 YEARS LATER', CX, 400, eo(seg(u, 0, .5)))

def sc_end(ctx, u, d, t):
    floor(ctx, t); tree(ctx, CX, 860, 420, 1, ACC, t); crowd(ctx, [560, 720, 1200, 1360], t, 1, 220)
    receipt(ctx, 330, 320, 1 - eo(seg(u, 0, d * .5)), 1, GREYF)
    end_cmd(ctx, 'YOUR TIME, NOT YOUR DEBT.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s04', 's07', 's08'), pops=(('s03', .1), ('s03', .35), ('s03', .6), ('s13', .3), ('s13', .5), ('s13', .7)),
                        impacts=(('s06', .3), ('s09', .6), ('s12', .6)))
