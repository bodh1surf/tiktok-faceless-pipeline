"""Scenes for v02: 'Ten dollars a day' (calm money explainer)."""
from engine import *

def fv(age, start=20):
    n = max(0, age - start); return 3650 * ((1.07 ** n - 1) / .07)

# graph geometry
GX0, GX1, GY0, GY1 = 300, 1620, YG - 20, 420
VMAX = 1.1e6
def gx(age): return lerp(GX0, GX1, (age - 20) / 45)
def gy(v): return lerp(GY0, GY1, v / VMAX)

def axes(ctx, a=1.):
    line(ctx, GX0, GY0, GX1 + 40, GY0, 4, WHITE, .45 * a); line(ctx, GX0, GY0, GX0, GY1 - 40, 4, WHITE, .45 * a)
    for age in (20, 30, 40, 50, 65):
        text_c(ctx, str(age), gx(age), GY0 + 44, 24, WHITE, .5 * a, 'Inter SemiBold', 2)
    text_c(ctx, 'AGE', GX1 + 70, GY0 + 44, 20, WHITE, .4 * a, 'Inter SemiBold', 3)

def curve(ctx, age_to, start=20, col=GOLD, a=1., w=7):
    if age_to <= start: return
    ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, col, a)
    n = 120; ctx.move_to(gx(start), gy(0))
    for i in range(1, n + 1):
        ag = lerp(start, age_to, i / n); ctx.line_to(gx(ag), gy(fv(ag, start)))
    ctx.stroke()

def graph(ctx, u, d, t, a0, a1, star_end=False):
    p = eio(seg(u, .1, d * .85)); age = lerp(a0, a1, p); v = fv(age)
    axes(ctx); curve(ctx, age)
    for m in (30, 40, 50, 65):
        if age >= m - .01:
            vx, vy = gx(m), gy(fv(m)); ctx.new_path(); ctx.arc(vx, vy, 9, 0, 7); rgba(ctx, GOLD, 1); ctx.fill()
            text_c(ctx, money(round(fv(m), -3)), vx, vy - 26, 22, WHITE, .55, 'Inter SemiBold', 1) if m < a1 or p >= 1 else None
    x, y = gx(age), gy(v)
    figure(ctx, x, y - 4, 110, walk_pose(t * 7, 20) if p < 1 else breathe(STAND, t))
    glow_dot(ctx, x, y, 90)
    text_c(ctx, money(v), CX, 345, 96, GOLD, 1)
    if star_end and p >= 1:
        q = eo(seg(u, d * .85, d * .85 + .4)); star(ctx, x + 70, y - 60, 40 * q); glow_dot(ctx, x + 70, y - 60, 240 * q)

def sc_hook(ctx, u, d, t):
    ground(ctx)
    v = 1042985 * eo(seg(u, -.3, 2.2))
    text_c(ctx, money(v), CX + 160, 520, 130, GOLD, 1)
    text_c(ctx, 'FROM $10 A DAY', CX + 160, 580, 28, WHITE, .6, 'Inter SemiBold', 8)
    figure(ctx, 560, YG, 300, breathe(STAND, t))
    jar(ctx, 760, YG - 210, 170, 210, eo(seg(u, 0, d)))
    rnd = random.Random(4)
    for k in range(14):
        t0 = k * .22; q = seg(u, t0, t0 + .7)
        if 0 < q < 1: coin(ctx, 760 + rnd.uniform(-40, 40), lerp(260, YG - 200, q * q), 22, 1 - q * .3)
    spotlight(ctx, 560, .8)

def sc_believe(ctx, u, d, t):
    ground(ctx); fa = eo(u / .4)
    figure(ctx, 520, YG, 230, breathe(THINK, t))
    # tall podium far right with BIG SALARY
    h = lerp(0, 430, eo(seg(u, .1, 1.0)))
    rrect(ctx, 1260, YG - h, 220, h, 12); rgba(ctx, WHITE, .9 * fa); ctx.set_line_width(5); ctx.stroke()
    if h > 60: coin(ctx, 1370, YG - h - 80, 55, fa)
    pill(ctx, 'BIG SALARY', 1370, YG - h - 175, eo(seg(u, .6, 1.0)), 28, True, GOLD)
    ctx.save(); ctx.set_dash([10, 12]); line(ctx, 600, YG - 200, 1240, YG - h + 20, 3, WHITE, .35 * fa); ctx.restore()

def sc_wait(ctx, u, d, t):
    ground(ctx)
    figure(ctx, 760, YG, 230, mix(STAND, SLUMP, eio(seg(u, 0, d))))
    clock(ctx, 1220, 560, 140, t, 1, WHITE, 1.4)
    pill(ctx, 'THE RAISE', 1220, 360, eo(seg(u, d * .25, d * .35)), 26, False)
    pill(ctx, 'THE RIGHT TIME', 1220, 770, eo(seg(u, d * .55, d * .65)), 26, False)

