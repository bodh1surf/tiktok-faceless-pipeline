"""m46 "Do it tired". YOU cyan."""
from mkit import *
from m36 import battery, tick
from m42 import bedbig, laptopbig, lamp, armchair, deskbig

def star(x, y, r, a=1.0):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45
        ang = -math.pi / 2 + i * math.pi / 5
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    line(pts, BLUE_L, a, 6, close=True, fill=(BLUE_L, 0.5), glow=True)

def s0(t):
    pawn(560, FLOOR, 320, 'you', 1, hdy=14)
    laptopbig(1050, 470, 1.0, 1.3)
    k, a = pop(t, -0.3)
    with at(1600, 400, 1.3 * k):
        battery(1600, 400, 0.0, a, w=240)
        text('0%', 1600, 400, 46, GREY, a * (0.5 + 0.5 * (math.sin(t * 12) > 0)), 0.1)
    ring(560, FLOOR - 160, 200, t, 1.2)

def s1(t):
    tn = wt(1, 'rested')
    pawn(480, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(1) + 0.05)
    u = seg(t, S(1), E(1))
    with at(1200 + 40 * math.sin(t * 2), 380 - 60 * u, 1.6 * k): battery(1200, 380, 1.0, a, w=260)
    line([(700, 540), (900, 540)], GREY, a, 5)
    pill('ONE STEP OUT OF REACH', 1200, 640, t, tn - 0.2, 28, GREY)

def s2(t):
    tw = wt(2, 'work'); ts = wt(2, 'school'); tf = wt(2, 'family')
    pawn(1700, FLOOR, 280, 'you', 1, hdy=10)
    k, a = pop(t, S(2) + 0.05)
    deskbig(420, a, 1.0 * k)
    k, a = pop(t, ts - 0.2)
    with at(930, 520, 1.5 * k):
        line([(860, 440), (1000, 440), (1010, 600), (850, 600)], BLUE_L, a, 7, close=True, fill=(BLUE_L, 0.25))
        line([(880, 520), (980, 520), (980, 590), (880, 590)], BLUE_L, a, 5, close=True)
        line([(880, 440), (880, 400), (980, 400), (980, 440)], WHITE, a, 6)
    with at(1080, 560, 1.4 * k):
        line([(1050, 530), (1140, 530), (1140, 600), (1050, 600)], WHITE, a, 5, close=True, fill=((0.1, 0.12, 0.2), 1.0)); line([(1095, 530), (1095, 600)], GREY, a, 3)
    k, a = pop(t, tf - 0.2)
    with at(1400, FLOOR, 1.4 * k):
        house(1400, a, 1.0) if False else None
        line([(1300, FLOOR), (1300, FLOOR - 130), (1400, FLOOR - 220), (1500, FLOOR - 130), (1500, FLOOR)], WHITE, a, 7, close=True, fill=((0.08, 0.12, 0.18), 1.0))
        for x, h in ((1370, 80), (1430, 60)): pawn(x, FLOOR, h, 'grey', a)
    text('EXHAUSTED', 1600, 740, 38, GREY, pop(t, wt(2, 'exhausted') - 0.2)[1], 0.14)

def s3(t):
    tf = wt(3, 'fine')
    pawn(560, FLOOR, 300, 'you', 1, hdy=14)
    bedbig(1150, FLOOR - 120, 1.0, 1.4)
    stamp("THAT'S FINE", 1500, 330, t, tf - 0.1, BLUE_L, 56)

def s4(t):
    td = wt(4, 'dream')
    bedbig(700, FLOOR - 120, 1.0, 1.3)
    pawn(1500, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(4) + 0.05)
    with at(1000, 300, 1.0): star(1000, 330, 120 * k, a)
    stamp("DOESN'T CARE", 1050, 600, t, td - 0.1, BLUE_L, 46)

def s5(t):
    te = wt(5, 'envy')
    pawn(380, FLOOR, 280, 'you', 0.9)
    k, a = pop(t, S(5) + 0.05)
    line([(1000, FLOOR), (1000, FLOOR - 200), (1400, FLOOR - 200), (1400, FLOOR)], WHITE, a, 6, close=True, fill=((0.08, 0.12, 0.18), 1.0))
    text('1', 1200, FLOOR - 100, 80, BLUE_L, a, 0.1)
    pawn(1200, FLOOR - 200, 210, 'grey', a)
    for dx in (-22, 22): line([(1200 + dx - 14, FLOOR - 200 - 190), (1200 + dx + 14, FLOOR - 200 - 190)], GREY, a, 4)
    text('Z z', 1330, FLOOR - 420, 40, GREY, a, 0.1)
    pill('JUST AS TIRED', 1200, 720, t, te - 0.1, 30, WHITE)

