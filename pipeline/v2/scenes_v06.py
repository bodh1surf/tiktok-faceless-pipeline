"""Scenes for v06: 'One percent' (same start, who wins? comparison with real numbers)."""
from engine import *

AX, BX = 640, 1280   # left = better (gold), right = worse (grey)
def better(day): return 1.01 ** day
def worse(day): return .99 ** day

def pair(ctx, day, t, show_vals=True, a=1.):
    ground(ctx)
    hb = 140 * min(better(day), 3.2); hw = 140 * worse(day)
    figure(ctx, AX, YG, 120 + hb * .8, breathe(STAND, t), a, GOLD)
    figure(ctx, BX, YG, max(40, 120 + hw * .8 - 50 * (1 - worse(day))), breathe(mix(STAND, SLUMP, 1 - worse(day)), t), a * lerp(.35, 1, worse(day)), WHITE)
    if show_vals:
        text_c(ctx, f'{better(day):.2f}×', AX, 400, 70, GOLD, a)
        text_c(ctx, f'{worse(day):.2f}×', BX, 400, 70, WHITE, a * .8)
        text_c(ctx, '1% BETTER', AX, YG + 52, 24, GOLD, .7 * a, 'Inter ExtraBold', 4)
        text_c(ctx, '1% WORSE', BX, YG + 52, 24, WHITE, .5 * a, 'Inter ExtraBold', 4)

def sc_hook(ctx, u, d, t):
    pair(ctx, 0, t, False)
    pill(ctx, 'DAY 1', CX, 420, 1, 30, False)
    text_c(ctx, 'VS', CX, YG - 140, 60, WHITE, .5 + .2 * math.sin(t * 4))

def sc_rules(ctx, u, d, t):
    pair(ctx, 0, t, False); pill(ctx, '+1% / DAY', AX, 420, eo(seg(u, .2, .5)), 30, True, GOLD)
    arrow(ctx, AX + 140, YG - 100, AX + 140, YG - 300, eo(seg(u, .3, .9)), 1, GOLD, 6)

def sc_rules2(ctx, u, d, t):
    pair(ctx, 0, t, False); pill(ctx, '+1% / DAY', AX, 420, 1, 30, True, GOLD)
    pill(ctx, '-1% / DAY', BX, 420, eo(seg(u, .1, .4)), 30, False)
    arrow(ctx, BX + 140, YG - 300, BX + 140, YG - 100, eo(seg(u, .2, .8)), 1, WHITE, 6)

def sc_tiny(ctx, u, d, t):
    ground(ctx)
    text_c(ctx, '1.00', CX - 200, 560, 110, WHITE, 1); text_c(ctx, '→', CX, 550, 90, WHITE, .5); text_c(ctx, '1.01', CX + 200, 560, 110, GOLD, 1)
    figure(ctx, CX, YG, 200, breathe(SHRUG, t))

def grow(ctx, u, d, t, d0, d1):
    day = lerp(d0, d1, eio(seg(u, 0, d * .85)))
    pair(ctx, day, t); text_c(ctx, f'DAY {int(round(day))}', CX, 320, 34, WHITE, .6, 'Inter SemiBold', 6)

def sc_day30(ctx, u, d, t): grow(ctx, u, d, t, 1, 30)
def sc_day100(ctx, u, d, t): grow(ctx, u, d, t, 30, 100)
def sc_day100b(ctx, u, d, t):
    pair(ctx, 100, t); text_c(ctx, 'DAY 100', CX, 320, 34, WHITE, .6, 'Inter SemiBold', 6)
    text_c(ctx, '-63%', BX, 520, 64, RED, eo(seg(u, .2, .5)))

def sc_day365(ctx, u, d, t):
    pair(ctx, 100, t, True, 1 - eo(seg(u, 0, d)))
    calendar(ctx, CX, 560, 300, 320, 'DAY', '365', eo(seg(u, .1, .5)), WHITE, GOLD, 110)

def sc_result(ctx, u, d, t):
    ground(ctx); p = eo(seg(u, 0, d * .8)); v = lerp(1, 37.78, p)
    rrect(ctx, AX - 110, YG - 420 * p, 220, 420 * p, 14); rgba(ctx, GOLD, .9); ctx.fill()
    text_c(ctx, f'{v:.1f}×', AX, YG - 420 * p - 40, 90, GOLD, 1)
    rrect(ctx, BX - 110, YG - 11, 220, 11, 4); rgba(ctx, WHITE, .4); ctx.fill()
    figure(ctx, AX + 230, YG, 180, breathe(ARMSUP, t), 1, GOLD)

def sc_result2(ctx, u, d, t):
    ground(ctx)
    rrect(ctx, AX - 110, YG - 420, 220, 420, 14); rgba(ctx, GOLD, .9); ctx.fill(); text_c(ctx, '37.8×', AX, YG - 460, 90, GOLD, 1)
    q = eo(seg(u, .1, .5))
    rrect(ctx, BX - 110, YG - 11, 220, 11, 4); rgba(ctx, WHITE, .5); ctx.fill(); text_c(ctx, '0.03×', BX, YG - 60, 90, WHITE, q)
    figure(ctx, BX + 230, YG, 90, SLUMP, .5)

def sc_lesson(ctx, u, d, t):
    ground(ctx); spotlight(ctx, CX, 1, col=GOLD)
    figure(ctx, CX, YG, 320, breathe(STAND, t), 1, GOLD)
    calendar(ctx, CX + 380, 540, 240, 260, 'TODAY', '1%', eo(seg(u, d * .5, d * .7)), WHITE, GOLD, 80)

def sc_end(ctx, u, d, t):
    fa = eo(u / .3)
    text_c(ctx, 'FOLLOW TO GET', CX, 470, 70, WHITE, fa)
    text_c(ctx, '1% BETTER DAILY', CX, 555, 70, GOLD, fa)
    ground(ctx, fa); figure(ctx, CX, YG, 200, ARMSUP if (u % 1.2) < .6 else STAND, fa, GOLD)
