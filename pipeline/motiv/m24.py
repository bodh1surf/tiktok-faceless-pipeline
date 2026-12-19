"""m24 "The choice is yours" (our script). YOU cyan between two doors; others grey."""
from mkit import *

D1, D2 = 880, 1320

def doors(t, l1=0.0, l2=0.0, a=1.0):
    door2(D1, 'DOOR 1', a, l1, WHITE)
    door2(D2, 'DOOR 2', a, l2, BLUE_L)

def bed(x, y, a=1.0):
    line([(x - 70, y + 20), (x + 70, y + 20)], WHITE, a, 5)
    line([(x - 70, y + 20), (x - 70, y - 25)], WHITE, a, 5)
    line([(x - 60, y - 5), (x + 60, y - 5), (x + 60, y + 20), (x - 60, y + 20)], GREY, a, 3, close=True)
    text('Z', x + 30, y - 45, 30, WHITE, a, 0.1)

def s0(t):
    doors(t, 0.3 * seg(t, 0.4, 0.6), 0.3 * seg(t, 0.4, 0.6))
    pawn(1100, FLOOR, 330, 'you', 1)
    text('?', 1100, 250, 60, WHITE, 0.6 + 0.4 * math.sin(t * 4), 0.1)
    ring(1100, FLOOR - 165, 200, t, 1.2)
    pill('EVERY MORNING', 460, 330, t, -0.3, 34, WHITE)
    with at(460, 460, 1.2): clockface(460, 460, 60, t * 3, 1)

def s1(t):
    doors(t, 0.4)
    pawn(420, FLOOR, 330, 'you', 1)
    for i, (w, lab) in enumerate((('snooze', 'SNOOZE'), ('scroll', 'SCROLL'), ('tomorrow', 'TOMORROW'))):
        pill(lab, 640, 340 + 80 * i, t, wt(1, w) - 0.15, 30, WHITE)
    k, a = pop(t, wt(1, 'scroll') - 0.3)
    with at(D1, 470, k): phone(D1, 470, 90, 150, a)

def s2(t):
    te = wt(2, 'everyone')
    doors(t, 0.4)
    pawn(460, FLOOR, 330, 'you', 1)
    for i in range(4):
        u = eo(seg(t, S(2) + 0.25 * i, te + 0.6 + 0.25 * i))
        x = lerp(1800 - 90 * i, D1, u)
        pawn(x, FLOOR, 220, 'grey', 1 - 0.9 * seg(u, 0.85, 1.0))
    pill('EASY', D1 - 220, 360, t, wt(2, 'easy') - 0.1, 32, WHITE)

def s3(t):
    tg = wt(3, 'up'); tt = wt(3, 'train'); tw = wt(3, 'work')
    doors(t, 0, 0.5)
    pawn(460, FLOOR, 330, 'you', 1)
    pops(t, [(tt - 0.15, D2, 440, 1.0, lambda x, y, a: dumbbell(x, y, 0.8, a)),
             (tw - 0.15, D2 + 260, 470, 1.1, lambda x, y, a: laptop(x, y, a))])
    k, a = pop(t, tg - 0.2)
    with at(D1 + 220, 420, k): sun(D1 + 220, 420, 40, a, t)

def s4(t):
    te = wt(4, 'empty')
    doors(t, 0.1, 0.5)
    pawn(460, FLOOR, 330, 'you', 1)
    for i in range(4): pawn(D1 - 60 + 40 * i, FLOOR, 200, 'grey', 0.5)
    pill('HARD', D2 + 230, 380, t, wt(4, 'hard') - 0.1, 30, WHITE)
    pill('EMPTY', D2, 470, t, te - 0.1, 34, BLUE_L, glow=True)

def s5(t):
    tb = wt(5, 'both')
    f = 0.5 + 0.5 * math.sin(t * 12) if t > tb else 0
    doors(t, 0.3 * f, 0.3 * f)
    pawn(1100, FLOOR, 330, 'you', 1)
    stamp('HARD', D1, 450, t, tb - 0.1, WHITE, 40)
    stamp('HARD', D2, 450, t, tb + 0.1, BLUE_L, 40)

