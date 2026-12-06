"""b04 'You're never going to feel ready' (growth, discplined.mind formula, mono theme). Script: scripts/batch-04/b04.json.
One diagram per line; others grey, YOU glowing."""
from stage import *

def loadbar(ctx, x, y, p, t, a=1., flick=False):
    w, h = 760, 70; ctx.new_path(); ctx.rectangle(x - w / 2, y, w, h); rgba(ctx, WHITE, .85 * a); ctx.set_line_width(5); ctx.stroke()
    f = p * (1 - (.03 * (math.sin(t * 23) > .6) if flick else 0))
    ctx.rectangle(x - w / 2 + 10, y + 10, (w - 20) * f, h - 20); rgba(ctx, ACC, .9 * a); ctx.fill()
    big(ctx, f'{100 * p:.0f}%', x, y - 30, 80, WHITE, a)

def startline(ctx, x, a=1.):
    line(ctx, x, YG - 6, x, YG + 60, 8, WHITE, .8 * a)
    for k in range(5): ctx.rectangle(x - 4 - 20 * (k % 2), YG + 10 + 10 * k, 20, 10)
    rgba(ctx, WHITE, .4 * a); ctx.fill()

def flame(ctx, x, y, s, t, a=1.):
    if s <= 0 or a <= 0: return
    f = 1 + .08 * math.sin(t * 12) + .05 * math.sin(t * 19)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * f); ctx.new_path(); ctx.move_to(0, 0)
    ctx.curve_to(-50, -20, -40, -80, 0, -140); ctx.curve_to(40, -80, 50, -20, 0, 0); ctx.restore()
    g = cairo.RadialGradient(x, y - 50 * s, 5, x, y - 50 * s, 140 * s); g.add_color_stop_rgba(0, *ACC, .9 * a); g.add_color_stop_rgba(1, *ACC, .25 * a)
    ctx.set_source(g); ctx.fill()

def stairs(ctx, x0, n=6, a=1.):
    ctx.new_path(); ctx.move_to(x0, YG)
    for i in range(n): ctx.line_to(x0 + i * 160, YG - (i + 1) * 55); ctx.line_to(x0 + (i + 1) * 160, YG - (i + 1) * 55)
    rgba(ctx, WHITE, .8 * a); ctx.set_line_width(6); ctx.stroke()

def on_stairs(p, x0=520, n=6):
    k = p * n; i = min(n - 1, int(k)); return x0 + 80 + k * 160, YG - (i + 1) * 55

def sc_hook(ctx, u, d, t):
    floor(ctx, t); startline(ctx, 760); you(ctx, 640, t, breathe(STAND, t), h=260)
    loadbar(ctx, 1180, 380, min(.99, (u + 1) / 2.2), t, 1, True)

def sc_s02(ctx, u, d, t):
    floor(ctx, t); startline(ctx, 760); you(ctx, 640, t, mix(STAND, SLUMP, eo(seg(u, .1, .8))), h=lerp(260, 200, eo(seg(u, .1, .8))), light=False)
    loadbar(ctx, 1180, 380, .99, t, .6, True)

DAYS = ('MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN')
def sc_s03(ctx, u, d, t):
    floor(ctx, t, .6); sh = (u * 1.6) % 7
    for i in range(9):
        k = i - 4; x = CX + (k - (sh % 1)) * 260; day = DAYS[(int(sh) + i) % 7]; hi = day == 'MON'
        a = cl(1 - abs(x - CX) / 900)
        ctx.new_path(); ctx.rectangle(x - 110, 420, 220, 260); rgba(ctx, ACC if hi else WHITE, (.95 if hi else .5) * a); ctx.set_line_width(6 if hi else 4); ctx.stroke()
        text_c(ctx, day, x, 575, 64, ACC if hi else WHITE, a, NUM, 2)

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .6); loadbar(ctx, CX, 480, .99, t, 1, True)
    you(ctx, 360, t, SLUMP, h=200, light=False)

def sc_s05(ctx, u, d, t):   # punch line + small visual under it
    q = eo(seg(u, .2, .7)); loadbar(ctx, 1380, 790, .99, t, .7 * q, True)
    person(ctx, 480, 200, breathe(SLUMP, t), t, q, ACC, yg=900)

