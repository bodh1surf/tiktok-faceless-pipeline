"""m52 "Your future self is watching". YOU cyan."""
from mkit import *
from m36 import tick
from m34 import coin
from m42 import bedbig
RED = (1.0, 0.36, 0.36)

def eye(x, y, a=1.0, s=1.0, look=0.0):
    with at(x, y, s):
        line([(x - 150, y), (x - 70, y - 70), (x + 70, y - 70), (x + 150, y), (x + 70, y + 70), (x - 70, y + 70)], BLUE_L, a, 9, close=True, fill=((0.06, 0.12, 0.2), 1.0), glow=True)
        ring(x + 40 * look, y, 42, 9, 9) if False else None
        line([(x + 40 * look - 36, y), (x + 40 * look, y - 36), (x + 40 * look + 36, y), (x + 40 * look, y + 36)], WHITE, a, 8, close=True, fill=(BLUE_L, 0.9), glow=True)

def dumbbell(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x - 110, y), (x + 110, y)], WHITE, a, 12)
        for d in (-1, 1):
            line([(x + d * 110 - 25, y - 70), (x + d * 110 + 25, y - 70), (x + d * 110 + 25, y + 70), (x + d * 110 - 25, y + 70)], col, a, 8, close=True, fill=(col, 0.4))

def purse(x, y, a=1.0, s=1.0, col=BLUE_L):
    with at(x, y, s):
        line([(x - 110, y - 70), (x + 110, y - 70), (x + 110, y + 80), (x - 110, y + 80)], col, a, 8, close=True, fill=(col, 0.25))
        line([(x - 110, y - 20), (x + 110, y - 20)], col, a, 6)
        line([(x + 40, y + 10), (x + 110, y + 10)], WHITE, a, 6)

def gift(x, y, a=1.0, s=1.0):
    with at(x, y, s):
        line([(x - 90, y - 50), (x + 90, y - 50), (x + 90, y + 90), (x - 90, y + 90)], BLUE_L, a, 8, close=True, fill=(BLUE_L, 0.3), glow=True)
        line([(x, y - 50), (x, y + 90)], WHITE, a, 8); line([(x - 100, y - 50), (x + 100, y - 50)], WHITE, a, 8)
        line([(x, y - 50), (x - 50, y - 100), (x - 10, y - 100)], WHITE, a, 6); line([(x, y - 50), (x + 50, y - 100), (x + 10, y - 100)], WHITE, a, 6)

def moon(x, y, a=1.0, s=1.0):
    import math
    with at(x, y, s):
        line([(x + 70 * math.cos(i / 12 * 6.283), y + 70 * math.sin(i / 12 * 6.283)) for i in range(13)], WHITE, a, 8, close=True, fill=(WHITE, 0.25), glow=True)

def old(x, h=380, a=1.0):
    pawn(x, FLOOR, h, 'you', a * 0.9)

def s0(t):
    pawn(520, FLOOR, 320, 'you', 1)
    k, a = pop(t, 0.3)
    eye(1250, 400, a, 1.8 * k, look=-1 + 0.5 * seg(t, 1, 2))
    ring(1250, 400, 280, t, 0.9)

def s1(t):
    tc = wt(1, 'choice')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.3)
    old(1500, 400, a)
    for i in range(3):
        g = seg(t, tc + 0.2 * i, tc + 0.2 * i + 0.6)
        line([(620 + 200 * g, 480), (800 + 200 * g, 480)], BLUE_L, g * (1 - g) * 4 * 0.9 if g < 1 else 0.0, 8) if False else ring(1500, 440, 60 + 80 * g + 60 * i, t, tc + 0.2 * i)
    pill('FEELS IT', 1500, 260, t, wt(1, 'feel'), 34, BLUE_L, glow=True)

def s2(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(2) + 0.1)
    bedbig(1050, 520, a, 2.2 * k)
    k2, a2 = pop(t, S(2) + 0.3)
    moon(1650, 360, a2, 1.3 * k2)
    pill('NIGHT OFF', 1050, 800, t, wt(2, 'night'), 34, BLUE_L, glow=True)

def s3(t):
    tf = wt(3, 'five')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, tf - 0.2)
    calendar(1000, 360, '5 YRS', a)
    k2, a2 = pop(t, S(3) + 0.3)
    old(1550, 420, a2)

def s4(t):
    tg = wt(4, 'grateful'); tp = wt(4, 'paying')
    pawn(260, FLOOR, 260, 'you', 1)
    old(640, 400, 1)
    k, a = pop(t, tg)
    with at(1000, 380, 1.5 * k): tick(1000, 380, 80, a)
    k2, a2 = pop(t, tp)
    purse(1500, 400, a2, 1.4 * k2, RED)
    xmark(1500, 400, 100, 100, seg(t, tp + 0.3, tp + 0.7))

