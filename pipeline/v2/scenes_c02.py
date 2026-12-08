"""c02 'What your hourly pay really is' (money explainer, Ava, mono). Script: scripts/batch-05/c02.json.
Maths (illustrative): $50,000 / 2,080 h = $24.04; +250 h commute +100 h unpaid = 2,430 h -> $20.58; ~20% tax -> $40,000 / 2,430 = $16.46."""
from stage import *

def payslip(ctx, x, y, val, a=1., col=WHITE, cut=0., title='PAYSLIP'):
    if a <= 0: return
    w, h = 520, 330
    ctx.new_path(); ctx.rectangle(x - w / 2, y - h / 2, w, h); rgba(ctx, col, .9 * a); ctx.set_line_width(6); ctx.stroke()
    lab(ctx, title, x, y - h / 2 + 60, a, col, 20)
    for k in range(3): line(ctx, x - w / 2 + 40, y - 40 + k * 34, x + w / 2 - 140 - 60 * (k % 2), y - 40 + k * 34, 5, col, .35 * a)
    big(ctx, val, x, y + h / 2 - 40, 90, ACC, a)
    if cut > 0:   # red tax slice cut off the right edge
        ctx.new_path(); ctx.rectangle(x + w / 2 - w * .2 + 40 * cut, y - h / 2 + 20 * cut, w * .2, h); rgba(ctx, RED, .85 * cut * a); ctx.fill()

def hourglass(ctx, x, y, p, t, a=1.):
    ctx.new_path(); ctx.move_to(x - 130, y - 200); ctx.line_to(x + 130, y - 200); ctx.line_to(x + 14, y); ctx.line_to(x + 130, y + 200); ctx.line_to(x - 130, y + 200); ctx.line_to(x - 14, y); ctx.close_path()
    rgba(ctx, WHITE, .9 * a); ctx.set_line_width(7); ctx.stroke()
    for k in range(4): coin(ctx, x + (k - 1.5) * 50, y - 150 + 70 * p + (k % 2) * 30, 20, a * (1 - p * .7), ACC)
    for k in range(int(3 + 5 * p)): coin(ctx, x + ((k % 4) - 1.5) * 50, y + 170 - (k // 4) * 42, 20, a, ACC)
    q = (t * 1.2) % 1; coin(ctx, x, y + q * 140, 14, a * (1 - q), ACC)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); s = eio(seg(u, d * .3, d * .8))
    payslip(ctx, lerp(CX, 1340, s), 600, '$16.46 / H', .5 * s, GREYF)
    payslip(ctx, lerp(CX, 620, s), 600, '$24.04 / H', 1, WHITE)

def sc_s02(ctx, u, d, t):
    floor(ctx, t); payslip(ctx, 620, 620, '$50,000', 1)
    for i, k in enumerate(('house', 'car', 'phone')):
        q = eo(seg(u, d * (.15 + .2 * i), d * (.15 + .2 * i) + .4)); icon(ctx, k, 1180 + 220 * i, 640, 1.3, q, WHITE); check(ctx, 1180 + 220 * i, 800, eo(seg(u, d * (.3 + .2 * i), d * (.3 + .2 * i) + .3)))
    pill(ctx, "THAT'S FINE", 1400, 400, eo(seg(u, d * .5, d * .75)), 30, True, WHITE)

def sc_s03(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, d * .45, d * .75))
    counter(ctx, tween(u, d, 0, 50000, .05, .45), 700, 650, 170, ACC); lab(ctx, 'A YEAR', 700, 730, 1)
    clock(ctx, 1360, 600, 140, t * .5, q, WHITE); lab(ctx, '40 H / WEEK', 1360, 830, q)

def sc_s04(ctx, u, d, t):
    floor(ctx, t); clock(ctx, 650, 610, 180, t * .3, 1, WHITE)
    big(ctx, f'${tween(u, d, 0, 24.04, .1, .6):.2f}', 1300, 640, 180, ACC); lab(ctx, 'PER HOUR', 1300, 720, 1)
    lab(ctx, '$50,000 ÷ 2,080 H', 1300, 420, eo(seg(u, 0, .4)), WHITE, 20)
    pill(ctx, 'NOT BAD', 1300, 820, eo(seg(u, d * .6, d * .85)), 26, False, WHITE)

def sc_s05(ctx, u, d, t):
    floor(ctx, t); sp = 1 + 6 * eio(seg(u, d * .2, d))
    clock(ctx, CX, 600, 200, t * sp * .3, 1, WHITE); lab(ctx, '5 PM', CX, 340, 1, ACC)
    big(ctx, f'{40 + 6 * eio(seg(u, d * .3, d)):.0f} H', CX + 420, 640, 120, ACC, eo(seg(u, d * .3, d * .6)))