def s6(t):
    ts = wt(6, 'shift'); td = wt(6, 'dull')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(6) + 0.05)
    with at(800, 430, 1.2 * k):
        line([(700, 400), (900, 400)], WHITE, a, 12)
        for dx in (-90, 90): line([(800 + dx - 25, 340), (800 + dx + 25, 340), (800 + dx + 25, 460), (800 + dx - 25, 460)], BLUE_L, a, 5, close=True, fill=(BLUE_L, 0.5))
    k, a = pop(t, td - 0.4)
    laptopbig(1200, 440, a, 1.3 * k)
    k, a = pop(t, td)
    with at(1620, 430, 1.5 * k): clockface(1620, 430, 100, 5.2, a)
    text('10 PM', 1620, 580, 40, BLUE_L, a, 0.14)

def s7(t):
    tt = wt(7, 'twenty')
    pawn(420, FLOOR, 300, 'you', 1, hdy=10)
    k, a = pop(t, S(7) + 0.05)
    n = int(20 * seg(t, tt, tt + 1.0))
    with at(1100, 380, 1.4 * k):
        card(1100, 380, 400, 200, a); text(f'{20 - n:02d}:00', 1100, 380, 100, WHITE, a, 0.05, glow=True)
    pill('START', 1100, 600, t, S(7) + 0.3, 44, BLUE_L, glow=True)

def s8(t):
    tm = wt(8, 'closer')
    pawn(380 + 700 * eo(seg(t, S(8), tm + 0.5)), FLOOR, 300, 'you', 1)
    for i in range(5):
        k, a = pop(t, S(8) + 0.15 * i)
        line([(700 + 160 * i, FLOOR + 10), (820 + 160 * i, FLOOR + 10), (820 + 160 * i, FLOOR - 30 - 22 * i), (700 + 160 * i, FLOOR - 30 - 22 * i)], BLUE_L if i == 2 else WHITE, a, 5, close=True, fill=((0.08, 0.12, 0.18), 1.0))
    text('20 MIN', 1020, 310, 50, BLUE_L, pop(t, tm - 0.3)[1], 0.12, glow=True)
    line([(1600, FLOOR), (1600, FLOOR - 300)], WHITE, 1, 10); text('FINISH', 1600, FLOOR - 340, 34, WHITE, 1, 0.14)

def s9(t):
    tf = wt(9, 'feeling'); tc = wt(9, 'choice')
    u = seg(t, tc - 0.2, tc + 1.0)
    pawn(520 + 380 * u, FLOOR, 300, 'you', 1, hdy=10 * (1 - u))
    k, a = pop(t, S(9) + 0.05)
    with at(520, 260, 1.0 * k):
        cl = [(430, 290), (400, 240), (440, 200), (500, 190), (560, 170), (620, 200), (650, 250), (620, 290), (540, 300)]
        line(cl, GREY, a * (1 - 0.7 * u), 6, close=True, fill=((0.1, 0.1, 0.12), 1.0))
        text('TIRED', 525, 245, 34, GREY, a * (1 - 0.7 * u), 0.12)
    with at(1400, FLOOR, 1.3): door2(1400, 'CHOICE', 1.0, lit=seg(t, tc, tc + 0.8))
    stamp('A FEELING', 520, 700, t, tf - 0.2, GREY, 40)
    stamp('A CHOICE', 1400, 700, t, tc - 0.1, BLUE_L, 46)

def s10(t):
    tb = wt(10, 'couch'); tt = wt(10, 'small')
    armchair(1450); text('"SIT"', 1450, 330, 40, GREY, pop(t, tb - 0.2)[1], 0.14)
    u = seg(t, tt, tt + 1.0)
    pawn(500 + 500 * u, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(10) + 0.05)
    with at(1000, 640, 1.0): pill('ONE SMALL THING FIRST', 1000, 720, t, S(10) + 0.1, 32, BLUE_L, glow=True)
    k, a = pop(t, tt - 0.1)
    with at(800, 440, 1.2 * k): card(800, 440, 150, 150, a); tick(800, 445, 40, a)

def s11(t):
    te = wt(11, 'earned')
    armchair(900); pawn(900, FLOOR - 70, 300, 'you', 1)
    lamp(1450, 450, 1.0, 1.4)
    ring(900, FLOOR - 200, 260, t, S(11) + 0.1)
    stamp('EARNED', 1450, 700, t, te - 0.2, BLUE_L, 52)

def s12(t):
    tt = wt(12, 'tired')
    pawn(560, FLOOR, 330, 'you', 1)
    laptopbig(1050, 470, 1.0, 1.3)
    battery(1600, 400, 1.0, 1.0, w=240)
    text('100%', 1600, 400, 46, WHITE, 1, 0.1)
    ring(560, FLOOR - 165, 200, t, tt)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
