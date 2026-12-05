"""b02_10 'Read vs scroll, 20 minutes a day' (style 5, who wins, 16:9)."""
from kit import *

sc_hook = versus('PERSON A', 'PERSON B', lcol=GOLD, rcol=WHITE, mid='20 MIN')
sc_s02 = combo(hero(PHONE_POSE, GOLD, x=CX - 250), lambda ctx, u, d, t: icon(ctx, 'book', CX + 200, YG - 200, 1.4, eo(seg(u, 0, .4)), GOLD))
sc_s03 = scroll_phone(label='20 MIN SCROLLING')
sc_s04 = versus('A · BOOK', 'B · PHONE', lcol=GOLD, rcol=WHITE, lval='+0', rval='+0', mid=None,
                icons=[('book', 'l', GOLD), ('phone', 'r', WHITE)])
sc_s05 = count(0, 7300, plain, sub='PAGES · ~25 BOOKS', icon_kind='book', who='fig', fig_col=GOLD)
sc_s06 = count(0, 120, lambda v: f'{v:.0f} HRS', sub='SCROLLING · 5 FULL DAYS', col=WHITE, icon_kind='phone', who='fig', pose=SLUMP)
sc_s07 = cal('YEARS', '10', who='fig', pose=THINK)
sc_s08 = combo(count(0, 250, plain, sub='BOOKS', icon_kind='book', who='fig', pose=ARMSUP, fig_col=GOLD))
sc_s09 = count(0, 50, lambda v: f'{v:.0f} DAYS', sub='SCROLLING · REMEMBERS NOTHING', col=WHITE, icon_kind='phone', who='fig', pose=SLUMP)
sc_s10 = versus('ANSWERS', 'MEMES', lcol=GOLD, rcol=WHITE, to_lpose=POINT, to_rpose=SHRUG, mid=None,
                icons=[('brain', 'l', GOLD), ('phone', 'r', WHITE)])
sc_s11 = statement(['SAME 20 MIN', 'DIFFERENT PERSON'], cols=[WHITE, GOLD], size=110)
sc_s12 = statement(['NOT TALENT', 'THE BORING MINUTES'], cols=[WHITE, GOLD], size=100)
sc_lesson = combo(hero(STAND, GOLD, spot=True, x=CX - 200), lambda ctx, u, d, t: icon(ctx, 'book', CX + 250, YG - 200, 1.4, 1, GOLD),
                  lambda ctx, u, d, t: pill(ctx, '20 PAGES TONIGHT', CX, YG - 460, eo(seg(u, .2, .5)), 30, True, GOLD))
sc_end = end_card('FOLLOW FOR', '1% BETTER DAILY')
