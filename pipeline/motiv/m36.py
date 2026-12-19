"""m36 "Stop waiting for motivation". YOU cyan."""
from mkit import *

def tick(x, y, s, a=1.0, col=BLUE_L):
    line([(x - s, y), (x - s * .3, y + s * .7), (x + s, y - s * .7)], col, a, 8)

def battery(x, y, fill, a=1.0, blink=False, w=260):
    c = BLUE_L if fill > 0.05 else GREY
    line([(x - w / 2, y - 70), (x + w / 2, y - 70), (x + w / 2, y + 70), (x - w / 2, y + 70)], WHITE, a, 6, close=True)
    line([(x + w / 2, y - 25), (x + w / 2 + 26, y - 25), (x + w / 2 + 26, y + 25), (x + w / 2, y + 25)], WHITE, a, 6, close=True)
    if fill > 0.02:
        ww = (w - 24) * fill
        line([(x - w / 2 + 12, y - 56), (x - w / 2 + 12 + ww, y - 56), (x - w / 2 + 12 + ww, y + 56), (x - w / 2 + 12, y + 56)], BLUE_L, a, 3, close=True, fill=(BLUE_L, 0.6))

def s0(t):
    pawn(600, FLOOR, 330, 'you', 1)
    k, a = pop(t, -0.3)
    with at(1200, 400, 1.3 * k):
        battery(1200, 400, 0.0, a)
        text('0%', 1200, 400, 50, GREY, a * (0.5 + 0.5 * (math.sin(t * 12) > 0)), 0.1)
    text('MOTIVATION', 1200, 520, 34, WHITE, a, 0.12)
    xmark(1200, 400, 60, 60, seg(t, 0.5, 0.8))
    ring(1200, 400, 190, t, 1.2)

def s1(t):
    tc = wt(1, 'wakes') ; ty = wt(1, 'admire')
    kb, ab = pop(t, S(1) + 0.05)
    with at(1100, 420, 2.0 * kb * (1 - 0.45 * seg(t, wt(1, 'wakes') - 0.3, wt(1, 'wakes') + 0.2))):
        battery(1100, 420, 0.0, ab, w=260); xmark(1100, 420, 60, 60, seg(t, S(1) + 0.2, S(1) + 0.5))
    for i, x in enumerate((420, 780, 1140)):
        k, a = pop(t, tc + 0.2 * i - 0.2)
        x = x + 150
        pawn(x, FLOOR, 240, 'grey', a * 0.9)
        text('Z z', x + 60, FLOOR - 270 + 8 * math.sin(t * 3 + i), 40, GREY, a, 0.1)
        with at(x, 330, k):
            ring(x, 330, 55, t, tc + 0.2 * i) if False else line([(x-45,330),(x-30,295),(x+30,295),(x+45,330),(x+30,365),(x-30,365)], WHITE, a, 5, close=True)
            line([(x, 330), (x, 305)], BLUE_L, a, 4); line([(x, 330), (x + 18, 335)], BLUE_L, a, 4)
    pill('NOT EXCITED', 780, 560, t, ty - 0.2, 28, WHITE)

def s2(t):
    tr = wt(2, 'ready')
    pawn(520, FLOOR, 300, 'you', 1)
    pawn(1250, FLOOR - 80, 300, 'grey', 1)
    line([(1050, FLOOR), (1450, FLOOR), (1450, FLOOR - 80), (1050, FLOOR - 80)], WHITE, 0.8, 4, close=True, fill=((0.08, 0.1, 0.14), 1.0))
    pill('READY', 1250, 300, t, tr - 0.1, 34, WHITE)
    xmark(1250, 300, 100, 40, seg(t, tr + 0.5, tr + 0.8))

def s3(t):
    tg = wt(3, 'anyway'); tt = wt(3, 'do')
    pawn(1100, FLOOR, 300, 'grey', 1)
    text('Zzz', 1160, FLOOR - 330, 40, GREY, 1 - seg(t, S(3), tt), 0.1)
    pill('THEY DON\'T', 520, 330, t, S(3) - 0.1, 34, WHITE)
    stamp('ANYWAY', 1500, 400, t, tg - 0.2, BLUE_L, 48)
    pawn(1100, FLOOR, 300, 'you', 1) if False else ring(1100, FLOOR - 150, 170, t, tg)

