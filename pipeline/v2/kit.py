"""Reusable scene kit: build a video's scenes from short declarative calls instead of hand-drawing each one.

Every builder returns a scene function f(ctx, u, d, t) for engine.py. Coordinates adapt to 16:9 or 9:16.
Example (scenes_b02_XX.py):
    from kit import *
    sc_hook = count(0, 1_000_000, money, sub='YOUR CAR PAYMENT', icon='car')
"""
from engine import *

S = H / 1080 if not VERT else W / 1080          # scale relative to 1080 short side
MID_Y = (YG + CAP_Y + 120) / 2                    # vertical centre of the free stage area

def k(x): return x * S

# ---------- icons ----------
def icon(ctx, kind, x, y, s=1., a=1., col=WHITE):
    """Simple line icons, s=1 is ~120px."""
    if a <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path(); ctx.set_line_width(6); rgba(ctx, col, a)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == 'car':
        ctx.move_to(-70, 20); ctx.line_to(-70, -5); ctx.line_to(-45, -10); ctx.line_to(-25, -40); ctx.line_to(30, -40)
        ctx.line_to(50, -10); ctx.line_to(70, -5); ctx.line_to(70, 20); ctx.close_path(); ctx.stroke()
        for wx in (-38, 38): ctx.new_path(); ctx.arc(wx, 22, 15, 0, 7); ctx.stroke()
    elif kind == 'house':
        ctx.move_to(-60, -5); ctx.line_to(0, -60); ctx.line_to(60, -5); ctx.stroke()
        ctx.rectangle(-45, -10, 90, 65); ctx.stroke(); ctx.rectangle(-12, 20, 24, 35); ctx.stroke()
    elif kind == 'book':
        for sg in (-1, 1):
            ctx.move_to(0, -45); ctx.curve_to(sg * 25, -57, sg * 52, -57, sg * 68, -45); ctx.line_to(sg * 68, 45)
            ctx.curve_to(sg * 52, 33, sg * 25, 33, 0, 45); ctx.close_path(); ctx.stroke()
    elif kind == 'phone':
        rrect(ctx, -32, -58, 64, 116, 12); ctx.stroke(); line(ctx, -8, 46, 8, 46, 5, col, a)
    elif kind == 'coin':
        ctx.restore(); coin(ctx, x, y, 55 * s, a, col); return
    elif kind == 'dumbbell':
        line(ctx, -50, 0, 50, 0, 8, col, a)
        for sx in (-1, 1):
            rrect(ctx, sx * 52 - 7, -40, 14, 80, 4); rgba(ctx, col, a); ctx.stroke(); rrect(ctx, sx * 72 - 6, -26, 12, 52, 4); ctx.stroke()
    elif kind == 'card':
        rrect(ctx, -70, -45, 140, 90, 12); ctx.stroke(); ctx.rectangle(-70, -25, 140, 18); ctx.fill()
        line(ctx, -50, 25, -10, 25, 5, col, a)
    elif kind == 'bank':
        ctx.move_to(-65, -25); ctx.line_to(0, -60); ctx.line_to(65, -25); ctx.close_path(); ctx.stroke()
        for i in range(4): line(ctx, -45 + i * 30, -15, -45 + i * 30, 35, 7, col, a)
        line(ctx, -70, 48, 70, 48, 8, col, a)
    elif kind == 'chart':
        line(ctx, -60, 50, 60, 50, 5, col, a); line(ctx, -60, 50, -60, -55, 5, col, a)
        ctx.move_to(-50, 35); ctx.line_to(-15, 5); ctx.line_to(10, 18); ctx.line_to(55, -40); ctx.stroke()
        line(ctx, 55, -40, 35, -38, 5, col, a); line(ctx, 55, -40, 52, -20, 5, col, a)
    elif kind == 'couch':
        rrect(ctx, -70, -20, 140, 50, 10); ctx.stroke(); rrect(ctx, -60, -50, 120, 32, 10); ctx.stroke()
        line(ctx, -60, 30, -60, 48, 6, col, a); line(ctx, 60, 30, 60, 48, 6, col, a)
    elif kind == 'briefcase':
        rrect(ctx, -65, -30, 130, 85, 10); ctx.stroke(); rrect(ctx, -22, -52, 44, 24, 6); ctx.stroke(); line(ctx, -65, 5, 65, 5, 4, col, a)
    elif kind == 'brain':
        for sg in (-1, 1):
            ctx.new_path(); ctx.arc(sg * 22, -12, 34, 0, 7); ctx.stroke(); ctx.new_path(); ctx.arc(sg * 26, 22, 28, 0, 7); ctx.stroke()
    elif kind == 'mirror':
        ctx.save(); ctx.scale(.75, 1); ctx.arc(0, -10, 60, 0, 7); ctx.restore(); ctx.stroke(); line(ctx, 0, 50, 0, 75, 6, col, a); line(ctx, -25, 75, 25, 75, 6, col, a)
    elif kind == 'building':
        ctx.rectangle(-45, -60, 90, 120); ctx.stroke()
        for r in range(4):
            for c in range(2): ctx.rectangle(-28 + c * 34, -48 + r * 26, 20, 14); ctx.stroke()
    elif kind == 'stock':
        ctx.restore(); icon(ctx, 'chart', x, y, s, a, col); return
    elif kind == 'bed':
        line(ctx, -70, 20, 70, 20, 7, col, a); line(ctx, -70, -20, -70, 45, 7, col, a); line(ctx, 70, 5, 70, 45, 7, col, a)
        rrect(ctx, -62, -5, 40, 20, 8); ctx.stroke()
    ctx.restore()

