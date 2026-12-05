"""b02_08 'Why billionaires hold almost no cash' (style 4, Max, 9:16)."""
from kit import *

def shrink(ctx, u, d, t):  # purchasing power falling
    ground(ctx); p = eio(seg(u, .1, d * .85)); v = 1e6 * .5 ** p
    box(ctx, CX, BOX_Y, 620, 240, 'BANK', '$1,000,000', 1, WHITE)
    w = 560 * v / 1e6; rrect(ctx, CX - 280, BOX_Y + 150, w, 34, 10); rgba(ctx, GOLD, .9); ctx.fill()
    text_c(ctx, f'BUYS ${v / 1e3:,.0f}K', CX, BOX_Y + 245, 50, GOLD, 1)
    actor(ctx, 'max', CX, 200, SLUMP if p > .6 else STAND, t)

sc_hook = combo(boxed('CASH', '~0%', pose=SHRUG))
sc_s02 = count(100, 97, lambda v: f'{v:.0f}¢', sub='WHAT $1 BUYS AFTER A YEAR', col=RED, who='max', pose=THINK, size=200)
sc_s03 = hero(STAND, who='max', spot=True, to_pose=POINT, col=GOLD, pills=[('WATCH MAX', 0, -470, True, GOLD)])
sc_s04 = boxed('BANK', '$1,000,000', WHITE)
sc_s05 = boxed('BANK', '$1,000,000', WHITE, pose=ARMSUP)
sc_s06 = statement(['PRICES', '+3% / YEAR'], cols=[WHITE, RED], size=110)
sc_s07 = statement(['72 ÷ 3', '= 24 YEARS'], cols=[WHITE, GOLD], size=120)
sc_s08 = shrink
sc_s09 = combo(boxed('BANK', '$1,000,000', WHITE, pose=SLUMP),
               lambda ctx, u, d, t: text_c(ctx, 'WORTH HALF', CX, BOX_NOTE_Y, 70, RED, eo(seg(u, .3, .7))))
sc_s10 = combo(boxed('INSURED', '$250,000', WHITE, pose=THINK),
               lambda ctx, u, d, t: pill(ctx, 'PER PERSON · PER BANK', CX, BOX_NOTE_Y - 20, eo(seg(u, d * .5, d * .8)), 28, False, WHITE))
sc_s11 = hero(THINK, who='max', pills=[('SO WHAT INSTEAD?', 0, -470, False, WHITE)])
sc_s12 = icons_row([(('briefcase', GOLD), 'BUSINESS'), (('stock', GOLD), 'STOCKS'), (('house', GOLD), 'REAL ESTATE')], stagger=.6, who=None)
sc_s13 = bars([('CASH', 10, WHITE), ('INVESTED', 90, GOLD)], fmt=lambda v: f'{v:.0f}%', who='max')
sc_s14 = versus('INVEST', 'SAVE', lcol=GOLD, rcol=WHITE, to_lpose=ARMSUP, mid=None)
sc_cta = end_card('FOLLOW MAX', 'MONEY RULES NOBODY TAUGHT YOU', who='max', button=True)
sc_end = end_card('FOLLOW MAX', 'FOR MORE MONEY TRICKS', who='max', button=True)
