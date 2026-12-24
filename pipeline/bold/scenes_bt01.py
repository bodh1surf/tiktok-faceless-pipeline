"""bt01 'Ten years costs this' - big compounding chart. Stage 16:9."""
from bkit import *
TAIL = 0.9; LOOP_AT = 0.0
X0, X1, Y0, Y1 = 150, 1770, FLOOR, 430            # chart box
R = .07 / 12
def fv(m): return 300 * ((1 + R) ** m - 1) / R     # contributions at 300/mo
TOPV = fv(480)                                      # 787k
def early(u): return fv(480 * u) / TOPV             # u 0..1 over 40 yrs
def late(u):  return fv(max(0, 480 * u - 120)) / TOPV
WORDS = []; ST = []
def init(cfg, words, timing, starts):
    global WORDS, ST; WORDS = words; ST = starts
def S(i): return ST[i]
def wt(i, key, nth=0):
    hits = [w['s'] for w in WORDS[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
    return hits[nth] if len(hits) > nth else ST[i] + .3 * nth
def pt(f, u): return (lerp(X0, X1, u), lerp(Y0, Y1, f(u)))

def both(t, pe=1.0, pl=1.0, glowgap=0.0, lab=True):
    chart(X0, Y0, X1, Y1, early, pe, ACC, 1, 16, True, True, False)
    chart(X0, Y0, X1, Y1, late, pl, BLUE, 1, 16, True, False, False)
    if lab:
        text('START AT 25', pt(early, 0)[0] + 230, Y0 + 45, 46, ACC, 1, outline=6) if pe > .3 else None
def gapmark(t, t0, num=True, glow=True):
    k, a = pop(t, t0); xe = X1 + 10; ya, yb = pt(early, 1)[1], pt(late, 1)[1]
    ln(xe, ya, xe, yb, GOLD, a, 14, glow=glow); ln(xe - 24, ya, xe + 4, ya, GOLD, a, 14); ln(xe - 24, yb, xe + 4, yb, GOLD, a, 14)
    return (xe, (ya + yb) / 2, a)

def s0(t):
    pawn(250, FLOOR, 360, 'you', 1)
    both(t); xe, ym, a = gapmark(t, .4)
    with at(xe - 130, ym, 1 + .05 * math.sin(t * 6)): text('?', xe - 150, ym, 190, GOLD, a, outline=10, glow=True)
    ring(xe - 150, ym, 140, t, 1.2, .7, GOLD)

def jars(t, x, lab, fill, who, a=1.0):
    pawn(x, FLOOR, 340, who, a); jar(x + 250, FLOOR - 190, 230, 260, fill, a, WHITE, ACC, lab, 70)

def s1(t):
    k = eo(seg(t, S(1), S(1) + .8))
    jars(t, 420, '$300', .25 + .5 * k, 'you'); jars(t, 1180, '$300', .25 + .5 * k, 'white')
    for x in (420, 1180):
        for i in range(3): coin(x + 250, lerp(470, FLOOR - 240, (t * 1.3 + i / 3) % 1), 34, 1)

def timeline(t, a1, a2, k=1.0):
    # 40-year timeline bar
    ln(X0, 560, X1, 560, GREY, 1, 8)
    for yr in range(0, 41, 10): ln(lerp(X0, X1, yr / 40), 535, lerp(X0, X1, yr / 40), 585, WHITE, 1, 6)
    return lerp(X0, X1, 0), lerp(X0, X1, 10 / 40)

def s2(t):
    ts = wt(2, 'start'); tn = wt(2, 'same', 1) if False else S(2)
    timeline(t, 1, 1)
    xa, xb = lerp(X0, X1, 0), lerp(X0, X1, .25)
    pawn(xa + 80, 560, 200, 'you', 1); pawn(xb + 80, 560, 200, 'white', pop(t, S(2) + .5)[1])
    text('7%', CX, 380, 150, ACC, 1, outline=10, glow=True)
    k, a = pop(t, wt(2, 'start'))
    text('START', xa + 80, 640, 56, CYAN_C, a, outline=6); text('10 YEARS LATER', xb + 200, 640, 56, WHITE, a, outline=6)
    arrow(xa + 120, 700, xb + 40, 700, seg(t, S(2) + .6, S(2) + 1.1), GOLD, 1, 12)

def s3(t):
    for x, kind in ((560, 'you'), (1360, 'white')):
        pawn(x, FLOOR, 330, kind, 1)
        with at(x + 190, FLOOR - 60, 1): box(x + 190, FLOOR - 55, 150, 100, WHITE, 1, 8, (0.12, .1, .06), 14); ln(x + 150, FLOOR - 105, x + 230, FLOOR - 105, WHITE, 1, 10)
    text('ORDINARY', CX, 480, 130, WHITE, pop(t, wt(3, 'ordinary'))[1], outline=10)
    k, a = pop(t, S(3) + .1); cross(CX, 650, 55, seg(t, wt(3, 'rich'), wt(3, 'rich') + .35), RED, a)
    text('RICH', CX + 190, 650, 90, GREY, a, outline=8)

def bar(t, x0, x1, y, col, label, p, a=1.0):
    frect(x0, y - 40, (x1 - x0) * p, 80, 14, col, a)
    if p > .05: text(label, (x0 + (x0 + (x1 - x0) * p)) / 2, y, 60, (0.02, .1, .05), a)

def s4(t):
    pawn(250, FLOOR, 340, 'you', 1)
    text('25', 560, 470, 200, WHITE, 1, outline=12); arrow(720, 470, 1010, 470, seg(t, wt(4, 'stops') - .3, wt(4, 'stops') + .3), GOLD, 1, 16, 44)
    text('65', 1210, 470, 200, ACC, pop(t, wt(4, 'stops'))[1], outline=12, glow=True)
    bar(t, 420, 1700, 680, ACC, '40 YEARS', eo(seg(t, wt(4, 'forty') - .3, wt(4, 'forty') + .6)))

def s5(t):
    pawn(250, FLOOR, 340, 'white', 1)
    text('35', 560, 470, 200, WHITE, 1, outline=12); arrow(720, 470, 1010, 470, seg(t, S(5) + .5, S(5) + 1), GOLD, 1, 16, 44)
    text('65', 1210, 470, 200, BLUE, pop(t, S(5) + .8)[1], outline=12)
    bar(t, 420, 1700, 680, BLUE, '30 YEARS', eo(seg(t, wt(5, 'thirty') - .3, wt(5, 'thirty') + .6)) * .75)

def s6(t):
    f = eo(seg(t, S(6) + .5, S(6) + 3.0))
    jar(CX, FLOOR - 200, 420, 420, f, 1, WHITE, BLUE, '$108,000', 78)
    pawn(380, FLOOR, 320, 'white', 1)
    for i in range(4): coin(CX, lerp(TOP + 40, FLOOR - 330, (t * 1.1 + i / 4) % 1), 40, 1 if f < .98 else 0)

def s7(t):
    f = eo(seg(t, S(7) + .3, S(7) + 2.5))
    jar(520, FLOOR - 200, 340, 380, .75, 1, WHITE, BLUE, '$108,000', 56)
    jar(1400, FLOOR - 210, 380, 420, .75 + .25 * f, 1, WHITE, ACC, '$144,000', 60)
    pawn(120, FLOOR, 280, 'you', 1)

def s8(t):
    jar(520, FLOOR - 200, 340, 380, .75, 1, WHITE, BLUE, '$108K', 70)
    jar(1400, FLOOR - 210, 380, 420, 1.0, 1, WHITE, ACC, '$144K', 70)
    k, a = pop(t, S(8) + .2)
    with at(960, 560, k): text('+$36,000', 960, 560, 110, GOLD, a, outline=12)

def s9(t):
    sparkles(t, 16, GOLD)
    k = eo(seg(t, S(9), S(9) + .5)); k2 = eo(seg(t, wt(9, 'extra', 1), wt(9, 'extra', 1) + 1.0))
    bars(560, FLOOR, 320, [34 * k], [GOLD]); text('$36K', 560, FLOOR - 80, 90, GOLD, 1, outline=8)
    bars(1250, FLOOR, 320, [400 * k2], [ACC]); text('~$421K', 1250, FLOOR - 400 * k2 - 60, 110, ACC, k2, outline=8, glow=True)
    pawn(130, FLOOR, 260, 'you', 1)

def s10(t):
    sparkles(t, 14, ACC)
    p = eo(seg(t, S(10) + .2, S(10) + 3.6)); pawn(130, FLOOR - 40, 220, 'you', .0)
    chart(X0, Y0, X1, Y1, early, p, ACC, 1, 18)
    xh, yh = pt(early, p); text('~$787,000', 760, 470, 130, ACC, seg(t, S(10) + 2.4, S(10) + 3), outline=10, glow=True)
    pawn(190, FLOOR, 330, 'you', 1)

def s11(t):
    sparkles(t, 14, BLUE)
    chart(X0, Y0, X1, Y1, early, 1, DIM, .5, 12, False, True, False)
    p = eo(seg(t, S(11) + .2, S(11) + 3.0)); chart(X0, Y0, X1, Y1, late, p, BLUE, 1, 18, True, False)
    xh, yh = pt(late, p); text('~$366,000', 1100, 560, 130, BLUE, seg(t, S(11) + 2, S(11) + 2.6), outline=10)

def s12(t):
    both(t); xe, ym, a = gapmark(t, S(12) + .2)
    tx = wt(12, 'four'); k, a2 = pop(t, tx - .1)
    with at(xe - 360, ym, k): text('~$421,000', xe - 380, ym - 5, 130, GOLD, a2, outline=10, glow=True)
    text('$36K IN', 600, 640, 90, WHITE, pop(t, S(12))[1], outline=8); arrow(840, 640, 1380, ym + 60, seg(t, S(12) + .3, S(12) + 1.2), GOLD, 1, 14)

def s13(t):
    sparkles(t, 12, WHITE)
    p = eo(seg(t, S(13), S(13) + 4.5))
    poly([(X0, Y1 + 40), (X1, Y0 - 40)], WHITE, .0, 0, None, False)
    ln(X0, TOP + 80, 1500, FLOOR - 10, GREY, 1, 12)
    x = lerp(X0 + 40, 1450, p); y = lerp(TOP + 80, FLOOR - 10, p); r = 40 + 190 * p
    snowball(x, y - r - 6, r, 1, p * 14)
    text('YEAR 1', 300, 560, 80, WHITE, 1 - p, outline=8); text('YEAR 40', 1600, 560, 80, ACC, p, outline=8, glow=True)

def s14(t):
    sparkles(t, 16, ACC)
    chart(X0, Y0, X1, Y1, early, 1, DIM, .6, 12, False, True, False)
    xe = lerp(X0, X1, .25)
    P.c.save(); P.c.rectangle(X0, 0, xe - X0, H); P.c.clip(); chart(X0, Y0, X1, Y1, early, 1, ACC, 1, 22, True, False, False); P.c.restore()
    text('FIRST 10 YEARS', xe - 20, 640, 74, ACC, 1, outline=8, glow=True)
    k, a = pop(t, wt(14, 'later') - .1); padlock(1450, 600, 1.5, a, RED)

def s15(t):
    box(CX, 590, 1500, 190, GREY, 1, 6, None, 10); wobble(300, 1620, 590, 60, t)
    text('AN EXAMPLE, NOT A PROMISE', CX, 430, 100, WHITE, 1, outline=9)

def s16(t):
    P.c.save(); frect(160, 470, 1600, 260, 30, ACC, .14); P.c.restore()
    ln(160, 470, 1760, 470, ACC, .8, 4); ln(160, 730, 1760, 730, ACC, .8, 4)
    wobble(200, 1720, 600, 90, t, 1, ACC, 16); text('SAME SHAPE', CX, 430, 100, WHITE, 1, outline=9)
    pawn(CX, FLOOR + 0, 0.1, 'white', 0)

def s17(t):
    pawn(520, FLOOR, 400, 'you', 1, arm=eo(seg(t, S(17), S(17) + .4)))
    k = eo(seg(t, wt(17, 'whatever') - .2, wt(17, 'whatever') + .8))
    jar(1150, FLOOR - 200, 340, 390, .15 + .25 * k, 1, WHITE, ACC)
    if 0 < k < 1: coin(lerp(700, 1150, k), lerp(450, FLOOR - 460, k * k), 55, 1)
    chart(1400, FLOOR - 60, 1840, TOP + 40, early, seg(t, wt(17, 'whatever') + .6, wt(17, 'whatever') + 2.0), ACC, 1, 12, True, False)

def s18(t):
    s0(t); k, a = pop(t, wt(18, 'follow') - .1)
    with at(800, 500, k): text('FOLLOW', 800, 500, 170, GOLD, a, outline=12)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18]
