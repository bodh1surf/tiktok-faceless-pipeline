"""m37 "Your phone is winning". YOU cyan; phone big."""
from mkit import *

def bigphone(x, y, a=1.0, s=1.0, glow=True, lab=''):
    with at(x, y, s):
        phone(x, y, 190, 340, a)
        line([(x - 70, y - 120), (x + 70, y - 120), (x + 70, y + 110), (x - 70, y + 110)], BLUE_L, a * 0.7, 4, close=True, fill=(BLUE_L, 0.2 if glow else 0.05))
        if lab: text(lab, x, y, 36, WHITE, a, 0.1)

def score(x, y, p, u, a=1.0, s=1.0):
    with at(x, y, s):
        card(x, y, 440, 130, a)
        text(f'PHONE {p}', x - 110, y, 34, WHITE, a, 0.1)
        text(f'YOU {u}', x + 110, y, 34, BLUE_L, a, 0.1)

def tick(x, y, s, a=1.0, col=BLUE_L):
    line([(x - s, y), (x - s * .3, y + s * .7), (x + s, y - s * .7)], col, a, 8)

def s0(t):
    pawn(520, FLOOR, 340, 'you', 1)
    bigphone(1250, 420, 1.0, 1.35)
    k, a = pop(t, 0.4)
    score(900, 240 + 0 * a, 1 if t > 0.6 else 0, 0, 1.0, 0.9 + 0.1 * k)
    ring(520, FLOOR - 170, 200, t, 1.2)

def s1(t):
    th = wt(1, 'three')
    pawn(420, FLOOR, 300, 'you', 1)
    bigphone(1550, 420, 1.0, 1.1)
    k, a = pop(t, S(1) + 0.05)
    with at(950, 420, 1.6 * k): clockface(950, 420, 100, t * 1.5, a)
    n = int(3 * seg(t, th - 0.1, th + 0.8))
    for i in range(3):
        kk, aa = pop(t, th + 0.25 * i)
        line([(800 + 150 * i, 600), (900 + 150 * i, 600), (900 + 150 * i, 640), (800 + 150 * i, 640)], BLUE_L, aa, 4, close=True, fill=(BLUE_L, 0.5))
    text('3 HOURS', 950, 700, 44, BLUE_L, pop(t, th)[1], 0.12, glow=True)

def s2(t):
    th = wt(2, 'thousand')
    pawn(420, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(2) + 0.05)
    with at(1100, 430, 1.0 * k):
        card(1100, 430, 400, 420, a); text('1 YEAR', 1100, 300, 40, GREY, a, 0.14)
        n = int(1095 * eo(seg(t, S(2) + 0.4, th + 0.6)))
        text(f'{n:,}', 1100, 430, 110, WHITE, a, 0.08, glow=n > 1000); text('HOURS', 1100, 540, 40, BLUE_L, a, 0.14)

def s3(t):
    tf = wt(3, 'forty'); tg = wt(3, 'gone')
    pawn(380, FLOOR, 300, 'you', 1)
    n = int(45 * seg(t, S(3) + 0.1, tg))
    for i in range(45):
        r, c = divmod(i, 15)
        x = 650 + 80 * c; y = 280 + 85 * r
        d = i < n
        line([(x - 30, y - 30), (x + 30, y - 30), (x + 30, y + 30), (x - 30, y + 30)], GREY if d else WHITE, 1.0, 3, close=True, fill=((0.02, 0.02, 0.03) if d else (0.1, 0.16, 0.24), 1.0))
    text('45 DAYS', 1250, 600, 56, BLUE_L, pop(t, tf - 0.1)[1], 0.12, glow=True)

def s4(t):
    tf = wt(4, 'fine')
    sofa_x = 700
    line([(520, FLOOR), (520, FLOOR - 140), (880, FLOOR - 140), (880, FLOOR)], WHITE, 1, 7, close=True, fill=((0.08, 0.12, 0.18), 1.0))
    line([(500, FLOOR - 140), (500, FLOOR - 230), (560, FLOOR - 230), (560, FLOOR - 140)], WHITE, 1, 7)
    pawn(700, FLOOR - 140, 220, 'you', 1)
    ring(700, FLOOR - 250, 220, t, S(4) + 0.1)
    stamp("THAT'S FINE", 1350, 330, t, tf - 0.1, BLUE_L, 60)
    bigphone(1350, 520, 0.6, 0.8)

def s5(t):
    tn = wt(5, 'nobody'); tr = wt(5, 'relax')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(5) + 0.05)
    bigphone(1000, 380, a, 1.2 * k)
    u = seg(t, tn, tr)
    line([(1000, 200), (1100 + 100 * u, 200 + 200 * u), (1150, 500)], WHITE, a, 4)
    line([(1150, 500), (1150, 570)], WHITE, a, 4)
    P.c.new_path(); P.c.arc(1150, 600, 36, 0, 2 * math.pi); rgba(BLUE_L, a); P.c.set_line_width(7); P.c.stroke()
    text('$', 1150, 600, 40, BLUE_L, a, 0.1)
    stamp('HOOKED', 1550, 360, t, tr - 0.1, BLUE_L, 50)