def sc_s06(ctx, u, d, t):
    floor(ctx, t, .6); f = eio(seg(u, d * .45, d * .8)); q = eo(seg(u, 0, .4))
    x1, x2 = lerp(620, 1300, f), lerp(1300, 620, f)
    big(ctx, 'MOTIVATION', x1, 560, 80, WHITE, q); big(ctx, 'ACTION', x2, 560, 80, ACC, q)
    arrow(ctx, 860, 530, 1080, 530, q, q * (1 - f), WHITE, 6, 22)
    if u > d * .2: cross(ctx, 970, 530, 50, seg(u, d * .2, d * .4), 1 - f)
    arrow(ctx, 860, 530, 1080, 530, f, f, ACC, 6, 22)

def sc_s07(ctx, u, d, t):
    floor(ctx, t); door(ctx, 1300, 520, 240, 360, eo(seg(u, d * .3, d * .6)), 1, ACC); icon(ctx, 'dumbbell', 1300, 440, .9, 1, WHITE)
    crowd(ctx, [420, 540, 660], t, .7, 220)
    p = eio(seg(u, d * .3, d * .9)); person(ctx, lerp(820, 1300, p), 250, walk_pose(t * 6, 18) if p < 1 else STAND, t, 1 - .7 * seg(p, .85, 1), ACC)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, .1, d * .5)); x = lerp(600, 1000, p)
    you(ctx, x, t, walk_pose(t * 6, 18) if p < 1 else STAND, h=260)
    flame(ctx, x, YG - 300, eo(seg(u, d * .6, d * .85)) * .9, t)

def sc_s09(ctx, u, d, t):
    floor(ctx, t); stairs(ctx, 520); p = eio(seg(u, .1, d * .9)); x, yg = on_stairs(p)
    person(ctx, x, 240, walk_pose(t * 6, 18), t, 1, ACC, refl=False, yg=yg); flame(ctx, x + 120, max(330, yg - 110), .3 + .5 * p, t)   # Reviewer b04 (2): beside the head, never in the caption band

def sc_s10(ctx, u, d, t):
    floor(ctx, t); stairs(ctx, 520); x, yg = on_stairs(.7)
    person(ctx, x, 240, breathe(STAND, t), t, 1, ACC, refl=False, yg=yg); flame(ctx, x + 120, max(330, yg - 110), .75, t)
    m = 5 if u < d * .5 else 10; big(ctx, f'0:{m:02d}', 560, 400, 120, ACC, eo(seg(u, 0, .4)))

def sc_s11(ctx, u, d, t):
    floor(ctx, t, .6)
    for i, s in enumerate(('SCARED', 'TIRED', 'BADLY')):
        x = 560 + i * 400; q = eo(seg(u, d * (.15 + .22 * i), d * (.15 + .22 * i) + .3))
        ctx.new_path(); ctx.rectangle(x - 170, 420, 340, 240); rgba(ctx, WHITE, .3 + .6 * q); ctx.set_line_width(5); ctx.stroke()
        if q > 0: ctx.rectangle(x - 170, 420, 340, 240); rgba(ctx, ACC, .15 * q); ctx.fill()
        text_c(ctx, s, x, 565, 64, ACC if q > .5 else WHITE, .4 + .6 * q, NUM, 2)

def sc_end(ctx, u, d, t):
    floor(ctx, t); stairs(ctx, 520); p = eio(seg(u, 0, d * .8)); x, yg = on_stairs(lerp(.3, 1, p))
    person(ctx, x, 240, walk_pose(t * 6, 18) if p < 1 else ARMSUP, t, 1, ACC, refl=False, yg=yg)
    loadbar(ctx, 680, 400, .99 if p < .5 else 1., t, 1, p < .5)   # Reviewer b04 (3): 100% label well below the caption

def sc_outro(ctx, u, d, t):
    sc_hook(ctx, 3, 4, t); end_cmd(ctx, 'START SCARED.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s03', 's10'), pops=(('s06', .5), ('s08', .6), ('s11', .15), ('s11', .37), ('s11', .59)), impacts=(('s05', 0.), ('end', .5)))
