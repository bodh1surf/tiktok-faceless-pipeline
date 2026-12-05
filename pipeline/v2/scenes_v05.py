"""Scenes for v05: 'Why billionaires borrow' (vertical 9:16, recurring character Max).
Max = gold stick figure with a small crown, reused in every video of this series.
"""
from engine import *

def max_fig(ctx, x, yg, h, pose, a=1.):
    hy = figure(ctx, x, yg, h, pose, a, GOLD)
    # tiny crown above the head
    hx = x + math.sin(math.radians(pose['lean'])) * .30 * h
    top = hy - .30 * h - .17 * h - .085 * h * 2 - 14
    ctx.new_path(); rgba(ctx, GOLD, a)
    ctx.move_to(hx - 26, top); ctx.line_to(hx - 26, top - 26); ctx.line_to(hx - 13, top - 12); ctx.line_to(hx, top - 30)
    ctx.line_to(hx + 13, top - 12); ctx.line_to(hx + 26, top - 26); ctx.line_to(hx + 26, top); ctx.close_path(); ctx.fill()

def stock_box(ctx, x, y, w, h, val, a=1., col=GOLD):
    ctx.new_path(); rrect(ctx, x - w / 2, y - h / 2, w, h, 22); rgba(ctx, col, a); ctx.set_line_width(6); ctx.stroke()
    text_c(ctx, 'STOCK', x, y - h / 2 + 46, 26, col, .7 * a, 'Inter SemiBold', 6)
    text_c(ctx, val, x, y + 30, 72, col, a)

def bank(ctx, x, y, s, a=1.):
    ctx.new_path(); rgba(ctx, WHITE, a); ctx.set_line_width(6)
    ctx.move_to(x - s, y - s * .55); ctx.line_to(x, y - s); ctx.line_to(x + s, y - s * .55); ctx.close_path(); ctx.stroke()
    for k in range(4): line(ctx, x - s * .75 + k * s * .5, y - s * .45, x - s * .75 + k * s * .5, y + s * .3, 7, WHITE, a)
    line(ctx, x - s, y + s * .4, x + s, y + s * .4, 8, WHITE, a); text_c(ctx, 'BANK', x, y + s * .75, 26, WHITE, .7 * a, 'Inter ExtraBold', 6)

def sc_hook(ctx, u, d, t):
    ground(ctx)
    stock_box(ctx, CX, 860, 520, 240, '$100M')
    q = (u * .9) % 1
    for k in range(3):
        qq = (q + k / 3) % 1
        coin(ctx, lerp(CX + 160, CX - 160, qq), lerp(1060, 1180, qq) - 60 * math.sin(qq * math.pi), 30, 1 - abs(qq - .5) * 1.6)
    max_fig(ctx, CX, YG, 260, breathe(STAND, t))
    text_c(ctx, '?', CX + 260, 1150, 120, WHITE, .5 + .3 * math.sin(t * 4))

def sc_broke(ctx, u, d, t):
    ground(ctx); max_fig(ctx, CX - 160, YG, 300, breathe(SHRUG, t))
    pill(ctx, 'BROKE?', CX + 200, 980, eo(seg(u, .1, .4)), 34, False)
    cross(ctx, CX + 200, 980, 110, seg(u, .5, 1.1))

def sc_trick(ctx, u, d, t):
    ground(ctx); spotlight(ctx, CX, eo(seg(u, d * .4, d * .7)), col=GOLD, top=600)
    max_fig(ctx, CX, YG, 360, breathe(ARMSUP if u > d * .5 else STAND, t))
    pill(ctx, 'MEET MAX', CX, 860, eo(seg(u, d * .5, d * .7)), 34, True, GOLD)

def sc_owns(ctx, u, d, t):
    ground(ctx)
    v = 100e6 * eo(seg(u, 0, d * .8))
    stock_box(ctx, CX, 820, 640, 260, f'${v / 1e6:,.0f}M')
    max_fig(ctx, CX, YG, 260, breathe(POINT, t))

def sc_sell(ctx, u, d, t):
    ground(ctx)
    stock_box(ctx, CX, 780, 560, 230, '$100M')
    q = eo(seg(u, .6, d * .8))
    text_c(ctx, f'-${20 * q:,.0f}M TAX', CX, 980, 64, RED, q)
    text_c(ctx, '(20% ON THE GAINS)', CX, 1040, 26, WHITE, .5 * q, 'Inter SemiBold', 4)
    max_fig(ctx, CX, YG, 220, breathe(SLUMP if q > .5 else STAND, t))

def sc_dont(ctx, u, d, t):
    ground(ctx)
    stock_box(ctx, CX, 820, 560, 230, '$100M')
    pill(ctx, 'SELL', CX, 1040, 1, 34, False, RED); cross(ctx, CX, 1040, 80, seg(u, .1, .6))
    max_fig(ctx, CX - 300, YG, 240, breathe(STAND, t))

