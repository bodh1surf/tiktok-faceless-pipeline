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
def s3(t):
    livingroom(night=1); couch_you(420, 620); v = eo(seg(t, S(3) + .1, Q(3, 'ninety') + .4)); text(f'{int(1095 * v):,}', 1290, 390, 400, GOLD, 1, outline=16); text('HOURS A YEAR', 1290, 690, 140, WHITE, 1, outline=10)
def s4(t):
    office(); desk(700, w=460, laptop=True); chair(430); person(430, F, 560, 'sit', 'you'); u = Q.u(t, 4, 'twenty', 1.0, .3); n = 1 + int(26 * u)
    if u > 0: cal_stack(1330, F, 215, n, 1, 'WORK WEEK', str(n)); return
    for i, d in enumerate(('MON', 'TUE', 'WED', 'THU', 'FRI')):
        k, a = pop(t, S(4) + .1 + .26 * i)
        with at(1040 + 165 * i, F - 70, k): cal_page(1040 + 165 * i, F - 70, 150, a, .05 * math.sin(t * 5 + i), d, '8 H')
    h = 8 * min(5, 1 + int(max(0, t - S(4) - .1) / .26)); text(f'{h} HOURS', 1370, 450, 230 * (1 + .05 * math.sin(t * 6)), GOLD, 1, outline=13)
def s5(t):
    livingroom(night=1, window=False); couch_you(420, 620); n = int(27 * eo(seg(t, S(5), Q(5, 'year') + .2)))
    frect(855, 225, 910, 385, 18, (.05, .06, .08))
    for i in range(52): x, y = 880 + (i % 13) * 67, 250 + (i // 13) * 86; frect(x, y, 56, 72, 6, RED if i < n else (.26, .28, .32))
    text(f'{n} OF 52 WEEKS', 1310, 700, 130, GOLD, 1, outline=10)
def s6(t):
    b = Q.u(t, 6, 'build', .4, .2)
    if b < .5:
        livingroom(); person(430, F, 560, 'talk', 'you'); person(1560, F, 540, 'stand', look='woman', face=-1, to='cheer', u=.5 * Q.u(t, 6, 'language', .4))
        for i, (s, x, y) in enumerate((('HOLA!', 800, 300), ('BONJOUR!', 1120, 470), ('CIAO!', 780, 620))): k, a = pop(t, S(6) + .15 + .4 * i); bubble(s, x, y, 380 * k, 140 * k, a, (WHITE, GOLD, ACC)[i])
    else: d = shop('YOUR SHOP', x=1200); person(d, F, 330, 'talk', look='woman', face=-1); person(470, F, 560, 'stand', 'you', to='cheer', u=Q.u(t, 6, 'business', .4))
def s7(t):
    livingroom(); person(430, F, 560, 'think', 'you'); k = 1 + .02 * math.sin(t * 4); remote(1000, F, 185 * k, 1, .04 * math.sin(t * 2)); p = Q.u(t, 7, 'know', .4); r = .10 * math.sin(t * 3)
    if p > 0: ln(1000, 330, 1230, 420, WHITE, p, 8); [None]; c = at(1230, 420, .7 + .3 * p, r); c.__enter__(); poly([(1230, 420), (1300, 330), (1740, 330), (1740, 560), (1300, 560)], WHITE, p, 8, CREAM); circle(1290, 440, 18, INK, p); text('27', 1520, 410, 150, RED, p); text('WEEKS A YEAR', 1520, 515, 66, INK, p); c.__exit__()
def s8(t):
    livingroom(); tv(1480, F, 620, 1, 0); person(520, F, 560, 'stand', 'you', to='cheer', u=Q.u(t, 8, 'nine', .4)); v = Q.u(t, 8, 'nine', .5, .2)
    for i in range(9):
        u = eo(seg(t, S(8) + .3 + .16 * i, S(8) + 1.0 + .16 * i)); 
        if u > 0: cal_page(lerp(1500, 900, u), lerp(420, F - 50 - 22 * i, u) - 160 * math.sin(u * math.pi), 170, 1, (1 - u) * 4)
    if v > 0: stage_glow(1480, 430, 380, ACC, .4 * v); text('+9', 1480, 370, 250 * (.7 + .3 * v), ACC, v, outline=16); text('WEEKS', 1480, 545, 90, WHITE, v, outline=10)
def s9(t):
    livingroom(night=1, window=False); sofa(1080, F, 680); person(1080, F, 540, 'sit', look='man'); tv(1640, F, 440, 1, .4 + .4 * math.sin(t * 9)); person(330, F, 560, 'phone', 'you'); k, a = Q.pop(t, 9, 'no', .1)
    if a > 0: bubble('NO TIME!', 860, 290, 380 * k, 140 * k, a, tail=1)
    u = seg(t, S(9) + .1, S(9) + 1.2)
    if 0 < u < 1: envelope(lerp(470, 900, u), 460 - 120 * math.sin(u * math.pi), 210, math.sin(u * math.pi) ** .4, GOLD, u)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
def cover(F, T): livingroom(night=1, window=False); sofa(330, F, 520); person(330, F, 470, 'sit', 'you'); tv(810, F, 440, 1, .7)
