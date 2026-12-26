"""m175 Book forty-one - 16:9, Started Late 8. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

COL = ((.62, .26, .24), (.24, .40, .56), (.30, .48, .36), (.66, .50, .26), (.44, .32, .52))
def pile(x, y, n, w=250): [frect(x - w / 2 + 12 * math.sin(i * 2.1), y - 24 * (i + 1), w, 21, 3, COL[i % 5], 1) for i in range(n)]
def s0(t):      # forty books, all refused
    office(); n = Q.u(t, 0, 'no', .25, .1); stage_glow(660, 480, 330, GOLD, .5); [pile(x, F, 13 + i) for i, x in enumerate((1010, 1290, 1570))]; person(600, F, 600, 'stand', look='harry', to='slump' if n > 0 else 'cheer', u=.35, mood=-1 if n > 0 else 1); stamp('NO', 1290, 330, 420, n) if n > 0 else None; text('40', 1290, 330, 260, GOLD, 1 - n, outline=17) if n < 1 else None
def s1(t):      # torn up
    livingroom(night=1); g = Q.u(t, 1, 'destroyed', .3, .1); person(600, F, 600, 'stand', look='harry', to='push' if g > 0 else 'slump', u=.3 + .12 * math.sin(t * 8), mood=-1); pile(1160, F, 9, 300) if g <= 0 else None; r_ = random.Random(4)
    [scrap(1160 + r_.uniform(-430, 460), F - 30 - r_.uniform(0, 420) * abs(math.cos(min(1.5, (t - Q(1, 'destroyed')) * 1.1))), r_.uniform(50, 100), r_.uniform(-1, 1) + t * .3) for i in range(26)] if g > 0 else None
def scrap(x, y, w, r):
    if P.glow: return
    with on_(x, y, r): path(P.c, [(-w * .5, -w * .3), (w * .2, -w * .4), (w * .5, w * .1), (-w * .1, w * .4)], (.93, .91, .84), 1); [ln(-w * .3, -w * .12 + w * .16 * i, w * .25, -w * .12 + w * .16 * i, (.55, .55, .55), 1, 4) for i in range(2)]
def s2(t):      # film scripts and building sites
    office(); b = Q.u(t, 2, 'building', .3, .2); desk(700, F, 420); person(420, F, 580, 'stand', look='man', to='carry', u=.55 + .08 * math.sin(t * 8), mood=0); clapboard(730, 500, 260, 1, 'SCRIPT', t); tome(1400, F, 400 * max(.02, b), b, 'BRICKS') if b > 0 else None; cone(1700, F, 180, b)
def s3(t):      # ninety-three
    livingroom(night=1); k, a = Q.pop(t, 3, 'ninety'); desk(1000, F, 520); typewriter(1000, F - 152, 330, 1, t, .25 + .5 * seg(t, S(3), S(4))); person(600, F, 590, 'stand', look='harry', to='carry', u=.6 + .1 * math.sin(t * 12), mood=1); text('93', 1530, 400, 350 * max(.01, k), GOLD, a, outline=20)
def s4(t):      # one street, two sides
    millstreet(1, Q.u(t, 4, 'jewish', .5, .2)); person(960, F, 380, 'stand', look='kid', to='think', u=.5 + .1 * math.sin(t * 4), mood=0, face=-1 if t < Q(4, 'christian') else 1); [person(x, F, 500, 'stand', look=l, face=f, mood=0) for x, l, f in ((330, 'grandad', 1), (560, 'mom', 1), (1360, 'dad', -1), (1600, 'gran', -1))]
def s5(t):      # ninety-six
    hall(seats=False); k, a = Q.pop(t, 5, 'ninety'); stage_glow(960, 500, 360, GOLD, .7); person(480, F, 600, 'stand', look='harry', to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1); tome(960, F, 370, 1, 'THE|INVISIBLE|WALL', (.62, .26, .24)); text('96', 1490, 420, 350 * max(.01, k), GOLD, a, outline=20); sparkles(t, 18, GOLD, .7)
def s6(t):      # three more
    hall(seats=False); g = Q.u(t, 6, 'three', .7, .1); person(400, F, 600, 'stand', look='harry', to='cheer', u=.4 + .2 * math.sin(t * 6), mood=1); [tome(840 + 360 * i, F, 300 * max(.02, eb(cl(g * 2 - .5 * i))), 1, s, COL[i + 1]) for i, s in enumerate(('DREAM', 'WILLOW', 'ROSE'))] if g > 0 else None
def s7(t):      # book forty-one
    office(); g = Q.u(t, 7, 'one', .3, .1); [pile(x, F, 8 + i % 2, 210) for i, x in enumerate((300, 540, 1460, 1700))]; stage_glow(1000, 480, 380, GOLD, .5 + .4 * g); tome(1120, F, 370, 1, '41', (.62, .26, .24)); person(800, F, 600, 'stand', look='harry', to='cheer', u=.35 + .3 * g + .1 * math.sin(t * 6), mood=1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): office(); [pile(x, F, 14, 230) for x in (130, 860)]; stage_glow(480, F - 240, 300, GOLD, .5); person(320, F, 560, 'stand', look='harry', to='cheer', u=.4, mood=1); tome(600, F, 300, 1, '41', (.62, .26, .24))
