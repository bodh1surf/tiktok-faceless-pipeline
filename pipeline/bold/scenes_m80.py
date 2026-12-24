"""m80 Your TV costs twenty-seven work weeks - 16:9, bold look (people + places)."""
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

def livingroom(dark=0.0):
    rgba((.12, .115, .10), 1); P.c.rectangle(-40, TOP - 40, W + 80, FLOOR - TOP + 40); P.c.fill(); rgba((.085, .08, .07), 1); P.c.rectangle(-40, FLOOR, W + 80, H - FLOOR + 40); P.c.fill()
    ln(-40, FLOOR, W + 40, FLOOR, EDGE, 1, 6)
    wx = 230; box(wx, TOP + 190, 260, 260, EDGE, 1, 6, (.42 - .36 * dark, .55 - .46 * dark, .62 - .44 * dark), 8); ln(wx, TOP + 60, wx, TOP + 320, EDGE, 1, 6)
def couch(x, y=None, w=640, a=1.0, sink=0.0):
    y = (FLOOR if y is None else y) + 24 * sink
    frect(x - w / 2, y - 190, w, 150, 22, (.30, .18, .20), a); frect(x - w / 2 - 36, y - 150, 60, 130, 18, (.38, .22, .24), a); frect(x + w / 2 - 24, y - 150, 60, 130, 18, (.38, .22, .24), a)
    frect(x - w / 2 + 20, y - 100, w - 40, 80, 14, (.42, .25, .27), a)
def tv(x, y, w=520, a=1.0, flick=0.0):
    box(x, y, w, w * .58, WHITE, a, 9, (.04 + .08 * flick, .06 + .1 * flick, .10 + .16 * flick), 10); ln(x, y + w * .29, x, y + w * .29 + 90, GREY, a, 14); ln(x - 120, y + w * .29 + 90, x + 120, y + w * .29 + 90, GREY, a, 14)
def page(x, y, s=1.0, a=1.0, rot=0.0, n=None):
    with at(x, y, s, rot):
        box(x, y, 150, 120, WHITE, a, 6, (.93, .93, .90), 6); frect(x - 75, y - 60, 150, 26, 6, RED, a)
        if n: text(str(n), x, y + 14, 60, (.15, .15, .15), a)
def stack(x, y, n, s=1.0, a=1.0, wob=0.0):
    for i in range(n):
        yy = y - i * 20 * s; page(x + 6 * math.sin(i * 1.9 + wob), yy, s, a)
def laptop(x, y, s=1.0, a=1.0):
    with at(x, y, s):
        poly([(x - 120, y - 120), (x + 120, y - 120), (x + 100, y), (x - 100, y)], WHITE, a, 7, (.14, .28, .36)); poly([(x - 140, y), (x + 140, y), (x + 150, y + 26), (x - 150, y + 26)], WHITE, a, 7, (.70, .72, .75))

def s0(t):
    livingroom(); k, a = pop(t, .4)
    couch(700); person(700, FLOOR - 70, 520, 'sit', 'you'); tv(1340, 420, 480, 1, .4 + .3 * math.sin(t * 8))
    text('27', 1340, 380, 230, GOLD, pop(t, .3)[1], outline=12, glow=True); text('WEEKS', 1340, 560, 90, WHITE, pop(t, .4)[1], outline=9)
    stack(1740, FLOOR - 20, int(14 * k) + 1, 1.2, a)
    ring(1740, 560, 200, t, 1.2, .7, GOLD)
def s1(t):
    livingroom(); k, a = pop(t, S(1) + .1)
    stack(1400, FLOOR - 20, 22, 1.5, 1, t * 2)
    person(560, FLOOR + 30, 588, 'stand', 'you', to='point', u=eo(seg(t, S(1) + .3, S(1) + .8)))
    u = eo(seg(t, wt(1, 'dollars') - .2, wt(1, 'dollars') + .3)); coin(CX, 470, 90, u); cross(CX, 470, 170, seg(t, wt(1, 'dollars') + .1, wt(1, 'dollars') + .5), RED, u)
    k2, a2 = pop(t, wt(1, 'time') - .1)
    with at(980, 470, k2 * 1.4): clock(CX + 20, 470, 110, t * .7, a2, GOLD, 1.0)
    stage_glow(CX + 20, 470, 260, GOLD, .3 * a2)
def s2(t):
    d = eo(seg(t, S(2) + 1.0, S(2) + 4.0)); livingroom(d); couch(700); person(700, FLOOR - 70, 520, 'sit', 'you')
    tv(1340, 420, 520, 1, .5 + .4 * math.sin(t * 9)); rgba((0, 0, 0), .25 * d); P.c.rectangle(0, 0, W, H); P.c.fill()
    for i in range(3):
        k, a = pop(t, wt(2, ('three', 'maybe', 'maybe')[i]) + (0 if i < 2 else .9) - .1)
        if i == 0:
            with at(1000, 360, k * 1.4): clock(1000, 360, 90, t * 1.5, a, WHITE, 1.0)
def s3(t):
    livingroom(); couch(560); person(560, FLOOR - 70, 520, 'sit', 'you'); tv(1380, 440, 520, 1, .5 + .3 * math.sin(t * 9))
    stack(300, FLOOR - 20, 24, 1.5, 1)
    for i in range(8):
        u = eo(seg(t, S(3) + 1.0 + .35 * i, S(3) + 2.2 + .35 * i)); x = lerp(300, 1380, u); y = lerp(FLOOR - 260, 420, u) - 220 * math.sin(u * math.pi)
        if 0 < u < .98: page(x, y, 1.0 - .3 * u, 1, u * 6)
    n = int(1095 * eo(seg(t, S(3) + 1.0, S(3) + 4.0))); text(f'{n:,}', 1380, 400, 150, GOLD, pop(t, wt(3, 'thousand') - .6)[1], outline=10, glow=True)
