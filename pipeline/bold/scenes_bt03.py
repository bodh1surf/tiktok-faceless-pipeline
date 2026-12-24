"""bt03 Sanders - 16:9 story."""
from bkit import *
TAIL = 0.9; LOOP_AT = 0.0
WORDS = []; ST = []
def init(cfg, words, timing, starts):
    global WORDS, ST; WORDS = words; ST = starts
def S(i): return ST[i]
def wt(i, key, nth=0):
    hits = [w['s'] for w in WORDS[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
    return hits[nth] if len(hits) > nth else ST[i] + .3 * nth
def old(x, h=360, a=1.0, slump=0):
    pawn(x, FLOOR, h, 'white', a, hdx=-16 * slump)
    ln(x + h * .38, FLOOR - h * .5, x + h * .46, FLOOR, GOLD, a, 12)   # cane

def s0(t):
    pawn(330, FLOOR, 380, 'you', 1); old(1000, 380); bucket(1550, FLOOR - 170, 1.6); stage_glow(1550, FLOOR - 170, 330, RED, .25)
    text('?', 1300, FLOOR - 400, 200, GOLD, pop(t, .4)[1], outline=12, glow=True); ring(1550, FLOOR - 170, 220, t, 1.2, .7, GOLD)
def s1(t):
    clock(600, 560, 220, t * .15, 1); text('?', 600, 560, 220, GOLD, 1, outline=12, glow=True)
    calendar(1330, 560, 380, 380, 'LATE?', '60', 1, WHITE, WHITE, 200); pawn(160, FLOOR, 260, 'you', 1)
def s2(t):
    pawn(150, FLOOR, 330, 'you', 1)
    old(CX, 380, 1, 1); k, a = pop(t, wt(2, 'investors') - .2)
    bill(480, 600, 300, a, ACC); cross(480, 600, 90, seg(t, wt(2, 'investors'), wt(2, 'investors') + .4), RED, a)
    text('PLAN?', 1440, 600, 150, GREY, pop(t, wt(2, 'plan') - .2)[1], outline=10); cross(1440, 600, 0, 0)
def s3(t):
    xs = (800, 1180, 1580); ti = [wt(3, 'farm'), wt(3, 'rail'), wt(3, 'sales')]
    for i, x in enumerate(xs):
        k, a = pop(t, ti[i] - .15)
        with at(x, 560, k * 1.3):
            if i == 0:
                ln(x, 700, x, 440, WHITE, a, 14)
                for dx in (-50, 0, 50): ln(x + dx, 440, x + dx, 380, WHITE, a, 12)
                ln(x - 50, 440, x + 50, 440, WHITE, a, 12)
            elif i == 1:
                box(x - 40, 600, 240, 130, WHITE, a, 9, (0.1, .1, .12), 12); box(x + 110, 560, 90, 90, WHITE, a, 9, (0.1, .1, .12), 8); circle(x - 80, 680, 30, WHITE, a); circle(x + 30, 680, 30, WHITE, a); ln(x - 190, 720, x + 190, 720, GREY, a, 8)
            else:
                box(x, 600, 260, 170, GOLD, a, 9, (0.2, .15, .05), 14); poly([(x - 60, 515), (x - 60, 480), (x + 60, 480), (x + 60, 515)], GOLD, a, 9, None, False)
        pass
    old(280, 400, 1, 1)
def s4(t):
    pawn(260, FLOOR, 330, 'you', 1)
    tick(CX, 560, 200, seg(t, S(4) + .15, S(4) + .7), ACC, 1, 60)
    for i, x in enumerate((640, 1260, 1520, 1740)): pawn(x + 25 * math.sin(t * 1.5 + i), FLOOR, 250 + 20 * (i % 2), 'grey', .9)
    text('STILL SEARCHING', CX, 735, 70, GREY, pop(t, wt(4, 'most'))[1], outline=8)
def s5(t):
    pawn(110, FLOOR, 300, 'you', 1)
    box(600, 580, 440, 300, WHITE, 1, 9, (0.93, .93, .88), 14)
    for i in range(4): ln(400, 490 + i * 55, 700 - 40 * (i % 2), 490 + i * 55, (0.2, .2, .2), 1, 9)
    k, a = pop(t, wt(5, 'one') - .1)
    with at(1340, 580, k): bill(1340, 580, 540, a, ACC, 0, '$105')
    text('NOTHING ELSE', CX, 775 + 0, 0, WHITE, 0); text('+ NOTHING ELSE', CX, 760, 80, GREY, pop(t, wt(5, 'nothing') - .2)[1], outline=8)
def s6(t):
    pawn(110, 470, 270, 'you', 1)
    p = seg(t, S(6), S(6) + 5.0); cx = lerp(340, 1560, p)
    ln(80, FLOOR - 40, W - 80, FLOOR - 40, GREY, 1, 10)
    for i in range(4):
        x = 520 + i * 360; k, a = pop(t, S(6) + 1.0 + 1.0 * i)
        with at(x, FLOOR - 230, k): house(x, FLOOR - 50, .6, a, WHITE, 1)
    car(cx, FLOOR - 40, .9, 1)
def s7(t):
    pawn(110, 420, 270, 'you', 1)
    for i in range(5): cross(380 + i * 280, 520, 70, seg(t, S(7) + .15 + .2 * i, S(7) + .5 + .2 * i), RED, 1)
    p = seg(t, wt(7, 'kept') - .2, wt(7, 'kept') + 2.2); ln(80, FLOOR - 40, W - 80, FLOOR - 40, GREY, 1, 10); car(lerp(360, 1560, p), FLOOR - 40, .9, 1)
def s8(t):
    house(520, FLOOR - 60, 1.3, 1, WHITE, 1); ln(80, FLOOR - 40, 760, FLOOR - 40, GREY, 1, 10); ln(760, FLOOR - 40, 1000, FLOOR - 40, GREY, 1, 10)
    arrow(900, FLOOR - 40, 1750, FLOOR - 260, seg(t, S(8) + .8, S(8) + 1.6), GOLD, 1, 14); text('65', 1440, 480, 200, WHITE, pop(t, wt(8, 'sold') + .1)[1], outline=12)
def s9(t):
    n = 12
    for i in range(n):
        x = 330 + (i % 6) * 250; y = 480 + (i // 6) * 250; k, a = pop(t, S(9) + .05 + .12 * i); 
        stage_glow(x, y, 200, RED, .2 * a); bucket(x, y, .62 * k, a)
def s10(t):
    pawn(520, FLOOR, 420, 'you', 1, arm=eo(seg(t, S(10), S(10) + .5)))
    ln(900, FLOOR, 900, 430, WHITE, 1, 18); poly([(900, 430), (1300, 540), (900, 650)], ACC, 1, 10, ACC, glow=True); text('START', 1100, 770, 100, WHITE, pop(t, wt(10, 'started') - .3)[1], outline=9)
def s11(t):
    k = seg(t, wt(11, 'weakest') - .2, wt(11, 'weakest') + .5); calendar(CX, 560, 520, 420, 'AGE', '60s', 1, GOLD, GOLD, 200)
    ln(CX - 40, 380, CX + 10, 520, RED, k, 16); ln(CX + 10, 520, CX - 30, 620, RED, k, 16); ln(CX - 30, 620, CX + 60, 760, RED, k, 16); ln(CX + 10, 520, CX + 140, 470, RED, k, 14)
    pawn(250, FLOOR, 330, 'you', 1)
def s12(t):
    pawn(330, FLOOR, 380, 'you', 1); bucket(1600, FLOOR - 170, 1.6); stage_glow(1600, FLOOR - 170, 330, RED, .25)
    k, a = pop(t, wt(12, 'follow') - .1)
    with at(980, 560, k): text('FOLLOW', 980, 560, 170, GOLD, a, outline=12)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