def s5(t):
    pawn(420, FLOOR, 280, 'you', 1)
    k, a = pop(t, S(5) + 0.2)
    old(1100, 400, a)
    line([(620, 520), (880, 520)], BLUE_L, a, 10); line([(840, 480), (890, 520), (840, 560)], BLUE_L, a, 10)
    pill('YOU', 420, 760, t, S(5) + 0.4, 34, BLUE_L, glow=True)
    pill('ONLY OLDER', 1100, 760, t, wt(5, 'older'), 34, GREY)
    xmark(1550, 480, 90, 90, seg(t, wt(5, 'change'), wt(5, 'change') + 0.5))
    k2, a2 = pop(t, wt(5, 'change')); 
    with at(1550, 480, k2): text('CHANGE', 1550, 480, 50, GREY, a2, 0.14)

def s6(t):
    tw = wt(6, 'workout'); ti = wt(6, 'inherit')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, tw)
    dumbbell(1000, 420, a, 1.8 * k)
    xmark(1000, 420, 200, 120, seg(t, tw + 0.3, tw + 0.8))
    k2, a2 = pop(t, ti)
    pawn(1600, FLOOR, 210, 'grey', a2 * 0.9)
    pill('WEAKER', 1600, 380, t, ti + 0.2, 32, RED)

def s7(t):
    ts = wt(7, 'spend'); ti = wt(7, 'inherit')
    pawn(420, FLOOR, 300, 'you', 1)
    for i in range(3):
        k, a = pop(t, ts + 0.15 * i)
        coin(900 + 160 * i, 360 + 70 * i - seg(t, ts + 0.5, ts + 1.2) * 0, a, 1.2 * k)
    k2, a2 = pop(t, ti)
    purse(1500, 520, a2, 1.7 * k2, GREY)
    pill('EMPTY', 1500, 740, t, ti + 0.3, 36, RED)

def s8(t):
    th = wt(8, 'hard'); ti = wt(8, 'head')
    pawn(420, FLOOR, 300, 'you', 1)
    for i in range(4):
        k, a = pop(t, th + 0.15 * i)
        line([(800 + 150 * i, FLOOR - 70 * i), (950 + 150 * i, FLOOR - 70 * i), (950 + 150 * i, FLOOR - 70 * (i + 1)), (800 + 150 * i, FLOOR - 70 * (i + 1))], BLUE_L if i == 3 else WHITE, a, 6, close=True, fill=((0.08, 0.14, 0.22), 1.0))
    k, a = pop(t, ti)
    flag(1500, FLOOR - 420, a, 1.0) if False else None
    stamp('HEAD START', 1250, 250, t, ti, BLUE_L, 70)

def s9(t):
    tr = wt(9, 'rob')
    pawn(420, FLOOR, 300, 'you', 1)
    pawn(1000, FLOOR, 280, 'grey', 1)
    k, a = pop(t, S(9) + 0.4)
    purse(1350, 500, a, 1.2 * k, GREY)
    xmark(1350, 500, 170, 120, seg(t, wt(9, 'never'), wt(9, 'never') + 0.5))
    k2, a2 = pop(t, wt(9, 'why'))
    old(1600, 400, a2)
    with at(1600, 250, 1.4 * k2): text('?', 1600, 250, 100, RED, a2, 0.1, glow=True)

def s10(t):
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(10) + 0.3)
    gift(1000, 420, a, 1.8 * k)
    k2, a2 = pop(t, wt(10, 'met'))
    old(1600, 380, a2)
    line([(1250, 520), (1450, 520)], BLUE_L, a2, 10); line([(1410, 480), (1460, 520), (1410, 560)], BLUE_L, a2, 10)

def s11(t):
    tq = wt(11, 'question'); tt = wt(11, 'thank')
    pawn(420, FLOOR, 320, 'you', 1)
    k, a = pop(t, S(11) + 0.1)
    with at(1000, 400, 1.5 * k):
        line([(850, 300), (1150, 300), (1150, 480), (1040, 480), (980, 550), (990, 480), (850, 480)], BLUE_L, a, 8, close=True, fill=((0.06, 0.12, 0.2), 1.0), glow=True)
        text('?', 1000, 390, 120, BLUE_L, a, 0.1, glow=True)
    k1, a1 = pop(t, S(11) + 0.3)
    old(1600, 400, a1)
    k2, a2 = pop(t, tt)
    tick(1600, 230, 60 * k2, a2)

def s12(t):
    pawn(520, FLOOR, 320, 'you', 1)
    k, a = pop(t, 0.3)
    eye(1250, 360, a, 1.6 * k)
    k2, a2 = pop(t, wt(12, 'proud'))
    old(1250, 300, a2) if False else None
    tick(1250, 640, 90 * k2, a2)
    stamp('PROUD', 1250, 780, t, wt(12, 'proud'), BLUE_L, 80)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
