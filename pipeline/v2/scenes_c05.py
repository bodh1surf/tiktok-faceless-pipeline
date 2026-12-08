"""c05 'You got your money habits from your parents' (growth/people, Emma, red). Script: scripts/batch-05/c05.json.
Source: Whitebread & Bingham, University of Cambridge (2013), for the UK Money Advice Service: money habits formed by ~age 7."""
from stage import *

def shadow(ctx, x, h, pose, t, a=1., dx=0.):
    """long floor shadow cast to the right; dx separates it from its owner."""
    ctx.save(); ctx.translate(x + dx, YG); ctx.transform(cairo.Matrix(1, 0, -1.3, -.35, 0, 0)); ctx.translate(-x - dx, -YG)
    figure(ctx, x + dx, YG, h, breathe(pose, t), a * .6, GREYF); ctx.restore()

def parents(ctx, x, t, a=1., col=GREYF):
    for i, ox in enumerate((-90, 90)): person(ctx, x + ox, 290 - 14 * i, STAND, t + i * .7, a, col)

def kid(ctx, x, t, a=1., col=WHITE, pose=STAND):
    person(ctx, x, 150, pose, t + 3, a, col)

def doorway(ctx, x, a=1.):
    ctx.new_path(); ctx.move_to(x - 110, YG); ctx.line_to(x - 110, YG - 360); ctx.line_to(x + 110, YG - 360); ctx.line_to(x + 110, YG)
    rgba(ctx, WHITE, .8 * a); ctx.set_line_width(7); ctx.stroke()

def sc_hook(ctx, u, d, t):
    floor(ctx, t)
    for i, ox in enumerate((-110, 110)): shadow(ctx, 1250 + ox, 290, STAND, t, 1)
    parents(ctx, 1250, t)
    s = eo(seg(u, d * .3, d * .7)); shadow(ctx, 620, 280, STAND, t, s); you(ctx, 620, t, STAND, h=280)
    lab(ctx, 'SAME SHADOW', 920, 980, eo(seg(u, d * .6, d * .9)), ACC)

def sc_s02(ctx, u, d, t):
    floor(ctx, t); icon(ctx, 'house', 760, 700, 4.0, 1, WHITE); parents(ctx, 760, t, eo(seg(u, d * .3, d * .6)))
    pill(ctx, "THAT'S FINE", 1350, 520, eo(seg(u, d * .2, d * .5)), 30, True, WHITE)
    lab(ctx, 'THEY DID THEIR BEST', 1350, 640, eo(seg(u, d * .5, d * .8)))

def sc_s03(ctx, u, d, t):
    floor(ctx, t); person(ctx, 760, 190, STAND, t + 3, 1, ACC); spot(ctx, 760, 1)
    for k in range(4):
        an = t * .9 + k * math.pi / 2; coin(ctx, 760 + 220 * math.cos(an), 640 + 90 * math.sin(an), 26, eo(seg(u, .2 * k, .2 * k + .5)), WHITE)
    big(ctx, f'AGE {int(tween(u, d, 1, 7, .1, .6))}', 1360, 640, 170, ACC, eo(seg(u, 0, .4)))
    lab(ctx, 'CAMBRIDGE, 2013', 1360, 720, eo(seg(u, d * .5, d * .8)))

def sc_s04(ctx, u, d, t):
    floor(ctx, t); doorway(ctx, 520); kid(ctx, 520, t, 1, ACC)
    parents(ctx, 1250, t, 1, GREYF); table(ctx, 1050, 1450, 760, 1)
    icon(ctx, 'bank', 1250, 400, 1.4, eo(seg(u, d * .3, d * .6)), WHITE); cross(ctx, 1250, 400, 70, eo(seg(u, d * .5, d * .8)))
    lab(ctx, 'WATCHING', 520, 440, eo(seg(u, d * .4, d * .7)), ACC)

def sc_s05(ctx, u, d, t):
    floor(ctx, t)
    for i, l in enumerate(('STRESS', 'ARGUMENTS', 'JUST SPEND IT')):
        x = 520 + 440 * i; q = eo(seg(u, d * (.1 + .25 * i), d * (.1 + .25 * i) + .45))
        ctx.new_path(); rrect(ctx, x - 190, 500, 380, 220, 18); rgba(ctx, ACC if i == 2 else WHITE, .9 * q); ctx.set_line_width(5); ctx.stroke()
        lab(ctx, l, x, 625, q, ACC if i == 2 else WHITE, 24)
    kid(ctx, CX, t, eo(seg(u, d * .5, d * .8)), WHITE)
    lab(ctx, 'LEARNED', CX, 440, eo(seg(u, d * .7, d)), ACC)

def sc_s07(ctx, u, d, t):
    floor(ctx, t); sep = 260 * eio(seg(u, d * .3, d * .9))
    shadow(ctx, CX - 40, 300, STAND, t, 1, sep); you(ctx, CX - 40, t, STAND)
    lab(ctx, 'NOT YOUR FAULT', 520, 440, eo(seg(u, 0, .5)), WHITE)
    lab(ctx, 'YOUR JOB NOW', 1420, 440, eo(seg(u, d * .5, d * .8)), ACC)

def sc_s08(ctx, u, d, t):
    floor(ctx, t)
    for i, l in enumerate(('NOTICE', 'ASK WHY', 'CHOOSE')):
        x = 560 + 400 * i; y = 760 - 120 * i; q = eo(seg(u, d * (.05 + .28 * i), d * (.05 + .28 * i) + .4))
        line(ctx, x - 180, y, x + 180, y, 10, ACC if q > .9 else WHITE, .4 + .6 * q); lab(ctx, l, x, y + 70, q, ACC if i == 2 else WHITE)
    k = min(2, int(u / max(d, .1) * 3)); x = 560 + 400 * k; person(ctx, x, 200, walk_pose(t * 4, 12) if u < d * .9 else STAND, t, 1, ACC, yg=760 - 120 * k)

def sc_s09(ctx, u, d, t):
    floor(ctx, t); doorway(ctx, 520); kid(ctx, 520, t, 1, WHITE)
    you(ctx, 1250, t, STAND, h=290)
    p = eio(seg(u, d * .3, d * .8)); line(ctx, 640, 700, lerp(640, 1100, p), 700, 4, WHITE, .5)
    lab(ctx, 'NEXT', 520, 440, eo(seg(u, d * .5, d * .8)), ACC)

def sc_end(ctx, u, d, t):
    floor(ctx, t); you(ctx, 820, t, POINT, h=290); kid(ctx, 1120, t, 1, mix_col(WHITE, ACC, eo(seg(u, d * .3, d * .6))))
    p = eio(seg(u, 0, d * .4)); coin(ctx, lerp(900, 1080, p), 640 - 60 * math.sin(p * math.pi), 26, 1, ACC)
    end_cmd(ctx, 'CHOOSE WHAT YOU GIVE.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s03',), pops=(('s05', .1), ('s05', .35), ('s05', .6), ('s08', .05), ('s08', .33), ('s08', .61)),
                        impacts=(('s07', .3), ('end', .05)))