def sc_imagine(ctx, u, d, t):
    ground(ctx); spotlight(ctx, CX, eo(u / .6))
    figure(ctx, CX, YG, 300, breathe(STAND, t))
    pill(ctx, 'AGE 20', CX, 470, eo(seg(u, .3, .7)), 30, True, WHITE)

def sc_coffee(ctx, u, d, t):
    ground(ctx); fa = eo(u / .4)
    cx, cy = 760, YG - 170   # cup
    ctx.set_line_width(7); rgba(ctx, WHITE, fa)
    ctx.move_to(cx - 90, cy - 80); ctx.line_to(cx - 70, cy + 160); ctx.line_to(cx + 70, cy + 160); ctx.line_to(cx + 90, cy - 80); ctx.stroke()
    rrect(ctx, cx - 100, cy - 105, 200, 28, 10); ctx.stroke()
    for k in range(3):
        sx = cx - 40 + k * 40; ph = t * 2 + k
        ctx.move_to(sx, cy - 130); ctx.curve_to(sx + 18 * math.sin(ph), cy - 170, sx - 18 * math.sin(ph), cy - 200, sx, cy - 240); rgba(ctx, WHITE, .35 * fa); ctx.set_line_width(4); ctx.stroke()
    text_c(ctx, '= $10', cx, cy + 260, 40, WHITE, .7 * fa)
    jar(ctx, 1240, YG - 260, 200, 260, .15 + .1 * eo(seg(u, d * .5, d * .8)), fa)
    q = eio(seg(u, d * .3, d * .75))
    coin(ctx, lerp(cx + 120, 1240, q), lerp(cy - 60, YG - 300, q) - 140 * math.sin(q * math.pi), 36, fa)

def sc_invest(ctx, u, d, t):
    ground(ctx)
    jar(ctx, 520, YG - 260, 200, 260, .25)
    arrow(ctx, 680, YG - 160, 980, YG - 160, eo(seg(u, .2, .9)), 1, WHITE, 6)
    q = eio(seg(u, .6, d))
    ox, oy = 1060, YG - 40
    line(ctx, ox, oy, ox + 520, oy, 4, WHITE, .5); line(ctx, ox, oy, ox, oy - 420, 4, WHITE, .5)
    ctx.set_line_width(7); rgba(ctx, GOLD, 1); ctx.move_to(ox, oy)
    for i in range(1, int(60 * q) + 1):
        x = i / 60; ctx.line_to(ox + 520 * x, oy - 400 * (math.exp(2.6 * x) - 1) / (math.exp(2.6) - 1))
    ctx.stroke()
    pill(ctx, '7% / YEAR', ox + 260, oy - 470, eo(seg(u, .8, 1.2)), 28, True, GOLD)

def sc_age30(ctx, u, d, t): graph(ctx, u, d, t, 20, 30)

def sc_quit(ctx, u, d, t):
    axes(ctx); curve(ctx, 30)
    x, y = gx(30), gy(fv(30)); ctx.arc(x, y, 9, 0, 7); rgba(ctx, GOLD, 1); ctx.fill()
    figure(ctx, x, y - 4, 110, breathe(STAND, t))
    text_c(ctx, money(fv(30)), CX, 345, 96, GOLD, 1)
    for k in range(9):
        q = seg(u, .2 + k * .08, d)
        px = x + 140 + k * 70 - 900 * q * q
        person_icon(ctx, px, GY0 - 2, 34, GREY, .8 * (1 - q))
    pill(ctx, 'MOST PEOPLE', x + 420, GY0 - 120, eo(seg(u, .1, .5)) * (1 - seg(u, d - .5, d)), 24, False)

def sc_age40(ctx, u, d, t): graph(ctx, u, d, t, 30, 40)
def sc_age50(ctx, u, d, t): graph(ctx, u, d, t, 40, 50)
def sc_age65(ctx, u, d, t): graph(ctx, u, d, t, 50, 65, star_end=True)

def two(ctx, u, t, a=1.):
    ground(ctx)
    figure(ctx, 640, YG, 250, breathe(STAND, t), a, GOLD); pill(ctx, 'STARTS AT 20', 640, 520, a, 24, True, GOLD)
    q = eo(seg(u, .2, .9))
    figure(ctx, lerp(1500, 1280, q), YG, 250, flip(breathe(STAND, t + 1)) if q >= 1 else flip(walk_pose(t * 7)), a * q)
    pill(ctx, 'STARTS AT 30', 1280, 520, a * eo(seg(u, .7, 1.1)), 24, False)