def s4(t):
    livingroom(); couch(1000, w=760); stack(280, FLOOR - 20, 18, 1.5, 1)
    for i in range(27):
        u = eo(seg(t, S(4) + .8 + .09 * i, S(4) + 1.4 + .09 * i)); x = lerp(280, 760 + (i % 9) * 55, u); y = lerp(FLOOR - 40 - i * 12, FLOOR - 190 - (i // 9) * 18, u) - 140 * math.sin(u * math.pi)
        if u > 0: page(x, y, .55, 1, (1 - u) * 2)
    person(1000, FLOOR - 70, 520, 'sit', 'you')
    text('27', 1560, 520, 330, GOLD, pop(t, wt(4, 'twenty') - .1)[1], outline=14, glow=True)
def s5(t):
    livingroom(); sink = eo(seg(t, S(5), S(5) + 2.5)); couch(CX, w=780, sink=sink)
    for i in range(27):
        x = CX - 330 + (i % 9) * 82; y = FLOOR - 140 - (i // 9) * 46 + 24 * sink
        page(x, y, .7, 1, .15 * math.sin(i * 2.1))
    person(CX, FLOOR - 250 + 24 * sink, 400, 'sit', 'you')
def s6(t):
    livingroom(); xs = (520, 960, 1400); stack(260, FLOOR - 20, 14, 1.0, .5)
    for i, x in enumerate(xs):
        k, a = pop(t, wt(6, ('language', 'build', 'build')[i]) + (0 if i < 2 else .8) - .1)
        with at(x, 500, k * 1.6):
            if i == 0: book(x, 500, 1.6, a, ACC)
            elif i == 1: laptop(x, 500, 1.4, a)
            else: box(x, 540, 280, 190, WHITE, a, 8, (.45, .30, .20), 8); poly([(x - 170, 440), (x + 170, 440), (x + 140, 400), (x - 140, 400)], RED, a, 6, RED)
    person(CX, FLOOR + 40, 435, 'stand', 'you', a=0)
def s7(t):
    livingroom(); k, a = pop(t, S(7) + .3)
    box(CX, 560, 230, 520, WHITE, 1, 10, (.10, .10, .12), 22)
    for i in range(3): circle(CX, 400 + i * 90, 28, ACC if i == 0 else GREY, 1)
    with at(CX + 210, 440, k * 1.2, .25 * math.sin(t * 3)): ln(CX, 600, CX + 210, 440, GREY, a, 8); calendar(CX + 210, 440, 220, 220, 'WK', '27', a, WHITE, GOLD, 100)
    person(500, FLOOR + 30, 537, 'stand', 'you', to='refuse', u=eo(seg(t, wt(7, 'throw'), wt(7, 'throw') + .5)) * .6)
def s8(t):
    kitchen(); box(1380, 600, 560, 300, WHITE, 1, 9, (.16, .18, .22), 14); box(1380, 440, 420, 130, WHITE, 1, 8, (.04, .09, .06), 8)
    k, a = pop(t, wt(8, 'weeks') - .3); text('27', 1380, 440, 120, ACC, a, outline=8, glow=True)
    person(560, FLOOR + 40, 600, 'stand', 'you', to='carry', u=eo(seg(t, S(8) + .3, S(8) + 1.0)))
    stack(900, 600, 16, 1.2, eo(seg(t, S(8) + .6, S(8) + 1.0)), t)
def s9(t):
    livingroom(); tv(1380, 440, 520, 1, .4 + .2 * math.sin(t * 8)); couch(560); person(560, FLOOR - 70, 520, 'sit', 'you')
    stack(1000, FLOOR - 20, 6, 1.2, 1)
    for i in range(9):
        u = eo(seg(t, wt(9, 'nine') - .3 + .22 * i, wt(9, 'nine') + .4 + .22 * i)); x = lerp(1380, 1000, u); y = lerp(440, FLOOR - 140 - i * 10, u) - 150 * math.sin(u * math.pi)
        if 0 < u < .97: page(x, y, .8, 1, (1 - u) * 5)
    text('-1', 1000, 380, 190, ACC, pop(t, wt(9, 'cut') + .2)[1], outline=12, glow=True)
def s10(t):
    livingroom(); couch(1350, w=700); person(1350, FLOOR - 70, 520, 'sit', 'white', face=-1); tv(1000, 380, 380, 1, .4 + .3 * math.sin(t * 8))
    person(330, FLOOR + 40, 560, 'phone', 'you')
    u = eo(seg(t, wt(10, 'send') + .1, wt(10, 'send') + 1.6)); k, a = pop(t, wt(10, 'send') - .1)
    with at(lerp(560, 1150, u), lerp(500, 560, u) - 160 * math.sin(u * math.pi), k * 1.6): envelope(lerp(560, 1150, u), lerp(500, 560, u) - 160 * math.sin(u * math.pi), 230, a, GOLD, u)
def s11(t):
    street(); p = eio(seg(t, S(11), S(11) + 3.0)); x = lerp(520, 1100, p) + 20 * math.sin(t * 2)
    car(x, FLOOR - 40, 1.7, 1)
    for i in range(3):
        k, a = pop(t, S(11) + .5 + .3 * i)
        page(x + 60 + 10 * i, FLOOR - 180 + 12 * i, .45, a, .2 * i)
    for j, c in enumerate((1500, 1720)): car(c, FLOOR - 40, 1.2, .55)
    stage_glow(1900, TOP + 60, 500, GOLD, .25)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