def sc_loan(ctx, u, d, t):
    ground(ctx)
    stock_box(ctx, CX - 230, 760, 380, 200, '$100M')
    bank(ctx, CX + 250, 800, 130)
    arrow(ctx, CX - 20, 760, CX + 90, 760, eo(seg(u, .2, .7)), 1, WHITE, 6)
    q = eio(seg(u, .8, d))
    pill(ctx, '+$10M LOAN', lerp(CX + 250, CX, q), lerp(960, 930, q), eo(seg(u, .7, 1.0)), 34, True, GOLD)
    max_fig(ctx, CX, YG, 220, breathe(POINT, t))

def sc_notincome(ctx, u, d, t):
    ground(ctx)
    for k, (lab, x, ok) in enumerate((('INCOME', CX - 220, False), ('LOAN', CX + 220, True))):
        q = eo(seg(u, k * .5, k * .5 + .35))
        rrect(ctx, x - 170, 640, 340, 300, 24); rgba(ctx, WHITE if not ok else GOLD, q); ctx.set_line_width(6); ctx.stroke()
        text_c(ctx, lab, x, 720, 40, WHITE if not ok else GOLD, q)
        text_c(ctx, 'TAXED' if not ok else '0% TAX', x, 860, 52, RED if not ok else GOLD, q)
    max_fig(ctx, CX, YG, 220, breathe(STAND, t))

def sc_grow(ctx, u, d, t):
    ground(ctx); p = eio(seg(u, 0, d))
    ox, oy, gw, gh = 160, 1180, 760, 520
    line(ctx, ox, oy, ox + gw, oy, 4, WHITE, .5); line(ctx, ox, oy, ox, oy - gh, 4, WHITE, .5)
    ctx.new_path(); ctx.set_line_width(8); rgba(ctx, GOLD, 1); ctx.move_to(ox, oy - 120)
    for i in range(1, int(60 * p) + 1):
        x = i / 60; ctx.line_to(ox + gw * x, oy - 120 - (gh - 140) * (math.exp(2 * x) - 1) / (math.exp(2) - 1) - 8 * math.sin(x * 40))
    ctx.stroke()
    text_c(ctx, f'${100 + 40 * p:,.0f}M', CX, 700, 80, GOLD, 1)
    max_fig(ctx, CX + 280, YG, 170, walk_pose(t * 6, 18))
    for k in range(3):
        qq = (u * .8 + k / 3) % 1; coin(ctx, CX + 200 - 260 * qq, YG - 40 - 200 * math.sin(qq * math.pi), 22, 1 - qq)

def sc_again(ctx, u, d, t):
    ground(ctx); cx, cy, r = CX, 860, 250
    ctx.new_path(); ctx.set_line_width(5); ctx.set_dash([16, 14]); rgba(ctx, WHITE, .5); ctx.arc(cx, cy, r, 0, 7); ctx.stroke(); ctx.set_dash([])
    labs = ('BORROW', 'SPEND', 'BORROW AGAIN')
    for k, lab in enumerate(labs):
        an = -math.pi / 2 + k * 2 * math.pi / 3; pill(ctx, lab, cx + math.cos(an) * r, cy + math.sin(an) * r, 1, 28, k != 1, GOLD)
    an = t * 2; coin(ctx, cx + math.cos(an) * r, cy + math.sin(an) * r, 26)
    max_fig(ctx, CX, YG, 200, breathe(STAND, t))

def sc_bbd(ctx, u, d, t):
    ground(ctx)
    for k, lab in enumerate(('BUY', 'BORROW', 'DIE')):
        q = eo(seg(u, k * d * .28, k * d * .28 + .3))
        text_c(ctx, lab, CX, 720 + k * 150, 120, GOLD if k < 2 else WHITE, q)

def sc_rich(ctx, u, d, t):
    ground(ctx); spotlight(ctx, CX, 1, col=GOLD, top=500, spread=260)
    stock_box(ctx, CX, 740, 520, 230, '$140M')
    max_fig(ctx, CX, YG, 300, breathe(ARMSUP, t))

def sc_end(ctx, u, d, t):
    fa = eo(u / .3)
    max_fig(ctx, CX, YG, 300, ARMSUP if (u % 1.2) < .6 else STAND, fa); ground(ctx, fa)
    q = 1 + .06 * math.sin(u * 6)
    ctx.save(); ctx.translate(CX, 760); ctx.scale(q, q); pill(ctx, 'FOLLOW MAX', 0, 0, fa, 52, True, GOLD); ctx.restore()
    text_c(ctx, 'FOR MORE MONEY TRICKS', CX, 870, 34, WHITE, .7 * fa, 'Inter SemiBold', 6)
