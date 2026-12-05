"""best01 flagship: 'Your next raise is worth $472,000' (calm money explainer, 16:9, emerald theme, 61.0 s).

Built to research/briefs/2026-12-05-best-video-brief.md:
 - 3D perspective grid floor that keeps scrolling, camera drift + parallax, floor reflections
 - one glowing emerald "you" figure in a spotlight, grey crowd
 - frame 0 already moving (counter ticking), rolling counters, graph that draws itself, doors, bars, coins, pills, over-lines
 - payoff light-ray burst + zoom + accent wash, ending loops back to the opening counter
 - quiet SFX layer (sfx.py): whoosh per scene, ticks on counters, pops on labels, impact on payoffs
"""
from kit import *

ACC = GOLD                       # emerald accent (engine maps GOLD -> #2BD97C)
GREYF = (0.54, 0.54, 0.54)       # crowd grey #8A8A8A
HZ = 500                         # horizon of the grid floor
NUM = 'Anton'

def fv(years, pay=5000, r=.07):  # invested at the end of each year
    v = 0.
    for _ in range(int(years)): v = v * (1 + r) + pay
    fr = years - int(years)
    return v * (1 + r) ** fr + pay * fr if fr else v

# ---------- stage ----------
def floor(ctx, t, a=1.):
    vx = CX + 60 * math.sin(t * .23)            # vanishing point drifts: parallax against the figures
    g = cairo.LinearGradient(0, HZ, 0, H); g.add_color_stop_rgba(0, *ACC, 0); g.add_color_stop_rgba(.35, *ACC, .10 * a); g.add_color_stop_rgba(1, *ACC, .22 * a)
    ctx.set_source(g); ctx.set_line_width(2)
    for k in range(-16, 17):
        ctx.move_to(vx + k * 6, HZ); ctx.line_to(vx + k * 330, H + 40)
    off = (t * .55) % 1                           # rows slide towards the camera: the floor never stops moving
    for i in range(1, 26):
        z = i - off
        if z <= .25: continue
        y = HZ + 520 / z
        if y > H: continue
        ctx.move_to(0, y); ctx.line_to(W, y)
    ctx.stroke()
    hg = cairo.LinearGradient(0, HZ - 60, 0, HZ + 40); hg.add_color_stop_rgba(0, *ACC, 0); hg.add_color_stop_rgba(.6, *ACC, .07 * a); hg.add_color_stop_rgba(1, *ACC, 0)
    ctx.set_source(hg); ctx.rectangle(0, HZ - 60, W, 100); ctx.fill()

def spot(ctx, x, a=1., col=ACC, spread=230):
    if a <= 0: return
    g = cairo.LinearGradient(0, 0, 0, YG); g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(1, *col, .17 * a)
    ctx.move_to(x - 26, -20); ctx.line_to(x + 26, -20); ctx.line_to(x + spread, YG); ctx.line_to(x - spread, YG); ctx.close_path(); ctx.set_source(g); ctx.fill()
    pool = cairo.RadialGradient(x, YG, 5, x, YG, spread * 1.3); pool.add_color_stop_rgba(0, *col, .28 * a); pool.add_color_stop_rgba(1, *col, 0)
    ctx.save(); ctx.translate(x, YG); ctx.scale(1, .16); ctx.translate(-x, -YG); ctx.arc(x, YG, spread * 1.3, 0, 7); ctx.set_source(pool); ctx.fill(); ctx.restore()

def person(ctx, x, h, pose, t, a=1., col=WHITE, refl=True, yg=YG):
    if a <= 0: return
    p = breathe(pose, t + x * .01)
    figure(ctx, x, yg, h, p, a, col)
    if refl:   # faint mirror on the glossy floor
        ctx.save(); ctx.translate(0, 2 * yg); ctx.scale(1, -1); figure(ctx, x, yg, h, p, a * .13, col); ctx.restore()

def you(ctx, x, t, pose=STAND, a=1., h=300, light=True):
    if light: spot(ctx, x, a)
    person(ctx, x, h, pose, t, a, ACC)

def crowd(ctx, xs, t, a=1., h=220, pose=STAND):
    for i, x in enumerate(xs): person(ctx, x, h * (1 - .04 * (i % 2)), pose, t + i * .7, a * .9, GREYF)

def over(ctx, s, a=1.):   # tiny letter-spaced over-line above the caption
    text_c(ctx, s, CX, CAP_Y - 92, 18, ACC, .75 * a, 'Inter SemiBold', 9)

