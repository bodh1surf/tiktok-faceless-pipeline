"""m30 "The waiter who learned every name" (Scriptwriter script). YOU cyan waiter; others grey."""
from mkit import *
TAIL = 0.9

def apron(x, h, a=1.0):
    """white apron over a pawn standing at x with height h."""
    line([(x - 0.17 * h, FLOOR - 0.42 * h), (x + 0.17 * h, FLOOR - 0.42 * h), (x + 0.2 * h, FLOOR - 0.04 * h), (x - 0.2 * h, FLOOR - 0.04 * h)],
         WHITE, a, 3, close=True, fill=((0.85, 0.95, 0.97), 0.35))
    line([(x - 0.17 * h, FLOOR - 0.42 * h), (x - 0.1 * h, FLOOR - 0.58 * h)], WHITE, a, 2)
    line([(x + 0.17 * h, FLOOR - 0.42 * h), (x + 0.1 * h, FLOOR - 0.58 * h)], WHITE, a, 2)

def waiter(x, h=330, a=1.0, **kw):
    pawn(x, FLOOR, h, 'you', a, **kw); apron(x, h, a)

def resto(x, label, a=1.0, lit=0.0, w=420, h=280):
    line([(x - w / 2, FLOOR), (x - w / 2, FLOOR - h), (x + w / 2, FLOOR - h), (x + w / 2, FLOOR)], WHITE, a * 0.8, 3,
         fill=((0.05 + 0.15 * lit, 0.07 + 0.25 * lit, 0.09 + 0.3 * lit), 1.0))
    for i in range(4):   # awning stripes
        x0 = x - w / 2 + i * w / 4
        line([(x0, FLOOR - h), (x0 + w / 4, FLOOR - h), (x0 + w / 4 - 10, FLOOR - h + 40), (x0 + 10, FLOOR - h + 40)], BLUE_L if i % 2 else WHITE, a, 2, close=True)
    P.c.rectangle(x - 50, FLOOR - 140, 100, 140); rgba(CYAN_E if lit > 0.5 else GREY, a); P.c.set_line_width(3); P.c.stroke()
    line([(x - w / 2 + 30, FLOOR - h - 70), (x + w / 2 - 30, FLOOR - h - 70), (x + w / 2 - 30, FLOOR - h - 10), (x - w / 2 + 30, FLOOR - h - 10)], WHITE, a, 3, close=True, fill=((0.05, 0.06, 0.07), 1.0))
    text(label, x, FLOOR - h - 40, 30, BLUE_L if lit > 0.5 else WHITE, a, 0.12, glow=lit > 0.5)

def namecard(x, y, name, a=1.0, rot=0.0):
    if a <= 0.01: return
    with at(x, y, 1, rot):
        line([(x - 75, y - 32), (x + 75, y - 32), (x + 75, y + 32), (x - 75, y + 32)], BLUE_L, a, 3, close=True, fill=((0.06, 0.09, 0.12), 1.0))
        text(name, x, y, 26, WHITE, a, 0.1)

def cup(x, y, a=1.0, t=0.0):
    line([(x - 40, y - 40), (x + 40, y - 40), (x + 30, y + 40), (x - 30, y + 40)], WHITE, a, 4, close=True, fill=((0.08, 0.09, 0.10), 1.0))
    P.c.new_path(); P.c.arc(x + 42, y, 18, -math.pi / 2, math.pi / 2); rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
    for i in range(2):
        u = (t * 0.7 + i * 0.5) % 1
        line([(x - 12 + 24 * i, y - 50 - 40 * u), (x - 6 + 24 * i, y - 70 - 40 * u)], GREY, a * (1 - u), 3)

def notepad(x, y, a=1.0):
    line([(x - 25, y - 35), (x + 25, y - 35), (x + 25, y + 35), (x - 25, y + 35)], WHITE, a, 3, close=True, fill=((0.08, 0.08, 0.08), 1.0))
    for i in range(3): line([(x - 15, y - 15 + 14 * i), (x + 15, y - 15 + 14 * i)], GREY, a, 2)

def heart(x, y, r, a=1.0, glow=True):
    c = P.c; c.new_path(); c.move_to(x, y + r)
    c.curve_to(x - 1.6 * r, y - 0.2 * r, x - 0.8 * r, y - 1.3 * r, x, y - 0.5 * r)
    c.curve_to(x + 0.8 * r, y - 1.3 * r, x + 1.6 * r, y - 0.2 * r, x, y + r); c.close_path()
    if not P.glow: rgba(BLUE, 0.9 * a); c.fill_preserve()
    rgba(CYAN_E, a); c.set_line_width(4); c.stroke()

