"""m80 Your TV costs twenty-seven work weeks - 16:9, bold look, second-audit objects."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
def couch_you(x=480, w=700, **k): sofa(x, F, w); person(x, F, 560, 'sit', 'you', **k)

def s0(t):
    livingroom(night=1); couch_you(); y = tv(1230, F, 600, 1, .4 + .3 * math.sin(t * 8)); k, a = pop(t, .15)
    with at(1230, y, k): text('27', 1230, y - 45, 240, GOLD, a, outline=14); text('WEEKS', 1230, y + 110, 95, WHITE, a, outline=8)
    cal_stack(1690, F, 190, 3 + int(20 * eo(seg(t, 0, 1.4))))
def s1(t):
    livingroom(); u = Q.u(t, 1, 'time', .14, .16); person(420, F, 560, 'stand', 'you', to='point', u=eo(seg(t, S(1), S(1) + .4)))
    if u < 1: note(1150, 480, 640, 1 - u, -.05); cross(1150, 480, 190, seg(t, Q(1, 'dollars') - .1, Q(1, 'dollars') + .3), RED, 1 - u, 56)
    if u > 0: stage_glow(1150, 490, 480, GOLD, .5 * u); circle(1150, 490, 270 * u, (.12, .10, .05), u); clock(1150, 490, 270 * u, t * 2, u, GOLD, 1.5)
def s2(t):
    d = seg(t, S(2), S(3)); livingroom(night=d); couch_you(); y = tv(1330, F, 700, 1, .4 + .4 * math.sin(t * 9)); k, a = Q.pop(t, 2, 'three'); n = 1 + int(2.99 * seg(t, S(2), Q(2, 'three') + .35))
    with at(1330, y, k): text(str(n), 1330, y - 40, 300, GOLD, 1, outline=12); text('HOURS A DAY', 1330, y + 130, 90, WHITE, 1, outline=8)
def s3(t):      # the days pile up around him and he doesn't move
    d = S(3); livingroom(night=1); couch_you(400, 600); v = eo(seg(t, d + .1, Q(3, 'ninety') + .4))
    for i in range(34):
        r = random.Random(i); t0 = d + .05 * i; q = seg(t, t0, t0 + .5)
        x = 70 + r.random() * 760; x += (180 if x > 400 else -170) * (abs(x - 400) < 150 and i < 26)
        if q > 0: y1 = F - 30 - 26 * (i // 7) * (1 - abs(x - 430) / 700); cal_page(x, lerp(250, y1, q * q), 104, min(1, q * 4), (r.random() - .5) * (1.2 + 3 * (1 - q)))
    text(f'{int(1095 * v):,}', 1330, 390, 400, GOLD, 1, outline=16); text('HOURS A YEAR', 1330, 690, 140, WHITE, 1, outline=10)
def s4(t):
    office(); desk(700, w=460, laptop=True); chair(430); person(430, F, 560, 'sit', 'you'); u = Q.u(t, 4, 'twenty', 1.0, .3); n = 1 + int(26 * u)
    if u > 0: cal_stack(1330, F, 215, n, 1, 'WORK WEEK', str(n)); return
    for i, d in enumerate(('MON', 'TUE', 'WED', 'THU', 'FRI')):
        k, a = pop(t, S(4) + .1 + .26 * i)
        with at(1040 + 165 * i, F - 70, k): cal_page(1040 + 165 * i, F - 70, 150, a, .05 * math.sin(t * 5 + i), d, '8 H')
    h = 8 * min(5, 1 + int(max(0, t - S(4) - .1) / .26)); text(f'{h} HOURS', 1370, 450, 230 * (1 + .05 * math.sin(t * 6)), GOLD, 1, outline=13)
def s5(t):
    c = Q(5, 'sitting') - .15
    if t < c:      # the year fills up
        livingroom(night=1, window=False); n = int(27 * eo(seg(t, S(5), Q(5, 'year')))); frect(330, 200, 1260, 440, 20, (.05, .06, .08))
        for i in range(52): x, y = 365 + (i % 13) * 92, 228 + (i // 13) * 98; k = 1.12 if i == n - 1 else 1; frect(x, y, 78 * k, 82 * k, 7, RED if i < n else (.26, .28, .32))
        text(f'{n} OF 52 WEEKS', 960, 718, 130, GOLD, 1, outline=10); return
    livingroom(night=1, window=False); couch_you(480, 680); out = seg(t, c + .75, c + 1.6); door(1560, F, 270, 520, 1, WHITE, 1, True)      # his friend asks, waits, and goes without him
    person(lerp(1320, 1560, out), F, lerp(560, 480, out), 'stand' if out <= 0 else 'walk', look='friend', face=-1 if out <= 0 else 1, to='cheer' if out <= 0 else None, u=.35 + .2 * math.sin(t * 9), a=1 - seg(out, .8, 1), mood=1 if out <= 0 else -1)
    bubble('COMING?', 1010, 330, 460, 160, 1 - seg(out, 0, .3), tail=1)
def s6(t):
    b = Q.u(t, 6, 'build', .4, .2)
    if b < .5:
        livingroom(); person(430, F, 560, 'talk', 'you'); person(1560, F, 540, 'stand', look='woman', face=-1, to='cheer', u=.5 * Q.u(t, 6, 'language', .4))
        for i, (s, x, y) in enumerate((('HOLA!', 800, 300), ('BONJOUR!', 1120, 470), ('CIAO!', 780, 620))): k, a = pop(t, S(6) + .15 + .4 * i); bubble(s, x, y, 380 * k, 140 * k, a, (WHITE, GOLD, ACC)[i])
    else: d = shop('YOURS', x=1200); w = Q.u(t, 6, 'business', .7, .3); person(d, F, 350, 'stand', 'you', face=-1, to='cheer', u=.4 + .4 * abs(math.sin(t * 7))); x = lerp(120, 560, w); person(x, F, 560, 'walk' if w < .95 else 'talk', look='woman', to='carry', u=.7, mood=1); note(x + 230, F - 330, 210, 1, .1 * math.sin(t * 5))
def s7(t):      # he gets up, switches it off and leaves, with the price hanging on the set
    livingroom(night=.6); sofa(400, F, 600); up = eio(seg(t, S(7) + .1, S(7) + .5)); off = Q.u(t, 7, 'price', .12, 0); y = tv(1410, F, 640, 1, (.5 + .3 * math.sin(t * 9)) * (1 - off))
    p = seg(t, S(7) + .4, Q(7, 'price')); x = lerp(400, 730, p); person(x, F, 580, 'sit' if up < .4 else 'walk' if p < 1 else 'stand', 'you', to='point', u=Q.u(t, 7, 'know', .3))
    remote(x + 225, F - 300, 80, Q.u(t, 7, 'know', .3), .5)
    k = Q.u(t, 7, 'know', .4, .3); r = .09 * math.sin(t * 4)
    if k > 0:
        with at(1410, y - 150, .6 + .4 * k, r): ln(1410, y - 150, 1410, y - 120, WHITE, k, 8); poly([(1410, y - 130), (1650, y - 75), (1650, y + 160), (1170, y + 160), (1170, y - 75)], WHITE, k, 8, CREAM); text('27', 1410, y - 20, 140, RED, k); text('WEEKS A YEAR', 1410, y + 100, 84, INK, k)
def s8(t):      # outside, running, weeks landing in his hands
    street(); v = Q.u(t, 8, 'nine', .4, .15); x = lerp(260, 560, seg(t, S(8), S(9))); person(x, F, 580, 'run', 'you'); person(x - 250 + 40 * math.sin(t * 2), F, 540, 'run', look='friend', mood=1)
    n = int(9 * seg(t, S(8) + .3, Q(8, 'nine') + .3))
    for i in range(9):
        q = seg(t, S(8) + .1 + .17 * i, S(8) + .9 + .17 * i)
        if 0 < q < 1: cal_page(lerp(1950, x + 210, q), 470 - 170 * math.sin(q * math.pi), 145, 1, q * 5)
    if n: stage_glow(1370, 430, 420, ACC, .4 * v); text(f'+{n}', 1370, 390, 400 * (.85 + .15 * v), ACC, 1, outline=16); text('WEEKS', 1370, 680, 150, WHITE, 1, outline=10)
def s9(t):
    livingroom(night=1, window=False); sofa(1080, F, 680); person(1080, F, 540, 'sit', look='man'); tv(1640, F, 440, 1, .4 + .4 * math.sin(t * 9)); person(330, F, 560, 'phone', 'you'); k, a = Q.pop(t, 9, 'no', .1)
    if a > 0: bubble('NO TIME!', 860, 290, 380 * k, 140 * k, a, tail=1)
    u = seg(t, S(9) + .1, S(9) + 1.2)
    if 0 < u < 1: envelope(lerp(470, 900, u), 460 - 120 * math.sin(u * math.pi), 210, math.sin(u * math.pi) ** .4, GOLD, u)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
def cover(F, T): livingroom(night=1, window=False); sofa(330, F, 520); person(330, F, 470, 'sit', 'you'); tv(810, F, 440, 1, .7)
