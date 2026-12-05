"""b02_01 'Your car payment costs you a million' (style 1, calm explainer, 16:9)."""
from kit import *

PTS = [(0, 0), (10, 87e3), (20, 260e3), (30, 607e3), (40, 1.31e6)]
G = dict(labels=[0, 10, 20, 30, 40], x_lab='YEARS', fmt=money_k)

sc_hook = count(0, 1_300_000, money, sub='WHAT YOUR CAR PAYMENT COSTS', icon_kind='car', col=GOLD)
sc_s02 = icons_row([('car', 'THE CAR'), (('card', GOLD), 'THE PAYMENT')], cross=(0,), stagger=.5)
sc_believe = hero(SHRUG, pills=[('NORMAL ADULT LIFE', 0, -430, False, WHITE)], icons=[('car', 280, -70, 1, WHITE)])
sc_s04 = count(0, 500, money, sub='EVERY MONTH', icon_kind='card', col=WHITE, who='fig', pose=SHRUG)
sc_s05 = loop(['BUY CAR', 'PAY', 'PAID OFF', 'NEW CAR'])
sc_imagine = hero(STAND, GOLD, spot=True, icons=[('car', 280, -70, .9, WHITE)], pills=[('CHEAP + RELIABLE', 0, -430, True, GOLD)])
sc_s07 = count(0, 500, money, sub='INVESTED EVERY MONTH', icon_kind='chart', col=GOLD, who='fig', pose=POINT, fig_col=GOLD)
sc_s08 = growth(PTS, until=10, **G)
sc_s09 = growth(PTS, until=20, start_frac=.5, **G)
sc_s10 = growth(PTS, until=30, start_frac=2 / 3, **G)
sc_s11 = growth(PTS, until=40, start_frac=.75, **G)
sc_s12 = statement(['SAME INCOME', 'SAME JOB', 'SAME NEIGHBORHOOD'], cols=[WHITE] * 3, size=90)
sc_s13 = versus('NICER CAR', 'MILLIONAIRE', lcol=WHITE, rcol=GOLD, to_rpose=ARMSUP, mid=None,
                icons=[('car', 'l', WHITE), ('coin', 'r', GOLD)])
sc_s14 = versus('THE CAR', 'INVESTED', lcol=WHITE, rcol=GOLD, lval='LOSES VALUE', rval='GROWS', to_lpose=SLUMP, mid=None,
                icons=[('car', 'l', WHITE), ('chart', 'r', GOLD)])
sc_s15 = hero(THINK, pills=[('BEFORE YOUR NEXT PAYMENT', 0, -430, False, WHITE)])
sc_lesson = hero(POINT, GOLD, spot=True, icons=[('car', 280, -70, 1, WHITE)], pills=[('WORTH $1,000,000?', 0, -430, True, GOLD)])
sc_end = end_card('FOLLOW FOR', 'MONEY THAT GROWS')