def plate(x, y, a=1.0):
    P.c.save(); P.c.translate(x, y); P.c.scale(1, 0.3); P.c.new_path(); P.c.arc(0, 0, 90, 0, 2 * math.pi); P.c.restore()
    rgba(WHITE, a); P.c.set_line_width(4); P.c.stroke()
    P.c.save(); P.c.translate(x, y); P.c.scale(1, 0.3); P.c.new_path(); P.c.arc(0, 0, 55, 0, 2 * math.pi); P.c.restore()
    rgba(GREY, a); P.c.set_line_width(2); P.c.stroke()

def opening(t, lit=1.0):
    waiter(560, 340)
    resto(1250, 'OWNER', 1, lit)

def s0(t):
    opening(t, seg(t, 0.0, 0.4))
    namecard(560 + 170, 330, 'HI, SAM', pop(t, -0.1)[1], 0.1 * math.sin(t * 3))
    qmark(1250, 230 - 30, 50, pop(t, 1.0)[1])
    ring(1250, FLOOR - 140, 100, t, 1.2)

def s1(t):
    to = wt(1, 'order'); tw = wt(1, 'walked')
    waiter(400, 330)
    turn = seg(t, tw - 0.2, tw + 0.2)
    for i, x in enumerate((900, 1200, 1500)):
        k, a = pop(t, S(1) - 0.2 + 0.12 * i)
        pawn(x + 120 * eo(seg(t, tw, tw + 0.8)), FLOOR, 280, 'grey', a, hdx=-12 + 24 * turn)
        notepad(x - 70 + 120 * eo(seg(t, tw, tw + 0.8)), FLOOR - 170, a * (1 - 0.6 * turn))
    pill('ORDER. WALK AWAY.', 1200, 250, t, to - 0.2, 28, GREY)

def s2(t):
    tn = wt(2, 'names'); tk = wt(2, 'kids'); tc = wt(2, 'coffee')
    waiter(560, 340, arm=0.5 * seg(t, tn - 0.2, tn + 0.2), arm_side=1)
    names = (('ANNA', 880, 270, tn - 0.2), ('MIKE', 1170, 330, tn), ('LILY, 6', 880, 430, tk - 0.1), ('LEO, 8', 1170, 520, tk + 0.15))
    for nm, x, y, t0 in names:
        k, a = pop(t, t0)
        with at(x, y, 1.35 * k): namecard(x, y, nm, a, 0.06 * math.sin(t * 2 + x))
    k, a = pop(t, tc - 0.25)
    with at(1500, 380, 1.4 * k): cup(1500, 380, a, t)
    text('OAT, NO SUGAR', 1500, 500, 26, BLUE_L, a, 0.1)

def s3(t):
    tl = wt(3, 'laughed'); tb = wt(3, 'bother')
    waiter(420, 330)
    lau = tl - 0.1 < t < tl + 1.2
    for i, x in enumerate((950, 1200, 1450)):
        pawn(x, FLOOR - (8 * abs(math.sin(t * 14 + i)) if lau else 0), 270, 'grey', pop(t, S(3) - 0.2 + 0.1 * i)[1], hdx=-12, arm=0.3 * (i == 1) * (t > tb - 0.3))
    pill('HA HA', 950, 300, t, tl - 0.1, 28, GREY)
    bubble(1300, 250, 'WHY BOTHER?', pop(t, tb - 0.4)[1], pop(t, tb - 0.4)[0], grey=True)

def s4(t):
    ta = wt(4, 'asking'); tt = wt(4, 'table')
    waiter(520, 330)
    line([(700, FLOOR - 150), (900, FLOOR - 150)], WHITE, 0.85, 5); line([(800, FLOOR - 150), (800, FLOOR)], WHITE, 0.6, 4)
    pill('HIS TABLE', 800, FLOOR - 220, t, tt - 0.2, 28, BLUE_L, glow=True)
    for i in range(5):
        x = 1150 + 130 * i
        pawn(x, FLOOR, 240, 'grey', pop(t, S(4) - 0.2 + 0.1 * i)[1], hdx=-12, arm=0.7 * seg(t, ta - 0.2 + 0.08 * i, ta + 0.2 + 0.08 * i), arm_side=-1)

def s5(t):
    tr = wt(5, 'regular'); to = wt(5, 'owner'); ta = wt(5, 'asked')
    waiter(560, 340)
    lean = seg(t, ta - 0.3, ta + 0.2)
    pawn(1050 - 60 * lean, FLOOR, 330, 'white', pop(t, tr - 0.3)[1], hdx=-14, hdy=8 * lean)
    k, a = pop(t, to - 0.25)
    with at(1350, 360, k): briefcase(1350, 360, a)
    pill('BUSINESS OWNER', 1350, 250, t, to - 0.1, 28, WHITE)
    qmark(830, 300, 55, pop(t, ta)[1])

