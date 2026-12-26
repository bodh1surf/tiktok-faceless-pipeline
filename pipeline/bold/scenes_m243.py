"""m243 The luckiest merchant - 16:9, It Really Happened 40. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def coins(x, t, n=5): [circle(x + 90 * math.sin(i * 2.4), F - 30 - ((t * 260 + i * 97) % 420), 34, GOLD, 1) if not P.glow else None for i in range(n)]
def s0(t):      # he shrugs, money rains
    oldtown(dx=None); q = [(300 + i * 173) % 1500 + 200 for i in range(9)]; [(circle(x, 260 + (t * 300 + i * 131) % 520, 44, (.80, .58, .18), 1), circle(x, 260 + (t * 300 + i * 131) % 520, 36, (.98, .80, .34), 1)) if not P.glow else None for i, x in enumerate(q) if abs(x - 960) > 190]; person(960, F, 610, 'stand', look='dexter', to='refuse', u=.5 + .3 * math.sin(t * 6), mood=1); stage_glow(960, 470, 320, GOLD, .5); sparkles(t, 18, GOLD, .7)
def s1(t):      # bed warmers on a ship to palm trees
    beach(); u = seg(t, S(1), S(2)); palm(1690, F, 520); oldship(lerp(1020, 1200, u), F - 60, 560, 1, t); person(330, F, 590, 'stand', look='dexter', to='point', u=.5 + .25 * math.sin(t * 6), mood=1); bedwarmer(560, 640, 400, 1, -.25 + .08 * math.sin(t * 4)); sparkles(t, 18, GOLD, .7)
def s2(t):      # ladles for molasses
    beach(); g = Q.u(t, 2, 'ladles', .3, .1); palm(1720, F, 520); syrupvat(1010, F, 430, 1, t); r = -.75 + .16 * math.sin(t * 4); bedwarmer(1010, 520 - 40 * math.sin(t * 4), 520, 1, r, g); person(1480, F, 580, 'stand', look='planter', face=-1, to='carry', u=.85 + .1 * math.sin(t * 8), mood=1); person(420, F, 580, 'stand', look='worker', to='cheer', u=.45 + .35 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def s3(t):      # coal to a coal town
    millstreet(); g = Q.u(t, 3, 'full', .3, .1); coalheap(1560, F, 560); coalheap(1060, F, 430, 1); person(330, F, 590, 'stand', look='dexter', to='carry', u=.8 + .12 * math.sin(t * 7), mood=1); bucketcoal(500, 590, t); sign(1300, 330, 420, 'NEWCASTLE', 1, (.93, .90, .80), INK); sparkles(t, 18, GOLD, .7)
def bucketcoal(x, y, t): bucket(x, y + 80, 190, 1, (.44, .48, .54)); coalheap(x, y - 70, 170)
def s4(t):      # strike
    millstreet(); g = Q.u(t, 4, 'strike', .3, .15); [person(x, F, 560, 'stand', look='miner', face=f, to='cheer', u=.4 + .35 * math.sin(t * 8 + x), mood=-1) for x, f in ((300, 1), (560, 1), (1640, -1))]; sign(1080, 430, 560, 'STRIKE', 1, (.95, .93, .86), RED, .04 * math.sin(t * 5)); ln(1080, 530, 1080, F, (.52, .36, .22), 1, 18) if not P.glow else None; person(1370, F, 570, 'stand', look='dexter', face=-1, to='cheer', u=g * (.5 + .4 * math.sin(t * 8)), mood=1); sparkles(t, 18, GOLD, .7)
def s5(t):      # a page with no punctuation
    livingroom(); g = Q.u(t, 5, 'no', .3, .1); page(1080, 510, 620, ('I THE FIRST LORD', 'IN THE EAST AND', 'I NEVER EVER STOP', 'TO BREATHE AND SO'), t); person(420, F, 600, 'stand', look='dexter', to='write', u=.55 + .3 * math.sin(t * 9), mood=1); feather(640, 560 + 20 * math.sin(t * 9), t); sparkles(t, 18, GOLD, .7)
def feather(x, y, t):
    if P.glow: return
    path(P.c, [(x, y), (x + 40, y - 80, x + 60, y - 170, x + 130, y - 210), (x + 120, y - 130, x + 90, y - 70, x, y)], (.95, .95, .98), 1); path(P.c, [(x, y), (x + 110, y - 190)], (.70, .74, .82), 1, 6)
def page(x, y, w, L, t, big=None):
    if P.glow: return
    with on_(x, y, .015 * math.sin(t * 3)):
        frect(-w / 2, -w * .42, w, w * .84, 6, (.95, .92, .82), 1); [text(s, 0, -w * .28 + w * .185 * i, fit(s, w * .86, w * .125), INK, 1) for i, s in enumerate(L)]
def s6(t):      # the added page of marks
    livingroom(); g = Q.u(t, 6, 'page', .3, .1); u = Q.u(t, 6, 'complained', .3, .1); person(320, F, 580, 'stand', look='woman', to='refuse', u=.5 + .3 * math.sin(t * 7) if g <= 0 else .2, mood=-1); person(1600, F, 600, 'stand', look='dexter', face=-1, to='carry', u=.7 + .12 * math.sin(t * 6), mood=1)
    page(960, 500, 620, (', , , , , , ,', '. . . . . . .', '! ! ! ! ! !', '? ? ? ? ? ?') if g > 0 else ('WHERE DOES', 'IT STOP AND', 'WHO KNOWS', 'NOT ME'), t); sparkles(t, 18, GOLD, .7)
def s7(t):      # sprinkle like salt
    livingroom(); page(1130, 610, 600, ('', '', 'ANYWHERE', 'YOU LIKE'), t); saltshaker(1040, 315 + 14 * math.sin(t * 12), 210, 1, 2.35 + .15 * math.sin(t * 12), 1, t * .8); person(520, F, 610, 'stand', look='dexter', to='point', u=.75 + .15 * math.sin(t * 12), mood=1); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): beach(); syrupvat(690, F, 400, 1, 0); bedwarmer(690, F - 300, 480, 1, -.6, 1); person(240, F, 560, 'stand', look='dexter', to='cheer', u=.6, mood=1)