def s6(t):
    tn = wt(6, 'now'); tl = wt(6, 'later')
    doors(t, 0.2, 0.4)
    pawn(1100, FLOOR, 330, 'you', 1)
    k, a = pop(t, tn - 0.15)
    with at(D2, 430, k): clockface(D2, 430, 55, t * 6, a)
    text('NOW', D2, 530, 32, BLUE_L, a, 0.1, glow=True)
    k2, a2 = pop(t, tl - 0.15)
    with at(D1, 460, 0.8 * k2): calendar(D1, 460, 'LATER', a2)

def s7(t):
    tm = wt(7, 'mornings'); tl = wt(7, 'legs')
    pawn(520, FLOOR, 340, 'you', 1, hdy=-4 * math.sin(t * 3))
    sun(980, FLOOR - 40 * eo(seg(t, S(7), tm + 0.3)) - 20, 90, 0.8, t)
    k, a = pop(t, tm - 0.25)
    with at(1350, 360, 1.3 * k): clockface(1350, 360, 70, t * 2, a)
    text('5:30', 1350, 470, 40, BLUE_L, a, 0.08, glow=True)
    pill('SORE LEGS', 520, 230, t, tl - 0.1, 30, WHITE)

def s8(t):
    tf = wt(8, 'forty'); tn = wt(8, 'nothing')
    tw = wt(8, 'waking')
    with at(560, FLOOR - 40, 2.2): bed(560, FLOOR - 40, 1)
    sit = eo(seg(t, tw - 0.2, tw + 0.3))
    pawn(520, FLOOR - 60, 170 + 60 * sit, 'grey', 1, hdy=8)
    k0, a0 = pop(t, S(8) - 0.1)
    sh = 6 * math.sin(t * 40) * (seg(t, tw - 0.2, tw + 0.6) > 0) * (seg(t, tw - 0.2, tw + 0.6) < 1)
    with at(800 + sh, 400, 1.7 * k0): clockface(800 + sh, 400, 45, t * 2, a0)
    if sh: text('RING', 800, 270, 34, BLUE_L, a0, 0.15, glow=True)
    k, a = pop(t, tf - 0.2)
    with at(950, 360, 1.2 * k): calendar(950, 360, 'AGE 40', a)
    k2, a2 = pop(t, tn - 0.2)
    with at(1350, 420, 1.4 * k2): jar(1350, 420, 0.0, a2)
    text('EMPTY', 1350, 560, 34, GREY, a2, 0.1)

def s9(t):
    te = wt(9, 'easy'); tn = wt(9, 'nobody')
    doors(t, 0.1, 0.1)
    pawn(1100, FLOOR, 330, 'you', 1)
    k, a = pop(t, te - 0.2)
    door2(460, 'EASY', a * 0.7, 0, GREY)
    xmark(460, FLOOR - 150, 90, 90, seg(t, te + 0.1, te + 0.5))
    for i, x in enumerate((1550, 1680)):
        pawn(x, FLOOR, 200, 'grey', pop(t, tn - 0.1 + 0.1 * i)[1], hdy=6 * math.sin(t * 2 + i))

def s10(t):
    th = wt(10, 'hard')
    doors(t, 0.1, 0.4 + 0.5 * seg(t, th, th + 0.4))
    u = eio(seg(t, S(10) + 0.2, th + 0.5))
    x = lerp(1100, D2, u)
    pawn(x, FLOOR - 6 * abs(math.sin(t * 7)) * (u < 1), lerp(300, 270, u), 'you', 1)
    pill('YOUR HARD', D2 + 260, 400, t, th - 0.1, 34, BLUE_L, glow=True)

def s11(t):
    tm = wt(11, 'morning'); ty = wt(11, 'yours')
    door2(D1, 'DOOR 1', 0.5, 0, WHITE)
    door2(D2, 'DOOR 2', 1, 1.0, BLUE_L)
    pawn(D2, FLOOR, 270, 'you', 1)
    sun(D2 + 260, 330, 50, seg(t, tm - 0.2, tm + 0.3), t)
    ring(D2, FLOOR - 170, 200, t, ty)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
