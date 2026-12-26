"""m102 One word added seven miles an hour - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def gauge(x, y, r, v, a=1.0, col=WHITE, label=''):
    """speedometer: v 0..80 mph."""
    circle(x, y, r, WHITE, a, 12)
    for i in range(9):
        ang = math.pi * (.85 + 1.3 * i / 8); ln(x + r * .82 * math.cos(ang), y + r * .82 * math.sin(ang), x + r * .95 * math.cos(ang), y + r * .95 * math.sin(ang), WHITE, a, 6)
    ang = math.pi * (.85 + 1.3 * v / 80); ln(x, y, x + r * .8 * math.cos(ang), y + r * .8 * math.sin(ang), col, a, 14); circle(x, y, 18, col, a)
    text(label, x, y + r * .46, r * .30, col, a, outline=8)
def crash(x, y, w, a=1.0, tilt=0.0):
    car2(x - w * .52, y, w, (.78, .34, .30), a, 1); car2(x + w * .52, y, w, (.30, .52, .78), a, -1)
def s0(t):
    street(); crash(960, F + 30, 520); k, a = pop(t, .3); k2, a2 = pop(t, .7)
    with at(560, 380, k): text('34', 560, 380, 240, (.85, .85, .88), a, outline=14)
    with at(1360, 380, k2): text('41', 1360, 380, 240, GOLD, a2, outline=14)
    person(180, F, 420, 'stand', 'you', to='think', u=.6); ring(960, F - 140, 150, t, 1.2, .7, GOLD)
def s1(t):
    classroom(''); k, a = Q.pop(t, 1, 'films'); 
    with at(960, 500, 1): crash(960, 560, 200, 1)
    for i, x in enumerate((420, 820, 1220)): person(x, F, 420, 'stand', look=('man', 'woman', 'friend')[i], face=1)
    person(1620, F, 460, 'stand', 'you', face=-1, to='cheer', u=eo(seg(t, Q(1, 'fast') - .2, Q(1, 'fast') + .4)))
def s2(t):
    classroom(''); k, a = Q.pop(t, 2, 'hit'); k2, a2 = Q.pop(t, 2, 'smashed')
    with at(640, 335, k): box(640, 335, 460, 160, WHITE, a, 7, (.93, .92, .88), 10); text('HIT', 640, 335, 100, (.10, .10, .13), a, outline=0)
    with at(1280, 335, k2): box(1280, 335, 560, 160, WHITE, a2, 7, (.95, .85, .82), 10); text('SMASHED', 1280, 335, 84, RED, a2, outline=0)
    person(640, F, 340, 'stand', look='friend'); person(1280, F, 340, 'stand', look='woman')
def s3(t):
    classroom(''); k, a = Q.pop(t, 3, 'thirty'); v = lerp(0, 34, eo(seg(t, S(3) + .3, S(3) + 1.8))); gauge(1150, 500, 250, v, 1, (.85, .85, .88), '34 MPH')
    person(480, F, 520, 'stand', look='friend', to='point', u=.7); stage_glow(1150, 520, 400, WHITE, .2)
def s4(t):
    classroom(''); k, a = Q.pop(t, 4, 'forty'); v = lerp(34, 41, eo(seg(t, S(4) + .3, S(4) + 1.0))); gauge(1150, 500, 250, v, 1, GOLD, '41 MPH')
    person(480, F, 520, 'stand', look='woman', to='point', u=.7); stage_glow(1150, 520, 500, GOLD, .5 * a)
def s5(t):
    classroom(''); k, a = Q.pop(t, 5, 'glass'); person(400, F, 520, 'stand', 'you', to='think', u=.6)
    box(1150, 560, 700, 440, WHITE, 1, 9, (.55, .70, .80), 10)
    u = eo(seg(t, Q(5, 'glass'), Q(5, 'glass') + .5))
    for j in range(7):
        ang = j * .9 + .3; ln(1150, 560, 1150 + 330 * u * math.cos(ang), 560 + 210 * u * math.sin(ang), WHITE, 1, 6)
    k2, a2 = Q.pop(t, 5, 'none'); 
    with at(1150, 560, k2): cross(1150, 560, 120, 1, RED, a2, 30)
def s6(t):
    classroom(''); k, a = Q.pop(t, 6, 'thirty'); k2, a2 = Q.pop(t, 6, 'fourteen'); p = eo(seg(t, S(6) + .3, S(6) + 1.3))
    bars(1100, F - 20, 640, [300 * p * (.32 / .32), 300 * p * (.14 / .32)], [(.80, .30, .30), GREY], 1)
    text('32%', 880, F - 360, 130, RED, a, outline=10); text('14%', 1320, F - 160 - 0, 130, GREY, a2, outline=10)
    person(380, F, 500, 'stand', 'you', to='carry', u=.6)
def s7(t):
    classroom(''); k, a = Q.pop(t, 7, 'memory'); u = eo(seg(t, S(7) + .6, S(7) + 1.8)); person(450, F, 540, 'stand', look='woman', to='point', u=.8)
    box(1100, 470, 700, 360, WHITE, 1, 8, (.95, .94, .90), 12); text('HIT', 1100, 470, 170, (.10, .10, .13), 1 - u, outline=0); text('SMASHED', 1100, 470, 120, RED, u, outline=0)
    ln(1000, 540, 1240, 540, RED, u, 8)
def s8(t):
    classroom(''); k, a = Q.pop(t, 8, 'verbs'); person(480, F, 540, 'stand', 'you', to='point', u=.8); s = lerp(1.0, .45, eo(seg(t, S(8) + .8, S(8) + 2.0)))
    with at(1200, 480, s): text('SMASHED' if s > .7 else 'HIT', 1200, 480, 190, RED if s > .7 else GOLD, 1, outline=12)
    tick(1200, 700, 150 * (1 - s) * 1.8, 1, ACC, a, 50) if s < .7 else None
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7, s8)]
def cover(F, T): street(); stage_glow(540, F - 240, 480, GOLD, .5); crash(540, F + 30, 440); text('41', 540, F - 380, 300, GOLD, 1, outline=16)