def s6(t):
    tt = wt(6, 'thought'); to = wt(6, 'own')
    waiter(560, 340)
    pawn(1000, FLOOR, 330, 'white', 1, hdx=-14, hdy=8)
    k, a = pop(t, tt - 0.3)
    with at(1400, 330, k):
        P.c.new_path(); P.c.arc(1400, 330, 150, 0, 2 * math.pi)
        if not P.glow: rgba((0.06, 0.07, 0.08), a); P.c.fill_preserve()
        rgba(WHITE, a); P.c.set_line_width(3); P.c.stroke()
        for j, (dx, r) in enumerate(((-170, 18), (-210, 11))):
            P.c.new_path(); P.c.arc(1400 + dx, 450 + 40 * j, r, 0, 2 * math.pi); rgba(WHITE, a); P.c.stroke()
    k2, a2 = pop(t, tt + 0.2)
    with at(1400, FLOOR - 270, 0.38 * k2): resto(1400, 'YOURS?', a * a2, seg(t, to - 0.2, to + 0.2))

def s7(t):
    td = wt(7, 'did'); tf = wt(7, 'followed')
    resto(500, 'OLD PLACE', 0.6, 0)
    resto(1450, 'HIS PLACE', 1, seg(t, td - 0.2, td + 0.4))
    k = eio(seg(t, tf - 0.4, E(7) - 0.1))
    waiter(1180, 300)
    for i in range(5):
        x = lerp(760 + 70 * i, 1300 + 60 * i - 200, k)
        pawn(x, FLOOR - 6 * abs(math.sin(t * 7 + i)) * (0 < k < 1), 210, 'grey', 1, hdx=12)

def s8(t):
    tf = wt(8, 'forget'); tl = wt(8, 'feel')
    waiter(420, 330)
    fade = seg(t, tf, tf + 0.6)
    k, a = pop(t, S(8) - 0.2)
    with at(900, 430, 2.0 * k): plate(900, 430, a * (1 - 0.7 * fade))
    with at(1170, 420, 0.9 * k): cup(1170, 420, a * (1 - 0.7 * fade), t)
    pill('WHAT YOU SERVED', 960, 290, t, S(8) - 0.1, 26, GREY)
    k2, a2 = pop(t, tl - 0.3)
    hk = 1 + 0.08 * math.sin(t * 7)
    with at(1400, 380, 1.6 * k2 * hk): heart(1400, 380, 60, a2)
    pill('HOW THEY FELT', 1400, 230, t, tl - 0.2, 30, BLUE_L, glow=True)

def s9(t):
    tm = wt(9, 'money'); tc = wt(9, 'connections'); ta = wt(9, 'attention')
    spotlight(560, seg(t, ta - 0.3, ta + 0.3))
    waiter(560, 340)
    k, a = pop(t, S(9) - 0.25)
    with at(950, 360, 1.3 * k): wallet(950, 360, 1.0, a)
    text('EMPTY', 950, 480, 26, GREY, a, 0.12)
    xmark(950, 360, 95, 70, seg(t, tm + 0.05, tm + 0.35))
    k, a = pop(t, tc - 0.35)
    with at(1350, 370, k):
        phone(1350, 370, 140, 240, a); text('0', 1350, 345, 64, WHITE, a, 0); text('CONTACTS', 1350, 405, 20, GREY, a, 0.12)
    xmark(1350, 370, 95, 130, seg(t, tc + 0.15, tc + 0.45))
    stamp('ATTENTION', 1150, 560, t, ta, BLUE_L, 36)

def s10(t):
    ts = wt(10, 'small'); tb = wt(10, 'big')
    waiter(420, 330)
    n = int(1 + 9 * eo(seg(t, ts - 0.2, tb)))
    for i in range(n):
        col, row = i % 2, i // 2
        namecard(900 + 165 * col, FLOOR - 40 - 66 * row, ['ANNA', 'MIKE', 'LILY', 'LEO', 'JO', 'SAM', 'RAY', 'MIA', 'BEN', 'EVA'][i], 1, 0.03 * (-1) ** i)
    k, a = pop(t, tb - 0.2)
    with at(1450, FLOOR, k): resto(1450, 'HIS PLACE', a, 1, 360, 240)

def s11(t):
    tn = wt(11, 'names'); to = wt(11, 'owning')
    opening(t, 1)
    namecard(560 + 170, 330, 'HI, SAM', 1, 0.1 * math.sin(t * 3))
    ring(1250, FLOOR - 140, 100, t, to)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]
register(SCENES)
