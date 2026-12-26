"""m93 She framed the only C she ever got - 16:9, People You Know 6."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):
    office(); u = eo(seg(t, 0, .4)); stage_glow(1180, 520, 480, GOLD, .5 * u); grade(1180, 535, 330 * (.9 + .1 * u), 1, 'C', .02 * math.sin(t * 2.5), True); person(560, F, 580, 'stand', look='woman', to='point', u=.5 + .5 * u, mood=1); ring(1180, 565, 160, t, .7, .6, GOLD)
def s1(t):      # the paper comes back; then the hallway
    c = Q(1, 'she') - .15
    if t < c: classroom(''); person(450, F, 580, 'stand', look='woman', to='carry', u=.9, mood=-1); k, a = pop(t, S(1) + .1); grade(1200, 540, 360 * k, a, 'C', .05 * math.sin(t * 3)); return
    office(); w = math.sin(t * 6); door(1560, F, 260, 460, 1, WHITE, 0); person(880, F, 600, 'huddle', look='woman', to='slump', u=.3 + .1 * w, mood=-1); grade(1240, F - 60, 110, 1, 'C', .5)
    for i in range(3): q = (t * .9 + i / 3) % 1; P.quiet += 1; circle(1010 + 16 * i, F - 285 + 190 * q, 11, BLUE, math.sin(q * math.pi)); P.quiet -= 1
def s2(t):      # red pen across the top
    classroom(''); u = seg(t, S(2) + .3, S(3) - .5); w = math.sin(t * 15); person(400, F, 580, 'stand', look='grandad', to='point', u=.8 + .05 * w); grade(1100, 540, 380, 1, 'C', .015 * math.sin(t * 4)); pencil(870 + 440 * u, 375 + 9 * w, 250, 1, -.9); k, a = Q.pop(t, 2, 'you')
    if a > 0: text('CHECK', 1590, 440, 170 * k, RED, a, outline=12); text('YOUR WORK', 1590, 600, 105, WHITE, a, outline=9)
def s3(t):      # hammer time
    livingroom(night=1, window=False); h = Q.u(t, 3, 'hung', .5, .3); w = abs(math.sin(t * 9)); y = lerp(560, 480, h); desk(1150, F, 520); person(610, F, 580, 'stand', look='woman', to='cheer' if h <= 0 else 'point', u=.55 + .1 * w if h <= 0 else .95, mood=1); stage_glow(1150, 480, 340, GOLD, .5 * h); grade(lerp(840, 1150, h), y, lerp(200, 240, h), 1, 'C', .12 * (1 - h) + .03 * math.sin(t * 5), True)
def s4(t):      # clients come and point
    office(); u = eo(seg(t, S(4), S(4) + .4)); stage_glow(960, 500, 420, GOLD, .4); grade(960, 510, 290, 1, 'C', .02 * math.sin(t * 3), True)
    for i, (x, l, f) in enumerate(((330, 'man', 1), (600, 'mom', 1), (1330, 'boss', -1), (1600, 'friend', -1))): k, a = pop(t, S(4) + .5 + .3 * i); person(x + (1 - min(1, k)) * -60 * f, F, 550, 'stand', look=l, face=f, to='point', u=.6 + .3 * abs(math.sin(t * 3 + i)), a=a)
def s5(t):      # two ticks beside her report
    office(); person(430, F, 580, 'stand', look='woman', to='point', u=.8, mood=1); papers(1010, 550, 300, 1, .02 * math.sin(t * 3)); b = Q.u(t, 5, 'check', .4, .1); d = Q.u(t, 5, 'twice', .4, .1)
    for x, v in ((1400, b), (1680, d)): stage_glow(x, 540, 170, ACC, .4 * v); tick(x, 540, 120 * max(.01, v), 1, ACC, v, 50)
def s6(t):      # the professor walks in
    office(); d = Q.u(t, 6, 'professor', .5, .4); door(1600, F, 270, 520, 1, WHITE, d, True); p = eo(seg(t, Q(6, 'professor'), Q(6, 'client') + .3)); person(lerp(1590, 1320, p), F, 570, 'walk' if p < .97 else 'stand', look='grandad', face=-1, to='point' if p >= .97 else None, u=Q.u(t, 6, 'looked', .4), a=d); person(400, F, 580, 'stand', look='woman', mood=1); stage_glow(860, 560, 380, GOLD, .5 * Q.u(t, 6, 'frame', .5)); grade(860, 575, 245, 1, 'C', 0, True)
    k, a = Q.pop(t, 6, 'remember')
    if a > 0: bubble('I REMEMBER THAT C', 900, 325, 500 * k, 130 * k, a, tail=1)
def s7(t):
    livingroom(night=1, window=False); k, a = pop(t, S(7)); stage_glow(960, 520, 560, GOLD, .7); grade(960, 540, 340 * k, a, 'C', .02 * math.sin(t * 3), True); person(420, F, 560, 'stand', look='woman', to='cheer', u=.5 + .3 * math.sin(t * 6), mood=1); person(1500, F, 560, 'stand', look='grandad', face=-1, to='cheer', u=.5 + .3 * math.sin(t * 6 + 1), mood=1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): office(); stage_glow(740, F - 240, 420, GOLD, .5); person(290, F, 500, 'stand', look='woman', to='point', u=.9, mood=1); grade(740, F - 250, 280, 1, 'C', 0, True)
