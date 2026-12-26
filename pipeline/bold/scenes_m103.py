"""m103 He drove his city bus to Florida - 16:9, What People Really Do 12. True: William Cimillo, 1947."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

GREEN = (.30, .58, .46)
def nyc(x, y, w, face=1, openp=1.0, roll=0.0, s='NEW YORK'): return bus(x, y, w, 1, openp, roll, face, s, GREEN)
def s0(t):      # a New York bus rolls onto the sand
    beach(sea=.86); palm(1400, F + 10, 560); u = eo(seg(t, -.4, 1.0)); x = lerp(420, 760, u); dx = nyc(x, F + 10, 1080, roll=-9 * u); person(dx, F - 36, 370, 'stand', look='driver', to='cheer', u=.35 + .2 * abs(math.sin(t * 6)), mood=1); k, a = Q.pop(t, 0, 'florida', .3); signpost(1560, F + 20, 420, 'FLORIDA', 1)
def s1(t):      # the same road for 17 years, then left
    street(); l = Q.u(t, 1, 'turned', .5, .2); o = Q.u(t, 1, 'one', .3, .2)
    if o <= 0: x = -500 + ((t - S(1)) * 900 + 900) % 2900; nyc(x, F + 10, 900, 1, 0, t * 9); n = 1 + int(16 * eo(seg(t, S(1), S(1) + 1.3))); text(str(n), 1000, 290, 250, GOLD, 1, outline=16); text('YEARS', 1330, 300, 150, WHITE, 1, outline=11)
    else: signpost(1570, F + 30, 420, 'BRONX', 1, 1); signpost(350, F + 30, 420, 'SOUTH', 1, -1, (.62, .30, .22)); x = lerp(1040, 960, l) - 220 * eio(seg(t, Q(1, 'turned') + .3, S(2) + .2)); nyc(x, F + 10, 820, -1 if l > .5 else 1, 0, t * 9); stage_glow(290, F - 300, 300, GOLD, .7 * l)
def s2(t):      # eggs in New Jersey, then the President's front lawn
    p = Q.u(t, 2, 'parked', .3, .5)
    if p <= 0: diner(nx=1300); chair(560); person(560, F, 590, 'sit', look='driver', to='carry', u=.4 + .15 * math.sin(t * 6), mood=1); y = table(900, F, 640, 200); eggs(830, y, 330, 1, t); mug(1110, y, 140, 1, t=t); signpost(1580, F, 430, 'NEW JERSEY', 1, 1)
    else: whitehouse(); x = lerp(560, 700, eo(seg(t, Q(2, 'parked') - .5, Q(2, 'parked') + .5))); dx = nyc(x, F + 30, 900, roll=3); person(dx, F - 10, 310, 'stand', look='driver', to='cheer', u=.3, mood=1); person(1420, F + 30, 560, 'stand', look='police', face=-1, to='refuse', u=.6 + .2 * math.sin(t * 6)); k, a = Q.pop(t, 2, 'house', .3); text('?', 1650, 400, 260 * k, RED, a, outline=15)
def s3(t):      # day three: the sea
    beach(sea=.42); palm(170, F, 560); nyc(420, F - 30, 560, 1, 1, 0, ''); u = seg(t, S(3), S(4)); swimmer(lerp(1000, 1350, u), F - 10, 300, t=t); m = Q.u(t, 3, 'thirteen', .3); d = 1 + int(2.99 * seg(t, S(3), S(3) + .7)); cal_page(1000, 380, 320, 1 - m, .03 * math.sin(t * 4), 'DAY', str(d))
    if m > 0: text('1,300', 1180, 340, 250, GOLD, m, outline=16); text('MILES', 1590, 350, 140, WHITE, m, outline=11)
def s4(t):      # the boss reads it
    office(); person(420, F, 590, 'stand', look='boss', to='refuse' if t > Q(4, 'fifty') else 'think', u=.8, mood=-1); u = eo(seg(t, S(4) + .1, S(4) + .6)); f = Q.u(t, 4, 'fifty', .3); telegram(lerp(1900, 1160, u), 500, 620, 1, .04 * math.sin(t * 3) + .3 * (1 - u), ('SEND', '$50') if f > 0 else ('SEND', '...')); [note(1600, 640 - 70 * i, 200, f, .1 * math.sin(t * 4 + i), '20') for i in range(0)]
def s5(t):      # two detectives, and a cheering crowd
    street(); c = Q.u(t, 5, 'hundreds', .4, .2); ch = t > Q(5, 'cheering') - .3; x = lerp(500, 960, eo(seg(t, S(5), S(5) + 2.2)))
    for i, (xx, l) in enumerate(((120, 'mom'), (300, 'worker'), (1600, 'woman'), (1790, 'student'), (1420, 'cook'), (480, 'friend'))): person(xx, F, 500, 'stand', look=l, face=1 if xx < 960 else -1, to='cheer' if ch else 'talk', u=.3 + .5 * abs(math.sin(t * 6 + i)), a=max(.02, c), mood=1)
    walk = 'walk' if x < 950 else 'stand'; person(x - 200, F + 20, 590, walk, look='boss'); person(x + 200, F + 20, 590, walk, look='boss'); person(x, F + 20, 590, walk, look='driver', to='cheer' if ch else 'slump', u=.5, mood=1 if ch else -1); stage_glow(960, F - 300, 420, GOLD, .6 * ch)
def s6(t):      # charges torn up, the key back in his hand
    office(); j = Q.u(t, 6, 'job', .4, .5); person(420, F, 590, 'stand', look='driver', to='cheer' if j > 0 else 'slump', u=.4 + .1 * math.sin(t * 6), mood=1 if j > 0 else -1); person(1540, F, 590, 'stand', look='boss', face=-1, to='carry', u=.8, mood=1 if j > 0 else None)
    if j <= 0:
        def ch(): newspaper(960, 500, 430, 1, 'STOLEN BUS')
        torn(960, 500, 430, Q.u(t, 6, 'dropped', .6), ch)
    else: u = eio(j); stage_glow(960, 480, 330, GOLD, .7); key(lerp(1300, 960, u), 480 + 10 * math.sin(t * 5), 420, 1, .1 * math.sin(t * 4))
def s7(t):      # 350 people, 44 seats
    street(); dx = nyc(1330, F + 6, 1060, -1); person(dx, F - 40, 360, 'stand', look='driver', face=-1, to='cheer', u=.4 + .2 * abs(math.sin(t * 6)), mood=1); n = int(350 * eo(seg(t, Q(7, 'three') - .2, Q(7, 'fifty') + .2))); f = Q.u(t, 7, 'forty', .3, .1)
    for i, l in enumerate(('girl', 'student', 'mom', 'student2', 'woman', 'friend')): person(lerp(110, 770 - 130 * i, eo(seg(t, S(7) + .1 * i, S(7) + 1.4 + .1 * i))), F + 20, 440, 'run' if t < S(7) + 1.3 else 'push', look=l, mood=1, a=max(.02, seg(t, S(7) + .1 * i, S(7) + .3 + .1 * i)))
    if f <= 0: text(str(max(1, n)), 420, 260, 240, GOLD, 1, outline=16)
    else: text('44 SEATS', 470, 260, 210 * f, RED, f, outline=15)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): beach(sea=.42); palm(170, F, 520); dx = nyc(520, F + 10, 820); person(dx, F - 30, 290, 'stand', look='driver', to='cheer', u=.4, mood=1)