def counter(ctx, v, x, y, size=150, col=ACC, a=1., neg=False):
    text_c(ctx, ('-' if neg else '') + f'${v:,.0f}', x, y, size, col, a, NUM, 2)

def rays(ctx, x, y, p, t, col=ACC, n=18, r=1100):
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * .12)
    for i in range(n):
        an = i * 2 * math.pi / n; w = .07
        g = cairo.RadialGradient(0, 0, 10, 0, 0, r); g.add_color_stop_rgba(0, *col, .20 * p); g.add_color_stop_rgba(1, *col, 0)
        ctx.move_to(0, 0); ctx.arc(0, 0, r, an - w, an + w); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.restore()

def wash(ctx, p, col=ACC):
    if p > 0: rgba(ctx, col, .10 * p); ctx.rectangle(-50, -50, W + 100, H + 100); ctx.fill()

def punch(ctx, p):   # payoff zoom 1.0 -> 1.08 around the centre
    z = 1 + .08 * p; ctx.translate(CX, CY); ctx.scale(z, z); ctx.translate(-CX, -CY)

def float_coins(ctx, x, y, u, a=1., n=5, rise=260, spread=120, speed=.9):
    for k in range(n):
        q = (u * speed + k / n) % 1
        coin(ctx, x + spread * math.sin(k * 2.4 + q * 2), y - rise * q, 22, a * (1 - q) * eo(q * 6))

def bar(ctx, x, y, w, h, p, col, label, a=1., right=None):
    rrect(ctx, x, y, w, h, h / 2); rgba(ctx, WHITE, .12 * a); ctx.fill()
    if p > 0: rrect(ctx, x, y, max(h, w * p), h, h / 2); rgba(ctx, col, .95 * a); ctx.fill()
    text_c(ctx, label, x + 10 + len(label) * 6.5, y - 22, 20, WHITE, .7 * a, 'Inter ExtraBold', 5)
    if right: text_c(ctx, right, x + w + 70, y + h * .8, 40, col, a, NUM, 1)

def door(ctx, x, y, w, h, open_, a=1., col=ACC):
    if open_ > 0:   # light pouring out
        g = cairo.LinearGradient(x, y, x, y + h); g.add_color_stop_rgba(0, *col, .55 * open_ * a); g.add_color_stop_rgba(1, *col, .25 * open_ * a)
        ctx.rectangle(x - w / 2, y, w, h); ctx.set_source(g); ctx.fill()
        fl = cairo.LinearGradient(0, y + h, 0, y + h + 220); fl.add_color_stop_rgba(0, *col, .3 * open_ * a); fl.add_color_stop_rgba(1, *col, 0)
        ctx.move_to(x - w / 2, y + h); ctx.line_to(x + w / 2, y + h); ctx.line_to(x + w * 1.4, y + h + 220); ctx.line_to(x - w * 1.4, y + h + 220); ctx.close_path(); ctx.set_source(fl); ctx.fill()
    ctx.new_path(); rrect(ctx, x - w / 2, y, w, h, 6); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(6); ctx.stroke()
    # the door leaf swings (drawn as a narrowing panel)
    lw = w * (1 - .85 * open_)
    ctx.new_path(); ctx.move_to(x - w / 2, y); ctx.line_to(x - w / 2 + lw, y + 14 * open_); ctx.line_to(x - w / 2 + lw, y + h - 14 * open_); ctx.line_to(x - w / 2, y + h); ctx.close_path()
    rgba(ctx, (.05, .07, .06), a); ctx.fill_preserve(); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(x - w / 2 + lw * .82, y + h * .52, 7, 0, 7); rgba(ctx, WHITE, a); ctx.fill()

# ---------- scenes (one per script line) ----------
def sc_hook(ctx, u, d, t):
    floor(ctx, t); you(ctx, 520, t, POINT)
    p = (u + .55) / (d + .2)                      # already moving on frame 0
    v = 472_000 * eio(cl(p)) ** 1.6
    counter(ctx, max(3240, v), 1180, 560, 170)
    text_c(ctx, 'YOUR NEXT RAISE', 1180, 620, 22, WHITE, .6, 'Inter ExtraBold', 9)
    float_coins(ctx, 1180, 470, u, 1, 6, 300, 260)
    over(ctx, 'THE RAISE TRAP')