def s4(t):
    tf = wt(4, 'fine'); tw = wt(4, 'safe')
    pawn(520, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    with at(1100, 420, 1.4 * k):
        line([(1000, 400), (1200, 400), (1200, 520), (1000, 520)], WHITE, a, 6, close=True, fill=((0.08, 0.1, 0.14), 1.0))
        line([(1040, 400), (1040, 340), (1160, 340), (1160, 400)], WHITE, a, 6)
        text('SAFE', 1100, 460, 36, BLUE_L, a, 0.12)
    stamp("THAT'S FINE", 1520, 330, t, S(4) + 0.1, BLUE_L, 62)

def s5(t):
    pawn(460, FLOOR, 340, 'you', 1)
    n = int(12 * seg(t, S(5) + 0.2, E(5) - 0.3))
    MON = ['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC']
    k, a = pop(t, S(5))
    with at(1150, 450, 1.0 * k):
        card(1150, 450, 420, 440, a)
        text('YEAR', 1150, 290, 50, GREY, a, 0.12)
        text(MON[min(n, 11)], 1150, 450, 130, WHITE, a, 0.1, glow=True)
        line([(960, 560), (960 + 380 * (n / 12.0), 560)], BLUE_L, a, 10)
    pill('GONE', 1550, 400, t, wt(5, 'disappears') - 0.1, 34, GREY)

def s6(t):
    tm = wt(6, 'result'); ts = wt(6, 'starting')
    pawn(420, FLOOR, 300, 'you', 1)
    pill('ACTION', 850, 340, t, S(6), 34, WHITE)
    pill('MOTIVATION', 1400, 340, t, S(6) + 0.2, 34, BLUE_L, glow=True)
    line([(1000, 340), (1220, 340)], BLUE_L, pop(t, tm)[1], 6)
    pill('X', 1110, 480, t, ts, 30, GREY)
    line([(1220, 480), (1000, 480)], GREY, pop(t, ts)[1], 5)
    xmark(1110, 480, 60, 40, seg(t, ts + 0.2, ts + 0.5))

def s7(t):
    tl = wt(7, 'lace'); tw = wt(7, 'walk'); tf = wt(7, 'feeling')
    pawn(520, FLOOR, 330, 'you', 1)
    k, a = pop(t, tl)
    with at(900, 570, 1.3 * k): line([(850, 590), (950, 590), (950, 550), (880, 540), (850, 560)], WHITE, a, 6, close=True)
    door2(1300, 'OUT', 1.0, lit=seg(t, tw, tw + 0.8))
    k, a = pop(t, tf)
    with at(520, 250, 1.4 * k):
        line([(520, 205), (555, 255), (540, 300), (500, 300), (485, 255)], BLUE_L, a, 6, close=True, fill=(BLUE_L, 0.5))

def s8(t):
    tf = wt(8, 'five'); tm = wt(8, 'months')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, tf - 0.1)
    w1 = 320 + 100 * seg(t, tf, tf + 0.3)
    line([(700, 260), (700 + w1, 260), (700 + w1, 360), (700, 360)], BLUE_L, a, 5, close=True, fill=(BLUE_L, 0.55))
    text('5 MIN', 700 + w1 / 2, 310, 44, WHITE, a, 0.12)
    u = seg(t, tm - 0.3, tm + 0.6)
    line([(700, 430), (700 + 1000 * u, 430), (700 + 1000 * u, 530), (700, 530)], GREY, 1, 5, close=True)
    text('PLANNING', 700 + 500 * u, 480, 44, GREY, pop(t, tm - 0.3)[1], 0.12)

def s9(t):
    tr = wt(9, 'receipt'); ts = wt(9, 'comes')
    pawn(480, FLOOR, 300, 'you', 1)
    k0, a0 = pop(t, S(9) + 0.05)
    with at(900, 330, 1.4 * k0):
        line([(720, 270), (1080, 270), (1080, 390), (720, 390)], BLUE_L, a0, 6, close=True, fill=(BLUE_L, 0.4))
        text('START', 900, 330, 70, WHITE, a0, 0.12, glow=True)
    u = eo(seg(t, tr - 0.2, tr + 1.2))
    y = 400 + 200 * u
    line([(1300, 400), (1500, 400), (1500, y), (1300, y)], WHITE, 1, 4, close=True, fill=((0.1, 0.12, 0.16), 1.0))
    if u > 0.3: text('MOTIVATION', 1400, 450, 28, BLUE_L, 1, 0.1)

def s10(t):
    tw = wt(10, 'badly'); tb = wt(10, 'going')
    u = seg(t, tw, tw + 1.2)
    pawn(520 + 400 * u, FLOOR + 8 * math.sin(t * 8) * (1 - u), 330, 'you', 1)
    k, a = pop(t, S(10) + 0.1)
    with at(1350, 400, 1.3 * k): battery(1350, 400, 0.15 + 0.7 * seg(t, tw, E(10)), a)

def s11(t):
    tb = wt(11, 'reason')
    u = seg(t, S(11), E(11) - 0.5)
    pawn(600 + 500 * u, FLOOR, 360, 'you', 1)
    k, a = pop(t, S(11))
    with at(1350, 400, 1.3 * k): battery(1350, 400, 1.0, a)
    ring(1350, 400, 190, t, tb)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
