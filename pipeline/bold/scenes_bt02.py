"""bt02 'One percent costs this' - 16:9 fee-drag chart."""
from bkit import *
TAIL = 2.0; LOOP_AT = 0.0
X0, X1, Y0, Y1 = 150, 1700, FLOOR, 430
def fv(m, r): r /= 12; return 500 * ((1 + r) ** m - 1) / r
TOPV = fv(360, .07)
def fa(u): return fv(360 * u, .07) / TOPV
def fb(u): return fv(360 * u, .06) / TOPV
WORDS = []; ST = []
def init(cfg, words, timing, starts):
    global WORDS, ST; WORDS = words; ST = starts
def S(i): return ST[i]
def wt(i, key, nth=0):
    hits = [w['s'] for w in WORDS[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
    return hits[nth] if len(hits) > nth else ST[i] + .3 * nth
def pt(f, u): return (lerp(X0, X1, u), lerp(Y0, Y1, f(u)))
def two(pa=1.0, pb=1.0, lw=16):
    chart(X0, Y0, X1, Y1, fa, pa, ACC, 1, lw, True, True, False); chart(X0, Y0, X1, Y1, fb, pb, RED, 1, lw, True, False, False)
def gap(t, t0, glow=True):
    k, a = pop(t, t0); xe = X1 + 40; ya, yb = pt(fa, 1)[1], pt(fb, 1)[1]
    ln(xe, ya, xe, yb, GOLD, a, 14, glow=glow); ln(xe - 24, ya, xe + 4, ya, GOLD, a, 14); ln(xe - 24, yb, xe + 4, yb, GOLD, a, 14); return xe, (ya + yb) / 2, a

def s0(t):
    pawn(250, FLOOR, 360, 'you', 1); two(); xe, ym, a = gap(t, .4)
    text('?', xe - 120, ym, 190, GOLD, a, outline=10, glow=True); ring(xe - 120, ym, 130, t, 1.2, .7, GOLD)
def s1(t):
    f = (t - S(1)) * 1.1
    calendar(520, CY, 330, 330, 'MONTH', str(1 + int(f * 7) % 12), 1, WHITE, WHITE, 170)
    jar(1180, FLOOR - 200, 340, 400, .2 + .1 * (f % 1), 1, WHITE, ACC, '$500', 110)
    pawn(1600, FLOOR, 330, 'you', 1)
    for i in range(3): coin(1180, lerp(TOP, FLOOR - 420, (t * 1.2 + i / 3) % 1), 38, 1)
def s2(t):
    z = eo(seg(t, S(2) + .3, S(2) + 2.2))
    ln(X0, 560, X1, 560, GREY, 1, 8)
    for yr in range(0, 31, 5): ln(lerp(X0, X1, yr / 30), 535, lerp(X0, X1, yr / 30), 585, WHITE, 1, 6)
    text('30 YEARS', X1 - 160, 650, 80, GREY, z, outline=8)
    with at(CX, 560, 2.4 - 1.6 * z): box(CX, 560, 300, 160, GOLD, 1, 12, (0.15, .12, .04), 18); text('FEE 1%', CX, 560, 80, GOLD, 1)
    pawn(250, FLOOR, 300, 'you', 1)
def s3(t):
    f = eo(seg(t, S(3) + .6, S(3) + 3.2))
    jar(CX, FLOOR - 220, 420, 440, f, 1, WHITE, ACC, '$180,000', 120); pawn(420, FLOOR, 340, 'you', 1)
    for i in range(4): coin(CX, lerp(TOP, FLOOR - 440, (t * 1.2 + i / 4) % 1), 42, 1 if f < .97 else 0)
def s4(t):
    ka, aa = pop(t, wt(4, 'a')); kb, ab = pop(t, wt(4, 'b'))
    with at(520, 560, ka): text('FUND A', 520, 460, 100, ACC, aa, outline=9); text('7%', 520, 640, 260, ACC, aa, outline=14, glow=True)
    with at(1340, 560, kb): text('FUND B', 1340, 460, 100, RED, ab, outline=9); text('6%', 1340, 640, 260, RED, ab, outline=14)
    pawn(960, FLOOR, 260, 'you', 1)
def s5(t):
    z = eo(seg(t, S(5) + .8, S(5) + 2.8)); r = lerp(150, 10, z)
    circle(CX, 590, r, GOLD, 1); text('1%', CX, 590, lerp(220, 40, z), (0.2, .13, 0), 1 - z)
    text('TINY', CX - 520, 560, 150, WHITE, pop(t, wt(5, 'tiny'))[1], outline=12); text('NOTHING', CX + 520, 560, 130, GREY, pop(t, wt(5, 'nothing'))[1], outline=10)
    pawn(210, FLOOR, 280, 'you', 1)
def s6(t):
    p = eo(seg(t, S(6) + .1, S(6) + 2.6)); chart(X0, Y0, X1, Y1, fa, p, ACC, 1, 18)
    xh, yh = pt(fa, p); text('$610,000', min(xh, X1 - 160), yh - 70, 120, ACC, seg(t, S(6) + 1.6, S(6) + 2.2), outline=10, glow=True)
def s7(t):
    chart(X0, Y0, X1, Y1, fa, 1, DIM, .5, 12, False, True, False)
    p = eo(seg(t, S(7) + .1, S(7) + 2.4)); chart(X0, Y0, X1, Y1, fb, p, RED, 1, 18, True, False)
    xh, yh = pt(fb, p); text('$502,000', min(xh, X1 - 160), yh + 80, 120, RED, seg(t, S(7) + 1.4, S(7) + 2), outline=10)
def s8(t):
    jar(560, FLOOR - 200, 340, 400, 1, 1, WHITE, ACC, '$180K', 100); jar(1360, FLOOR - 200, 340, 400, 1, 1, WHITE, RED, '$180K', 100)
    text('=', CX, 580, 200, WHITE, 1, outline=12); k, a = pop(t, wt(8, 'one', 1) if len(WORDS[8]) > 6 else S(8) + 2)
    text('1% APART', CX, 330 + 0, 0, WHITE, 0)
    text('1% APART', CX, 760, 80, GOLD, a, outline=8)
def s9(t):
    two(); xe, ym, a = gap(t, S(9) + .2)
    k, a2 = pop(t, wt(9, 'one') - .1)
    with at(xe - 360, ym, k): text('-$107,000', xe - 380, ym, 130, GOLD, a2, outline=10, glow=True)
    for i in range(6): 
        u = (t * .8 + i / 6) % 1; coin(lerp(xe - 140, xe + 30, u), ym - 80 - 150 * u, 34 * (1 - u * .5), a2 * (1 - u))
def s10(t):
    p = eo(seg(t, S(10) + .3, S(10) + 1.2)); w = 1500; x0 = CX - w / 2
    rrect(x0, 520, w, 150, 14); rgba(ACC, .9); P.c.fill(); text('$180,000 YOU PAID IN', CX - 100, 595, 74, (0.02, .1, .05), 1)
    ww = w * (107.7 / 180) * p; rrect(x0, 700, ww, 150, 14); rgba(RED, 1); P.c.fill()
    text('$107,000 LOST', x0 + ww / 2, 775, 74, WHITE, p); ln(CX, 480, CX, 880, GOLD, p, 6)
    text('MORE THAN HALF', CX, 410, 100, GOLD, seg(t, wt(10, 'half') - .2, wt(10, 'half') + .1), outline=9, glow=True)
def s11(t):
    p = eo(seg(t, S(11), S(11) + 3.5)); n = 3 + int(14 * p)
    coin_stack(CX - 240, FLOOR - 20, n, 140); text('FEE', CX + 250, 520, 200, RED, 1, outline=12, glow=True)
    text(f'{int(p * 7) + 1}%'.replace('8%', '1%'), CX + 250, 700, 160, RED, 0)
    arrow(CX - 60, 480, CX - 60, 640, 1, RED, 1, 16); pawn(1560, FLOOR, 300, 'you', 1)
def s12(t):
    for i in range(6):
        x = 330 + i * 250; f = seg(t, S(12) + .25 * i, S(12) + .25 * i + .5); h = 340 + 26 * i
        rrect(x - 90, FLOOR - h, 180, h, 10); rgba(ACC, .95); P.c.fill()
        rrect(x - 90, FLOOR - h, 180, h * .22 * f, 10); rgba(RED, 1); P.c.fill()
    text('EVERY YEAR', CX, 395, 110, WHITE, 1, outline=9)
def s13(t):
    rrect(520, 470, 880, 250, 20); rgba(ACC, 1); P.c.fill(); text('LOOKS HEALTHY', CX, 595, 100, (0.02, .1, .05), 1)
    for i in range(5):
        u = (t * .9 + i / 5) % 1; coin(CX - 300 + i * 150, 720 + 120 * u, 34, 1 - u)
    ln(520, 740, 1400, 740, RED, 1, 10); pawn(1650, FLOOR, 300, 'you', 1)
def s14(t):
    circle(760, 610, 190, WHITE, 1, 18); ln(900, 750, 1100, 920, WHITE, 1, 30)
    text('0.1%', 760, 600, 130, ACC, 1, outline=10, glow=True); text('1%', 1450, 600, 220, RED, pop(t, wt(14, 'lower', 0) + .5)[1], outline=14)
    text('VS', 1160, 600, 90, GREY, 1, outline=8)
def s15(t):
    k1, a1 = pop(t, S(15) + .1); k2, a2 = pop(t, wt(15, 'much') - .3)
    with at(520, 600, k1): text('LOW FEE', 520, 460, 100, ACC, a1, outline=9); text('0.1%', 520, 650, 230, ACC, a1, outline=14, glow=True)
    with at(1400, 600, k2): text('HIGH FEE', 1400, 460, 100, RED, a2, outline=9); text('1%+', 1400, 650, 230, RED, a2, outline=14)
def s16(t):
    box(CX, 590, 1500, 190, GREY, 1, 6, None, 10); wobble(300, 1620, 590, 60, t, 1, RED); text('AN EXAMPLE, NOT A PROMISE', CX, 430, 100, WHITE, 1, outline=9)
def s17(t):
    items = [('1%', GOLD, 160), ('30 YRS', BLUE, 300), ('$107K', ACC, 440)]
    for i, (lab, col, h) in enumerate(items):
        k, a = pop(t, S(17) + .2 + .9 * i); y = FLOOR - sum(x[2] for x in items[:i]) * 0
        x = 330 + 600 * i
        with at(x, FLOOR - h / 2, k): rrect(x - 200, FLOOR - h, 400, h, 14); rgba(col, a); P.c.fill(); text(lab, x, FLOOR - h / 2, 110, (0.03, .05, .06), a)
        if i < 2: text('×' if i == 0 else '=', x + 300, FLOOR - 120, 150, WHITE, a, outline=10)
def s18(t):
    for i in range(7):
        u = (t * .6 + i / 7) % 1; coin(lerp(620, 1500, u), lerp(560, 330, u) + 30 * math.sin(i), 46, 1 - seg(u, .7, 1))
    ln(520, 760, 1700, 350, GREY, .0, 0)
    P.c.save(); P.c.set_dash([18, 14]); rgba(GREY, .9); P.c.set_line_width(16); P.c.move_to(1900, 330); P.c.line_to(1620, 440); P.c.stroke(); P.c.restore()
    circle(1570, 470, 80, GREY, .5, 10); pawn(300, FLOOR, 340, 'you', 1); text('NO BILL', 1100, 760, 110, GREY, pop(t, wt(18, 'nobody') + .6)[1], outline=9)
def s19(t):
    s0(t); k, a = pop(t, wt(19, 'follow') - .1)
    with at(CX, 640, k): text('FOLLOW', CX, 640, 170, GOLD, a, outline=12, glow=True)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]
