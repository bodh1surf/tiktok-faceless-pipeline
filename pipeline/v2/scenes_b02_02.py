"""b02_02 'The rule of 72' (style 1, calm explainer, 16:9)."""
from kit import *

PTS = [(25, 10e3), (35, 20e3), (45, 40e3), (55, 80e3), (65, 150e3)]
G = dict(labels=[25, 35, 45, 55, 65], x_lab='AGE', fmt=money_k)

sc_hook = hero(THINK, spot=True, pills=[('DOUBLE YOUR MONEY', 0, -430, False, WHITE)], icons=[('coin', 260, -80, 1, GOLD), ('coin', 340, -40, .8, GOLD)])
sc_s02 = count(0, 72, plain, sub='THE MAGIC NUMBER', size=220)
sc_believe = hero(SHRUG, icons=[('bank', 300, -110, 1.1, WHITE)], pills=[('"SAFE"', 0, -430, False, WHITE)])
sc_s04 = statement(['72 ÷ RETURN', '= YEARS TO DOUBLE'], cols=[GOLD, WHITE], size=100)
sc_imagine = combo(count(0, 10_000, money, sub='SAVINGS ACCOUNT · 0.5%', col=WHITE, icon_kind='bank'))
sc_s06 = statement(['72 ÷ 0.5', '= 144 YEARS'], cols=[WHITE, RED], size=110)
sc_s07 = hero(SLUMP, pills=[('NEVER', 0, -430, True, RED)], icons=[('bank', 300, -110, 1, WHITE)])
sc_s08 = hero(POINT, GOLD, spot=True, icons=[('chart', 300, -110, 1.1, GOLD)], pills=[('INVEST · 7%', 0, -430, True, GOLD)])
sc_s09 = statement(['72 ÷ 7', '≈ 10 YEARS'], cols=[WHITE, GOLD], size=110)
sc_s10 = growth(PTS, until=45, **G)
sc_s11 = growth(PTS, until=65, start_frac=.5, **G)
sc_s12 = hero(ARMSUP, GOLD, spot=True, pills=[('1 DEPOSIT', -150, -430, True, GOLD), ('$0 ADDED', 150, -430, False, WHITE)])
sc_s13 = hero(STAND, to_pose=SHRUG, pills=[('WORKS BOTH WAYS', 0, -430, False, RED)])
sc_s14 = combo(statement(['72 ÷ 24', '= 3 YEARS'], cols=[WHITE, RED], size=110),
               lambda ctx, u, d, t: icon(ctx, 'card', CX - 600, MID_Y, 1.2, eo(seg(u, 0, .4)), RED))
sc_lesson = versus('WORKS FOR YOU', 'WORKS AGAINST YOU', lcol=GOLD, rcol=RED, to_lpose=ARMSUP, to_rpose=SLUMP, mid='72')
sc_end = end_card('FOLLOW FOR', 'MONEY RULES THAT WORK')
