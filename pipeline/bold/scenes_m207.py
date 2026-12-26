"""m207 The broken promise - 16:9, What People Really Do 25. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def two(t, a=1, b=1, ma=0, mb=0, ta=None, tb=None): person(420, F, 430, 'stand', look='kid', a=a, to=ta, u=.45 + .2 * math.sin(t * 6), mood=ma); person(1310, F, 430, 'stand', look='girl', a=b, to=tb, u=.45 + .2 * math.sin(t * 6 + 1), mood=mb)
def tab(x, n=1, e=False): table(x, F, 300); [marshmallow(x + 100 * (i - (n - 1) / 2), F - 150, 90, 1, True) for i in range(n)]
def s0(t):      # three against twelve
    classroom(); two(t, 1, 1, -1, 1, 'push', 'think'); tab(700); tab(1590); u = eo(seg(t, .1, 1.5)); text('3 MIN', 700, 330, 170, RED, 1, outline=17); text(f'{int(lerp(3, 12, u))} MIN', 1540, 330, 170, ACC, 1, outline=17); sparkles(t, 18, GOLD, .7)
def s1(t):      # one now or two later
    classroom(); g = Q.u(t, 1, 'two', .3, .1); person(420, F, 450, 'stand', look='kid', to='cheer', u=.35 + .3 * math.sin(t * 8), mood=1); tab(900); [marshmallow(1390 + 190 * i, F - 0 - 40 * abs(math.sin(t * 5 + i)), 160 * max(.02, g), g, True) for i in range(2)]; arrow(1090, 520, 1240, 520, 1, GOLD, g, 18, 46); sparkles(t, 18, GOLD, .7)
def s2(t):      # empty hands
    classroom(); n = Q.u(t, 2, 'nothing', .3, .2); s_ = Q.u(t, 2, 'stickers', .3, .1); person(560, F, 440, 'stand', look='kid', to='slump' if n > 0 else 'cheer', u=.4 + .2 * math.sin(t * 6), mood=-1 if n > 0 else 1); person(1180, F, 590, 'stand', look='woman', face=-1, to='refuse' if n > 0 else 'talk', u=.5 + .2 * math.sin(t * 6), mood=-1 if n > 0 else 1); [starsticker(1430 + 150 * (i % 2), 330 + 150 * (i // 2), 62, s_ * (1 - n), .2 * math.sin(t * 3 + i), c) for i, c in enumerate((GOLD, (.40, .70, .95), (.90, .44, .60), ACC))]; text('0', 1620, 420, 330, RED, n, outline=19) if n > 0 else None
def s3(t):      # kept
    classroom(); g = Q.u(t, 3, 'got', .3, .2); person(560, F, 440, 'stand', look='girl', to='cheer', u=.45 + .3 * math.sin(t * 8), mood=1); person(1180, F, 590, 'stand', look='woman', face=-1, to='carry', u=.7 + .1 * math.sin(t * 6), mood=1); [starsticker(790 + 120 * (i % 2), 420 + 130 * (i // 2) + 10 * math.sin(t * 5 + i), 62 * max(.05, eb(g)), g, .2 * math.sin(t * 3 + i), c) for i, c in enumerate((GOLD, (.40, .70, .95), (.90, .44, .60), ACC))]; sparkles(t, 18, GOLD, .7)
def s4(t):      # three minutes
    classroom(); k, a = Q.pop(t, 4, 'three'); person(480, F, 440, 'stand', look='kid', to='push', u=.35 + .3 * math.sin(t * 5), mood=-1); tab(840); clock(1230, 500, 150, t, 1, WHITE, 3); text('3', 1580, 450, 380 * max(.4, k), RED, a, outline=20); sparkles(t, 18, GOLD, .7)
def s5(t):      # twelve
    classroom(); k, a = Q.pop(t, 5, 'twelve'); person(480, F, 440, 'stand', look='girl', to='think', u=.5 + .25 * math.sin(t * 5), mood=1); tab(840, 2 if a > 0 else 1); clock(1230, 500, 150, t, 1, WHITE, 10); text('12', 1590, 450, 380 * max(.4, k), ACC, a, outline=20); sparkles(t, 18, GOLD, .7)
def s6(t):      # what a promise was worth
    classroom(); g = Q.u(t, 6, 'promise', .3, .1); two(t, 1, 1, -1, 1, 'slump', 'cheer'); torn_(780, 480, 330, g, t); star2(1640, 480, t); sparkles(t, 18, GOLD, .7)
def torn_(x, y, w, g, t):
    if P.glow: return
    for s in (-1, 1):
        with on_(x + s * 40 * g, y, s * .12 * g): path(P.c, [(0, -w * .34), (s * w * .5, -w * .34), (s * w * .5, w * .34), (0, w * .34), (-s * 16, w * .18), (s * 12, 0), (-s * 14, -w * .18)], (.95, .92, .82), 1); [ln(s * 34, -w * .16 + w * .16 * i, s * w * .42, -w * .16 + w * .16 * i, (.62, .60, .56), 1, 9) for i in range(3)]
def star2(x, y, t): starsticker(x, y, 130, 1, .15 * math.sin(t * 3)); smiley(x, y, 50, 1, 1)
def s7(t):      # you
    classroom(); g = Q.u(t, 7, 'wait', .3, .1); person(520, F, 600, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); table(1160, F, 420); marshmallow(1160, F - 150, 230, 1, True); text('?', 1580, 420, 330 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): classroom(); table(650, F, 520, 130); marshmallow(530, F - 130, 210, 1, True); marshmallow(780, F - 130, 210, 1, True); person(230, F, 430, 'stand', look='kid', to='think', u=.6, mood=0)
