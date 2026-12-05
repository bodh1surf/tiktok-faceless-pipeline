"""b02_06 'Nobody cares about your excuses' (style 3, profane insult hook, 16:9)."""
from kit import *

sc_hook = hero(SHRUG, pills=[('EXCUSES', 0, -430, False, RED)])
sc_s02 = icons_row([('briefcase', 'BOSS'), ('bank', 'BANK'), ('house', 'FUTURE')], stagger=.7)
sc_s03 = statement(['TOO TIRED', 'TOO BUSY', 'NOT THE RIGHT TIME'], cols=[WHITE] * 3, size=90)
sc_s04 = versus('DOING IT', 'YOU', lcol=GOLD, rcol=WHITE, lpose=walk_pose(0, 20), rpose=SLUMP, mid=None, lval='LESS TIME', rval='EXCUSES')
sc_s05 = statement(['RESULTS', "DON'T CARE"], cols=[GOLD, WHITE], size=130)
sc_s06 = icons_row([(('chart', GOLD), 'DID'), ('couch', "DIDN'T")], cross=(1,), stagger=.5)
sc_s07 = hero(STAND, GOLD, spot=True, to_pose=ARMSUP, pills=[('START', 0, -430, True, GOLD)])
sc_end = end_card('FOLLOW IF YOU', 'STOP EXPLAINING')
