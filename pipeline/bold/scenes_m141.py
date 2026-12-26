"""m141 The subway fall - 16:9, What People Really Do 13. True: papers in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def fallen(x, y, h, look, rot=1.0, mood=-1, face=1):
    """someone lying on the floor on their back, feet at x (rot 1 = flat, 0 = standing)."""
    c = P.c; c.save(); c.translate(x, y - .06 * h * rot); c.rotate(-math.pi / 2 * rot * face); P.noshadow = rot > .3; person(0, 0, h, 'stand', look=look, mood=mood, face=face, bob=False); P.noshadow = False; c.restore()
def helper(x, look, t, face=1, h=560): person(x, F, h, 'kneel', look=look, face=face, to='push', u=.12 + .06 * math.sin(t * 5), mood=0)
def s0(t):      # down, and someone is already there
    train(1, t); fallen(1130, F, 520, 'major'); cane(1250, F, 300, 1, 1.2); u = eo(seg(t, 0, 1.0)); person(lerp(120, 420, u), F, 560, 'run' if u < .97 else 'kneel', look='driver', mood=0); person(1620, F, 560, 'stand', look='woman', face=-1, to='point', u=.7 + .15 * math.sin(t * 6), mood=0); text(f'{min(5, 2 + int(3.01 * seg(t, 0, 1.6)))} SEC', 960, 330, 240, ACC, 1, outline=15)
def s1(t):      # nobody moves for the other
    train(1, t); fallen(1130, F, 520, 'poor'); n = int(lerp(5, 109, eo(seg(t, S(1), Q(1, 'minutes') + .3)))); text(f'{n // 60}:{n % 60:02d}', 960, 330, 260, RED, 1, outline=16); [person(x, F, 560, 'stand', look=l, face=f, mood=0) for x, l, f in ((260, 'boss', -1), (1500, 'woman', 1), (1730, 'student', 1))]
def s2(t):      # both of them act
    train(1, t); a_ = Q.u(t, 2, 'acting', .25, .1); r = eio(seg(t, Q(2, 'collapsed') - .3, Q(2, 'collapsed') + .4)) * (1 - eio(seg(t, Q(2, 'acting') - .3, Q(2, 'acting') + .2)))
    if a_ > 0: [stage_glow(x, 480, 330, GOLD, .55 * a_) for x in (640, 1400)]
    for x, l in ((640, 'major'), (1400, 'poor')): fallen(x, F, 540, l, r, 1 if a_ > 0 else -1)
    if a_ > 0: clap(1020, 470, 330 * a_, t)
def clap(x, y, w, t):
    if w < 4 or P.glow: return
    frect(x - w / 2, y - w * .22, w, w * .62, 10, (.16, .17, .21), 1); text('ACTORS', x, y + w * .10, w * .24, WHITE, 1); c = P.c; c.save(); c.translate(x - w / 2, y - w * .24); c.rotate(-.30 * abs(math.sin(t * 4))); frect(0, -w * .14, w, w * .14, 6, (.93, .93, .92), 1); [poly([(w * (.08 + .2 * i), -w * .14), (w * (.18 + .2 * i), -w * .14), (w * (.12 + .2 * i), 0), (w * (.02 + .2 * i), 0)], (.16, .17, .21), 1, 0, (.16, .17, .21)) for i in range(5)]; c.restore()
def s3(t):      # cane: almost always
    train(1, t); h = Q.u(t, 3, 'strangers', .3, .1); n = int(62 * eo(seg(t, Q(3, 'helped'), Q(3, 'times')))); person(560, F, 560, 'stand', look='major', to='carry', u=.4, mood=1 if h > 0 else 0); cane(735, F, 330); [person(x, F, 560, 'stand', look=l, a=h, face=f, to='carry', u=.6 + .1 * math.sin(t * 5), mood=1) for x, l, f in ((330, 'driver', 1), (960, 'nurse', -1))]
    text(f'{n}', 1420, 360, 300, ACC, 1 if n > 0 else 0, outline=17); text('OF 65', 1420, 560, 140, WHITE, 1 if n > 0 else 0, outline=11)
def s4(t):      # the bottle
    train(1, t); k, a = Q.pop(t, 4, 'bottle'); person(620, F, 580, 'stand', look='poor', to='slump', u=.25 + .12 * math.sin(t * 2.4), mood=-1); [puff(700 + 60 * q, 330 - 110 * q, 40 + 40 * q, (.70, .84, .46), .5 * (1 - q)) for q in ((t * .7 + i / 4) % 1 for i in range(4))] if not P.glow else None; bagbottle(1230, F - 10, 500 * max(.01, k), a, .05 * math.sin(t * 3)); person(1660, F, 560, 'walk' if t > Q(4, 'alcohol') else 'stand', look='woman', mood=-1)
def s5(t):      # half
    train(1, t); g = Q.u(t, 5, 'half', .25, .1); fallen(1100, F, 460, 'poor'); [person(x, F, 540, 'stand' if l_ else 'walk', look=l, face=(1 if x < 900 else -1) * (1 if l_ else -1), to='carry' if l_ and g > 0 else None, u=.6, mood=0) for x, l, l_ in ((190, 'boss', False), (430, 'driver', True), (1420, 'nurse', True), (1690, 'woman', False))]; k, a = Q.pop(t, 5, 'half'); text('HALF', 920, 330, 270 * k, RED, a, outline=16)
def s6(t):      # same fall, two objects
    train(1, t); d = Q.u(t, 6, 'different', .3, .1); s_ = eio(seg(t, Q(6, 'fall') - .2, Q(6, 'fall') + .3)); fallen(760, F, 480, 'major', s_); fallen(1560, F, 480, 'poor', s_); person(170, F, 520, 'kneel', look='nurse', to='push', u=.12 + .05 * math.sin(t * 5), mood=0, a=max(.001, d)) if d > 0 else None; person(1700 + 40 * d, F, 540, 'walk', look='boss', mood=0, a=max(.001, d)) if d > 0 else None; ln(960, 330, 960, F, (.6, .64, .7), .6, 6); cane(560, 660, 380 * max(.01, d), d, .1 * math.sin(t * 3)) if d > 0 else None; bagbottle(1360, 660, 380 * max(.01, d), d, .06 * math.sin(t * 3)) if d > 0 else None
def s7(t):      # you, on the train
    train(1, t); p_ = Q.u(t, 7, 'past', .3, .2); fallen(620, F, 420, 'major'); fallen(1720, F, 420, 'poor'); person(lerp(860, 1000, seg(t, S(7), S(7) + 2)), F, 580, 'walk' if p_ <= 0 else 'stand', kind='you', to='think' if p_ > 0 else None, u=.6); cane(400, 640, 330, 1, .1 * math.sin(t * 3)); bagbottle(1580, 640, 330, 1); k, a = Q.pop(t, 7, 'past'); text('?', 1230, 380, 260 * k, GOLD, a, outline=15)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): train(1, 1); fallen(880, F, 480, 'major'); person(230, F, 520, 'kneel', look='driver', to='push', u=.15, mood=0); cane(930, F, 260, 1, .3)