def sc_s06(ctx, u, d, t):
    floor(ctx, t); ph = t * .5
    ctx.new_path(); ctx.save(); ctx.translate(700, 620); ctx.scale(1, .45); ctx.arc(0, 0, 360, 0, 7); ctx.restore(); rgba(ctx, WHITE, .35); ctx.set_line_width(5); ctx.stroke()
    icon(ctx, 'car', 700 + 360 * math.cos(ph), 620 + 162 * math.sin(ph) - 30, 1.2, 1, WHITE)
    icon(ctx, 'building', 340, 610, 1.1, .6, WHITE); icon(ctx, 'house', 1060, 640, 1.1, .6, WHITE)
    big(ctx, f'{tween(u, d, 0, 250, .2, .85):.0f} H', 1450, 620, 160, ACC); lab(ctx, 'A YEAR, COMMUTING', 1450, 700, 1)

def sc_s07(ctx, u, d, t):
    floor(ctx, t)
    phone(ctx, 640, 620, ('Quick one?', 'Can you check', 'Before tmrw'), [seg(u, d * k * .2, d * k * .2 + 1) for k in range(3)], 1, WHITE)
    lab(ctx, '10:47 PM', 640, 270, 1, WHITE)
    big(ctx, f'+{tween(u, d, 0, 100, .3, .85):.0f} H', 1350, 640, 160, ACC); lab(ctx, 'UNPAID, A YEAR', 1350, 720, 1)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); s = eio(seg(u, .1, d * .7))
    big(ctx, f'${lerp(24.04, 20.58, s):.2f}', CX, lerp(520, 680, s), 200, ACC)
    lab(ctx, '2,080 H → 2,430 H', CX, 380, 1)

def sc_s09(ctx, u, d, t):
    floor(ctx, t); c = eio(seg(u, d * .3, d * .8))
    payslip(ctx, 760, 600, '$50,000', 1, WHITE, c)
    big(ctx, '-20%', 1400, 620, 160, RED, c); lab(ctx, 'TAX', 1400, 700, c, RED)

def sc_s10(ctx, u, d, t):
    floor(ctx, t); q = eo(seg(u, .1, d * .5))
    big(ctx, '$24', 560, 640, 150, GREYF, 1); cross(ctx, 560, 580, 90, eo(seg(u, d * .2, d * .5)))
    big(ctx, f'${tween(u, d, 20.58, 16.46, .1, .6):.2f}', 1260, 680, 230, WHITE, q); lab(ctx, 'YOUR REAL PAY / HOUR', 1260, 780, q)

def tag(ctx, x, y, s, a=1., col=WHITE):
    if a <= 0: return
    ctx.new_path(); ctx.move_to(x - 200, y - 90); ctx.line_to(x + 140, y - 90); ctx.line_to(x + 220, y); ctx.line_to(x + 140, y + 90); ctx.line_to(x - 200, y + 90); ctx.close_path()
    rgba(ctx, col, a); ctx.set_line_width(7); ctx.stroke(); ctx.new_path(); ctx.arc(x + 130, y, 14, 0, 7); ctx.stroke()
    big(ctx, s, x - 40, y + 40, 110, col, a)

def sc_s12(ctx, u, d, t):
    floor(ctx, t)
    tag(ctx, 520, 620, '$160', eo(seg(u, 0, .4)))
    big(ctx, '÷ $16', 1000, 660, 120, ACC, eo(seg(u, d * .35, d * .55)))
    big(ctx, '= HOURS', 1450, 660, 120, WHITE, eo(seg(u, d * .6, d * .8)))

def sc_s13(ctx, u, d, t):
    floor(ctx, t); b = .06 * math.sin(t * 1.5) * (1 - eo(seg(u, d * .5, d)))
    line(ctx, CX, 860, CX, 470, 8, WHITE, .7)
    ctx.save(); ctx.translate(CX, 470); ctx.rotate(b); ctx.translate(-CX, -470)
    line(ctx, CX - 520, 470, CX + 520, 470, 8, WHITE, .9)
    icon(ctx, 'card', CX - 480, 560, 1.4, 1, WHITE); lab(ctx, '$160 SHOES', CX - 480, 680, 1)
    n = int(10 * eio(seg(u, .1, d * .6)))
    for k in range(n): clock(ctx, CX + 300 + (k % 5) * 70, 530 + (k // 5) * 70, 30, t * .4 + k, 1, ACC)
    ctx.restore()
    big(ctx, f'{n} HOURS', CX + 440, 380, 90, ACC, eo(seg(u, d * .6, d * .8)))

def sc_s14(ctx, u, d, t):
    floor(ctx, t)
    for sg in (-1, 1): line(ctx, CX, 860, CX + sg * 520, 520, 8, WHITE, .5)
    lab(ctx, 'BUY', CX - 560, 480, eo(seg(u, d * .2, d * .5))); lab(ctx, 'KEEP THE HOURS', CX + 560, 480, eo(seg(u, d * .3, d * .6)))
    you(ctx, CX, t, THINK if u < d * .6 else POINT, h=260)

def sc_end(ctx, u, d, t):
    floor(ctx, t); hourglass(ctx, CX, 540, eo(seg(u, 0, d)), t)
    end_cmd(ctx, 'SPEND HOURS ON PURPOSE.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s03', 's04', 's06', 's07', 's10'), pops=(('s02', .15), ('s02', .35), ('s02', .55), ('s12', .35), ('s12', .6)),
                        impacts=(('s09', .4), ('s10', .2), ('s13', .5)))
