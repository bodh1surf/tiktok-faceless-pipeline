"""b02_07 'Why billionaires take a $1 salary' (style 4, Max, 9:16)."""
from kit import *

sc_hook = count(0, 1, money, sub='BILLIONAIRE SALARY', who='max', pose=SHRUG, size=200)
sc_s02 = icons_row([('building', 'JOBS'), ('phone', 'ZUCKERBERG')], stagger=.5, who=None)
sc_s03 = hero(THINK, who='max', pills=[('GENEROUS?', 0, -470, False, WHITE)])
sc_s04 = hero(STAND, who='max', spot=True, to_pose=ARMSUP, col=GOLD, pills=[('MEET MAX', 0, -470, True, GOLD)])
sc_s05 = boxed('SALARY', '$10M / YR', pose=POINT)
sc_s06 = combo(boxed('INCOME', '$10M', WHITE),
               lambda ctx, u, d, t: text_c(ctx, '-37% TAX', CX, BOX_NOTE_Y, 70, RED, eo(seg(u, d * .4, d * .7))))
sc_s07 = count(0, 3_700_000, money, sub='GONE EVERY YEAR', col=RED, who='max', pose=SLUMP, neg=True, size=110)
sc_s08 = boxed('SALARY', '$1', pose=ARMSUP)
sc_s09 = combo(boxed('STOCK', '$ BILLIONS'),
               lambda ctx, u, d, t: pill(ctx, '0% TAX UNTIL SOLD', CX, BOX_NOTE_Y - 20, eo(seg(u, d * .5, d * .8)), 30, True, GOLD))
sc_s10 = growth([(0, 1e9), (5, 2e9), (10, 4e9)], labels=[0, 5, 10], x_lab='YRS', fmt=lambda v: f'${v / 1e9:.1f}B', who='max')
sc_s11 = icons_row([(('stock', GOLD), 'SHARES'), ('bank', 'BANK'), (('coin', GOLD), 'LOAN')], stagger=.6, who=None)
sc_s12 = count(0, 50_000, money, sub='WORKER · TAXED EVERY PAYCHECK', col=WHITE, who='fig', pose=SLUMP, size=120)
sc_s13 = versus('OWNS', 'EARNS', lcol=GOLD, rcol=WHITE, to_lpose=ARMSUP, rpose=SLUMP, mid=None)
sc_s14 = statement(['$1 SALARY', 'BILLIONS', 'IN STOCK'], cols=[WHITE, GOLD, GOLD], size=110)
sc_s15 = statement(['NOT GENEROSITY', 'STRATEGY'], cols=[WHITE, GOLD], size=100)
sc_cta = end_card('FOLLOW MAX', 'HOW THE RICH PLAY', who='max', button=True)
sc_end = end_card('FOLLOW MAX', 'FOR MORE MONEY TRICKS', who='max', button=True)
