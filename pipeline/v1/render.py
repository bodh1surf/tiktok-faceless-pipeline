"""Faceless motivational TikTok renderer.
Glowing white line-art on black, stick figures, bold captions w/ accent word.
Usage: python3 render.py  (reads script.json + timing.json + voice.wav -> out.mp4)
"""
import json, math, random, subprocess, sys
import numpy as np, cairo
from PIL import Image, ImageFilter
from multiprocessing import Pool

W, H, FPS = 1080, 1920, 30
WHITE = (1, 1, 1); GOLD = (1.0, 0.74, 0.25); RED = (0.93, 0.22, 0.2); GREY = (0.42, 0.42, 0.42)
YG = 1330          # ground line
CAP_Y = 560        # caption baseline area
END_HOLD = 2.6

S = json.load(open('script.json')); T = json.load(open('timing.json'))
SCENES = []
for l, t in zip(S['lines'], T):
    SCENES.append(dict(name=l['scene'], cap=l['cap'], a=t['start'], b=t['next'], vend=t['end'],
                       label=l.get('label')))
TOTAL = SCENES[-1]['b'] + END_HOLD
SCENES.append(dict(name='end', cap='', a=SCENES[-1]['b'], b=TOTAL, vend=TOTAL, label=None))

# ---------- helpers ----------
def cl(x, a=0., b=1.): return max(a, min(b, x))
def seg(u, a, b): return cl((u - a) / (b - a)) if b > a else float(u >= a)
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return 3 * x * x - 2 * x * x * x
def lerp(a, b, t): return a + (b - a) * t
def rgba(ctx, c, a=1.): ctx.set_source_rgba(c[0], c[1], c[2], a)

def font(ctx, size, w='Inter ExtraBold'):
    ctx.select_font_face(w, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)

def text_c(ctx, s, x, y, size, col=WHITE, a=1., w='Inter ExtraBold', spacing=0):
    font(ctx, size, w)
    if spacing:
        widths = [ctx.text_extents(ch).x_advance + spacing for ch in s]; tw = sum(widths) - spacing
        cx = x - tw / 2
        for ch, wd in zip(s, widths):
            ctx.move_to(cx, y); rgba(ctx, col, a); ctx.show_text(ch); cx += wd
        return tw
    e = ctx.text_extents(s); ctx.move_to(x - e.x_advance / 2, y); rgba(ctx, col, a); ctx.show_text(s)
    return e.x_advance

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def pill(ctx, s, x, y, a=1., size=30, filled=True, col=WHITE):
    font(ctx, size); e = ctx.text_extents(s); pw, ph = e.x_advance + size * 1.3, size * 1.75
    rrect(ctx, x - pw / 2, y - ph / 2, pw, ph, ph / 2)
    if filled:
        rgba(ctx, col, a); ctx.fill(); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.set_source_rgba(.05, .05, .05, a); ctx.show_text(s)
    else:
        rgba(ctx, col, a); ctx.set_line_width(4); ctx.stroke(); ctx.move_to(x - e.x_advance / 2, y + size * 0.36); ctx.show_text(s)

def line(ctx, x1, y1, x2, y2, w=8, col=WHITE, a=1.):
    ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, col, a)
    ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke()