def sc_gone(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, .15, d * .8))
    you(ctx, 520, t, mix(POINT, SHRUG, eo(seg(u, 0, .6))))
    counter(ctx, 472_000 * (1 - p), 1180, 560, 170, mix_col(ACC, RED, p))
    text_c(ctx, '30 DAYS LATER' if p > .5 else 'PAYDAY', 1180, 620, 22, WHITE, .6, 'Inter ExtraBold', 9)
    for k in range(6):   # coins fall off the bottom
        q = seg(u, .2 + k * .12, .9 + k * .12); coin(ctx, 1040 + k * 55, 620 + 380 * eio(q), 20, 1 - q)
    over(ctx, 'THE RAISE TRAP')

def mix_col(a, b, p): return tuple(lerp(x, y, cl(p)) for x, y in zip(a, b))

def sc_believe(ctx, u, d, t):
    floor(ctx, t); xs = [560, 760, 960, 1160, 1360]
    for i, x in enumerate(xs): person(ctx, x, 230, STAND, t + i, eo(seg(u, i * .08, i * .08 + .4)) * .9, GREYF)
    pill(ctx, 'MOST PEOPLE', CX, 520, eo(seg(u, .2, .5)), 26, False, WHITE)
    q = eo(seg(u, .6, 1.1))
    pill(ctx, 'RAISE', 820, 420, q, 30, True, ACC); arrow(ctx, 905, 420, 1010, 420, eo(seg(u, .9, 1.4)), q, WHITE, 5, 16)
    pill(ctx, 'BETTER LIFE', 1130, 420, eo(seg(u, 1.2, 1.6)), 30, False, WHITE)

def sc_lands(ctx, u, d, t):
    floor(ctx, t); spot(ctx, 420, .6); you(ctx, 420, t, SHRUG, light=False)
    items = [('car', 'NICER CAR', '-$650/MO', 900), ('house', 'BIGGER PLACE', '-$900/MO', 1280)]
    for i, (k, lab, cost, x) in enumerate(items):
        t0 = d * (.3 + .3 * i); q = eo(seg(u, t0, t0 + .45))
        # a coin flies from the figure to the item
        c = seg(u, t0 - .45, t0);
        if 0 < c < 1: coin(ctx, lerp(470, x, eio(c)), lerp(650, 640, c) - 160 * math.sin(c * math.pi), 22)
        icon(ctx, k, x, 700 + (1 - q) * 30, 2.0, q, WHITE)
        text_c(ctx, lab, x, 868, 22, WHITE, .75 * q, 'Inter ExtraBold', 6)
        text_c(ctx, cost, x, 560, 52, RED, q, NUM, 1)

def sc_costs(ctx, u, d, t):
    floor(ctx, t, .7); spot(ctx, 420, .35); you(ctx, 420, t, SLUMP, light=False)
    bar(ctx, 760, 440, 760, 44, eio(seg(u, .1, d * .55)), RED, 'MONTHLY COSTS', 1, f'+{int(100 * eio(seg(u, .1, d * .55)))}%')
    bar(ctx, 760, 620, 760, 44, .05 * eo(seg(u, d * .5, d * .8)), ACC, 'FEELS RICHER', 1, '+0%')

def sc_creep(ctx, u, d, t):
    floor(ctx, t, .7)
    for i in range(7):   # a staircase of costs climbing behind the figure
        q = eo(seg(u, i * .14, i * .14 + .4)); x = 760 + i * 120; h = 60 + i * 60
        rrect(ctx, x, YG - h * q, 92, h * q, 8); rgba(ctx, RED, .55 + .05 * i); ctx.fill()
    spot(ctx, 480, .3); you(ctx, 480, t, mix(STAND, SLUMP, eo(seg(u, .3, 1.2))), light=False)
    text_c(ctx, 'EVERY RAISE = NEW BILLS', 1120, 440, 34, RED, eo(seg(u, .4, .9)), 'Inter ExtraBold', 6)

def sc_imagine(ctx, u, d, t):
    floor(ctx, t)
    crowd(ctx, [300, 1620, 1450, 470], t, 1 - .5 * eo(seg(u, 0, .6)))
    sp = eo(seg(u, .3, .7)); spot(ctx, CX, sp, spread=260)
    person(ctx, CX, 330, mix(STAND, POINT, eo(seg(u, d * .5, d * .7))), t, 1, mix_col(GREYF, ACC, sp))
    pill(ctx, 'SAME RAISE', CX, 430, eo(seg(u, d * .35, d * .55)), 26, False, WHITE)
    text_c(ctx, '+$5,000 / YEAR', CX, 380, 74, ACC, eo(seg(u, d * .5, d * .75)), NUM, 2)

