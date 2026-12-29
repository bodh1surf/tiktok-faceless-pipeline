"""m297 Walk for ideas - 16:9, What People Really Do 34. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def bulbs(x, y, n, r, t, w=3): [lightbulb(x + (i % w) * r * 2.5, y + (i // w) * r * 3.0 + 6 * math.sin(t * 4 + i), r, 1, t, 1) for i in range(n)]
def s0(t):      # the walker is full of ideas, the sitter has half
    park(); person(560 + 20 * math.sin(t), F, 590, 'walk', look='volunteer', mood=1); bulbs(720, 380, 4, 54, t, 2); chair(1450, F, 1, 1); person(1450, F - 0, 560, 'sit', look='woman', mood=0) if False else sitter(1390, t); bulbs(1690, 400, 2, 54, t, 1); sparkles(t, 26, GOLD, .8)
def sitter(x, t, look='woman', m=0): chair(x, F, 1, 1); person(x, F, 560, 'sit', look=look, to='think', u=.45 + .25 * math.sin(t * 5), mood=m)
def s1(t):      # 176 people
    campus(); k, a = Q.pop(t, 1, 'one'); [st(x, t, l, 550, f, 'cheer') for x, l, f in ((180, 'student', 1), (480, 'woman', 1), (1440, 'friend', -1), (1740, 'student2', -1))]; big('176', 960, 470, 480, 270, k, a); sparkles(t, 26, GOLD, .8)
def s2(t):      # new uses for a brick
    bareroom(); g = Q.u(t, 2, 'uses', .3, .1); table(1080, F, 760, 150); brick(860, F - 152, 230, 1, .02 * math.sin(t * 5)); key(1100, F - 210, 190, 1, .1 * math.sin(t * 4)); mug(1310, F - 152, 150, 1, (.36, .56, .84), t); st(400, t, 'volunteer', 590, 1, 'think', 0); lightbulb(620, 420 - 20 * g, 66, 1, t, 1) if g > 0 else None; sparkles(t, 26, GOLD, .8)
def s3(t):      # sit or treadmill, blank wall
    bareroom(); g = Q.u(t, 3, 'treadmill', .3, .1); sitter(420, t); treadmill(1230, F, 700, 1, t); person(1170, F - 72, 520, 'walk', look='volunteer', mood=1); sparkles(t, 26, GOLD, .8)
def s4(t):      # outside
    park(); u = seg(t, S(4), S(5)); [person(lerp(320, 560, u) + 420 * i, F, 580 - 10 * i, 'walk', look=l, mood=1) for i, l in enumerate(('friend', 'woman', 'volunteer'))]; [signpost(1660, F, 330, 'PATH', 1)]; sparkles(t, 26, GOLD, .8)
def s5(t):      # double
    park(); k, a = Q.pop(t, 5, 'twice'); person(400 + 20 * math.sin(t), F, 590, 'walk', look='volunteer', mood=1); big('2X', 1000, 480, 440, 330, k, a); bulbs(1360, 370, min(6, 3 + int(3.99 * a)), 58, t, 3); sparkles(t, 26, GOLD, .8)
def s6(t):      # one right answer
    bareroom(); g = Q.u(t, 6, 'worse', .3, .1); puzzle(1150, 520, t, g); person(430, F, 590, 'walk', look='volunteer', mood=-1 if g > 0 else 0); sparkles(t, 26, GOLD, .8)
def puzzle(x, y, t, g):
    if P.glow: return
    c = P.c; frect(x - 330, y - 200, 660, 400, 14, (.94, .93, .88), 1); text('4  8  16', x, y - 90, 130, INK, 1); frect(x - 95, y + 10, 190, 150, 10, (.98, .84, .44), 1); text('?', x, y + 85, 130, INK, 1); cross(x + 250, y + 85, 90, g, RED, 1, 24) if g > 0 else None
def s7(t):      # you, walking it out
    park(); g = Q.u(t, 7, 'question', .3, .1); person(560 + 40 * seg(t, S(7), S(7) + 3), F, 610, 'walk', kind='you'); lightbulb(1130, 480, 120, 1, t, 1) if t > Q(7, 'walk') - .1 else text('?', 1130, 500, 330 * max(.5, g), GOLD, 1, outline=18); sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): park(); person(330, F, 560, 'walk', look='volunteer', mood=1); [lightbulb(560 + 190 * (i % 2), F - 420 + 230 * (i // 2), 70, 1, 0, 1) for i in range(4)]
