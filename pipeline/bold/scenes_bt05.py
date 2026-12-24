"""bt05 'Twenty minutes is three weeks' - 9:16 vertical."""
from bkit import *
TAIL = 0.9; LOOP_AT = 0.0
WORDS = []; ST = []
def init(cfg, words, timing, starts):
    global WORDS, ST; WORDS = words; ST = starts
def S(i): return ST[i]
def wt(i, key, nth=0):
    hits = [w['s'] for w in WORDS[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
    return hits[nth] if len(hits) > nth else ST[i] + .3 * nth
def weeks(y0, rows, t, t0, d=.22, col=ACC, lit=None, sp=170, bh=124):
    """rows of 5 day-blocks (one work week per row), pop in one by one."""
    for r in range(rows):
        for c in range(5):
            i = r * 5 + c; k, a = pop(t, t0 + d * i, .2); x = 170 + c * 185; y = y0 + r * sp
            with at(x, y, k): frect(x - 75, y - bh / 2, 150, bh, 14, col, a * .95)
def wedge(x, y, r, frac, col=ACC, a=1.0):
    if P.glow: return
    P.c.new_path(); P.c.move_to(x, y); P.c.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); P.c.close_path(); rgba(col, a); P.c.fill()

def s0(t):
    clock(330, 770, 190, 0, 1); wedge(330, 770, 170, 20 / 60, ACC, .9)
    pawn(800, 960, 300, 'you', 1)
    weeks(1080, 3, t, .5, .09, ACC, None, 120, 92)
    ring(330, 770, 200, t, 1.2, .7, GOLD)
def s1(t):
    clock(CX, 700, 130, 0, 1); wedge(CX, 700, 117, 20 / 60, ACC, .9); arrow(CX, 860, CX, 960, seg(t, S(1) + .6, S(1) + 1.0), GOLD, 1, 16)
    weeks(1060, 3, t, S(1) + 1.0, .09, ACC, None, 120, 92)
    k, a = pop(t, wt(1, 'typo')); text('NOT A TYPO', CX, 1440 if False else 1430, 130, WHITE, a, outline=12)
def s2(t):
    pre = 1 - seg(t, wt(2, 'twenty') - .1, wt(2, 'twenty') + .15)
    if pre > 0: text('DO THE MATH', CX, 960, 150, GOLD, pre * pop(t, S(2) + .1)[1], outline=12); text('?', CX, 1180, 300, GOLD, pre * pop(t, S(2) + .4)[1], outline=16)
    k1, a1 = pop(t, wt(2, 'twenty')); k2, a2 = pop(t, wt(2, 'three', 1) if False else wt(2, 'three'))
    with at(CX, 720, k1): text('20 MIN', CX, 720, 200, ACC, a1, outline=16)
    text('×', CX, 930, 140, GREY, a2, outline=10)
    with at(CX, 1150, k2): text('365 DAYS', CX, 1150, 190, WHITE, a2, outline=16)
def s3(t):
    pawn(930, FLOOR + 10, 250, 'you', 1)
    k1, a1 = pop(t, S(3) + .1); k2, a2 = pop(t, wt(3, 'about'))
    with at(CX, 760, k1): text('7,300', CX, 760, 260, WHITE, a1, outline=18); text('MINUTES', CX, 1010, 110, GREY, a1, outline=10)
    arrow(CX, 1090, CX, 1170, seg(t, wt(3, 'about') - .2, wt(3, 'about') + .2), GOLD, 1, 16)
    if t < wt(3, 'about'): clock(CX, 1330, 130, t * .2, 1); wedge(CX, 1330, 117, 20 / 60, ACC, .9)
    with at(CX, 1280, k2): text('122 HOURS', 470, 1330, 170, ACC, a2, outline=14)
def s4(t):
    pre = 1 - seg(t, wt(4, 'forty') - .1, wt(4, 'forty') + .15)
    if pre > 0: text('1 WORK WEEK', CX, 1000, 150, WHITE, pre * pop(t, S(4) + .1)[1], outline=12); calendar(CX, 1230, 300, 200, 'MON-FRI', '5', pre, WHITE, WHITE, 100)
    for i in range(3):
        k, a = pop(t, wt(4, 'three') + .25 * i if i else wt(4, 'forty')); x = 235 + i * 305
        with at(x, 880, k): calendar(x, 880, 260, 300, f'WEEK {i + 1}', '40H', a, WHITE, ACC, 150)
    text('3 WORK WEEKS', 480, 1230, 110, WHITE, pop(t, wt(4, 'three'))[1], outline=12)
    pawn(940, FLOOR + 10, 250, 'you', 1)

def s5(t):
    tick(CX, 820, 230, seg(t, S(5) + .1, S(5) + .7), ACC, 1, 64)
    clock(CX, 1220, 110, 0, 1); wedge(CX, 1220, 98, 20 / 60, ACC, .9)
    text('TOO SMALL?', CX, 1420 if False else 1400, 100, GREY, pop(t, wt(5, 'too') - .1)[1], outline=9)
def s6(t):
    pawn(930, FLOOR + 10, 250, 'you', 1)
    phone(CX, 960, 1.9, 1); n = (t * 90) % 220
    for i in range(5):
        y = 780 + ((i * 110 + n) % 560); frect(CX - 150, y, 300, 70, 14, (0.25, .35, .5), .9) if 780 < y < 1250 else None
    f = seg(t, S(6) + .3, S(6) + 2.8); clock(160, 620, 90, 0, 1); wedge(160, 620, 80, 20 / 60 * (1 - f), ACC, .9)
    text('GONE', CX, 1420, 160, RED, pop(t, wt(6, 'vanishes') - .1)[1], outline=14)
def s7(t):
    pawn(CX, FLOOR + 10, 300, 'you', 1, arm=eo(seg(t, S(7) + .4, S(7) + .8))); weeks(660, 3, t, S(7) + .6, .12, GOLD, None, 115, 92)
    text('ONE SKILL', CX, 1000, 130, WHITE, pop(t, wt(7, 'one') - .1)[1], outline=12)
def s8(t):
    items = [('guitar', wt(8, 'guitar')), ('writing', wt(8, 'writing')), ('coding', wt(8, 'coding')), ('language', wt(8, 'language'))]
    pos = [(310, 780), (770, 780), (310, 1130), (770, 1130)]
    for i, ((nm, t0), (x, y)) in enumerate(zip(items, pos)):
        k, a = pop(t, t0 - .15)
        with at(x, y, k):
            if i == 0: circle(x - 20, y + 40, 85, GOLD, a); circle(x - 20, y + 40, 28, (0.1, .07, 0), a); ln(x + 30, y - 10, x + 150, y - 130, GOLD, a, 24)
            elif i == 1: ln(x - 90, y + 90, x + 90, y - 90, WHITE, a, 34); poly([(x - 100, y + 100), (x - 85, y + 60), (x - 60, y + 85)], GOLD, a, 4, GOLD)
            elif i == 2: text('</>', x, y, 190, ACC, a, outline=10)
            else: box(x, y, 250, 150, BLUE, a, 10, (0.06, .1, .16), 40); text('HI', x, y, 90, WHITE, a, outline=6); poly([(x - 40, y + 75), (x - 70, y + 125), (x, y + 75)], BLUE, a, 10, (0.06, .1, .16), False)
        text(nm.upper(), x, y + 200, 70, WHITE, a, outline=8)
def s9(t):
    pawn(930, FLOOR + 10, 250, 'you', 1)
    weeks(620, 6, t, S(9) + .3, .05, ACC, None, 120, 90); text('6 WEEKS', CX, 1370, 150, GOLD, pop(t, wt(9, 'six') - .1)[1], outline=12)
def s10(t):
    clock(230, 960, 150, 0, 1); wedge(230, 960, 135, 20 / 60, ACC, .9)
    w = eo(seg(t, S(10) + .2, S(10) + 2.4)); frect(400, 950, 600 * w, 20 * (1 - .6 * w) + 6, 8, GREY, 1)
    text('TOO THIN', CX, 760, 190, RED, pop(t, S(10) + .3)[1], outline=14); pawn(CX, FLOOR + 10, 300, 'you', 1)
def s11(t):
    sec = max(0, 1200 - int(max(0, t - S(11)) * 60)); text(f'{sec // 60}:{sec % 60:02d}', CX, 960, 330, ACC, 1, outline=20)
    clock(CX, 1250, 100, t * .3, 1); text('TONIGHT', CX, 1420, 120, GOLD, pop(t, wt(11, 'tonight') - .2)[1], outline=10)
    pawn(130, FLOOR + 10, 180, 'you', 1)
def s12(t):
    phone(CX + 150, 900, 1.6, 1); clock(250, 900, 120, 0, 1); wedge(250, 900, 108, 20 / 60, ACC, .9)
    tk = wt(12, 'take'); u = seg(t, tk - .2, tk + 1.0)
    for i in range(6):
        v = (t * .7 + i / 6) % 1; x = lerp(380, 640, v) if u < .5 else lerp(640, 380, v)
        coin(x, 760 + 40 * math.sin(i), 34, 1 if u < .5 else 1)
    text('TAKE THEM BACK' if u > .3 else 'STOLEN', CX, 1400, 120, ACC if u > .3 else RED, 1, outline=11)
def s13(t):
    clock(330, 770, 190, 0, 1); wedge(330, 770, 170, 20 / 60, ACC, .9); pawn(800, 960, 300, 'you', 1)
    weeks(1080, 3, t, -3, .09, ACC, None, 120, 92); ring(330, 770, 200, t, 1.2, .7, GOLD)
    k, a = pop(t, wt(13, 'follow') - .1)
    with at(CX, 1470, k): text('FOLLOW', CX, 1470, 200, GOLD, a, outline=14)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
