"""b02_04 '365 days from now' (style 2, deadline hype, 16:9)."""
from kit import *

sc_hook = cal('DAYS', '365', who='fig', pose=STAND, col=GOLD)
sc_s02 = hero(SHRUG, pills=[('WORK', -170, -430, True, GOLD), ('NO WORK', 170, -430, False, WHITE)])
sc_s03 = cal('NEXT', 'DEC', who='fig', pose=THINK, col=WHITE)
sc_s04 = hero(SLUMP, pills=[('SAME PERSON', 0, -430, False, WHITE)], icons=[('couch', 300, -40, 1, WHITE)])
sc_s05 = hero(STAND, GOLD, spot=True, to_pose=ARMSUP, pills=[('NEW YOU', 0, -430, True, GOLD)])
sc_s06 = count(0, 365, plain, sub='CHANCES', size=220)
sc_s07 = cal('2026', 'GONE', who='fig', pose=SLUMP, cross_it=True, col=RED)
sc_s08 = stairs_cta()
sc_end = end_card('FOLLOW TO', 'NOT WASTE 2027')