def sc_friend(ctx, u, d, t): two(ctx, u, t)

def sc_same(ctx, u, d, t):
    ground(ctx)
    for x, col in ((640, GOLD), (1280, WHITE)):
        jar(ctx, x, YG - 260, 200, 260, .3 + .05 * math.sin(t * 2), 1, col, col)
        pill(ctx, '$10 / DAY', x, YG - 330, eo(seg(u, .2, .6)), 24, False, col)
        pill(ctx, '7%', x, YG - 400, eo(seg(u, d * .5, d * .5 + .4)), 24, True, col)

def sc_half(ctx, u, d, t):
    ground(ctx); p = eo(seg(u, .1, d * .8))
    top = 330; full = YG - top
    for x, v, col, lab in ((720, fv(65), GOLD, 'STARTED AT 20'), (1200, fv(65, 30), WHITE, 'STARTED AT 30')):
        h = full * (v / fv(65)) * p
        rrect(ctx, x - 110, YG - h, 220, h, 14); rgba(ctx, col, .85); ctx.fill()
        text_c(ctx, money(v * p), x, YG - h - 30, 48, col, 1)
        text_c(ctx, lab, x, YG + 50, 22, col, .7, 'Inter SemiBold', 4)

def sc_cost(ctx, u, d, t):
    ground(ctx)
    v = (fv(65) - fv(65, 30)) * eo(seg(u, .1, d * .8))
    text_c(ctx, '-' + money(v), CX, 560, 150, RED, 1)
    text_c(ctx, 'THE PRICE OF WAITING 10 YEARS', CX, 630, 28, WHITE, .6, 'Inter SemiBold', 6)
    clock(ctx, CX, 790, 70, t, .8, WHITE, 2.5)

def sc_lesson(ctx, u, d, t):
    ground(ctx)
    coin(ctx, CX, 540, 150, lerp(1, .35, eo(seg(u, .3, d))))
    cross(ctx, CX, 540, 170, seg(u, d * .45, d * .85), 1)
    figure(ctx, 520, YG, 220, breathe(SHRUG, t))

def sc_time(ctx, u, d, t):
    ground(ctx); fa = eo(u / .3)
    hx, hy = CX, 560
    glow_dot(ctx, hx, hy, 380, GOLD, fa)
    ctx.set_line_width(9); rgba(ctx, GOLD, fa)
    ctx.move_to(hx - 130, hy - 220); ctx.line_to(hx + 130, hy - 220); ctx.line_to(hx - 130, hy + 220); ctx.line_to(hx + 130, hy + 220); ctx.close_path(); ctx.stroke()
    line(ctx, hx - 160, hy - 220, hx + 160, hy - 220, 12, GOLD, fa); line(ctx, hx - 160, hy + 220, hx + 160, hy + 220, 12, GOLD, fa)
    q = seg(u, 0, d + 1)
    ctx.move_to(hx - 100 * (1 - q), hy - 180 + 180 * q); ctx.line_to(hx + 100 * (1 - q), hy - 180 + 180 * q); ctx.line_to(hx, hy - 10); ctx.close_path(); ctx.fill()
    ctx.move_to(hx - 120 * q, hy + 210); ctx.line_to(hx + 120 * q, hy + 210); ctx.line_to(hx, hy + 210 - 150 * q); ctx.close_path(); ctx.fill()
    line(ctx, hx, hy - 10, hx, hy + 200, 3, GOLD, fa * .8)

def sc_cta(ctx, u, d, t):
    for k in range(10):
        x0 = 460 + k * 90; y0 = YG - k * 50
        line(ctx, x0, y0, x0 + 90, y0, 6, WHITE, .8); line(ctx, x0 + 90, y0, x0 + 90, y0 - 50, 6, WHITE, .8)
    p = eio(seg(u, .1, d)); step = p * 8.5; k = int(step); f = step - k
    fx = 500 + step * 90; fy = YG - k * 50 - (50 * eo((f - .5) * 2) if f > .5 else 0)
    figure(ctx, fx, fy, 130, walk_pose(t * 8, 24))
    sx, sy = 1460, YG - 560; star(ctx, sx, sy, 60 * (1 + .08 * math.sin(t * 5))); glow_dot(ctx, sx, sy, 380)

def sc_end(ctx, u, d, t):
    fa = eo(u / .4)
    text_c(ctx, 'FOLLOW FOR MORE', CX, 470, 70, WHITE, fa)
    text_c(ctx, 'MONEY LESSONS', CX, 555, 70, GOLD, fa)
    ground(ctx, fa); figure(ctx, CX, YG, 200, ARMSUP if (u % 1.2) < .6 else STAND, fa)
