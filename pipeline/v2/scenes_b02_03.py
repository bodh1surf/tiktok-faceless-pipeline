"""b02_03 'Less than four weeks left in 2026' (style 2, deadline hype, 16:9). Post before Dec 31."""
from kit import *

sc_hook = cal('DECEMBER', '<4', who='fig', pose=STAND, col=RED, flip_to='WKS')
sc_s02 = hero(ARMSUP, pills=[('NEW YEAR, NEW ME', 0, -430, False, WHITE)])
sc_s03 = icons_row([('dumbbell', 'NEW BODY'), ('coin', 'MORE MONEY'), ('brain', 'NO EXCUSES')], stagger=.6)
sc_s04 = combo(hero(SLUMP, x=CX - 240), lambda ctx, u, d, t: icon(ctx, 'mirror', CX + 240, YG - 170, 1.4, eo(seg(u, 0, .4)), WHITE))
sc_s05 = cal('2026', 'TIME', who='fig', pose=POINT, col=GOLD)
sc_s06 = cal('JANUARY', '1', who='fig', pose=STAND, cross_it=True, col=WHITE)
sc_s07 = hero(SLUMP, GOLD, spot=True, to_pose=ARMSUP, pills=[('GO', 0, -430, True, GOLD)])
sc_s08 = stairs_cta()
sc_end = end_card('FOLLOW IF YOU', 'START TODAY')