def s6(t):
    te = wt(6, 'engineers'); ts = wt(6, 'scrolling')
    pawn(1650, FLOOR, 300, 'you', 1)
    bigphone(1250, 400, 1.0, 1.0)
    for i, x in enumerate((420, 760)):
        k, a = pop(t, te - 0.2 + 0.25 * i)
        pawn(x, FLOOR, 240, 'grey', a * 0.9)
        line([(x + 40, FLOOR - 160), (1150, 400)], BLUE_L, a * seg(t, ts - 0.4, ts), 3)
    pill('ENGINEERS', 590, 300, t, te - 0.1, 30, WHITE)

def s7(t):
    tw = wt(7, 'win'); tl = wt(7, 'loss')
    pawn(420, FLOOR, 300, 'you', 1)
    n = int(6 * seg(t, S(7), E(7) - 0.3))
    k, a = pop(t, S(7) + 0.05)
    score(1100, 330, n, -n if False else 0, a, 1.5 * k)
    text(f'PHONE +{n}', 1100, 500, 56, WHITE, a, 0.1)
    text(f'YOU -{n}', 1100, 590, 56, BLUE_L, a, 0.1, glow=True)
    bigphone(1600, 420, a, 0.8)

def s8(t):
    th = wt(8, 'three') if False else wt(8, 'sixty')
    pawn(380, FLOOR, 300, 'you', 1)
    k, a = pop(t, S(8) + 0.05)
    with at(850, 420, 1.5 * k): clockface(850, 420, 100, 2.0, a)
    u = eo(seg(t, S(8) + 0.4, th))
    line([(950, 420), (1250 + 0 * u, 420)], BLUE_L, a * u, 5)
    n = int(365 * u)
    text(f'{n}', 1450, 420, 130, WHITE, a, 0.08, glow=n > 360); text('HOURS BACK', 1450, 530, 36, BLUE_L, a, 0.14)

def s9(t):
    tw = wt(9, 'weeks'); ts = wt(9, 'shop') if False else wt(9, 'build')
    pawn(380, FLOOR, 300, 'you', 1)
    for i in range(9):
        r, c = divmod(i, 3)
        k, a = pop(t, S(9) + 0.1 * i)
        with at(700 + 150 * c, 340 + 140 * r, k): card(700 + 150 * c, 340 + 140 * r, 120, 110, a); text('WK', 700 + 150 * c, 340 + 140 * r, 30, BLUE_L, a, 0.1)
    k, a = pop(t, ts - 0.2)
    with at(1300, 420, 1.5 * k):
        line([(1190, 330), (1410, 330), (1410, 450), (1190, 450)], WHITE, a, 5, close=True, fill=((0.06, 0.08, 0.10), 1.0))
        line([(1160, 470), (1440, 470)], WHITE, a, 8)
        line([(1230, 420), (1290, 380), (1330, 410), (1380, 360)], BLUE_L, a, 5, glow=True)
    stamp('9 WORK WEEKS', 1300, 620, t, tw - 0.2, BLUE_L, 44)

def s10(t):
    td = wt(10, 'room') ; tn = wt(10, 'tonight')
    pawn(420, FLOOR, 300, 'you', 1)
    line([(520, 600), (740, 600), (740, 640), (520, 640)], WHITE, 1, 4, close=True, fill=((0.1, 0.14, 0.2), 1.0))
    text('BOOK', 630, 620, 24, BLUE_L, 1, 0.1)
    u = seg(t, td - 0.3, td + 0.8)
    with at(1100 + 300 * u, 400, 1.3): phone(1100 + 300 * u, 400, 170, 300, 1.0 - 0.2 * u)
    door2(1650, 'OTHER ROOM', 1.0, lit=0.4 * u)
    pill('TONIGHT', 1100, 250, t, tn - 0.1, 34, BLUE_L, glow=True)

def s11(t):
    ts = wt(11, 'seven')
    pawn(380, FLOOR, 300, 'you', 1)
    n = int(7 * seg(t, ts - 0.1, E(11) - 0.5))
    for i in range(7):
        k, a = pop(t, S(11) + 0.1 * i)
        lit = i < n
        with at(700 + 130 * i, 430, k):
            card(700 + 130 * i, 430, 105, 130, a); text(['M', 'T', 'W', 'T', 'F', 'S', 'S'][i], 700 + 130 * i, 410, 36, BLUE_L if lit else GREY, a, 0.1)
            if lit: tick(700 + 130 * i, 470, 22, a)
    stamp('7 NIGHTS', 1100, 620, t, ts - 0.1, BLUE_L, 52)

def s12(t):
    tb = wt(12, 'back')
    pawn(520, FLOOR, 340, 'you', 1)
    bigphone(1250, 420, 0.7, 1.35, glow=False)
    k, a = pop(t, 0.0 + S(12) + 0.05)
    score(900, 245, 0, 1, 1.0, 0.95)
    ring(520, FLOOR - 170, 200, t, tb)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
register(SCENES)