def max_fig(ctx, x, yg, h, pose, a=1.):
    """Recurring character Max: gold stick figure with a small crown."""
    hy = figure(ctx, x, yg, h, pose, a, GOLD)
    hx = x + math.sin(math.radians(pose['lean'])) * .30 * h
    top = hy - .30 * h - .17 * h - .085 * h * 2 - 14
    ctx.new_path(); rgba(ctx, GOLD, a)
    ctx.move_to(hx - 26, top); ctx.line_to(hx - 26, top - 26); ctx.line_to(hx - 13, top - 12); ctx.line_to(hx, top - 30)
    ctx.line_to(hx + 13, top - 12); ctx.line_to(hx + 26, top - 26); ctx.line_to(hx + 26, top); ctx.close_path(); ctx.fill()

def box(ctx, x, y, w, h, title, val, a=1., col=GOLD, size=72):
    ctx.new_path(); rrect(ctx, x - w / 2, y - h / 2, w, h, 22); rgba(ctx, col, a); ctx.set_line_width(6); ctx.stroke()
    if title: text_c(ctx, title, x, y - h / 2 + 46, 26, col, .7 * a, 'Inter SemiBold', 6)
    text_c(ctx, val, x, y + size * .4 + (12 if title else 0), size, col, a)

def actor(ctx, who, x, h, pose, t, a=1., col=WHITE):
    p = breathe(pose, t)
    if who == 'max': max_fig(ctx, x, YG, h, p, a)
    else: figure(ctx, x, YG, h, p, a, col)

# ---------- formats ----------
def money(v): return f'${v:,.0f}'
def money_k(v):
    if v >= 1e6: return f'${v / 1e6:.1f}M'
    if v >= 1e3: return f'${v / 1e3:,.0f}K'
    return f'${v:,.0f}'
def plain(v): return f'{v:,.0f}'

# ---------- builders ----------
def hero(pose=STAND, col=WHITE, who='fig', spot=False, pills=(), icons=(), h=None, x=None, to_pose=None, extra=None):
    """One figure (optionally changing pose), optional pills [(text, dx, dy, filled, col)] and icons [(kind, dx, dy, s, col)]."""
    def f(ctx, u, d, t):
        ground(ctx)
        X = CX if x is None else x; HH = h or (330 if not VERT else 360)
        if spot: spotlight(ctx, X, eo(seg(u, 0, .6)), col=col if col != WHITE else WHITE, top=CAP_Y + 60)
        p = mix(pose, to_pose, eio(seg(u, .2, min(1.2, d * .6)))) if to_pose else pose
        actor(ctx, who, X, HH, p, t, 1, col)
        for i, (txt, dx, dy, filled, c) in enumerate(pills):
            pill(ctx, txt, X + k(dx), YG + k(dy), eo(seg(u, .15 + i * .25, .45 + i * .25)), int(k(28)), filled, c)
        for i, (kind, dx, dy, s, c) in enumerate(icons):
            q = eo(seg(u, .1 + i * .2, .4 + i * .2)); icon(ctx, kind, X + k(dx), YG + k(dy) + (1 - q) * 20, s * S, q, c)
        if extra: extra(ctx, u, d, t)
    return f

