"""m92 Three in four agreed with a wrong answer - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
LOOKS = ('man', 'woman', 'boss', 'friend')

def card(x, y, w, a=1.0, wrong=False):
    """a card with one line, and the three answer lines A B C beside it."""
    box(x, y, w, w * .8, WHITE, a, 7, (.93, .92, .88), 10); ln(x - w * .08, y - w * .26, x - w * .08, y + w * .26, (.1, .1, .12), a, 14)
    for i, (L, h) in enumerate((('A', .13), ('B', .26), ('C', .40))):
        xx = x + w * .62 + i * w * .22; ln(xx, y + w * .36, xx, y + w * .36 - h * w * 1.1, WHITE, a, 12); text(L, xx, y + w * .36 + 62, 80, (RED if wrong and L == 'B' else WHITE), a, outline=5)
def s0(t):
    classroom(''); k, a = pop(t, .3)
    for i, lk in enumerate(LOOKS): chair(270 + i * 260, F, 1, 1); person(270 + i * 260, F, 380, 'sit', look=lk, face=1)
    chair(1500, F, 1, -1); person(1500, F, 440, 'sit', 'you', face=-1, to='think', u=.6)
    with at(960, 330, k): text('75%', 960, 330, 150, GOLD, a, outline=11)
    ring(1500, F - 300, 130, t, 1.2, .7, GOLD)
def s1(t):
    classroom(''); person(330, F, 520, 'stand', 'you', to='point', u=.6); k, a = Q.pop(t, 1, 'fifty')
    with at(1100, F - 250, k): card(1000, F - 280, 420, a)
def s2(t):
    classroom(''); x0 = 260
    for i, lk in enumerate(LOOKS): person(x0 + i * 220, F, 440, 'stand', look=lk, to='point', u=eo(seg(t, S(2) + .3 + .25 * i, S(2) + .8 + .25 * i)))
    k, a = Q.pop(t, 2, 'wrong'); card(1330, F - 290, 340, 1, True)
    with at(1600, F - 430, k): cross(1600, F - 430, 100, 1, RED, a, 36)
def s3(t):
    classroom(''); stage_glow(1100, F - 300, 700, WHITE, .35 * Q.u(t, 3, 'student', .5)); k, a = Q.pop(t, 3, 'student')
    for i, lk in enumerate(LOOKS): person(250 + i * 230, F, 340, 'stand', look=lk, face=1)
    chair(1400, F, 1, -1); person(1400, F, 560, 'sit', 'you', face=-1, to='think', u=.8)
    with at(1480, F - 590, k): circle(1480, F - 590, 22, BLUE, a); circle(1478, F - 600, 8, WHITE, a * .7)
def s4(t):
    classroom(''); k, a = Q.pop(t, 4, 'three'); stage_glow(960, F - 300, 700, GOLD, .4 * a)
    for i, lk in enumerate(LOOKS): person(330 + i * 420, F, 400, 'stand', look=lk, to=('cheer' if i < 3 else None), u=.5 + .5 * math.sin(t * 5 + i))
    with at(960, 300, k): text('3 OF 4', 960, 300, 120, GOLD, a, outline=11)
def s5(t):
    classroom(''); person(330, F, 520, 'stand', 'you', to='think', u=.6)
    for i in range(9):
        k, a = pop(t, S(5) + .2 + .08 * i); red = i < 3 and t > Q(5, 'crowd') - .2
        x = 800 + (i % 3) * 300; y = F - 470 + (i // 3) * 170
        with at(x, y, k): box(x, y, 220, 130, WHITE, a, 7, (.80, .22, .22) if red else (.93, .92, .88), 10)
    text('1 IN 3', 1100, 300, 120, GOLD, Q.pop(t, 5, 'one')[1], outline=10)
def s6(t):
    classroom(''); k, a = Q.pop(t, 6, 'never'); stage_glow(1500, F - 280, 450, GOLD, .5 * a)
    for i, lk in enumerate(LOOKS[:3]): person(300 + i * 280, F, 420, 'stand', look=lk, face=1)
    person(1500, F, 560, 'stand', 'you', face=-1, to='cheer', u=.8); text('1 IN 4', 1150, 330, 140, GOLD, Q.pop(t, 6, 'only')[1], outline=10)
def s7(t):
    classroom(''); k, a = Q.pop(t, 7, 'eyes'); stage_glow(960, F - 400, 700, WHITE, .3 * a)
    with at(1100, 460, k): oval(1100, 460, 330, 170, WHITE, a, (.1, .1, .12), 10); circle(1100, 460, 120, (.30, .60, .85), a); circle(1100, 460, 52, (.05, .05, .08), a); circle(1060, 420, 22, WHITE, a)
    person(420, F, 520, 'stand', 'you', to='point', u=.5)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
def cover(F, T): classroom(''); stage_glow(540, F - 260, 480, GOLD, .5); person(200, F, 560, 'stand', 'you', to='think', u=.8); card(600, F - 260, 340, 1, True)