def ground(ctx, a=1., dashed=False):
    ctx.save(); ctx.set_line_width(3); rgba(ctx, WHITE, 0.35 * a)
    if dashed: ctx.set_dash([14, 12])
    ctx.move_to(60, YG); ctx.line_to(W - 60, YG); ctx.stroke(); ctx.restore()
    # soft spotlight ellipse
    g = cairo.RadialGradient(540, YG, 10, 540, YG, 420); g.add_color_stop_rgba(0, 1, 1, 1, .10 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.save(); ctx.translate(540, YG); ctx.scale(1, .18); ctx.translate(-540, -YG); ctx.arc(540, YG, 420, 0, 2 * math.pi); ctx.set_source(g); ctx.fill(); ctx.restore()

def spotlight(ctx, x, a=1., top=150, col=WHITE):
    g = cairo.LinearGradient(0, top, 0, YG); g.add_color_stop_rgba(0, *col, 0.0); g.add_color_stop_rgba(1, *col, 0.13 * a)
    ctx.move_to(x - 40, top); ctx.line_to(x + 40, top); ctx.line_to(x + 230, YG); ctx.line_to(x - 230, YG); ctx.close_path()
    ctx.set_source(g); ctx.fill()

# ---------- stick figure ----------
STAND = dict(lean=0, lt1=-7, lt2=-5, rt1=7, rt2=5, la1=-14, la2=-10, ra1=14, ra2=10, head=0)
SLUMP = dict(lean=16, lt1=-5, lt2=-4, rt1=6, rt2=5, la1=10, la2=8, ra1=20, ra2=14, head=22)
PHONE = dict(lean=8, lt1=-6, lt2=-5, rt1=6, rt2=5, la1=-10, la2=-8, ra1=30, ra2=150, head=28)
SIT = dict(lean=10, lt1=88, lt2=4, rt1=95, rt2=10, la1=25, la2=70, ra1=35, ra2=110, head=26, hip=None)
ARMSUP = dict(lean=0, lt1=-12, lt2=-10, rt1=12, rt2=10, la1=-150, la2=-165, ra1=150, ra2=165, head=-10)
REACH = dict(lean=-4, lt1=-7, lt2=-5, rt1=7, rt2=5, la1=-14, la2=-10, ra1=80, ra2=90, head=0)

def walk_pose(ph, amp=26):
    s = math.sin(ph); c2 = math.sin(ph + math.pi)
    return dict(lean=4, lt1=amp * s, lt2=amp * s - max(0, -s) * 22, rt1=amp * c2, rt2=amp * c2 - max(0, -c2) * 22,
                la1=-amp * .8 * s, la2=-amp * .8 * s + 15, ra1=-amp * .8 * c2, ra2=-amp * .8 * c2 + 15, head=0)

def mix(p, q, t):
    return {k: lerp(p.get(k, 0) or 0, q.get(k, 0) or 0, t) for k in set(p) | set(q) if k != 'hip'}

def vec(a, l): r = math.radians(a); return math.sin(r) * l, math.cos(r) * l

def figure(ctx, x, yg, h, pose, a=1., col=WHITE, rot=0, dashed=False, lw=None, hip_y=None):
    thigh, shin, torso, upa, fore, hr = .24 * h, .23 * h, .30 * h, .17 * h, .16 * h, .085 * h
    lw = lw or max(4, h * .026)
    feet = []
    for s in ('l', 'r'):
        t1 = vec(pose[s + 't1'], thigh); t2 = vec(pose[s + 't2'], shin)
        feet.append((t1, (t1[0] + t2[0], t1[1] + t2[1])))
    hy = hip_y if hip_y is not None else yg - max(f[1][1] for f in feet)
    ctx.save(); ctx.translate(x, hy); ctx.rotate(math.radians(rot))
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); rgba(ctx, col, a)
    if dashed: ctx.set_dash([lw * 2.2, lw * 1.6])
    for (k, f) in feet:
        ctx.move_to(0, 0); ctx.line_to(*k); ctx.line_to(*f); ctx.stroke()
    lx, ly = vec(180 - pose['lean'], torso); lx = -lx  # torso up, lean forward(+x)
    sx, sy = math.sin(math.radians(pose['lean'])) * torso, -math.cos(math.radians(pose['lean'])) * torso
    ctx.move_to(0, 0); ctx.line_to(sx, sy); ctx.stroke()
    for s in ('l', 'r'):
        u = vec(pose[s + 'a1'], upa); f = vec(pose[s + 'a2'], fore)
        ctx.move_to(sx, sy + 6); ctx.line_to(sx + u[0], sy + 6 + u[1]); ctx.line_to(sx + u[0] + f[0], sy + 6 + u[1] + f[1]); ctx.stroke()
    ha = math.radians(pose['lean'] * .6 + pose.get('head', 0) * .5)
    hx, hyy = sx + math.sin(ha) * (hr + lw * 1.2), sy - math.cos(ha) * (hr + lw * 1.2)
    ctx.arc(hx, hyy, hr, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()
    return hy

def person_icon(ctx, x, yg, s, col=GREY, a=1.):
    rgba(ctx, col, a)
    ctx.arc(x, yg - s * 1.55, s * .32, 0, 2 * math.pi); ctx.fill()
    rrect(ctx, x - s * .45, yg - s * 1.12, s * .9, s * 1.12, s * .3); ctx.fill()

def phone(ctx, cx, cy, w, h, a=1., screen=0.0, col=WHITE, lw=7):
    ctx.set_line_width(lw); rrect(ctx, cx - w / 2, cy - h / 2, w, h, w * .14); rgba(ctx, col, a); ctx.stroke()
    if screen > 0:
        rrect(ctx, cx - w / 2 + lw * 1.6, cy - h / 2 + lw * 1.6, w - lw * 3.2, h - lw * 3.2, w * .1)
        ctx.set_source_rgba(.75, .85, 1, .55 * screen * a); ctx.fill()

def arrow(ctx, x1, y1, x2, y2, p, a=1., col=WHITE, w=6):
    p = cl(p)
    if p <= 0: return
    ex, ey = lerp(x1, x2, p), lerp(y1, y2, p); sx, sy = lerp(x1, x2, max(0, p - .35)), lerp(y1, y2, max(0, p - .35))
    line(ctx, sx, sy, ex, ey, w, col, a)
    ang = math.atan2(ey - y1, ex - x1)
    for d in (2.6, -2.6):
        line(ctx, ex, ey, ex + math.cos(ang + d) * 26, ey + math.sin(ang + d) * 26, w, col, a)

def counter_text(ctx, s, x, y, size, col=WHITE, a=1.):
    return text_c(ctx, s, x, y, size, col, a)

# ---------- scenes: f(ctx, u, d, sc) ; u=local time, d=scene duration ----------
def sc_bed(ctx, u, d):
    fa = eo(u / .3)
    # bed
    line(ctx, 250, 1230, 830, 1230, 8, WHITE, fa); line(ctx, 250, 1150, 250, 1330, 8, WHITE, fa); line(ctx, 830, 1200, 830, 1330, 8, WHITE, fa)
    rrect(ctx, 270, 1165, 120, 50, 20); rgba(ctx, WHITE, fa); ctx.set_line_width(6); ctx.stroke()
    figure(ctx, 470, 0, 320, mix(STAND, dict(STAND, la1=150, la2=175, ra1=-30, ra2=-80), 1), fa, rot=90, hip_y=1195)
    # phone glow above face
    ph = .6 + .4 * math.sin(u * 9)
    phone(ctx, 380, 1090, 50, 86, fa, screen=ph, lw=5)
    g = cairo.RadialGradient(380, 1100, 5, 380, 1100, 260); g.add_color_stop_rgba(0, .7, .82, 1, .25 * ph * fa); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.arc(380, 1100, 260, 0, 7); ctx.fill()
    # window + moon
    ctx.set_line_width(5); rgba(ctx, WHITE, .5 * fa); ctx.rectangle(640, 820, 200, 220); ctx.stroke(); line(ctx, 740, 820, 740, 1040, 4, WHITE, .5 * fa); line(ctx, 640, 930, 840, 930, 4, WHITE, .5 * fa)
    ctx.arc(790, 870, 26, 0, 7); rgba(ctx, WHITE, .8 * fa); ctx.fill()
    text_c(ctx, '3:12 AM', 540, 1440, 34, WHITE, .55 * fa, 'Inter SemiBold', 4)

def sc_arrows(ctx, u, d):
    ground(ctx); figure(ctx, 540, YG, 330, mix(STAND, SLUMP, eio(u / d)))
    rnd = random.Random(3)
    labels = ['NEW', '+99', 'LIKE', 'LIVE', 'SALE', '1 MSG', 'TREND', 'PING']
    for i in range(10):
        ang = rnd.uniform(0, 2 * math.pi); r = 560
        sx, sy = 540 + math.cos(ang) * r, 1150 + math.sin(ang) * r * .9
        t0 = i * .22
        p = eo((u - t0) / .55)
        tx, ty = 540 + math.cos(ang) * 120, 1150 + math.sin(ang) * 130
        arrow(ctx, sx, sy, tx, ty, p, .9)
        if i < len(labels) and u > t0 + .1:
            pill(ctx, labels[i], lerp(sx, tx, .25), lerp(sy, ty, .25) - 40, .85 * eo((u - t0 - .1) / .3), 22, filled=(i % 2 == 0))

def sc_phone_army(ctx, u, d, scroll=False):
    fa = eo(u / .3)
    cols, rows = 8, 6; n = cols * rows
    for i in range(n):
        r, c = divmod(i, cols); x = 225 + c * 90; y = 1000 + r * 95 - 180
        if c in (3, 4): continue
        p = eo((u - i * .035) / .3)
        if p > 0: person_icon(ctx, x, y + (1 - p) * 30, 34, GREY, .55 * p)
    shown = min(n, int(u / .035)); cnt = int(lerp(0, 4800, eo(u / (d * .8))))
    pill(ctx, f'{cnt:,} ENGINEERS', 540, 1400, fa, 34, False)
    phone(ctx, 540, 940, 230, 430, fa, screen=.15, lw=8)
    ctx.save(); rrect(ctx, 540 - 100, 940 - 200, 200, 400, 20); ctx.clip()
    off = (u * 220) % 120 if scroll else 0
    for k in range(6):
        yy = 740 + k * 120 - off
        rrect(ctx, 455, yy + 10, 170, 95, 12); rgba(ctx, WHITE, .5 * fa); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def sc_phone_army2(ctx, u, d):
    ground(ctx)
    fa = eo(u / .3)
    phone(ctx, 540, 890, 260, 440, fa, screen=.12, lw=9)
    ctx.save(); rrect(ctx, 424, 684, 232, 412, 24); ctx.clip()
    off = (u * 520) % 150
    for k in range(6):
        yy = 625 + k * 150 - off
        rrect(ctx, 440, yy + 12, 200, 120, 14); rgba(ctx, WHITE, .55 * fa); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(468, yy + 45, 13, 0, 7); ctx.fill()
    ctx.restore()
    # thumb/swipe arrow
    arrow(ctx, 760, 1000, 760, 760, (u * 1.6) % 1, .7, WHITE, 6)
    figure(ctx, 540, YG, 200, PHONE, fa)
    text_c(ctx, 'INFINITE SCROLL', 540, 1420, 28, WHITE, .5 * fa, 'Inter SemiBold', 5)

def sc_phone_army3(ctx, u, d):
    fa = eo(u / .3)
    rrect(ctx, 290, 820, 500, 240, 26); rgba(ctx, WHITE, fa); ctx.set_line_width(7); ctx.stroke()
    line(ctx, 540, 850, 540, 1030, 4, WHITE, .4 * fa)
    them = int(lerp(0, 99, eo(u / (d * .7))))
    text_c(ctx, 'THEM', 415, 880, 28, WHITE, .6 * fa, 'Inter SemiBold', 4); text_c(ctx, 'YOU', 665, 880, 28, WHITE, .6 * fa, 'Inter SemiBold', 4)
    text_c(ctx, str(them), 415, 1010, 120, RED, fa); text_c(ctx, '0', 665, 1010, 120, WHITE, fa)
    ground(ctx); figure(ctx, 540, YG, 170, SLUMP, fa)

def sc_counter(ctx, u, d):
    fa = eo(u / .3); p = eo(u / (d * .8)); mins = int(p * 240)
    text_c(ctx, f'{mins // 60}H {mins % 60:02d}M', 540, 1040, 170, GOLD, fa)
    text_c(ctx, 'DAILY SCREEN TIME', 540, 1120, 30, WHITE, .6 * fa, 'Inter SemiBold', 6)
    # progress bar
    rrect(ctx, 240, 1180, 600, 22, 11); rgba(ctx, WHITE, .3 * fa); ctx.fill()
    rrect(ctx, 240, 1180, max(22, 600 * p), 22, 11); rgba(ctx, GOLD, fa); ctx.fill()
    ground(ctx); figure(ctx, 540, YG, 150, PHONE, fa)

GRID_C, GRID_R, CELL = 15, 25, 44
def grid_xy(i):
    r, c = divmod(i, GRID_C); return 540 - GRID_C * CELL / 2 + c * CELL, 760 + r * CELL * .82
def gone_set():
    rnd = random.Random(9); return set(rnd.sample(range(365), 60))
GONE = gone_set()

def sc_grid(ctx, u, d, falling=0.0, fade=1.0):
    fa = eo(u / .25) if falling == 0 else 1
    order = sorted(GONE)
    lit = len(order) if falling else int(60 * eo(u / (d * .75)))
    litset = set(order[:lit])
    for i in range(365):
        x, y = grid_xy(i); s = CELL * .62
        if i in litset:
            if falling:
                rnd = random.Random(i); t = max(0, falling - rnd.uniform(0, .5))
                dy = 900 * t * t; rot = rnd.uniform(-3, 3) * t; aa = cl(1 - t * 1.1)
                ctx.save(); ctx.translate(x + s / 2, y + s / 2 + dy); ctx.rotate(rot); rrect(ctx, -s / 2, -s / 2, s, s, 6); rgba(ctx, GOLD, aa); ctx.fill(); ctx.restore()
            else:
                rrect(ctx, x, y, s, s, 6); rgba(ctx, GOLD, fa); ctx.fill()
        else:
            rrect(ctx, x, y, s, s, 6); rgba(ctx, WHITE, .22 * fa * fade); ctx.set_line_width(3); ctx.stroke()
    text_c(ctx, '1 YEAR = 365 DAYS', 540, 1760, 28, WHITE, .5 * fa * fade, 'Inter SemiBold', 5)

def sc_grid_gone(ctx, u, d): sc_grid(ctx, u, d, falling=max(.001, u / 1.1))

def sc_grid_gone2(ctx, u, d):
    fa = eo(u / .3)
    # receipt
    ctx.set_line_width(6); rgba(ctx, WHITE, fa)
    ctx.move_to(340, 760); ctx.line_to(740, 760); ctx.line_to(740, 1260)
    for k in range(10): ctx.line_to(740 - k * 40 - 20, 1240 if k % 2 == 0 else 1260)
    ctx.line_to(340, 1260); ctx.close_path(); ctx.stroke()
    text_c(ctx, 'TIME SPENT', 540, 830, 30, WHITE, .8 * fa, 'Inter SemiBold', 4)
    for k, (a_, b_) in enumerate([('SCROLLING', '1,460H'), ('REFUND', '0H'), ('RETURNS', 'NONE')]):
        font(ctx, 30, 'Inter SemiBold'); rgba(ctx, WHITE, .7 * fa)
        ctx.move_to(380, 920 + k * 70); ctx.show_text(a_); e = ctx.text_extents(b_); ctx.move_to(700 - e.x_advance, 920 + k * 70); ctx.show_text(b_)
    line(ctx, 380, 1130, 700, 1130, 3, WHITE, .4 * fa)
    # stamp
    sp = eo((u - .5) / .25)
    if sp > 0:
        sc = lerp(1.6, 1, sp)
        ctx.save(); ctx.translate(560, 1080); ctx.rotate(-.25); ctx.scale(sc, sc)
        rrect(ctx, -210, -70, 420, 140, 16); rgba(ctx, RED, sp); ctx.set_line_width(9); ctx.stroke()
        font(ctx, 78); e = ctx.text_extents('DENIED'); ctx.move_to(-e.x_advance / 2, 28); ctx.show_text('DENIED'); ctx.restore()

def sc_stand(ctx, u, d):
    ground(ctx); p = eio(seg(u, .4, 1.6))
    pose = mix(SLUMP, STAND, p)
    hy = figure(ctx, 540, YG, 330, pose)
    # glowing hourglass "1H" floats to him
    q = eo(seg(u, 1.4, 3.0))
    hx, hyy = lerp(820, 640, q), lerp(820, 1000, q)
    ctx.save(); ctx.translate(hx, hyy); s = 1.0
    rgba(ctx, GOLD, 1); ctx.set_line_width(6)
    ctx.move_to(-40, -60); ctx.line_to(40, -60); ctx.line_to(-40, 60); ctx.line_to(40, 60); ctx.close_path(); ctx.stroke()
    ctx.restore(); pill(ctx, '1 HOUR', hx, hyy - 110, eo(seg(u, 1.4, 1.8)), 26, True, GOLD)
    spotlight(ctx, 540, eo(seg(u, .3, 1.2)))

def sc_hours(ctx, u, d):
    ground(ctx); fa = eo(u / .3); p = eo(u / (d * .8))
    n = int(p * 365)
    text_c(ctx, f'{n}', 540, 980, 240, GOLD, fa)
    text_c(ctx, 'HOURS / YEAR', 540, 1060, 32, WHITE, .65 * fa, 'Inter SemiBold', 6)
    blocks = int(p * 14)
    for k in range(blocks):
        rrect(ctx, 720, YG - 26 - k * 26, 90, 22, 5); rgba(ctx, GOLD, .9); ctx.fill()
    figure(ctx, 400, YG, 260, STAND, fa)

def sc_skills(ctx, u, d):
    ground(ctx); fa = eo(u / .3)
    xs = [270, 540, 810]; lab = ['SKILL', 'BODY', 'BUSINESS']; times = [0, d * .3, d * .62]
    for k, x in enumerate(xs):
        on = eo(seg(u, times[k], times[k] + .35)); col = GOLD if on > .5 else WHITE; a = lerp(.3, 1, on)
        ctx.save(); ctx.translate(x, 960); ctx.set_line_width(7); rgba(ctx, col, a)
        if k == 0:   # book
            ctx.move_to(0, -60); ctx.curve_to(-30, -75, -70, -75, -90, -60); ctx.line_to(-90, 60); ctx.curve_to(-70, 45, -30, 45, 0, 60); ctx.close_path(); ctx.stroke()
            ctx.move_to(0, -60); ctx.curve_to(30, -75, 70, -75, 90, -60); ctx.line_to(90, 60); ctx.curve_to(70, 45, 30, 45, 0, 60); ctx.close_path(); ctx.stroke()
        elif k == 1:  # dumbbell
            line(ctx, -60, 0, 60, 0, 9, col, a)
            for sx in (-1, 1):
                rrect(ctx, sx * 60 - 16 if sx > 0 else -76, -50, 16, 100, 5); ctx.stroke(); rrect(ctx, sx * 84 - 12 if sx > 0 else -96, -34, 12, 68, 4); ctx.stroke()
        else:  # $ coin
            ctx.arc(0, 0, 75, 0, 7); ctx.stroke(); text_c(ctx, '$', 0, 34, 96, col, a)
        ctx.restore()
        text_c(ctx, lab[k], x, 1100, 30, col, a, 'Inter ExtraBold', 4)
        if on > 0: line(ctx, x, 1130, x, lerp(1130, 1200, on), 3, col, .4 * on)
    # figure walks under them
    fx = lerp(180, 900, eio(u / d))
    figure(ctx, fx, YG, 160, walk_pose(u * 7))

def sc_curve(ctx, u, d):
    fa = eo(u / .3); p = eio(seg(u, .2, d * .85))
    ox, oy, gw, gh = 170, 1350, 760, 650
    line(ctx, ox, oy, ox + gw, oy, 4, WHITE, .5 * fa); line(ctx, ox, oy, ox, oy - gh, 4, WHITE, .5 * fa)
    text_c(ctx, 'DAY 1', ox + 40, oy + 50, 24, WHITE, .5 * fa, 'Inter SemiBold', 3); text_c(ctx, 'DAY 365', ox + gw - 60, oy + 50, 24, WHITE, .5 * fa, 'Inter SemiBold', 3)
    def cy(x): return oy - gh * (math.exp(4 * x) - 1) / (math.exp(4) - 1)
    ctx.set_line_width(8); rgba(ctx, GOLD, fa); n = 80
    ctx.move_to(ox, oy)
    for i in range(1, int(n * p) + 1): x = i / n; ctx.line_to(ox + gw * x, cy(x))
    ctx.stroke()
    # flat line for "most people"
    line(ctx, ox, oy - 20, ox + gw * p, oy - 20 - 30 * p, 4, WHITE, .35 * fa)
    ex, ey = ox + gw * p, cy(p)
    figure(ctx, ex, ey - 4, 90, walk_pose(u * 8, 20), fa)
    if p > .9:
        q = eo((p - .9) / .1); pill(ctx, 'NEW YOU', ex - 40, ey - 150, q, 26, True, GOLD)

def sc_crowd(ctx, u, d, tomorrow=False):
    ground(ctx); fa = eo(u / .3)
    n = 9
    for k in range(n):
        x = 140 + k * 100; p = eo((u - k * .06) / .3)
        person_icon(ctx, x, YG, 46, GREY, .8 * p)
        ph = .5 + .5 * math.sin(u * 6 + k)
        rrect(ctx, x + 6, YG - 70, 18, 30, 4); ctx.set_source_rgba(.7, .85, 1, .6 * ph * p); ctx.fill()
    if not tomorrow:
        pill(ctx, 'MOST PEOPLE', 540, 1440, fa, 28, False)
    else:
        # calendar flipping, always one day ahead
        cx, cyy = 540, 960; flips = u * 2.2; k = int(flips); f = flips - k
        rrect(ctx, cx - 140, cyy - 150, 280, 300, 22); rgba(ctx, WHITE, fa); ctx.set_line_width(7); ctx.stroke()
        rrect(ctx, cx - 140, cyy - 150, 280, 70, 22); rgba(ctx, WHITE, fa); ctx.fill()
        font(ctx, 30); e = ctx.text_extents('TOMORROW'); ctx.move_to(cx - e.x_advance / 2, cyy - 103); ctx.set_source_rgba(.05, .05, .05, 1); ctx.show_text('TOMORROW')
        day = 2 + k
        ctx.save(); ctx.translate(cx, cyy + 40); ctx.scale(1, abs(math.cos(f * math.pi)) if f > .7 else 1)
        text_c(ctx, str(day + (1 if f > .85 else 0)), 0, 50, 140, GOLD, fa); ctx.restore()
        for ring in (-70, 70): line(ctx, cx + ring, cyy - 175, cx + ring, cyy - 130, 8, WHITE, fa)

def sc_crowd2(ctx, u, d): sc_crowd(ctx, u, d, tomorrow=True)

def sc_loop(ctx, u, d):
    fa = eo(u / .3); cx, cy, r = 540, 1010, 300; ang = u * 2.2
    line(ctx, cx, cy, cx - 200, YG + 10, 6, WHITE, .5 * fa); line(ctx, cx, cy, cx + 200, YG + 10, 6, WHITE, .5 * fa)
    ctx.set_line_width(7); rgba(ctx, WHITE, fa); ctx.arc(cx, cy, r, 0, 7); ctx.stroke()
    ctx.set_line_width(3); rgba(ctx, WHITE, .4 * fa); ctx.arc(cx, cy, r - 24, 0, 7); ctx.stroke()
    for k in range(10):
        a_ = ang + k * math.pi / 5
        line(ctx, cx + math.cos(a_) * 30, cy + math.sin(a_) * 30, cx + math.cos(a_) * (r - 24), cy + math.sin(a_) * (r - 24), 3, WHITE, .35 * fa)
    ctx.arc(cx, cy, 22, 0, 7); rgba(ctx, WHITE, fa); ctx.fill()
    figure(ctx, cx, cy + r - 26, 190, walk_pose(u * 11, 30), fa)
    pill(ctx, 'SAME PLACE', cx, YG + 80, fa, 28, False)
    km = u * 0.8
    text_c(ctx, f'DISTANCE: 0 KM', cx, cy - r - 50, 26, WHITE, .55 * fa, 'Inter SemiBold', 4)

def sc_phone_down(ctx, u, d):
    ground(ctx); p = eo(seg(u, .3, .9))
    pose = mix(PHONE, STAND, p); figure(ctx, 500, YG, 330, pose)
    # phone falls
    fx = lerp(585, 640, p); fy = lerp(1035, YG - 22, p * p)
    rot = lerp(0, 1.4, p)
    ctx.save(); ctx.translate(fx, fy); ctx.rotate(rot); phone(ctx, 0, 0, 44, 76, 1, screen=cl(1 - seg(u, .9, 1.4)), lw=5); ctx.restore()
    if u > .9:
        q = eo(seg(u, .9, 1.2))
        for k in range(6):
            a_ = k * 1.05 + .3; line(ctx, fx + math.cos(a_) * 40, fy + math.sin(a_) * 20, fx + math.cos(a_) * (40 + 50 * q), fy + math.sin(a_) * (20 + 25 * q), 4, WHITE, .6 * (1 - q))
    spotlight(ctx, 500, eo(seg(u, 1.0, 1.8)))

def sc_future(ctx, u, d, reach=False):
    ground(ctx, dashed=True); fa = eo(u / .4)
    figure(ctx, 330, YG, 230, STAND)
    big = mix(STAND, REACH, eio(seg(u, .2, 1.0))) if reach else STAND
    big = dict(big); big['ra1'], big['ra2'] = -big['ra1'], -big['ra2']  # face left
    for k in range(3):
        figure(ctx, 760 + k * 0, YG, 420, big, .18 * fa / (k + 1), GOLD, lw=14 + k * 10)
    figure(ctx, 760, YG, 420, big, fa, GOLD, dashed=True)
    spotlight(ctx, 760, fa, col=GOLD)
    pill(ctx, 'FUTURE YOU', 760, 820, eo(seg(u, .3, .7)), 26, True, GOLD)
    pill(ctx, 'YOU', 330, 1030, eo(seg(u, .1, .5)), 22, False)
    if reach:
        for k in range(5):
            q = eo(seg(u, .4 + k * .12, .7 + k * .12))
            x0 = 410 + k * 60; y0 = YG - k * 34
            line(ctx, x0, y0, x0 + 60 * q, y0, 5, GOLD, q); line(ctx, x0 + 60, y0, x0 + 60, y0 - 34 * q, 5, GOLD, q * .8)

def sc_future2(ctx, u, d): sc_future(ctx, u, d, reach=True)

def sc_cta(ctx, u, d):
    fa = eo(u / .3)
    for k in range(9):
        x0 = 180 + k * 80; y0 = YG - k * 60
        line(ctx, x0, y0, x0 + 80, y0, 6, WHITE, .8); line(ctx, x0 + 80, y0, x0 + 80, y0 - 60, 6, WHITE, .8)
    p = eio(seg(u, .2, d)); step = p * 7.5; k = int(step); f = step - k
    fx = 220 + step * 80; fy = YG - k * 60 - (60 * eo(f) if f > .5 else 0)
    figure(ctx, fx, fy, 130, walk_pose(u * 8, 24))
    sx, sy = 920, YG - 600; pulse = 1 + .08 * math.sin(u * 5)
    ctx.save(); ctx.translate(sx, sy); ctx.scale(pulse, pulse); rgba(ctx, GOLD, 1)
    for i in range(10):
        r = 70 if i % 2 == 0 else 30; a_ = -math.pi / 2 + i * math.pi / 5
        (ctx.move_to if i == 0 else ctx.line_to)(math.cos(a_) * r, math.sin(a_) * r)
    ctx.close_path(); ctx.fill(); ctx.restore()
    g = cairo.RadialGradient(sx, sy, 10, sx, sy, 380); g.add_color_stop_rgba(0, *GOLD, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.arc(sx, sy, 380, 0, 7); ctx.fill()

def sc_end(ctx, u, d):
    fa = eo(u / .4)
    text_c(ctx, 'FOLLOW FOR', 540, 900, 64, WHITE, fa)
    text_c(ctx, 'DAILY REMINDERS', 540, 985, 64, GOLD, fa)
    figure(ctx, 540, 1300, 200, ARMSUP if (u % 1.2) < .6 else STAND, fa)
    ground(ctx, fa)

FN = {k[3:]: v for k, v in globals().items() if k.startswith('sc_')}

# ---------- captions ----------
def caption(ctx, sc, u, t):
    cap = sc['cap']
    if not cap: return
    words = cap.split(' ')
    toks = []
    for w in words:
        acc = w.startswith('*') or w.endswith('*') or (toks and toks[-1][1] and not toks[-1][0].endswith('*'))
        toks.append((w, acc))
    # resolve *...* spans
    out, on = [], False
    for w in words:
        st = w.startswith('*'); en = w.endswith('*') and len(w) > 1
        if st: on = True
        out.append((w.strip('*'), on))
        if en: on = False
    size = 92; font(ctx, size)
    sp = ctx.text_extents(' ').x_advance
    lines, cur, cw = [], [], 0
    for w, a in out:
        ww = ctx.text_extents(w).x_advance
        if cur and cw + sp + ww > 940: lines.append((cur, cw)); cur, cw = [], 0
        cur.append((w, a, ww)); cw += (sp if cw else 0) + ww
    lines.append((cur, cw))
    vdur = max(.4, (sc['vend'] - sc['a']) * .85)
    n = len(out); idx = 0
    y0 = CAP_Y - (len(lines) - 1) * size * .55
    for li, (ln, lw) in enumerate(lines):
        x = 540 - lw / 2; y = y0 + li * size * 1.1
        for w, a, ww in ln:
            tw = idx / max(1, n) * vdur
            p = eo((u - tw) / .14)
            if p > 0:
                sc_ = lerp(.82, 1, p)
                ctx.save(); ctx.translate(x + ww / 2, y - size * .35); ctx.scale(sc_, sc_)
                font(ctx, size); ctx.move_to(-ww / 2, size * .35); rgba(ctx, GOLD if a else WHITE, p); ctx.show_text(w); ctx.restore()
            x += ww + sp; idx += 1

# ---------- background + compositing ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.exp(-(((xx - 540) / 700) ** 2 + ((yy - 1000) / 1050) ** 2))
BG = (np.float32(10) + 16 * VIG)[..., None].repeat(3, 2)
RND = np.random.RandomState(1); DUST = RND.rand(90, 4)

def frame(i):
    t = i / FPS
    sc = next(s for s in SCENES if s['a'] <= t < s['b']) if t < TOTAL else SCENES[-1]
    u, d = t - sc['a'], sc['b'] - sc['a']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    # dust
    for (dx, dy, ds, dp) in DUST:
        x = (dx * W + t * 6 * (dp - .5)) % W; y = (dy * H - t * 10 * dp) % H
        ctx.arc(x, y, 1 + ds * 2, 0, 7); ctx.set_source_rgba(1, 1, 1, .12 + .18 * dp); ctx.fill()
    # camera push-in
    z = 1.18 + .05 * eio(u / d)
    ctx.save(); ctx.translate(540, 1080); ctx.scale(z, z); ctx.translate(-540, -1040)
    FN[sc['name']](ctx, u, d)
    ctx.restore()
    caption(ctx, sc, u, t)
    # global fade in/out
    buf = np.ndarray((H, W, 4), np.uint8, surf.get_data()).astype(np.float32)
    rgb = buf[..., [2, 1, 0]]; a = buf[..., 3:4] / 255.
    img = Image.fromarray(rgb.astype(np.uint8))
    g1 = np.asarray(img.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR), np.float32)
    g2 = np.asarray(img.resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR), np.float32)
    out = BG * (1 - a) + rgb + g1 * .75 + g2 * .45
    fade = cl(t / .25) * cl((TOTAL - t) / .5)
    out = out * fade + RND.randn(1).astype(np.float32) * 0  # no-op placeholder
    noise = np.random.RandomState(i).randint(-4, 5, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1).astype(np.float32)
    out = np.clip(out + noise, 0, 255).astype(np.uint8)
    return out.tobytes()

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'video_only.mp4'
    only = sys.argv[2] if len(sys.argv) > 2 else None
    frames = range(int(TOTAL * FPS))
    if only:  # stills for preview: comma list of seconds
        for s in only.split(','):
            Image.frombytes('RGB', (W, H), frame(int(float(s) * FPS))).save(f'prev_{s}.jpg', quality=85)
        sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for k, b in enumerate(pool.imap(frame, frames, chunksize=6)):
            ff.stdin.write(b)
            if k % 300 == 0: print(k, '/', len(frames), flush=True)
    ff.stdin.close(); ff.wait(); print('done', TOTAL)