def count(a, b, fmt=money, sub='', col=GOLD, icon_kind=None, who=None, pose=STAND, size=None, neg=False, fig_col=WHITE):
    """Big number counting from a to b, optional label, icon and figure."""
    def f(ctx, u, d, t):
        ground(ctx)
        v = lerp(a, b, eo(seg(u, 0, max(.6, d * .75))))
        sz = size or (150 if not VERT else 130)
        y = MID_Y - k(40)
        text_c(ctx, ('-' if neg else '') + fmt(v), CX, y, sz, col, 1)
        if sub: text_c(ctx, sub, CX, y + k(55), int(k(28)), WHITE, .6, 'Inter SemiBold', 6)
        if icon_kind: icon(ctx, icon_kind, CX + (k(-430) if not VERT else 0), (YG - k(120)) if not VERT else (YG - k(420)), 1.2 * S, 1, col)
        if who: actor(ctx, who, CX + (k(430) if not VERT else k(250)), k(220), pose, t, 1, fig_col)
    return f

def icons_row(items, cross=(), who=None, pose=STAND, stagger=.3, size=1.1, col=WHITE, label_col=None, fig_col=WHITE):
    """Row of icons with labels appearing one by one. items = [(kind, label)]; cross = indices to strike through."""
    def f(ctx, u, d, t):
        ground(ctx)
        n = len(items)
        if VERT:
            xs = [CX + (i - (n - 1) / 2) * k(300) for i in range(n)] if n <= 3 else [CX + (i % 2 - .5) * k(420) for i in range(n)]
            ys = [MID_Y - k(60)] * n if n <= 3 else [MID_Y - k(260) + (i // 2) * k(330) for i in range(n)]
        else:
            span = min(1400, 380 * n); xs = [CX + (i - (n - 1) / 2) * span / max(1, n) for i in range(n)]; ys = [MID_Y - 30] * n
        for i, ((kind, lab), x, y) in enumerate(zip(items, xs, ys)):
            t0 = i * d * stagger / max(1, n - 1) if n > 1 else 0
            q = eo(seg(u, t0, t0 + .35))
            c = (label_col or col) if not isinstance(kind, tuple) else kind[1]
            kk = kind if not isinstance(kind, tuple) else kind[0]
            icon(ctx, kk, x, y, size * S, q, c)
            text_c(ctx, lab, x, y + k(120), int(k(30)), c, .85 * q, 'Inter ExtraBold', 4)
            if i in cross and u > t0 + .4: cross_mark(ctx, x, y, k(90), seg(u, t0 + .4, t0 + .8))
        if who: actor(ctx, who, CX, k(200), pose, t, 1, fig_col)
    return f

def cross_mark(ctx, x, y, s, p): cross(ctx, x, y, s, p)

def bars(items, fmt=money_k, who=None, top_val=None, grow=True):
    """Bar comparison. items = [(label, value, col)]."""
    def f(ctx, u, d, t):
        ground(ctx); n = len(items); vmax = top_val or max(v for _, v, _ in items)
        full = YG - (CAP_Y + k(230)); p = eo(seg(u, .1, d * .8)) if grow else 1
        gap = k(420) if not VERT else k(330)
        for i, (lab, v, c) in enumerate(items):
            x = CX + (i - (n - 1) / 2) * gap; hh = max(k(10), full * v / vmax * p)
            rrect(ctx, x - k(105), YG - hh, k(210), hh, k(14)); rgba(ctx, c, .85); ctx.fill()
            text_c(ctx, fmt(v * p), x, YG - hh - k(30), int(k(56)), c, 1)
            text_c(ctx, lab, x, YG + k(52), int(k(26)), c, .8, 'Inter ExtraBold', 4)
        if who: actor(ctx, who, CX + (n / 2 + .2) * gap, k(170), STAND, t)
    return f

def growth(points, labels=None, col=GOLD, fmt=money_k, x_lab=None, until=None, who='fig', start_frac=0., second=None):
    """Growth curve through points [(x, y)] (x in years/ages). Draws up to `until` (x) over the scene; labels marks."""
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    X0, X1, YMAX = xs[0], xs[-1], max(ys) * 1.08
    gx0, gx1 = (k(260), W - k(260)) if not VERT else (k(130), W - k(110))
    gy0, gy1 = YG - k(20), CAP_Y + k(230)
    def val(x):
        for (a, va), (b, vb) in zip(points, points[1:]):
            if a <= x <= b:
                r = (x - a) / (b - a)
                return va * (vb / va) ** r if va > 0 and vb > 0 else lerp(va, vb, r)
        return ys[-1]
    def gx(x): return lerp(gx0, gx1, (x - X0) / (X1 - X0))
    def gy(v): return lerp(gy0, gy1, v / YMAX)
    def f(ctx, u, d, t):
        end = until if until is not None else X1
        startx = X0 + (end - X0) * start_frac
        cur = lerp(startx, end, eio(seg(u, .1, d * .85)))
        line(ctx, gx0, gy0, gx1 + k(30), gy0, 4, WHITE, .45); line(ctx, gx0, gy0, gx0, gy1 - k(30), 4, WHITE, .45)
        for x in (labels or xs):
            text_c(ctx, str(x), gx(x), gy0 + k(42), int(k(24)), WHITE, .5, 'Inter SemiBold', 2)
        if x_lab: text_c(ctx, x_lab, gx1 + k(40), gy0 + k(42), int(k(20)), WHITE, .4, 'Inter SemiBold', 3)
        if second:  # second curve [(x,y)], drawn fully (comparison)
            pts2, c2 = second
            ctx.new_path(); ctx.set_line_width(5); rgba(ctx, c2, .8)
            for i, (a, v) in enumerate(pts2): (ctx.move_to if i == 0 else ctx.line_to)(gx(a), gy(v))
            ctx.stroke()
        ctx.new_path(); ctx.set_line_width(7); rgba(ctx, col, 1); n = 120
        for i in range(n + 1):
            x = lerp(X0, cur, i / n); (ctx.move_to if i == 0 else ctx.line_to)(gx(x), gy(val(x)))
        ctx.stroke()
        for x in xs[1:]:
            if x <= cur + 1e-6:
                ctx.new_path(); ctx.arc(gx(x), gy(val(x)), 8, 0, 7); rgba(ctx, col, 1); ctx.fill()
                text_c(ctx, fmt(val(x)), gx(x), gy(val(x)) - k(26), int(k(24)), WHITE, .6, 'Inter SemiBold', 1)
        x, y = gx(cur), gy(val(cur))
        if who == 'max': max_fig(ctx, x, y - 4, k(110), walk_pose(t * 7, 20) if cur < end - .01 else breathe(STAND, t))
        elif who: figure(ctx, x, y - 4, k(110), walk_pose(t * 7, 20) if cur < end - .01 else breathe(STAND, t))
        glow_dot(ctx, x, y, k(90), col)
        text_c(ctx, fmt(val(cur)), CX, CAP_Y + k(150), int(k(90)), col, 1)
    return f

def versus(left, right, lpose=STAND, rpose=STAND, lcol=GOLD, rcol=WHITE, lval=None, rval=None, to_rpose=None, to_lpose=None, mid='VS', icons=None):
    """Two people side by side with labels/values. left/right = label text."""
    def f(ctx, u, d, t):
        ground(ctx)
        lx, rx = (CX - k(330), CX + k(330)) if not VERT else (CX - k(240), CX + k(240))
        lp = mix(lpose, to_lpose, eio(seg(u, .2, d * .7))) if to_lpose else lpose
        rp = mix(rpose, to_rpose, eio(seg(u, .2, d * .7))) if to_rpose else rpose
        figure(ctx, lx, YG, k(260), breathe(lp, t), 1, lcol); figure(ctx, rx, YG, k(260), breathe(rp, t + 1), 1, rcol)
        pill(ctx, left, lx, YG - k(340), eo(seg(u, .1, .4)), int(k(26)), True, lcol)
        pill(ctx, right, rx, YG - k(340), eo(seg(u, .3, .6)), int(k(26)), False, rcol)
        if lval: text_c(ctx, lval, lx, YG - k(420), int(k(60)), lcol, eo(seg(u, .4, .7)))
        if rval: text_c(ctx, rval, rx, YG - k(420), int(k(60)), rcol, eo(seg(u, .6, .9)))
        if mid: text_c(ctx, mid, CX, YG - k(140), int(k(56)), WHITE, .4 + .2 * math.sin(t * 4))
        if icons:
            for (kind, side, c) in icons:
                icon(ctx, kind, (lx if side == 'l' else rx) + k(150), YG - k(140), .8 * S, eo(seg(u, .3, .6)), c)
    return f

def statement(lines, cols=None, who=None, pose=STAND, size=None, fig_col=WHITE):
    """Words stacked big in the middle, one after another (e.g. BUY / BORROW / DIE)."""
    def f(ctx, u, d, t):
        ground(ctx); n = len(lines); sz = size or (110 if not VERT else 120)
        for i, s in enumerate(lines):
            q = eo(seg(u, i * d * .28, i * d * .28 + .3))
            c = (cols or [GOLD] * n)[i]
            text_c(ctx, s, CX, MID_Y - (n - 1) * sz * .6 + i * sz * 1.2 + sz * .35, sz, c, q)
        if who: actor(ctx, who, CX + (k(560) if not VERT else 0), k(200), pose, t, 1, fig_col)
    return f

def cal(top, big, who=None, pose=STAND, flip_to=None, cross_it=False, col=GOLD, fig_col=WHITE):
    def f(ctx, u, d, t):
        ground(ctx)
        cx = CX + (k(250) if not VERT else 0); cy = MID_Y - k(30) if not VERT else MID_Y - k(160)
        fq = seg(u, d * .3, d * .55) if flip_to else 0
        bg = flip_to if (flip_to and fq >= .5) else big
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, abs(math.cos(fq * math.pi)) if 0 < fq < 1 else 1)
        calendar(ctx, 0, 0, k(340), k(360), top, bg, 1, WHITE, col, k(130) if len(bg) < 4 else k(100)); ctx.restore()
        if cross_it and u > .4: cross(ctx, cx, cy + k(20), k(140), seg(u, .4, .8))
        if who: actor(ctx, who, CX - (k(380) if not VERT else 0), k(260), pose, t, 1, fig_col)
    return f

def scroll_phone(who='fig', label=None, fig_col=WHITE):
    def f(ctx, u, d, t):
        ground(ctx)
        px, py, pw, ph = (CX + k(260), MID_Y - k(20), k(260), k(470)) if not VERT else (CX, MID_Y - k(180), k(330), k(580))
        ctx.new_path(); rrect(ctx, px - pw / 2, py - ph / 2, pw, ph, pw * .12); rgba(ctx, WHITE, 1); ctx.set_line_width(8); ctx.stroke()
        ctx.save(); rrect(ctx, px - pw / 2 + 12, py - ph / 2 + 12, pw - 24, ph - 24, pw * .1); ctx.clip()
        off = (u * k(380)) % k(150)
        for i in range(6):
            yy = py - ph / 2 + i * k(150) - off
            rrect(ctx, px - pw / 2 + k(28), yy + k(14), pw - k(56), k(118), k(14)); rgba(ctx, WHITE, .5); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
        g = cairo.RadialGradient(px, py, 5, px, py, k(420)); g.add_color_stop_rgba(0, .7, .82, 1, .18); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.arc(px, py, k(420), 0, 7); ctx.fill()
        if who: actor(ctx, who, (CX - k(300)) if not VERT else CX - k(260), k(240), dict(PHONE_POSE), t, 1, fig_col)
        if label: pill(ctx, label, px, py + ph / 2 + k(50), 1, int(k(26)), False)
    return f

PHONE_POSE = dict(lean=10, lt1=-6, lt2=-5, rt1=6, rt2=5, la1=-10, la2=-8, ra1=30, ra2=150, head=30)

def loop(labels, who='fig', fig_col=WHITE, col=GOLD):
    def f(ctx, u, d, t):
        ground(ctx); cx, cy, r = CX, MID_Y - k(40), k(230)
        ctx.new_path(); ctx.set_line_width(5); ctx.set_dash([16, 14]); rgba(ctx, WHITE, .5); ctx.arc(cx, cy, r, 0, 7); ctx.stroke(); ctx.set_dash([])
        n = len(labels)
        for i, lab in enumerate(labels):
            an = -math.pi / 2 + i * 2 * math.pi / n; pill(ctx, lab, cx + math.cos(an) * r, cy + math.sin(an) * r, 1, int(k(26)), i % 2 == 0, col)
        an = t * 2; coin(ctx, cx + math.cos(an) * r, cy + math.sin(an) * r, k(24))
        if who: actor(ctx, who, CX + (k(520) if not VERT else 0), k(200) if not VERT else k(160), STAND, t, 1, fig_col)
    return f

def stairs_cta(who='fig', col=GOLD):
    def f(ctx, u, d, t):
        n = 9; sw, sh = (k(90), k(50)) if not VERT else (k(80), k(70))
        x0 = CX - n * sw / 2
        for i in range(n):
            xa = x0 + i * sw; ya = YG - i * sh
            line(ctx, xa, ya, xa + sw, ya, 6, WHITE, .8); line(ctx, xa + sw, ya, xa + sw, ya - sh, 6, WHITE, .8)
        p = eio(seg(u, .1, d)); step = p * (n - .5); i = int(step); fr = step - i
        fx = x0 + sw * .4 + step * sw; fy = YG - i * sh - (sh * eo((fr - .5) * 2) if fr > .5 else 0)
        if who == 'max': max_fig(ctx, fx, fy, k(130), walk_pose(t * 8, 24))
        else: figure(ctx, fx, fy, k(130), walk_pose(t * 8, 24))
        sx, sy = x0 + n * sw + k(30), YG - n * sh - k(80)
        star(ctx, sx, sy, k(55) * (1 + .08 * math.sin(t * 5)), 1, col); glow_dot(ctx, sx, sy, k(360), col)
    return f

def end_card(top, bottom, who='fig', fig_col=WHITE, button=False):
    def f(ctx, u, d, t):
        fa = eo(u / .3)
        if button:
            q = 1 + .06 * math.sin(u * 6)
            ctx.save(); ctx.translate(CX, MID_Y - k(160)); ctx.scale(q, q); pill(ctx, top, 0, 0, fa, int(k(52)), True, GOLD); ctx.restore()
            text_c(ctx, bottom, CX, MID_Y - k(50), int(k(34)), WHITE, .7 * fa, 'Inter SemiBold', 6)
        else:
            text_c(ctx, top, CX, MID_Y - k(130), int(k(70)), WHITE, fa); text_c(ctx, bottom, CX, MID_Y - k(45), int(k(70)), GOLD, fa)
        ground(ctx, fa)
        pose = ARMSUP if (u % 1.2) < .6 else STAND
        if who == 'max': max_fig(ctx, CX, YG, k(260), pose, fa)
        else: figure(ctx, CX, YG, k(200), pose, fa, fig_col)
    return f

def combo(*fs):
    """Draw several builders on top of each other (they each draw the ground; that's fine)."""
    def f(ctx, u, d, t):
        for g in fs: g(ctx, u, d, t)
    return f

def boxed(title, val, col=GOLD, pose=STAND, who='max', extra=None):
    """Value box above a (smaller) figure; annotations go at y=BOX_NOTE_Y, between box and head."""
    def f(ctx, u, d, t):
        ground(ctx); box(ctx, CX, BOX_Y, k(620), k(240), title, val, eo(seg(u, 0, .4)), col)
        actor(ctx, who, CX, k(220) if VERT else k(200), pose, t)
        if extra: extra(ctx, u, d, t)
    return f
BOX_Y = MID_Y - k(190) if VERT else MID_Y - k(160)
BOX_NOTE_Y = MID_Y + k(10) if VERT else MID_Y + k(30)
