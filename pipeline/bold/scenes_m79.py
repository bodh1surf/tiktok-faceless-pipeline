"""m79 The friend who never pays - 16:9 story, bold look (people + places)."""
from bkit import *
from people import *
from scenes_m78 import heart
TAIL = 0.9; LOOP_AT = 0.0
WORDS = []; ST = []
def init(cfg, words, timing, starts):
    global WORDS, ST; WORDS = words; ST = starts
def S(i): return ST[i]
def wt(i, key, nth=0):
    hits = [w['s'] for w in WORDS[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
    return hits[nth] if len(hits) > nth else ST[i] + .3 * (nth + 1)

def table(x, y=None, w=620, a=1.0):
    y = FLOOR - 150 if y is None else y; frect(x - w / 2, y, w, 26, 8, (.62, .45, .28), a)
    ln(x - w * .4, y + 26, x - w * .4, FLOOR, (.42, .31, .20), a, 16); ln(x + w * .4, y + 26, x + w * .4, FLOOR, (.42, .31, .20), a, 16)
def pocket(x, y, s, a, out):
    with at(x, y, s):
        box(x, y, 120, 150, WHITE, a, 8, (.20, .22, .28), 10)
        if out > 0: poly([(x - 55, y + 70), (x - 55, y + 70 + 110 * out), (x + 55, y + 70 + 110 * out), (x + 55, y + 70)], WHITE, a, 8, (.88, .88, .86))

def s0(t):
    shop('DINER'); table(1000); k, a = pop(t, .4)
    p = eo(seg(t, .3, 1.4)); bx = lerp(1180, 760, p)
    person(480, FLOOR + 40, 576, 'sit', 'you'); person(1540, FLOOR + 40, 576, 'sit', 'white', face=-1)
    with at(bx, FLOOR - 190, k * 1.5): box(bx, FLOOR - 190, 230, 170, WHITE, a, 8, (.93, .91, .80), 8); ln(bx - 70, FLOOR - 220, bx + 70, FLOOR - 220, (.3, .3, .3), a, 8); ln(bx - 70, FLOOR - 190, bx + 40, FLOOR - 190, (.3, .3, .3), a, 8)
    pocket(1540, 430, 1.4, pop(t, .7)[1], eo(seg(t, .7, 1.2)))
    ring(1540, 430, 210, t, 1.2, .7, GOLD)
def s1(t):
    shop('CAFE'); person(520, FLOOR + 40, 576, 'stand', 'you', to='carry', u=eo(seg(t, wt(1, 'dinners'), wt(1, 'dinners') + .6)))
    person(1250, FLOOR + 40, 576, 'stand', 'white', to='refuse', u=.5 + .5 * math.sin(t * 5), face=-1)
    k, a = pop(t, wt(1, 'dinners') - .1); n = 3
    for i in range(n):
        k2, a2 = pop(t, wt(1, ('dinners', 'drinks', 'birthdays')[i]) - .1)
        with at(820 + i * 190, 420, k2 * 1.2): coin(820 + i * 190, 420, 60, a2)
    k3, a3 = pop(t, wt(1, 'next') - .1)
    with at(1000, 560, k3): text('NEXT TIME', 1000, 580, 150, GOLD, a3, outline=12, glow=True)
def s2(t):
    kitchen(); k, a = pop(t, S(2) + .05); x0 = 640
    with at(x0, 520, 1.5): box(x0, 520, 330, 420, WHITE, a, 8, (.90, .88, .76), 10)
    n = int(seg(t, wt(2, 'eight'), wt(2, 'stopped')) * 12)
    for i in range(n): ln(x0 - 120 + (i % 4) * 56, 380 + (i // 4) * 120, x0 - 80 + (i % 4) * 56, 470 + (i // 4) * 120, (.2, .2, .25), a, 8)
    k2, a2 = pop(t, wt(2, 'three') - .2)
    with at(1350, 520, k2): text('300', 1350, 520, 360, GOLD, a2, outline=14, glow=True)
    cross(1350, 520, 360, seg(t, wt(2, 'three') + .2, wt(2, 'three') + .7), RED, a2)
    person(130, FLOOR + 40, 448, 'stand', 'you')
def s3(t):
    r = bedroom(night=True); bx = r[0] if r else W * .42; person(bx, FLOOR + 10, 563, 'sit', 'you', to='slump', u=.7)
    k, a = pop(t, wt(3, 'died') - .1)
    with at(bx + 330, FLOOR - 90, k * 1.1): phone(bx + 330, FLOOR - 90, 0.9, a)
    fade = eo(seg(t, wt(3, 'died'), wt(3, 'died') + 1)); rgba((0, 0, 0), .35 * fade); P.c.rectangle(0, 0, W, H); P.c.fill()
def s4(t):
    street(); p = eo(seg(t, S(4) + .2, S(4) + 1.6)); dx = 1380
    door(dx, FLOOR, 260, 440, 1, WHITE, eo(seg(t, S(4) + 1.0, S(4) + 1.6)), True)
    person(lerp(700, 1100, p), FLOOR + 40, 588, 'walk', 'white', swing=p)
    k, a = pop(t, wt(4, 'bread') - .1)
    with at(950, 480, k * 1.4): box(950, 520, 140, 170, WHITE, a, 8, (.72, .55, .35), 8); ln(930, 430, 930, 380, WHITE, a, 8)
    person(260, FLOOR + 40, 512, 'sit', 'you', a=pop(t, 0)[1] * 0 + 1)
    stage_glow(300, 350, 360, GOLD, .15 + .15 * math.sin(t))
def s5(t):
    kitchen(); wy = FLOOR - 170; w = math.sin(t * 6)
    person(1000 + 12 * w, FLOOR + 40, 600, 'push', 'white')
    for i in range(3):
        k, a = pop(t, wt(5, 'dishes') + .3 * i - .2)
        with at(1500, wy - 50 - 40 * i, k): box(1500, wy - 30 - 28 * i, 200, 22, WHITE, a, 7, (.88, .88, .86), 6)
    for i in range(3):
        k, a = pop(t, wt(5, 'stayed') - .2 + .35 * i)
        with at(380 + i * 190, 500, k * 1.1): calendar(380 + i * 190, 500, 170, 190, 'DAY', str(i + 1), a, WHITE, GOLD, 90)
    person(300, FLOOR + 40, 422, 'stand', 'you', a=0)
def s6(t):
    kitchen(); k, a = pop(t, S(6) + .05)
    with at(640, 560, k * 1.8): box(640, 560, 260, 170, WHITE, a, 9, (.30, .22, .15), 16); ln(560, 540, 720, 540, GREY, a * .6, 6)
    with at(1300, 500, k * 1.5): clock(1300, 500, 160, t * .5, a, GOLD, 1.0)
    stage_glow(1300, 500, 400, GOLD, .25 * a); person(330, FLOOR + 40, 460, 'stand', 'you')
def s7(t):
    kitchen(); u = eo(seg(t, S(7) + .2, S(7) + 1.4))
    with at(CX, 520, 2.0): box(CX, 520, 330, 420, WHITE, 1 - u, 8, (.90, .88, .76), 10)
    for i in range(8):
        x = CX - 130 + (i % 4) * 90; y = 420 + (i // 4) * 120 + 340 * u * u * (1 + .2 * i); r = .5 * u * (i - 3.5)
        with at(x, y, 1.0, r): box(x, y, 84, 110, WHITE, 1 - u * .6, 7, (.90, .88, .76), 8)
    person(380, FLOOR + 40, 600, 'stand', 'you', to='cheer', u=.55 * eo(seg(t, S(7), S(7) + 1.0)))
def s8(t):
    street(); door(1320, FLOOR, 280, 460, 1, WHITE, eo(seg(t, wt(8, 'showing') - .5, wt(8, 'showing') + .3)), True)
    person(640, FLOOR + 40, 600, 'stand', 'white', to='point', u=eo(seg(t, S(8) + .2, S(8) + .8)))
    stage_glow(1320, 560, 420, GOLD, .4 * eo(seg(t, wt(8, 'showing'), wt(8, 'showing') + .5)))
    person(1320, FLOOR + 40, 563, 'stand', 'you', a=eo(seg(t, wt(8, 'showing') + .1, wt(8, 'showing') + .6)))
    coin(250, 460, 80, pop(t, wt(8, 'money') - .1)[1])
def s9(t):
    kitchen(); person(420, FLOOR + 40, 600, 'phone', 'you')
    k, a = pop(t, S(9) + .2); u = eo(seg(t, wt(9, 'send') + .2, wt(9, 'send') + 1.6))
    with at(1000 + 500 * u, 560 - 140 * u, k * 1.2): heart(1000 + 500 * u, 560 - 140 * u, .9, a * (1 - .3 * u), GOLD)
    person(1560, FLOOR + 40, 563, 'stand', 'white', face=-1, a=1)
    phone(900, 560, .6, a)
def s10(t):
    classroom('NEXT'); xs = (480, 960, 1440)
    for x, kd in zip(xs, ('grey', 'grey', 'white')):
        desk(x, w=320); person(x - 150, FLOOR, 460, 'sit', kd, to='think' if x == 1440 else 'sit', u=eo(seg(t, S(10), S(10) + .6)))
    stage_glow(1440 - 30, 620, 240, GOLD, .35 * (.6 + .4 * math.sin(t * 3)))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
