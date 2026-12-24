"""m78 Mom kept the receipt - 16:9 story, bold look (people + places)."""
from bkit import *
from people import *
TAIL = 0.9; LOOP_AT = 0.0
WORDS = []; ST = []
def init(cfg, words, timing, starts):
    global WORDS, ST; WORDS = words; ST = starts
def S(i): return ST[i]
def wt(i, key, nth=0):
    hits = [w['s'] for w in WORDS[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
    return hits[nth] if len(hits) > nth else ST[i] + .3 * (nth + 1)

PAPER = (.93, .90, .78)
def receipt(x, y, s=1.0, a=1.0, price=False, glow=0.0):
    with at(x, y, s):
        if glow > 0: stage_glow(x, y, 330, GOLD, .45 * glow * a)
        box(x, y, 300, 420, WHITE, a, 7, PAPER, 8)
        for i in range(6): ln(x - 100, y - 150 + i * 46, x + 100 - 30 * (i % 3), y - 150 + i * 46, (.35, .32, .25), a, 9)
        if price: text('$9.95', x, y + 150, 90, (.25, .2, .1), a)
def shoe(x, y, s=1.0, a=1.0, col=RED, rot=0.0):
    with at(x, y, s, rot):
        poly([(x - 80, y + 40), (x - 80, y - 10), (x - 30, y - 50), (x + 10, y - 20), (x + 90, y), (x + 90, y + 40)], col, a, 8, col)
        ln(x - 80, y + 52, x + 92, y + 52, WHITE, a, 12)
def tin(x, y, s=1.0, a=1.0, openp=0.0):
    with at(x, y, s):
        box(x, y, 300, 170, WHITE, a, 8, (.55, .20, .16), 10)
        poly([(x - 150, y - 85), (x + 150, y - 85 - 40 * openp), (x + 150, y - 110 - 40 * openp), (x - 150, y - 110)], WHITE, a, 8, (.75, .30, .22))
        if openp > .3:
            for i, dx in enumerate((-60, 10, 70)):
                circle(x + dx, y - 40, 24, GOLD, a * openp, 9); ln(x + dx + 20, y - 40, x + dx + 90, y - 40, GOLD, a * openp, 9)
def heart(x, y, s=1.0, a=1.0, col=GOLD):
    with at(x, y, s):
        circle(x - 45, y - 25, 55, col, a); circle(x + 45, y - 25, 55, col, a); poly([(x - 92, y + 10), (x + 92, y + 10), (x, y + 110)], col, a, 4, col)

def s0(t):
    kitchen(); k, a = pop(t, .4)
    person(560, FLOOR + 40, 600, 'stand', 'you', to='point', u=eo(seg(t, .2, .8)))
    with at(930, 470, k): receipt(930, 470, 1.45, a, glow=eo(seg(t, .4, 1.0)))
    text('40', 1480, 470, 330, GOLD, pop(t, .5)[1], outline=12, glow=True); text('YEARS', 1480, 640, 120, WHITE, pop(t, .6)[1], outline=9)
    ring(930, 470, 260, t, 1.2, .7, GOLD)
def s1(t):
    kitchen(); wy = FLOOR - 170
    person(520, FLOOR + 40, 600, 'stand', 'you', to='carry', u=eo(seg(t, S(1) + .3, S(1) + .9)))
    tin(1150, wy - 130, 2.2, 1, eo(seg(t, wt(1, 'tin') - .2, wt(1, 'tin') + .4)))
    k, a = pop(t, wt(1, 'under') - .1)
    with at(1560, wy - 60, k): ln(1480, wy - 60, 1640, wy - 60, GREY, a, 10); circle(1480, wy - 60, 26, GREY, a, 10); ln(1590, wy - 60, 1590, wy - 20, GREY, a, 10)
def s2(t):
    kitchen(); k, a = pop(t, S(2) + .05)
    with shot(t, S(2), S(2) + 4, 1.0, 1.15, at_=(CX, 560)):
        receipt(800, 450, 1.55, 1, price=True)
        k2, a2 = pop(t, wt(2, 'pair') - .1)
        with at(1450, 620, k2 * 2.8): shoe(1450, 620, 1, a2)
        person(160, FLOOR + 40, 486, 'stand', 'you', 1)
def s3(t):
    kitchen(); door(1520, FLOOR, 240, 420, 1, WHITE, eo(seg(t, S(3) + 2.0, S(3) + 2.6)), True)
    p = eio(seg(t, S(3) + .3, S(3) + 3.6)); person(lerp(500, 1400, p), FLOOR + 40, 600, 'walk', 'white', swing=p)
    for i, x in enumerate((760, 960)):
        k, a = pop(t, wt(3, 'two') + .15 * i - .05)
        with at(x, 520, k * 1.5): box(x, 520, 150, 190, WHITE, a, 7, (.90, .90, .90), 8); circle(x, 490, 36, GREY, a, 8); ln(x - 40, 560, x + 40, 560, GREY, a, 9)
def s4(t):
    kitchen(); w = math.sin(t * 7)
    person(620, FLOOR + 40, 563, 'kneel', 'white'); shoe(1060 + 40 * w, 700, 3.2, 1, RED)
    k, a = pop(t, wt(4, 'night') - .2)
    sparkles(t, 12, WHITE, .6 * a, 480, 700)
    with at(1560, 500, k * 1.4): circle(1560, 500, 120, GOLD, a, 12); [ln(1560 + 190 * math.cos(q), 500 + 190 * math.sin(q), 1560 + 230 * math.cos(q), 500 + 230 * math.sin(q), GOLD, a, 10) for q in (0, .8, 1.6, 2.4, 3.1, 3.9, 4.7, 5.5)]
def s5(t):
    street(); p = eio(seg(t, S(5), S(5) + 4.5))
    with shot(t, S(5), S(5) + 4.5, 1.0, 1.12, pan=(-60, 0)):
        vx = lerp(260, 1000, p); box(vx, FLOOR - 160, 560, 230, WHITE, 1, 9, (.75, .72, .64), 12); box(vx + 360, FLOOR - 130, 190, 170, WHITE, 1, 9, (.28, .35, .45), 12)
        circle(vx - 150, FLOOR - 30, 54, WHITE, 1, 10); circle(vx + 260, FLOOR - 30, 54, WHITE, 1, 10)
        k, a = pop(t, wt(5, 'receipt') - .6)
        yb = lerp(300, 520, eo(seg(t, wt(5, 'receipt') - .6, wt(5, 'receipt') + .2)))
        box(1500, 600, 280, 220, WHITE, 1, 8, (.70, .55, .35), 8); tin(1500, yb, 1.0, a)
def s6(t):
    kitchen(); b = math.sin(t * 9) * 8
    person(560, FLOOR + 40, 600, 'talk', 'you'); person(1250, FLOOR + 40, 470 + b, 'cheer', 'white', to='stand', u=.35)
    k, a = pop(t, wt(6, 'laughed') - .2)
    heart(1250, 300, 0.9 * k, a, GOLD)
    receipt(900, 520, 1.3, 1)
def s7(t):
    kitchen(); person(1250, FLOOR + 40, 600, 'stand', 'white', to='point', u=eo(seg(t, S(7) + .2, S(7) + .7)), face=-1)
    shoe(780, FLOOR - 200, 3.2, 1, RED); k, a = pop(t, wt(7, 'knew') - .1)
    tick(CX, 480, 300 * k, seg(t, wt(7, 'knew') - .1, wt(7, 'knew') + .4), ACC, a, 40)
    person(330, FLOOR + 40, 486, 'stand', 'you')
def s8(t):
    kitchen(); k, a = pop(t, wt(8, 'keep') - .1); g = .6 + .4 * math.sin(t * 3)
    stage_glow(CX, 520, 420, GOLD, .35 * g)
    person(1450, FLOOR + 40, 600, 'stand', 'white', to='point', u=0.0, face=-1)
    with at(CX, 520, k * 1.6): heart(CX, 520, 1.5, a, GOLD)
    receipt(CX, 520, .9 * k, a)
    person(380, FLOOR + 40, 512, 'stand', 'you')
def s9(t):
    kitchen(); person(430, FLOOR + 40, 600, 'phone', 'you')
    k, a = pop(t, S(9) + .1)
    with at(1250, 520, k * 1.7):
        phone(1250, 520, 1.0, a); circle(1250, 500, 62, WHITE, a, 0); circle(1250, 500, 62, GREY, a, 6)
        ln(1220, 520, 1280, 520, GREY, a, 8); circle(1228, 488, 8, GREY, a); circle(1272, 488, 8, GREY, a)
    stage_glow(1250, 520, 330, GOLD, .25 * a)
def s10(t):
    kitchen(); k, a = pop(t, S(10) + .1)
    with at(640, 540, k * 1.5):
        box(640, 560, 340, 220, WHITE, a, 9, (.42, .30, .20), 20)
        for dx in (-110, -55, 0, 55, 110): ln(640, 450, 640 + dx * 1.5, 340, GREY, a * .7, 6)
        ln(540, 450, 740, 670, GREY, a * .7, 6)
    door(1450, FLOOR, 260, 440, 1, WHITE, eo(seg(t, S(10) + .3, S(10) + .9)), True)
    person(1450, FLOOR + 40, 512, 'stand', 'white', to='cheer', u=.5 + .5 * math.sin(t * 5) ** 2 * eo(seg(t, S(10) + 1.0, S(10) + 1.4)), a=eo(seg(t, S(10) + .6, S(10) + 1.0)))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
