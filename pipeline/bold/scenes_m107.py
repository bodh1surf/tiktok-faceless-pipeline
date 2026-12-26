"""m107 Eleven birthdays, one wrong number - 16:9, People You Know 10."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # her birthday text, answered by a stranger
    livingroom(night=.5, window=False); inhand(person(330, F, 580, 'stand', look='woman', to='phone', u=.8, mood=1)); u = eo(seg(t, .05, .4)); chat(850, F + 10, 440, ((1, 'HAPPY B-DAY!', 1), (-1, 'YOU TOO!', u)), 1, 'MIA'); k, a = Q.pop(t, 0, 'wrong'); text('?', 1150, 330, 250 * k, RED, a, outline=16)
    with at(1530, 470, 1 + .03 * math.sin(t * 4)): text('11', 1530, 420, 330, GOLD, 1, outline=16); text('YEARS', 1530, 620, 130, WHITE, 1, outline=11)
def s1(t):      # one birthday, two friends; then only texts; then a new number
    livingroom(night=.4); u = Q.u(t, 1, 'every', .4); g = Q.u(t, 1, 'changed', .4, .2); w = abs(math.sin(t * 5)); inhand(person(lerp(560, 330, u), F, 580, 'stand', look='woman', to='phone' if u > 0 else 'cheer', u=.8 * u if u > 0 else .3 + .1 * w, mood=1), a=u); person(lerp(1360, 1600, u), F, 580, 'stand', look='waitress', face=-1, to='carry' if u > 0 else 'cheer', u=.6 * u if u > 0 else .3 + .1 * w, mood=1)
    if u < 1: y = table(960, F, 420, 170, 1 - u); cake(960, y, 300, 1 - u, t, 3)
    if u > 0: chat(900, F + 10, 430, ((1, 'HAPPY B-DAY!', Q.u(t, 1, 'texted', .3)),), u, 'MIA', g)
    if g > 0: phone_call(1390, F - 260, 120, g, '', t, True)
def s2(t):      # the text flies to a stranger
    livingroom(night=.5); inhand(person(300, F, 580, 'stand', look='woman', to='phone', u=.8, mood=1)); u = eio(Q.u(t, 2, 'texts', 1.1)); s = Q.u(t, 2, 'stranger', .3, .2); inhand(person(1520, F, 590, 'stand', look='dad', face=-1, to='phone' if u > .8 else 'stand', u=.8, mood=0), a=1.0 * (u > .85)); x = lerp(520, 1240, u); y = 520 - 190 * math.sin(math.pi * u); 
    for i in range(6): xx = x - 70 * i - 150; circle(xx, y + 12 * i, 9 - i, GOLD, (.8 - .12 * i) * (0 < u < 1)) if 8 > i and xx > 430 else None
    letter(x, y + 8 * math.sin(t * 5), 330, 1, -.12 + .16 * u + .03 * math.sin(t * 4), 'HAPPY', 'BIRTHDAY'); stage_glow(1500, F - 300, 330, GOLD, .5 * s)
    if s > 0: text('WHO?', 1160, 300, 150 * s, RED, s, outline=12)
def s3(t):      # he could say wrong number. He writes back
    kitchen(); w = Q.u(t, 3, 'wrote', .4); inhand(person(420, F, 590, 'stand', look='dad', to='think' if w <= 0 else 'phone', u=.8, mood=1 if w > 0 else None), a=1.0 * (w > 0)); c = Q.u(t, 3, 'wrong', .3); chat(1010, F + 10, 430, ((-1, 'HAPPY B-DAY!', 1), (1, 'WHO IS THIS?' if w <= 0 else 'YOU TOO!', c if w <= 0 else w)), 1, 'UNKNOWN')
    if 0 < c and w <= 0: cross(1010, F - 170, 80 * Q.u(t, 3, 'number', .3), 1, RED, 1, 24)
    cake(1530, F, 330 * (.6 + .4 * w), max(.02, w), t, 3); stage_glow(1010, F - 260, 420, GOLD, .5 * w)
def s4(t):      # eleven cakes, one after another
    kitchen(); n = seg(t, S(4), S(4) + 2.0) * 11; y = table(900, F + 20, 1700, 180); person(lerp(180, 1500, n / 11), F - 30, 560, 'walk' if n < 11 else 'stand', look='woman', to='carry', u=.7, mood=1); table(900, F + 20, 1700, 180)
    for i in range(11): k = eb(seg(n, i, i + 1)); cake(150 + 150 * i, y, 138 * k, min(1, k), t + i, 1)
    text(str(max(1, int(n))), 1740, 340, 230, GOLD, 1, outline=15)
def s5(t):      # she calls, a man answers
    livingroom(night=.5, window=False); m = Q.u(t, 5, 'man', .3, .2); inhand(person(380, F, 580, 'stand', look='woman', to='phone', u=.9, mood=0 if m <= 0 else -1)); phone_call(890, F, 290, 1, 'MIA', t, m > 0); inhand(person(lerp(1840, 1530, m), F, 590, 'stand', look='dad', face=-1, to='phone', u=.9, a=max(.02, m), mood=1), a=m); [ring(890, F - 280, 160, t, S(5) + .5 * i, .7, ACC) for i in range(4)] if m <= 0 else None
    if m > 0: bubble('HELLO?', 1230, 300, 330 * m, 140 * m, m, tail=1)
def s6(t):      # you needed someone to
    livingroom(night=.7); n = Q.u(t, 6, 'needed', .5, .2); inhand(person(420, F, 590, 'stand', look='dad', to='phone', u=.9, mood=1)); sofa(1480, F, 520); inhand(person(1440, F - 50, 540, 'sit', look='woman', face=-1, to='phone', u=.9, mood=1 if n > 0 else -1)); stage_glow(940, F - 300, 400, GOLD, .6 * n); heart(950, F - 150 + 10 * math.sin(t * 4), 120 * n * (1 + .06 * math.sin(t * 6)), n); u = eo(seg(t, S(6) + .5, S(6) + .8)); bubble('I KEPT ANSWERING' if n <= 0 else 'YOU NEEDED SOMEONE', 900, 330, 620 * u, 150 * u, u)
def s7(t):      # coffee, at last
    diner(nx=960, name='CAFE'); w = math.sin(t * 5); chair(480); person(480, F, 580, 'sit', look='woman', to='talk', u=.5 + .2 * w, mood=1); chair(1440, F, 1, -1); person(1440, F, 580, 'sit', look='dad', face=-1, to='talk', u=.5 - .2 * w, mood=1); y = table(960, F, 700, 200); stage_glow(960, y - 90, 380, GOLD, .6); mug(740, y, 130, 1, (.86, .38, .36), t=t); mug(1180, y, 130, 1, (.36, .60, .80), t=t + 1); cake(960, y, 230, 1, t, 3)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): livingroom(night=.5, window=False); inhand(person(240, F, 480, 'stand', look='woman', to='phone', u=.8, mood=1)); cake(620, F, 360, 1, 0, 3); stage_glow(620, F - 160, 300, GOLD, .5)
