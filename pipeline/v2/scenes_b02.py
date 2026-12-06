"""b02 'Your twenties are already going' (growth, discplined.mind formula, red theme: ACC = red, losses = dim grey).
Script: scripts/batch-04/b02.json. One diagram per line; others grey, YOU glowing."""
from stage import *

TL0, TL1, TLY = 360, 1560, YG          # timeline 25 -> 35

def timeline(ctx, p=1., a=1., marks=True, prog=0.):
    line(ctx, TL0, TLY, lerp(TL0, TL1, p), TLY, 6, WHITE, .5 * a)
    if prog > 0: line(ctx, TL0, TLY, lerp(TL0, TL1, prog), TLY, 8, ACC, a)
    if marks:
        for i, age in enumerate((25, 30, 35)):
            x = lerp(TL0, TL1, i / 2); line(ctx, x, TLY - 16, x, TLY + 16, 5, WHITE, .6 * a); big(ctx, str(age), x, TLY + 90, 56, WHITE, .7 * a)

def hourglass(ctx, x, y, s, p, t, a=1.):
    w, h = 140 * s, 220 * s
    ctx.new_path(); ctx.move_to(x - w, y - h); ctx.line_to(x + w, y - h); ctx.line_to(x + 12, y); ctx.line_to(x + w, y + h); ctx.line_to(x - w, y + h); ctx.line_to(x - 12, y); ctx.close_path()
    rgba(ctx, WHITE, .85 * a); ctx.set_line_width(6); ctx.stroke()
    top = (1 - p) * h * .9; bot = p * h * .9
    ctx.move_to(x - w * top / h, y - top); ctx.line_to(x + w * top / h, y - top); ctx.line_to(x, y - 6); ctx.close_path(); rgba(ctx, ACC, .9 * a); ctx.fill()
    ctx.move_to(x - w * bot / h, y + h); ctx.line_to(x + w * bot / h, y + h); ctx.line_to(x, y + h - bot); ctx.close_path(); ctx.fill()
    line(ctx, x, y, x, y + h - bot, 3, ACC, .7 * a)   # Reviewer b02 r2 (4): visible sand stream
    for k in range(10): ctx.arc(x + 2 * math.sin(t * 9 + k), y + (t * 300 + k * 23) % max(1, h - bot), 4, 0, 7); ctx.fill()

def page(ctx, x, y, yr, a=1., stamp=0., flip=0.):
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 1 - 2 * min(flip, .5) if flip < .5 else 2 * flip - 1)
    calendar(ctx, 0, 0, 340, 300, 'YEAR', str(yr), a, WHITE, WHITE, 120); ctx.restore()
    if stamp > 0:
        ctx.save(); ctx.translate(x, y + 20); ctx.rotate(-.2); ctx.scale(lerp(1.4, 1, stamp), lerp(1.4, 1, stamp))
        ctx.new_path(); ctx.rectangle(-170, -40, 340, 80); rgba(ctx, ACC, stamp * a); ctx.set_line_width(6); ctx.stroke()
        text_c(ctx, 'NEXT YEAR', 0, 18, 46, ACC, stamp * a, NUM, 3); ctx.restore()

def dots(ctx, fill, a=1., dark_rows=0., one=0.):
    cols, rows, s = 73, 50, 15; x0 = CX - cols * s / 2; y0 = 290
    n = cols * rows; nf = int(n * fill)
    for i in range(n):
        r, c = divmod(i, cols)
        ctx.rectangle(x0 + c * s, y0 + r * s * .75, 9, 9)   # dark days stay as dim tiles (grid never empties)
    rgba(ctx, WHITE, .16 * a); ctx.fill()
    if nf:
        for i in range(nf):
            r, c = divmod(i, cols)
            if r < dark_rows * rows: continue
            ctx.rectangle(x0 + c * s, y0 + r * s * .75, 9, 9)
        rgba(ctx, ACC, .85 * a); ctx.fill()
    if one > 0:
        x, y = x0 + 36 * s, y0 + 25 * s * .75; glow_dot(ctx, x + 4, y + 4, 60 * one, WHITE, one); ctx.rectangle(x - 4, y - 4, 17, 17); rgba(ctx, WHITE, one); ctx.fill()

def sc_hook(ctx, u, d, t):
    floor(ctx, t, .5); timeline(ctx)
    old = 1440; person(ctx, old, 250, mix(STAND, SLUMP, .4), t, 1, GREYF)
    x = lerp(420, 560, cl((u + .4) / d)); you(ctx, x, t, walk_pose(t * 4, 12), h=250)
    q = eo(seg(u, 0, .6)); arrow(ctx, old - 90, 520, x + 120, 520, q, .5 * q, WHITE, 4, 18)

def sc_s02(ctx, u, d, t):
    floor(ctx, t, .5)
    ctx.save(); ctx.translate(1200, 560); ctx.rotate(.04 * math.sin(t * 1.6)); ctx.translate(-1200, -560)
    hourglass(ctx, 1200, 560, 1.1, .1 + .55 * eio(u / d), t); ctx.restore()
    you(ctx, 600, t, breathe(STAND, t), h=260)

def sc_s03(ctx, u, d, t):
    floor(ctx, t, .5)
    for i, k in enumerate(('couch', 'bed', 'phone')):
        x = 640 + i * 340; q = eo(seg(u, d * i * .22, d * i * .22 + .35)); y = 560 + 10 * math.sin(t * 2 + i)
        ctx.new_path(); ctx.rectangle(x - 140, y - 160, 280, 320); rgba(ctx, WHITE, .8 * q); ctx.set_line_width(5); ctx.stroke()
        icon(ctx, k, x, y, 1.4, q, WHITE)
    you(ctx, 280, t, SHRUG, h=240, light=False)