def sc_invest(ctx, u, d, t):
    floor(ctx, t); you(ctx, CX - 80, t, POINT)
    q = eo(seg(u, .2, .6))
    # left: life stays the same
    rrect(ctx, 300, 430, 330, 210, 18); rgba(ctx, WHITE, .8 * q); ctx.set_line_width(5); ctx.stroke()
    text_c(ctx, 'LIFESTYLE', 465, 490, 20, WHITE, .6 * q, 'Inter ExtraBold', 6); text_c(ctx, 'SAME', 465, 590, 80, WHITE, q, NUM, 2)
    # right: the difference flows into an invested jar
    rrect(ctx, 1260, 430, 330, 210, 18); rgba(ctx, ACC, q); ctx.set_line_width(5); ctx.stroke()
    text_c(ctx, 'INVESTED', 1425, 490, 20, ACC, .8 * q, 'Inter ExtraBold', 6)
    text_c(ctx, f'${5000 * eio(seg(u, .5, d * .8)):,.0f}', 1425, 590, 80, ACC, q, NUM, 2)
    for k in range(4):
        c = (u * .8 + k / 4) % 1
        if u > .5: coin(ctx, lerp(CX + 20, 1260, c), 640 - 120 * math.sin(c * math.pi), 20, math.sin(c * math.pi))

def sc_watch(ctx, u, d, t):
    floor(ctx, t)
    labs = ('10 YEARS', '20 YEARS', '30 YEARS')
    for i, lab in enumerate(labs):
        x = 560 + i * 400; q = eo(seg(u, i * .2, i * .2 + .4))
        rrect(ctx, x - 150, 380, 300, 300, 22); rgba(ctx, ACC if i == 2 else WHITE, q * (.6 + .4 * (i == 2) * (.5 + .5 * math.sin(t * 6)))); ctx.set_line_width(6); ctx.stroke()
        text_c(ctx, lab, x, 440, 22, WHITE, .7 * q, 'Inter ExtraBold', 6)
        text_c(ctx, '?' if i < 2 else '???', x, 600, 120, ACC if i == 2 else WHITE, q * (.5 if i < 2 else 1), NUM)
    person(ctx, 560, 170, THINK, t, 1, ACC)

# --- the compound curve (y10 -> y20 -> y30 share one graph so nothing cuts) ---
GX0, GX1, GY0, GY1 = 300, 1640, 840, 440
def gx(y): return lerp(GX0, GX1, y / 30)
def gy(v): return lerp(GY0, GY1, v / 480_000)

def graph(ctx, u, d, t, y0, y1, burst=False):
    floor(ctx, t, .6)
    cur = lerp(y0, y1, eio(seg(u, .1, d * .78)))
    line(ctx, GX0, GY0, GX1 + 40, GY0, 4, WHITE, .5); line(ctx, GX0, GY0, GX0, GY1 - 40, 4, WHITE, .5)
    for yr in (0, 10, 20, 30): text_c(ctx, f'{yr}', gx(yr), GY0 + 44, 24, WHITE, .5, 'Inter SemiBold', 2)
    text_c(ctx, 'YEARS', GX1 + 70, GY0 + 44, 18, WHITE, .4, 'Inter SemiBold', 4)
    # money you actually put in (straight line) vs what it became (curve)
    ctx.new_path(); ctx.set_dash([10, 10]); ctx.set_line_width(4); rgba(ctx, WHITE, .35)
    ctx.move_to(gx(0), gy(0)); ctx.line_to(gx(cur), gy(5000 * cur)); ctx.stroke(); ctx.set_dash([])
    ctx.new_path(); ctx.set_line_width(8); rgba(ctx, ACC, 1)
    for i in range(121):
        yr = cur * i / 120; (ctx.move_to if i == 0 else ctx.line_to)(gx(yr), gy(fv(yr)))
    ctx.stroke()
    # area fill under the curve
    ctx.new_path(); ctx.move_to(gx(0), GY0)
    for i in range(121): yr = cur * i / 120; ctx.line_to(gx(yr), gy(fv(yr)))
    ctx.line_to(gx(cur), GY0); ctx.close_path()
    g = cairo.LinearGradient(0, GY1, 0, GY0); g.add_color_stop_rgba(0, *ACC, .22); g.add_color_stop_rgba(1, *ACC, .02); ctx.set_source(g); ctx.fill()
    for yr in (10, 20, 30):
        if yr <= cur + 1e-6:
            ctx.new_path(); ctx.arc(gx(yr), gy(fv(yr)), 10, 0, 7); rgba(ctx, ACC, 1); ctx.fill()
            text_c(ctx, f'${fv(yr) / 1e3:,.0f}K', gx(yr), gy(fv(yr)) - 30, 30, WHITE, .8, NUM, 1)
    x, y = gx(cur), gy(fv(cur))
    figure(ctx, x, y - 4, 120, walk_pose(t * 7, 20) if cur < y1 - .01 else breathe(ARMSUP if burst else STAND, t), 1, ACC)
    glow_dot(ctx, x, y, 120, ACC)
    text_c(ctx, f'${fv(cur):,.0f}', 700, 365, 96, ACC, 1, NUM, 2)
    text_c(ctx, f'YOU PUT IN ${5000 * int(cur):,.0f}', 700, 405, 20, WHITE, .55, 'Inter ExtraBold', 6)

