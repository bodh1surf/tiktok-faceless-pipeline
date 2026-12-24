"""bt04 Rowling - 16:9 story."""
from bkit import *
TAIL = 0.9; LOOP_AT = 0.0
WORDS = []; ST = []
def init(cfg, words, timing, starts):
    global WORDS, ST; WORDS = words; ST = starts
def S(i): return ST[i]
def wt(i, key, nth=0):
    hits = [w['s'] for w in WORDS[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
    return hits[nth] if len(hits) > nth else ST[i] + .3 * nth
def pile(x, y, n, t, t0, a=1.0):
    for i in range(n):
        k, aa = pop(t, t0 + .12 * i); xx = x + 14 * ((i * 7) % 5 - 2); yy = y - i * 30
        with at(xx, yy, k): envelope(xx, yy, 280, aa * a); cross(xx, yy + 6, 28, seg(t, t0 + .12 * i + .1, t0 + .12 * i + .3), RED, aa * a)
def s0(t):
    pawn(330, FLOOR, 380, 'you', 1); box(330, FLOOR - 40, 520, 40, GREY, 1, 8, (0.15, .15, .17), 6)
    pile(1000, FLOOR - 40, 8, t, -3); book(1600, FLOOR - 200, 1.5); stage_glow(1600, FLOOR - 200, 340, ACC, .35)
    text('?', 1330, FLOOR - 330, 200, GOLD, pop(t, .4)[1], outline=12, glow=True); ring(1600, FLOOR - 200, 220, t, 1.2, .7, GOLD)
def s1(t):
    d = eo(seg(t, S(1) + .3, S(1) + 1.0)); door(CX, FLOOR, 330, 480, 1, WHITE, 1 - d)
    cross(CX, 540, 120, seg(t, S(1) + .9, S(1) + 1.4), RED, 1); pawn(250, FLOOR, 300, 'you', 1)
def s2(t):
    sparkles(t, 12, GOLD)
    box(CX, 640, 900, 36, GREY, 1, 0, (0.3, .3, .32), 6); ln(660, 650, 660, FLOOR, GREY, 1, 20); ln(1260, 650, 1260, FLOOR, GREY, 1, 20)
    pawn(700, 650, 330, 'white', 1); box(1100, 590, 180, 100, WHITE, 1, 8, (0.12, .12, .14), 10); circle(1230, 600, 34, WHITE, 1, 8)
    text('CAFE', CX, 400, 130, GOLD, pop(t, wt(2, 'cafes') - .2)[1], outline=10)
    k, a = pop(t, wt(2, 'almost')); box(1650, 600, 230, 160, WHITE, a, 9, (0.1, .1, .12), 14); cross(1650, 600, 50, seg(t, wt(2, 'money') - .2, wt(2, 'money') + .2), RED, a)
def s3(t):
    for i in range(12):
        x = 640 + (i % 4) * 330; y = 440 + (i // 4) * 190; k, a = pop(t, S(3) + .1 + .2 * i)
        with at(x, y, k): envelope(x, y, 230, a); cross(x, y + 6, 30, seg(t, S(3) + .25 + .2 * i, S(3) + .5 + .2 * i), RED, a)
    pawn(230, FLOOR, 330, 'you', 1)
def s4(t):
    sparkles(t, 18, GOLD)
    tick(540, 540, 170, seg(t, S(4) + .1, S(4) + .6), ACC, 1, 50)
    k, a = pop(t, S(4) + .5)
    with at(1340, 540, k):
        P.c.new_path(); P.c.move_to(1340, 660); P.c.curve_to(1140, 520, 1180, 380, 1340, 470); P.c.curve_to(1500, 380, 1540, 520, 1340, 660); rgba(RED, a); P.c.fill()
        ln(1340, 470, 1310, 540, (0.05, .05, .06), a, 14); ln(1310, 540, 1370, 580, (0.05, .05, .06), a, 14); ln(1370, 580, 1335, 640, (0.05, .05, .06), a, 14)
    pawn(CX, FLOOR, 220, 'you', 1)
def s5(t):
    sparkles(t, 12, ACC)
    o = eo(seg(t, S(5) + .9, S(5) + 1.6)); stage_glow(CX, 560, 420, ACC, .5 * o)
    pile(380, FLOOR - 40, 5, t, -9, .35)
    with at(CX, 560, 1.6 + .3 * o): envelope(CX, 560, 280, 1, ACC if o > .5 else WHITE, o)
    tick(CX, 540, 90 * o, 1, ACC, o, 24) if o > .6 else None; pawn(1600, FLOOR, 330, 'you', 1)
def s6(t):
    sparkles(t, 14, GOLD)
    n = 1 + int(11 * eo(seg(t, S(6) + .05, S(6) + 3.0)))
    for i in range(n):
        x = 200 + (i % 6) * 285; y = 470 + (i // 6) * 270; k, a = pop(t, S(6) - .2 + .15 * i)
        with at(x, y, k): book(x, y, .95, a, [ACC, BLUE, GOLD, RED][i % 4])
def s7(t):
    sparkles(t, 12, WHITE)
    pawn(430, FLOOR, 330, 'you', 1); cross(430, 380, 60, seg(t, S(7) + .3, S(7) + .7), RED, 1)
    for i in range(9): pawn(1000 + (i % 3) * 230 + (i // 3 % 2) * 60, FLOOR - (i // 3) * 40, 120 + 12 * (i // 3), 'grey', .7)
def s8(t):
    sparkles(t, 16, WHITE)
    for i in range(12):
        x = 260 + (i % 6) * 280; y = 640 + (i // 6) * 0; lit = i == 7
        if i < 6: door(x, 520, 150, 190, 1, WHITE if not lit else ACC)
        else: door(x - 1800 + 1800 - 0 if False else x, 790, 150, 190, 1, ACC if lit else WHITE, 0, lit)
    k = eo(seg(t, wt(8, 'right') - .1, wt(8, 'right') + .4)); text('1', 160 + 1 * 300 + 0, 395 if False else 560, 0, WHITE, 0)
    ring(540, 695, 130, t, wt(8, 'right'), .7, ACC)
def s9(t):
    sparkles(t, 16, ACC)
    u = eo(seg(t, S(9) + .5, S(9) + 1.4)); cross(560, 560, 130, 1, RED, 1 - u)
    door(1300, FLOOR - 40, 340, 440, 1, ACC, u, True); pawn(280, FLOOR, 300, 'you', 1)
def s10(t):
    ks = [wt(10, 'keep'), wt(10, 'keep', 1), wt(10, 'making')]
    xs = (480, 960, 1440)
    for i, x in enumerate(xs):
        k, a = pop(t, ks[i] - .2)
        with at(x, 560, k):
            if i == 0: ln(x - 90, 650, x + 90, 470, GOLD, a, 44); poly([(x - 110, 680), (x - 100, 630), (x - 70, 660)], WHITE, a, 6, WHITE)
            elif i == 1: envelope(x, 560, 300, a)
            else: book(x, 560, 1.0, a); arrow(x + 150, 650, x + 150, 450, 1, ACC, a, 18, 40)
        text(['WRITE', 'SEND', 'BETTER'][i], x, 760, 70, WHITE, a, outline=8)
    arrow(600, 560, 840, 560, seg(t, S(10) + .6, S(10) + 1.1), GOLD, 1, 14); arrow(1080, 560, 1320, 560, seg(t, S(10) + 1.3, S(10) + 1.8), GOLD, 1, 14)
    pawn(1750, FLOOR, 290, 'you', 1)

def s11(t):
    f = 1 - eo(seg(t, S(11) + .5, S(11) + 2.0)); pile(500, FLOOR - 40, 8, t, -9, .55 * f)
    book(1350, FLOOR - 210, 1.7, 1); stage_glow(1350, FLOOR - 210, 380, ACC, .4); pawn(230, FLOOR, 330, 'you', 1)
def s12(t):
    sparkles(t, 18, ACC)
    pawn(330, FLOOR, 380, 'you', 1); book(1600, FLOOR - 200, 1.5); stage_glow(1600, FLOOR - 200, 340, ACC, .35)
    k, a = pop(t, wt(12, 'follow') - .1)
    with at(980, 540, k): text('FOLLOW', 980, 540, 170, GOLD, a, outline=12)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