def sc_s04(ctx, u, d, t):
    floor(ctx, t, .5); f = seg(u, d * .3, d * .7)
    page(ctx, CX, 540, 2026 if f < .5 else 2027, 1, 0, f)
    you(ctx, 520, t, mix(STAND, SHRUG, eo(seg(u, 0, .6))), h=240, light=False)

def sc_s05(ctx, u, d, t):   # Reviewer b02 r2 (2): punch line alone, full screen, nothing behind it
    pass

def sc_s06(ctx, u, d, t):
    floor(ctx, t, .5)
    for i, yr in enumerate((2026, 2025)):   # Reviewer: cross out last year first
        x = 700 + i * 520; q = eo(seg(u, i * d * .3, i * d * .3 + .4))
        page(ctx, x, 540, yr, q, eo(seg(u, i * d * .3 + .35, i * d * .3 + .6)))

def sc_s07(ctx, u, d, t):   # Reviewer b02 r2 (6): grid + counter fully gone before BLINK enters
    f = eio(seg(u, d * .3, d * .85)); a = 1 - eo(seg(u, d - .45, d - .1))
    dots(ctx, f, a)
    big(ctx, f'{3650 * f:,.0f}', 1715, 590, 90, ACC, a); lab(ctx, 'DAYS', 1715, 650, a)

def sc_s08(ctx, u, d, t):
    floor(ctx, t, .5); p = eio(seg(u, .1, d * .8)); timeline(ctx, prog=p)
    x = lerp(TL0, TL1, p); person(ctx, x, lerp(250, 235, p), walk_pose(t * 8, 20) if p < .99 else mix(STAND, SLUMP, .4), t, 1, mix_col(ACC, GREYF, p))
    big(ctx, str(int(lerp(25, 35, p))), x, 470, 90, mix_col(ACC, WHITE, p))

def sc_s09(ctx, u, d, t):   # Reviewer b02 r2 (3): days go dark row by row, grid never empties
    dots(ctx, 1, 1, eio(seg(u, .1, d - .2)))

def sc_s10(ctx, u, d, t):   # Reviewer b02 (1): a real visual: path of grey days, one lights up, you step onto it
    floor(ctx, t, .5); line(ctx, 300, YG, 1620, YG, 6, WHITE, .3)
    for k in range(9):
        x = 420 + k * 140; on = k == 4; q = eo(seg(u, d * .35, d * .55)) if on else 0
        ctx.new_path(); ctx.rectangle(x - 50, YG - 20, 100, 40); rgba(ctx, ACC if on else WHITE, (.95 * q) if on else .18); ctx.fill()
    p = eio(seg(u, d * .5, d * .9)); person(ctx, lerp(300, 980, p), 260, walk_pose(t * 6, 18) if 0 < p < 1 else STAND, t, 1, ACC, yg=YG - 20)
    big(ctx, 'DAY 1', 980, 560, 120, ACC, eo(seg(u, d * .4, d * .6))); glow_dot(ctx, 980, YG, 140, ACC, eo(seg(u, d * .35, d * .55)))

def clock2(ctx, x, y, r, q, a=1.):
    ctx.new_path(); ctx.arc(x, y, r, 0, 7); rgba(ctx, WHITE, .85 * a); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(x, y); ctx.arc(x, y, r - 14, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (10 / 60) * q); ctx.close_path(); rgba(ctx, ACC, .9 * a); ctx.fill()

def sc_s11(ctx, u, d, t):
    floor(ctx, t, .5); q = eio(seg(u, .2, d * .6)); clock2(ctx, 1240, 520, 200, q)
    big(ctx, f'{10 * q:.0f} MIN', 1240, 830, 90, ACC); you(ctx, 560, t, mix(STAND, POINT, q), h=260)
    r = math.radians(t * 240); line(ctx, 1240, 520, 1240 + 170 * math.sin(r), 520 - 170 * math.cos(r), 5, WHITE, .9)   # Reviewer b02 r2 (4): hand keeps sweeping

def sc_s12(ctx, u, d, t):
    floor(ctx, t, .5); p = eio(seg(u, .2, d * .8))
    line(ctx, 300, YG, 1620, YG, 6, GREYF, .5)
    ctx.new_path(); ctx.move_to(800, YG); ctx.curve_to(1000, YG, 1100, 640, 1620, 560); rgba(ctx, ACC, .9 * eo(seg(u, 0, .6))); ctx.set_line_width(8); ctx.stroke()
    if p < .4: x, yg = lerp(500, 800, p / .4), YG
    else:
        k = (p - .4) / .6; x = lerp(800, 1560, k); yg = YG - (YG - 560) * (k ** 1.3)
    person(ctx, x, 250, walk_pose(t * 6, 20) if p < 1 else ARMSUP, t, 1, ACC, refl=False, yg=yg)

def sc_end(ctx, u, d, t):   # Reviewer b02 r2 (4): slow push-in + sway
    z = 1 + .08 * eio(u / d); ctx.translate(CX, CY); ctx.scale(z, z); ctx.rotate(.008 * math.sin(t * 1.3)); ctx.translate(-CX, -CY)
    floor(ctx, t, .5); timeline(ctx)
    person(ctx, 1440, 250, mix(STAND, SLUMP, .4), t, 1, GREYF); you(ctx, 520, t, breathe(STAND, t), h=250)
    q = eo(seg(u, d * .3, d * .5)); arrow(ctx, 1350, 520, 640, 520, q, .5 * q, WHITE, 4, 18)

def sc_outro(ctx, u, d, t):
    sc_hook(ctx, 3, 4, t); end_cmd(ctx, 'START TODAY.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s07', 's08', 's11'), pops=(('s06', .35), ('s10', .45)), impacts=(('s05', 0.), ('s10', .5)))