def sc_y10(ctx, u, d, t): graph(ctx, u, d, t, 0, 10)
def sc_y20(ctx, u, d, t): graph(ctx, u, d, t, 10, 20)
def sc_y30(ctx, u, d, t):
    p = eo(seg(u, d * .78, d * .78 + .5)) * (1 - .6 * seg(u, d * .78 + 1, d))
    ctx.save(); punch(ctx, eo(seg(u, d * .78, d * .78 + .6)))
    rays(ctx, gx(30), gy(fv(30)), p, t)
    graph(ctx, u, d, t, 20, 30, burst=u > d * .78)
    ctx.restore(); wash(ctx, p * (1 - seg(u, d * .78 + .3, d * .78 + .9)))

def sc_never(ctx, u, d, t):
    floor(ctx, t); you(ctx, 600, t, ARMSUP)
    counter(ctx, 472_304, 1240, 560, 130)
    text_c(ctx, 'FROM MONEY NEVER SPENT', 1240, 620, 22, WHITE, .6, 'Inter ExtraBold', 7)
    float_coins(ctx, 600, 520, u, 1, 6, 280, 160)

def sc_same(ctx, u, d, t):
    floor(ctx, t)
    person(ctx, 600, 300, STAND, t, 1, GREYF); spot(ctx, 1320, .5); person(ctx, 1320, 300, STAND, t + 1, 1, ACC)
    for i, lab in enumerate(('SAME JOB', 'SAME RAISE', 'SAME CITY')):
        q = eo(seg(u, i * d * .28, i * d * .28 + .35)); y = 400 + i * 90
        pill(ctx, lab, CX, y, q, 28, False, WHITE)
        if q > .5: text_c(ctx, '✓', CX + 170, y + 14, 40, ACC, q)

def sc_freedom(ctx, u, d, t):
    floor(ctx, t)
    talk = d - 1.0                                # last ~1 s is the silent beat before the lesson
    q1 = eo(seg(u, .1, .5)); age = eio(seg(u, .4, talk * .7))
    icon(ctx, 'car', 470, 790, 1.6, q1 * (1 - .7 * age), WHITE)
    person(ctx, 640, 300, mix(STAND, SLUMP, age), t, 1, GREYF)
    pill(ctx, 'NICER LIFE · FOR A FEW YEARS', 560, 420, q1, 24, False, WHITE)
    op = eio(seg(u, talk * .45, talk * .9))
    door(ctx, 1360, 470, 210, 410, op)
    spot(ctx, 1200, .6); person(ctx, 1200, 300, mix(STAND, ARMSUP, op), t, 1, ACC)
    pill(ctx, 'FREEDOM', 1360, 420, eo(seg(u, talk * .6, talk * .9)), 30, True, ACC)
    dim = eio(seg(u, talk, d)); rgba(ctx, (0, 0, 0), .35 * dim); ctx.rectangle(-50, -50, W + 100, H + 100); ctx.fill()

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, .0, .6)) * (1 - .8 * seg(u, .9, 2.2))
    ctx.save(); punch(ctx, eo(seg(u, 0, .7)) * .7); rays(ctx, CX, 560, p, t)
    floor(ctx, t)
    # earn vs spend: the gap between them is what makes you rich
    ep, sp_ = eio(seg(u, .2, 1.4)), eio(seg(u, .6, 1.8))
    bw = 1100
    bar(ctx, 410, 430, bw, 54, ep, WHITE, 'WHAT YOU EARN')
    bar(ctx, 410, 560, bw, 54, .62 * sp_, RED, 'WHAT YOU SPEND')
    g = eo(seg(u, 1.8, 2.4))
    if g > 0:
        x0, x1 = 410 + bw * .62, 410 + bw
        rrect(ctx, x0, 552, (x1 - x0) * g, 70, 12); rgba(ctx, ACC, .25); ctx.fill()
        line(ctx, x0, 700, x0 + (x1 - x0) * g, 700, 6, ACC, 1)
        line(ctx, x0, 680, x0, 720, 6, ACC, g); line(ctx, x1, 680, x1, 720, 6, ACC, g * (g > .95))
        text_c(ctx, 'THE GAP', (x0 + x1) / 2, 770, 60, ACC, g, NUM, 3)
    you(ctx, 260, t, POINT, 1, 230)
    ctx.restore(); wash(ctx, p * (1 - seg(u, .4, 1.0)))

