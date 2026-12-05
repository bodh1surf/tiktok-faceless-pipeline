"""Scenes for v04: 'Get off your phone' (insult-hook wake-up call)."""
from engine import *

def phone(ctx, cx, cy, w, h, a=1., glow=0., lw=7, col=WHITE):
    ctx.new_path(); ctx.set_line_width(lw); rrect(ctx, cx - w / 2, cy - h / 2, w, h, w * .14); rgba(ctx, col, a); ctx.stroke()
    if glow > 0:
        rrect(ctx, cx - w / 2 + lw * 1.6, cy - h / 2 + lw * 1.6, w - lw * 3.2, h - lw * 3.2, w * .1)
        ctx.set_source_rgba(.7, .82, 1, .5 * glow * a); ctx.fill()

def screen_glow(ctx, x, y, r, a):
    g = cairo.RadialGradient(x, y, 5, x, y, r); g.add_color_stop_rgba(0, .7, .82, 1, .3 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 7); ctx.fill()

PHONE_POSE = dict(lean=10, lt1=-6, lt2=-5, rt1=6, rt2=5, la1=-10, la2=-8, ra1=30, ra2=150, head=30)

def sc_hook(ctx, u, d, t):
    # instant: figure hunched over phone, phone gets slapped away at the end of the line
    ground(ctx)
    k = eo(seg(u, d * .55, d * .8))
    figure(ctx, CX - 80, YG, 340, mix(PHONE_POSE, STAND, k))
    px, py = lerp(CX + 20, CX + 620, k), lerp(YG - 200, YG - 420, k) + 400 * k * k
    ctx.save(); ctx.translate(px, py); ctx.rotate(k * 5); phone(ctx, 0, 0, 56, 96, 1, 1 - k, 5); ctx.restore()
    screen_glow(ctx, CX + 20, YG - 210, 340, 1 - k)
    if 0 < k < 1:
        for j in range(7):
            an = j * .9; line(ctx, CX + 20 + math.cos(an) * 50, YG - 200 + math.sin(an) * 50, CX + 20 + math.cos(an) * (50 + 90 * k), YG - 200 + math.sin(an) * (50 + 90 * k), 4, WHITE, .7 * (1 - k))

def sc_watch(ctx, u, d, t):
    ground(ctx)
    figure(ctx, 520, YG, 260, breathe(PHONE_POSE, t))
    screen_glow(ctx, 600, YG - 160, 260, 1)
    # feed of other people's wins scrolling past on a big screen
    ctx.save(); rrect(ctx, 900, 260, 640, 560, 30); rgba(ctx, WHITE, 1); ctx.set_line_width(7); ctx.stroke()
    rrect(ctx, 912, 272, 616, 536, 24); ctx.clip()
    off = (u * 260) % 280; labels = ['NEW CAR', 'DREAM JOB', '$10K MONTH', 'SIX PACK', 'TRAVEL']
    for k in range(4):
        y = 290 + k * 280 - off; lab = labels[(k + int(u * 260 / 280)) % len(labels)]
        rrect(ctx, 940, y, 560, 240, 18); rgba(ctx, WHITE, .45); ctx.set_line_width(4); ctx.stroke()
        figure(ctx, 1040, y + 215, 150, ARMSUP, .9, GOLD); pill(ctx, lab, 1330, y + 120, .9, 26, True, GOLD)
    ctx.restore()

def sc_three(ctx, u, d, t):
    ground(ctx)
    clock(ctx, CX, 520, 210, t, 1, RED, 6)
    text_c(ctx, '3:00:00', CX, 830, 44, RED, .9, 'Inter ExtraBold', 6)

def sc_wonder(ctx, u, d, t):
    ground(ctx)
    figure(ctx, CX, YG, 300, breathe(SLUMP, t))
    # flat line graph behind
    line(ctx, 400, 520, 1520, 520, 6, WHITE, .5); text_c(ctx, 'YOUR LIFE', 400 + 90, 490, 22, WHITE, .5, 'Inter SemiBold', 4)
    for k in range(6):
        x = 400 + k * 224; pill(ctx, ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'][k], x, 560, .5 * eo(seg(u, k * .15, k * .15 + .3)), 18, False)

def sc_nobody(ctx, u, d, t):
    ground(ctx, .6)
    figure(ctx, CX, YG, 300, breathe(SLUMP, t))
    spotlight(ctx, CX, 1 - .7 * eo(seg(u, .3, d)), spread=170)
    for k, x in enumerate((420, 640, 1280, 1500)):  # silhouettes walk away
        q = seg(u, .1, d); person_icon(ctx, x + (-1 if x < CX else 1) * 300 * q, YG, 70, GREY, .6 * (1 - q))

def sc_not(ctx, u, d, t):
    ground(ctx)
    for k, (lab, x) in enumerate((('PARENTS', 560), ('BOSS', CX), ('THIS VIDEO', 1360))):
        t0 = d * k * .3; q = eo(seg(u, t0, t0 + .3))
        if k < 2: person_icon(ctx, x, YG - 170, 110, WHITE, q)
        else: phone(ctx, x, YG - 260, 130, 230, q, .4)
        text_c(ctx, lab, x, YG - 40, 26, WHITE, .8 * q, 'Inter ExtraBold', 4)
        if u > t0 + .25: cross(ctx, x, YG - 260, 110, seg(u, t0 + .25, t0 + .6))

def sc_you(ctx, u, d, t):
    ground(ctx); spotlight(ctx, CX, 1, col=GOLD, spread=230)
    p = eio(seg(u, .2, .9))
    figure(ctx, CX, YG, 340, breathe(mix(SLUMP, STAND, p), t), 1, lerp_col(WHITE, GOLD, p))

def lerp_col(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))

def sc_go(ctx, u, d, t):
    ground(ctx)
    k = eo(seg(u, 0, .6))
    phone(ctx, 380, YG - 20, 90, 40, 1 - .5 * k, 0)   # phone face-down on the floor
    p = eio(seg(u, .2, d)); fx = lerp(560, 1500, p)
    figure(ctx, fx, YG, 280, walk_pose(t * 7, 26))
    door_x = 1600; ctx.new_path(); ctx.set_line_width(7); rgba(ctx, GOLD, 1); ctx.rectangle(door_x - 80, YG - 420, 160, 420); ctx.stroke()
    glow_dot(ctx, door_x, YG - 210, 420 * (.6 + .4 * p))
    pill(ctx, 'THE THING', door_x, YG - 470, eo(seg(u, .3, .7)), 24, True, GOLD)

def sc_end(ctx, u, d, t):
    fa = eo(u / .3)
    text_c(ctx, 'FOLLOW IF YOU', CX, 470, 70, WHITE, fa)
    text_c(ctx, 'ACTUALLY GOT UP', CX, 555, 70, GOLD, fa)
    ground(ctx, fa); figure(ctx, CX, YG, 200, ARMSUP if (u % 1.2) < .6 else STAND, fa)
