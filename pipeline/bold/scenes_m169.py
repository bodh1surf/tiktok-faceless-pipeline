"""m169 The box you built - 16:9, What People Really Do 18. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # proud of a plain box
    livingroom(); stage_glow(1130, 580, 330, GOLD, .6); storagebox(1130, F, 480, 1, wob=.02 * math.sin(t * 12) * max(0, 1 - t)); person(600, F, 600, 'stand', look='student', to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1); [coin(1480 + 122 * (i % 3), F - 62 - 122 * (i // 3) + 6 * math.sin(t * 5 + i), 60) for i in range(int(min(9, 3 + t * 5)))]
def s1(t):      # one built, one in parts
    livingroom(); p_ = Q.u(t, 1, 'parts', .4, .3); person(270, F, 580, 'stand', look='cook', to='point', u=.55 + .3 * math.sin(t * 6), mood=1); storagebox(620, F, 360, wob=.02 * math.sin(t * 9)); ln(960, 330, 960, F, (.5, .5, .54), .7, 6); person(1140, F, 580, 'stand', look='student', to='refuse', u=.4 + .3 * math.sin(t * 7), mood=0); flatpack(1480, F, 400, max(.02, p_), t, 0) if p_ > 0 else None
    sparkles(t, 18, GOLD, .7)
def s2(t):      # what would you pay
    livingroom(); g = Q.u(t, 2, 'pay', .3, .1); [(person(x, F, 580, 'stand', look=l, to='carry', u=.75 + .22 * math.sin(t * 5 + x), mood=0), storagebox(x + 330, F, 330)) for x, l in ((260, 'cook'), (1120, 'student'))]; [text('?', x, 400, 260 * max(.01, g), GOLD, g, outline=16) for x in (590, 1450)]
    sparkles(t, 18, GOLD, .7)
def s3(t):      # sixty-three percent more
    livingroom(); u = eio(seg(t, Q(3, 'sixty') - .3, Q(3, 'more') + .1)); person(330, F, 590, 'stand', look='student', to='cheer', u=.45 + .25 * math.sin(t * 7), mood=1); coin_stack(760, F, 5, 80); coin_stack(1040, F, int(5 + 3.2 * u), 80); storagebox(1560, F, 330); text(f'+{int(lerp(40, 63, u))}%', 1400, 360, 280, ACC, 1, outline=18)
def s4(t):      # the same box
    livingroom(); g = Q.u(t, 4, 'box', .3, .15); storagebox(660, F, 420, wob=.015 * math.sin(t * 9)); storagebox(1260, F, 420, wob=-.015 * math.sin(t * 9)); text('=', 960, 560, 260 * max(.01, g), GOLD, g, outline=16); person(270, F, 580, 'stand', look='cook', to='refuse', u=.4 + .22 * math.sin(t * 6), mood=0); person(1660, F, 580, 'stand', look='student', face=-1, to='refuse', u=.4 + .22 * math.sin(t * 6), mood=1)
    sparkles(t, 18, GOLD, .7)
def s5(t):      # terrible cranes
    classroom(); g = Q.u(t, 5, 'showed', .3, .1); [desk(x, F, 380) for x in (660, 1300)]; [person(x, F, 580, 'stand', look=l, to='carry', u=.6 + .22 * math.sin(t * 8 + x), mood=1 if g <= 0 else 0) for x, l in ((400, 'student2'), (1040, 'student'))]; [crane(x, 480, 300, 1, .5 + .5 * g, c, t) for x, c in ((720, (.90, .36, .34)), (1360, (.36, .58, .84)))]; crane(1720, 420, 200, 1, .8, GOLD, t + 1)
def s6(t):      # five cents, twenty-three cents
    classroom(); f, w = Q.u(t, 6, 'five', .3, .1), Q.u(t, 6, 'twenty', .3, .1); crane(960, 500, 420, 1, 1, (.90, .36, .34), t); person(300, F, 580, 'stand', look='boss', to='refuse', u=.4 + .22 * math.sin(t * 6), mood=0); person(1740, F, 580, 'stand', look='student2', face=-1, to='cheer', u=.4 + .2 * math.sin(t * 8), mood=1); text('5c', 560, 420, 230 * max(.01, f), WHITE, f, outline=15); text('23c', 1320, 400, 250 * max(.01, w), GOLD, w, outline=17)
def s7(t):      # the thing you kept
    bedroom(bed_x=-900); g = Q.u(t, 7, 'kept', .3, .1); frect(860, F - 230, 820, 24, 6, (.46, .33, .22), 1); crane(1000, F - 340, 230, 1, 1, (.90, .36, .34), t); mugbad(1280, F - 230); storagebox(1540, F - 230, 220, wob=.05); person(520, F, 590, 'stand', kind='you', to='point', u=.55 + .22 * math.sin(t * 5)); heart(1265, 300, 130 * max(.01, g), g)
def mugbad(x, y):
    if P.glow: return
    path(P.c, [(x - 70, y), (x - 96, y - 130), (x + 60, y - 150), (x + 78, y)], (.36, .62, .60), 1); path(P.c, [(x + 66, y - 120), (x + 150, y - 120, x + 140, y - 30, x + 74, y - 40)], (.36, .62, .60), 1, 20); smiley(x - 6, y - 70, 40, 1, 1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): livingroom(); stage_glow(690, F - 160, 280, GOLD, .5); storagebox(690, F, 430); person(260, F, 540, 'stand', look='student', to='cheer', u=.5, mood=1)
