"""b02_05 'Too damn comfortable' (style 3, profane insult hook, 16:9)."""
from kit import *

sc_hook = combo(hero(SLUMP, x=CX + 180), lambda ctx, u, d, t: icon(ctx, 'couch', CX - 220, YG - 60, 1.6, 1, WHITE))
sc_s02 = icons_row([('briefcase', 'SAME JOB'), ('couch', 'SAME COUCH'), ('brain', 'SAME EXCUSES')], stagger=.6)
sc_s03 = scroll_phone(label='EVERY NIGHT')
sc_s04 = hero(SLUMP, to_pose=dict(SLUMP, lean=30, head=40), pills=[('COMFORT', 0, -430, False, RED)], icons=[('couch', 300, -40, 1, RED)])
sc_s05 = icons_row([('couch', 'COMFORTABLE'), (('coin', GOLD), 'RICH')], cross=(0,), stagger=.5)
sc_s06 = icons_row([(('brain', GOLD), 'LEARN'), (('phone', GOLD), 'CALL'), (('coin', GOLD), 'ASK')], stagger=.5, label_col=GOLD)
sc_s07 = hero(STAND, GOLD, spot=True, to_pose=POINT, pills=[('YOUR CHOICE', 0, -430, True, GOLD)])
sc_end = end_card('FOLLOW IF YOU', 'GET UNCOMFORTABLE')