def sc_pretend(ctx, u, d, t):
    floor(ctx, t)
    calendar(ctx, 760, 560, 280, 300, 'PAYDAY', '+$5K', eo(seg(u, 0, .4)), WHITE, ACC, 92)
    q = eio(seg(u, d * .35, d * .75))   # the raise slides straight into the invested box
    rrect(ctx, 1250, 450, 300, 230, 20); rgba(ctx, ACC, .9); ctx.set_line_width(6); ctx.stroke()
    text_c(ctx, 'INVESTED', 1400, 510, 20, ACC, .8, 'Inter ExtraBold', 6)
    pill(ctx, '+$5,000', lerp(760, 1400, q), lerp(770, 600, q), eo(seg(u, d * .3, d * .4)), 34, True, ACC)
    person(ctx, lerp(260, 470, eio(seg(u, 0, d))), 260, walk_pose(t * 6, 18) if u < d * .95 else STAND, t, 1, GREYF)
    pill(ctx, 'LIFESTYLE: SAME', 360, 470, eo(seg(u, d * .5, d * .8)), 24, False, WHITE)

def sc_bank(ctx, u, d, t):
    # loops back to the opening frame: same stage, same counter
    p = eo(seg(u, 0, .4))
    ctx.save(); punch(ctx, p * .6); rays(ctx, 1180, 520, p * .8, t)
    floor(ctx, t); you(ctx, 520, t, ARMSUP)
    counter(ctx, 472_000, 1180, 560, 170)
    text_c(ctx, 'YOUR NEXT RAISE', 1180, 620, 22, WHITE, .6, 'Inter ExtraBold', 9)
    float_coins(ctx, 1180, 470, u, 1, 6, 300, 260)
    ctx.restore(); wash(ctx, p * (1 - seg(u, .3, .9)))

def sc_end(ctx, u, d, t):
    floor(ctx, t); you(ctx, 520, t, ARMSUP if (u % 1.4) < .7 else STAND)
    counter(ctx, 472_000, 1180, 560, 170)
    text_c(ctx, 'YOUR NEXT RAISE', 1180, 620, 22, WHITE, .6, 'Inter ExtraBold', 9)
    float_coins(ctx, 1180, 470, u, 1, 6, 300, 260)
    text_c(ctx, 'BANK IT.', 1180, 760, 64, WHITE, eo(seg(u, 0, .3)), NUM, 4)

# ---------- SFX ----------
def sfx_events(scenes, total):
    ev = []
    by = {s['name']: s for s in scenes}
    for i, s in enumerate(scenes):
        if 0 < i < len(scenes) - 1: ev.append((s['a'] + .02, 'whoosh', .9))
    h = by['hook']; tt = h['a']
    while tt < h['b'] - .3: ev.append((tt, 'tick', 1)); tt += .07 + .05 * (tt - h['a']) / max(.1, h['b'] - h['a'])
    for name in ('y10', 'y20', 'y30'):
        s = by[name]; d = s['b'] - s['a']; tt = s['a'] + .1
        while tt < s['a'] + d * .78: ev.append((tt, 'tick', .8)); tt += .11
    for name, frac in (('believe', .25), ('imagine', .45), ('watch', .1), ('same', .05), ('same', .33), ('same', .61), ('freedom', .55), ('pretend', .4)):
        s = by[name]; ev.append((s['a'] + (s['b'] - s['a']) * frac, 'pop', 1))
    y30 = by['y30']; hit = y30['a'] + (y30['b'] - y30['a']) * .78
    ev += [(hit, 'riser', 1), (hit, 'impact', 1), (by['lesson']['a'], 'impact', .7), (by['bank']['a'], 'impact', .9)]
    return ev
