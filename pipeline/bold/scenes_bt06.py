"""bt06 'You get four thousand weeks' - 9:16 vertical. Grid = 80 rows (years) x 52 cols (weeks)."""
from bkit import *
TAIL = 0.9; LOOP_AT = 0.0
COLS, ROWS = 52, 80; CW, CH = 15.6, 9.6; GX = CX - COLS * CW / 2; GY = 560
WORDS = []; ST = []
def init(cfg, words, timing, starts):
    global WORDS, ST; WORDS = words; ST = starts
def S(i): return ST[i]
def wt(i, key, nth=0):
    hits = [w['s'] for w in WORDS[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
    return hits[nth] if len(hits) > nth else ST[i] + .3 * nth
def grid(fn, a=1.0, ox=0, oy=0, k=1.0, r=3.6):
    if a <= 0.01: return
    c = P.c
    for rw in range(ROWS):
        for cl_ in range(COLS):
            v = fn(rw, cl_)
            if v is None: continue
            col, al, rr = v[0], v[1], (v[2] if len(v) > 2 else r)
            if P.glow and rr == r and col is not ACC and col is not WHITE: continue
            c.new_path(); c.arc(GX + cl_ * CW + CW / 2 + ox, GY + rw * CH + CH / 2 + oy, rr, 0, 6.3); rgba(col, al * a); c.fill()
def plain(rw, c_): return (BLUE, .75)

def s0(t):
    grid(lambda r, c: (BLUE, .7)); k, a = pop(t, .4)
    with at(CX, 900, k): text('~4,160', CX, 900, 250, WHITE, a, outline=20)
    pawn(CX, FLOOR + 40, 230, 'you', 1); ring(CX, 900, 330, t, 1.2, .8, GOLD)
    text('?', CX + 330, 1250, 170, GOLD, pop(t, .8)[1], outline=10, glow=True)

def s1(t):
    grid(lambda r, c: (BLUE, .3)); sparkles(t, 12, WHITE)
    k1, a1 = pop(t, S(1) + .1); k2, a2 = pop(t, wt(1, 'fifty')); k3, a3 = pop(t, wt(1, 'four'))
    with at(CX, 700, k1): text('80 YEARS', CX, 700, 190, WHITE, a1, outline=14)
    text('×', CX, 880, 130, GREY, a2, outline=10)
    with at(CX, 1060, k2): text('52 WEEKS', CX, 1060, 190, BLUE, a2, outline=14)
    with at(CX, 1280, k3): text('= 4,160', CX, 1280, 230, ACC, a3, outline=16, glow=True)

def s2(t):
    row = int(max(0, t - S(2)) * 7) % ROWS
    grid(lambda r, c: (WHITE, 1, 4.6) if r == row else (BLUE, .55))
    text('1 ROW = 1 YEAR', CX, 1500, 100, WHITE, pop(t, S(2) + .3)[1], outline=9)
    pawn(180, FLOOR + 10, 200, 'you', 1)

def s3(t):
    box(CX, 1020, 640, 900, WHITE, 1, 12, (0.05, .06, .07), 60)
    if not P.glow:
        P.c.save(); P.c.translate(CX, 1020); P.c.scale(.62, .62); P.c.translate(-CX, -(GY + ROWS * CH / 2)); grid(lambda r, c: (BLUE, .8)); P.c.restore()
    text('ONE SCREEN', CX, 1560, 110, GOLD, pop(t, wt(3, 'screen') - .2)[1], outline=9)

def s4(t):
    k, a = pop(t, S(4) + .1); tick(CX, 900, 260, seg(t, S(4) + .15, S(4) + .7), ACC, 1, 70)
    text("THAT'S FINE", CX, 1280, 170, WHITE, pop(t, wt(4, "that's") + .1)[1], outline=14)

def s5(t):
    p = eo(seg(t, S(5) + .5, S(5) + 3.4)); lim = 44 * p
    grid(lambda r, c: (GREY, .45) if r < lim else (BLUE, .8))
    text('USED', CX, 1500, 120, GREY, pop(t, wt(5, 'used') - .1)[1], outline=9)
    pawn(180, FLOOR + 10, 200, 'you', 1)

def s6(t):
    grid(lambda r, c: (GREY, .35) if r < 52 else (BLUE, .8))
    ti = [wt(6, 'sleeping'), wt(6, 'working'), wt(6, 'scrolling')]
    xs = (250, 540, 830)
    for i, x in enumerate(xs):
        k, a = pop(t, ti[i] - .1); y = 880
        with at(x, y, k * 1.0):
            if i == 0:   # bed
                box(x, y + 20, 280, 100, WHITE, a, 10, (0.12, .13, .15), 12); box(x - 100, y - 30, 80, 50, WHITE, a, 8, (0.2, .2, .22), 10); ln(x - 140, y + 70, x - 140, y + 120, WHITE, a, 12); ln(x + 140, y + 70, x + 140, y + 120, WHITE, a, 12)
            elif i == 1:  # laptop
                box(x, y - 20, 270, 170, WHITE, a, 10, (0.07, .08, .1), 12); poly([(x - 170, y + 90), (x + 170, y + 90), (x + 140, y + 60), (x - 140, y + 60)], WHITE, a, 8, (0.15, .16, .18))
            else: phone(x, y, .85, a)
    pawn(180, FLOOR + 10, 200, 'you', 1)

def s7(t):
    g = eo(seg(t, S(7) + .6, S(7) + 1.4))
    grid(lambda r, c: (WHITE, 1, 4.4) if r >= 70 else ((GREY, .3) if r < 70 else None), 1.0)
    if not P.glow: P.c.save(); rrect(GX - 20, GY + 70 * CH - 14, COLS * CW + 40, 10 * CH + 28, 20); rgba(WHITE, .9 * g); P.c.set_line_width(8); P.c.stroke(); P.c.restore()
    text('NOT ENDLESS', CX, 1500, 130, WHITE, pop(t, wt(7, 'endless') - .2)[1], outline=10)
    arrow(CX, 1500, CX, 1390, 1, WHITE, 1, 14) if False else None
    pawn(180, FLOOR + 10, 200, 'you', 1)

def s8(t):
    grid(lambda r, c: (BLUE, .35)); sparkles(t, 12, WHITE)
    pulse = 1 + .12 * math.sin(t * 6); k, a = pop(t, S(8) + .1)
    circle(CX, 960, 150 * pulse * k, WHITE, a, glow=True); circle(CX, 960, 260 * pulse, WHITE, .25 * a, 8)
    text('THIS WEEK', 700, 1300, 150, WHITE, pop(t, wt(8, 'this', 1) - .1)[1], outline=12); pawn(90, FLOOR - 40, 140, 'you', 1, arm=eo(seg(t, S(8) + .2, S(8) + .7)))

def s9(t):
    grid(lambda r, c: (BLUE, .3)); sparkles(t, 12, ACC)
    b = eo(seg(t, wt(9, 'choose') - .1, wt(9, 'choose') + .5))
    pawn(250, FLOOR + 10, 360, 'you', 1, arm=eo(seg(t, S(9), S(9) + .5)), arm_side=1)
    circle(700, 880, 110 + 140 * b, ACC, .35 + .65 * b, glow=True); circle(700, 880, 60 + 60 * b, WHITE, 1)
    ring(700, 880, 140, t, wt(9, 'choose'), .7, ACC)
    text('THIS WEEK', 700, 1300, 150, ACC, pop(t, wt(9, 'this') - .1)[1], outline=14)

def s10(t):
    ti = [wt(10, 'call'), wt(10, 'start'), wt(10, 'finish')]
    for i, x in enumerate((265, 540, 815)):
        k, a = pop(t, ti[i] - .15)
        with at(x, 880, k):
            if i == 0: phone(x, 880, .9, a, ACC)
            elif i == 1:   # sprout
                ln(x, 1020, x, 880, ACC, a, 16); poly([(x, 900), (x - 120, 800), (x - 20, 760)], ACC, a, 8, ACC); poly([(x, 880), (x + 120, 780), (x + 30, 740)], ACC, a, 8, ACC)
            else: ln(x - 60, 1050, x - 60, 700, WHITE, a, 16); poly([(x - 60, 700), (x + 120, 770), (x - 60, 840)], ACC, a, 8, ACC)
        text(['CALL', 'START', 'FINISH'][i], x, 1180, 82, WHITE, a, outline=8)
        text('ONE', x, 1290, 110, GOLD, a, outline=8)

def s11(t):
    n = 1 + int((t - S(11)) * 5) % 52
    calendar(CX, 900, 620, 620, 'WEEK', str(n), 1, WHITE, WHITE, 340)
    text("WON'T WAIT", CX, 1340, 140, RED, pop(t, wt(11, 'weeks') - .1)[1], outline=12); pawn(110, FLOOR + 10, 160, 'you', 1)

def s12(t):
    p = seg(t, S(12) + .4, S(12) + 3.4)
    for i in range(52):
        x = 70 + (i % 13) * 78; y = 780 + (i // 13) * 110; on = i < p * 52
        circle(x + 20, y, 30 if on else 18, ACC if on else BLUE, 1 if on else .7, glow=on)
    k, a = pop(t, wt(12, 'year') - .1); text('1 YEAR LIVED', CX, 1330, 130, ACC, a, outline=12)

def s13(t):
    p = seg(t, S(13), S(13) + 3.0)
    for rw in range(7):
        for cc in range(6 - (rw // 3 if rw > 3 else 0)):
            idx = rw * 6 + cc
            if idx / 42 < p:
                x = 260 + cc * 90 + (45 if rw % 2 else 0); y = 1300 - rw * 50
                frect(x - 42, y - 22, 84, 44, 6, (0.8, .35, .2) if True else WHITE, 1)
    house(CX, 1300, 1.4, 1, WHITE, eo(seg(t, S(13) + 1, S(13) + 3)))
    text('SMALL CHOICES', CX, 520 + 0, 0, WHITE, 0); text('WEEK BY WEEK', CX, 1450, 110, GOLD, pop(t, S(13) + 1)[1], outline=9)

def s14(t):
    grid(lambda r, c: (BLUE, .7)); text('~4,160', CX, 900, 250, WHITE, 1, outline=20)
    pawn(CX, FLOOR + 40, 230, 'you', 1); ring(CX, 900, 330, t, 1.2, .8, GOLD)
    k, a = pop(t, wt(14, 'follow') - .1)
    with at(CX, 650, k): text('FOLLOW', CX, 650, 190, GOLD, a, outline=14)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
