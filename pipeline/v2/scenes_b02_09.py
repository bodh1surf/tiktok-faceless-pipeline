"""b02_09 'Start at 25 vs 35: who retires richer?' (style 5, who wins, 16:9).
A: $5k/yr age 25-34 (10 deposits) then nothing, B: $5k/yr 35-64 (30 deposits), 7%. A ~$525K, B ~$472K."""
from kit import *

def fv(age, start, stop):
    v = 0.
    for a in range(25, int(age)):
        v = v * 1.07 + (5000 if start <= a < stop else 0)
    return v
A = [(a, fv(a, 25, 35)) for a in range(25, 66, 5)]
B = [(a, fv(a, 35, 65)) for a in range(25, 66, 5)]
GA = dict(labels=[25, 35, 45, 55, 65], x_lab='AGE', who='fig')

sc_hook = versus('PERSON A', 'PERSON B', lcol=GOLD, rcol=WHITE, mid='?')
sc_s02 = versus('A · AGE 25', 'B', lcol=GOLD, rcol=WHITE, lval='$5K / YR', to_lpose=POINT, mid=None)
sc_s03 = growth(A, until=35, col=GOLD, **GA)
sc_s04 = versus('A', 'B · AGE 35', lcol=GOLD, rcol=WHITE, rval='$5K / YR', to_rpose=POINT, mid=None)
sc_s05 = bars([('A PUT IN', 50e3, GOLD), ('B PUT IN', 150e3, WHITE)])
sc_s06 = combo(bars([('A PUT IN', 50e3, GOLD), ('B PUT IN', 150e3, WHITE)], grow=False),
               lambda ctx, u, d, t: text_c(ctx, '3×', CX, MID_Y - 80, 120, WHITE, eo(seg(u, .2, .5))))
sc_s07 = statement(['BOTH 7%', 'AGE 65?'], cols=[WHITE, GOLD], size=120)
sc_s08 = growth(B, until=65, col=WHITE, **GA)
sc_s09 = growth(A, until=65, col=GOLD, second=(B, WHITE), **GA)
sc_s10 = bars([('$50K IN', A[-1][1], GOLD), ('$150K IN', B[-1][1], WHITE)])
sc_s11 = hero(ARMSUP, GOLD, spot=True, pills=[('$0 FOR 30 YEARS', 0, -430, False, WHITE), ('STILL WON', 0, -340, True, GOLD)])
sc_s12 = growth(A, until=65, col=GOLD, start_frac=.5, second=(B, WHITE), **GA)
def _finish(ctx, u, d, t):
    x = CX + 150 + 350 * eo(seg(u, 0, d)); line(ctx, x, YG, x, YG - 300, 8, GOLD, 1); pill(ctx, 'FINISH', x, YG - 340, 1, 26, True, GOLD)
sc_s13 = combo(hero(walk_pose(0, 20), x=CX - 400), _finish)
sc_lesson = versus('STARTED AT 25', 'STARTED AT 35', lcol=GOLD, rcol=WHITE, to_lpose=ARMSUP, mid=None)
sc_end = end_card('FOLLOW AND', 'START TODAY')
