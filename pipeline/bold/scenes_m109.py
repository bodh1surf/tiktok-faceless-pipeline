"""m109 He gave away eight billion dollars secretly - 16:9, It Really Happened 2. True: Chuck Feeney."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # money goes out of the back door, a finger on his lips
    street(); u = seg(t, 0, 2.2); person(420, F, 590, 'stand', look='grandad', to='refuse', u=.55 + .1 * math.sin(t * 4), mood=1); building(1570, F, 420, 5, 1, (.24, .34, .46)); n = 8 * eo(seg(t, 0, 1.3))
    for i in range(7): q = (t * .55 + i / 7) % 1; note(lerp(640, 1420, q), 600 - 150 * math.sin(math.pi * q) + 20 * math.sin(t * 5 + i), 170, min(1, 6 * q * (1 - q)), .25 * math.sin(t * 4 + i), '')
    text(f'${max(1, int(n + .01))} BILLION', 930, 300, 165, GOLD, 1, outline=14)
def s1(t):      # duty free shops
    airport(plane=True); k = eo(seg(t, S(1) + .1, S(1) + .5)); dx = 1330; shop('DUTY FREE', 1, dx) if k > 0 else None; x = lerp(200, 520, eo(seg(t, S(1), S(1) + 1.2))); person(x, F, 590, 'walk' if x < 515 else 'stand', look='boss', to='cheer' if k > 0 else 'stand', u=.3 * k, mood=1); stage_glow(1330, F - 260, 420, GOLD, .4 * k)
    if k <= 0: suitcase(x + 170, F, 170)
    w = lerp(520, 740, seg(t, S(1) + .8, S(2))); person(w + 170, F + 30, 470, 'walk', look='mom', a=eo(seg(t, S(1) + .8, S(1) + 1.1)), mood=1)      # a traveller heads for the shop
def s2(t):      # the whole stake, handed over at night
    office(); g = eio(seg(t, Q(2, 'handed') - .2, Q(2, 'stake') + .6)); person(400, F, 590, 'stand', look='boss', to='carry', u=.85, mood=1); person(1600, F, 590, 'stand', look='mom', face=-1, to='carry', u=.8 * g, mood=1); desk(1000, F, 700); x = lerp(700, 1300, g); folder(x, 520 - 60 * math.sin(math.pi * g), 380, 1, 'SHARES'); m = Q.u(t, 2, 'five', .3, .1)
    if m > 0: text('$500M', 1000, 270, 190 * m, GOLD, m, outline=14)
def s3(t):      # two partners, none the wiser
    office(); o = Q.u(t, 3, 'owned', .4, .2); y = table(960, F, 760, 190); person(440, F, 590, 'stand', look='man', to='talk', u=.5 + .3 * math.sin(t * 6), mood=1); person(1480, F, 590, 'stand', look='woman', face=-1, to='talk', u=.5 - .3 * math.sin(t * 6), mood=1); folder(960, y - 130, 340, 1, 'OWNER'); stamp('0%', 960, y - 105, 250, Q.u(t, 3, 'longer', .25)); k, a = Q.pop(t, 3, 'know'); text('?', 720, 300, 200 * k, RED, a, outline=14); text('?', 1200, 300, 200 * k, RED, a, outline=14)
def s4(t):      # no house, no car, a $10 watch
    street(); w = Q.u(t, 4, 'wore', .4, .2); f = Q.u(t, 4, 'flew', .4, .2)
    if f <= 0: person(330, F, 590, 'stand', look='grandad', to='refuse', u=.4, mood=1); h = Q.u(t, 4, 'house', .3); c = Q.u(t, 4, 'car', .3); house(860, F - 10, 1.5, 1, WHITE); car2(1460, F, 480); cross(860, F - 170, 120 * h, 1, RED, h, 30); cross(1460, F - 110, 110 * c, 1, RED, c, 30)
    elif w <= 0: airport(); person(lerp(300, 620, seg(t, Q(4, 'flew') - .2, Q(4, 'wore'))), F, 590, 'walk', look='grandad', mood=1); text('COACH', 1320, 420, 250, GOLD, f, outline=15); suitcase(200, F, 170, 1 - f)
    else: person(420, F, 590, 'stand', look='grandad', to='carry', u=.7, mood=1); stage_glow(1100, 500, 420, GOLD, .6 * w); watch(1080, 500, 400 * w, w, '10:58', ); text('$10', 1580, 480, 280 * w, GOLD, w, outline=16)
def s5(t):      # eight billion out, two million left
    street(); k = Q.u(t, 5, 'kept', .4, .2); person(360, F, 590, 'stand', look='grandad', to='cheer', u=.35 + .1 * math.sin(t * 6), mood=1)
    if k <= 0: [note(660 + ((i * 130 + t * 420) % 1080), 500 + 60 * (i % 4) + 30 * math.sin(t * 5 + i), 190, 1, .3 * math.sin(t * 4 + i), '') for i in range(9)]; text('$8 BILLION', 1180, 310, 200, GOLD, 1, outline=14)
    else: text('$8,000,000,000', 1180, 330, 150, (.62, .62, .60), 1, outline=10); ln(790, 330, lerp(790, 1580, k), 330, RED, 1, 14); text('$2,000,000', 1180, 560, 260 * k, GOLD, k, outline=16)
def s6(t):      # the front page
    street(); a = Q.u(t, 6, 'admitted', .3); u = eo(seg(t, S(6), S(6) + .6)); person(400, F, 590, 'stand', look='grandad', to='talk', u=.6 + .2 * math.sin(t * 5), mood=1); newspaper(1080, 500 + 300 * (1 - u), 400, 1, 'IT WAS ME', -.05 + .02 * math.sin(t * 3)); l = Q.u(t, 6, 'lawsuit', .4, .1); gavel(1500, F, 330 * max(.05, l), 1, abs(math.sin(t * 5))) if l > 0 else None
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): street(); person(260, F, 520, 'stand', look='grandad', to='refuse', u=.55, mood=1); [note(560 + 110 * (i % 3), F - 90 - 95 * i, 230, 1, .2 * (-1) ** i, '') for i in range(4)]; stage_glow(620, F - 220, 300, GOLD, .5)
