"""c04 'Who you're pretending for at Christmas' (people story, Emma, grey). Script: scripts/batch-05/c04.json. Opinion, no statistics."""
from stage import *

TY = 760   # table top

def mask(ctx, x, y, a=1., col=WHITE, lift=0.):
    """smiling mask held over a face; lift 0 = on, 1 = lowered."""
    if a <= 0: return
    y = y + 70 * lift; a = a * (1 - .6 * lift)
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.15); ctx.arc(0, 0, 34, 0, 7); ctx.restore()
    rgba(ctx, (.05, .05, .05), a); ctx.fill_preserve(); rgba(ctx, col, a); ctx.set_line_width(5); ctx.stroke()
    for sg in (-1, 1): ctx.new_path(); ctx.arc(x + sg * 12, y - 8, 4, 0, 7); ctx.fill()
    ctx.new_path(); ctx.arc(x, y + 4, 18, .3, math.pi - .3); ctx.stroke()

def seated(ctx, x, t, a=1., col=GREYF, h=230):
    person(ctx, x, h, STAND, t + x * .01, a, col, refl=False, yg=TY + 40)

HEAD = lambda h: TY + 40 - h * .93   # approx head centre of a seated figure

def dinner(ctx, t, a=1., xs=(520, 720, 1200, 1400), cols=None):
    for i, x in enumerate(xs): seated(ctx, x, t, a, (cols or {}).get(i, GREYF))
    table(ctx, 380, 1540, TY, a)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); dinner(ctx, t, 1, (520, 720, 1200, 1400, 960), {4: ACC})
    spot(ctx, 960, eo(seg(u, d * .2, d * .6)))
    mask(ctx, 960, HEAD(230), eo(seg(u, d * .3, d * .6)), WHITE)

def sc_s02(ctx, u, d, t):
    floor(ctx, t); calendar(ctx, 760, 620, 380, 360, 'DEC', '25', 1, WHITE, ACC, 170)
    pill(ctx, "THAT'S OKAY", 1300, 520, eo(seg(u, d * .2, d * .5)), 30, True, WHITE)
    lab(ctx, 'ONE DAY', 1300, 650, eo(seg(u, d * .5, d * .8)))

def sc_s03(ctx, u, d, t):
    floor(ctx, t)
    for i, l in enumerate(('SMILE', 'EAT', 'PASS')):
        x = 560 + 400 * i; q = eo(seg(u, d * (.05 + .22 * i), d * (.05 + .22 * i) + .4))
        ctx.new_path(); rrect(ctx, x - 165, 470, 330, 260, 18); rgba(ctx, WHITE, .9 * q); ctx.set_line_width(5); ctx.stroke()
        big(ctx, l, x, 640, 110, ACC if i == 0 else WHITE, q)
    lab(ctx, "\"WORK'S GOING GREAT\"", CX, 850, eo(seg(u, d * .7, d * .95)), ACC)

def heavy_box(ctx, x, y, a=1.):
    ctx.new_path(); ctx.rectangle(x - 90, y - 140, 180, 140); rgba(ctx, WHITE, .8 * a); ctx.set_line_width(6); ctx.stroke()
    lab(ctx, 'HEAVY', x, y - 50, a, WHITE, 16)

def sc_s04(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, .1, d * .7))
    tree(ctx, 1500, 860, 380, 1, ACC, t)
    dinner(ctx, t, 1, (520, 720, 1000))
    heavy_box(ctx, lerp(300, 760, p), lerp(740, TY + 130, p), 1 - .5 * p)

def tree(ctx, x, y, h, a, col, t):
    for k in range(3):
        w = h * (.26 + .13 * k); top = y - h + k * h * .24
        ctx.new_path(); ctx.move_to(x, top); ctx.line_to(x - w, top + h * .38); ctx.line_to(x + w, top + h * .38); ctx.close_path()
        rgba(ctx, col, a); ctx.set_line_width(6); ctx.stroke()
    line(ctx, x, y - h * .14, x, y, 14, col, a); star(ctx, x, y - h - 10, 24, a, WHITE)
    for k in range(6): glow_dot(ctx, x + math.sin(k * 2.1) * h * .25, y - h * .2 - k * h * .11, 7, WHITE, a * (.5 + .5 * math.sin(t * 3 + k)))

def two(ctx, t, a=1., c1=ACC, c2=GREYF):
    seated(ctx, 700, t, a, c1, 250); seated(ctx, 1220, t, a, c2, 250); table(ctx, 520, 1400, TY, a)

def sc_s06(ctx, u, d, t):
    floor(ctx, t); two(ctx, t)
    mask(ctx, 700, HEAD(250), 1, WHITE)
    mask(ctx, 1220, lerp(HEAD(250) + 90, HEAD(250), eio(seg(u, d * .3, d * .7))), eo(seg(u, d * .3, d * .6)), WHITE)
    spot(ctx, 1220, eo(seg(u, d * .2, d * .5)), WHITE)

def sc_s07(ctx, u, d, t):
    floor(ctx, t); two(ctx, t)
    for x in (700, 1220): mask(ctx, x, HEAD(250), 1, WHITE)
    bubble(ctx, 'ALL GOOD', 700, 380, eo(seg(u, d * .1, d * .4)), WHITE, 28, 1)
    bubble(ctx, 'YEAH, ALL GOOD', 1220, 380, eo(seg(u, d * .45, d * .75)), WHITE, 28, -1)

def sc_s08(ctx, u, d, t):
    floor(ctx, t, .5); q = eo(seg(u, .1, d * .5)); dim(ctx, .8 * q)
    spot(ctx, 700, q, WHITE, 180); spot(ctx, 1220, q, WHITE, 180)
    two(ctx, t, 1, GREYF, GREYF)
    for x in (700, 1220): mask(ctx, x, HEAD(250), 1, WHITE)
    p = eio(seg(u, d * .4, d * .8)); line(ctx, 780, 600, lerp(780, 1140, p), 600, 4, WHITE, .5)
    lab(ctx, "AN ARM'S LENGTH", CX, 560, p)
    lab(ctx, 'ALONE', 700, 950, eo(seg(u, d * .7, d)), WHITE); lab(ctx, 'ALONE', 1220, 950, eo(seg(u, d * .75, d)), WHITE)

def sc_s09(ctx, u, d, t):
    floor(ctx, t); g = eo(seg(u, d * .45, d * .9))
    two(ctx, t, 1, mix_col(GREYF, ACC, g), mix_col(GREYF, ACC, g))
    for x in (700, 1220): mask(ctx, x, HEAD(250), 1, WHITE, eio(seg(u, d * .3, d * .7)))
    bubble(ctx, 'HOW ARE YOU, REALLY?', 760, 380, eo(seg(u, d * .1, d * .35)), ACC, 28, 1)
    k = int(t * 2) % 4; lab(ctx, '.' * (k + 1), 1220, 420, eo(seg(u, d * .55, d * .75)), WHITE, 40)
    spot(ctx, 960, g, ACC, 420)

def sc_end(ctx, u, d, t):
    floor(ctx, t); o = eio(seg(u, 0, d * .5))
    rays(ctx, CX, 560, o, t)
    ctx.new_path(); ctx.rectangle(CX - 160, 500, 320, 200); rgba(ctx, WHITE, .9); ctx.set_line_width(7); ctx.stroke()
    ctx.save(); ctx.translate(CX - 180, 500); ctx.rotate(-.3 * o); ctx.rectangle(0, -40, 360, 40); ctx.restore(); ctx.stroke()
    end_cmd(ctx, 'GIVE THEM THE TRUTH.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=(), pops=(('s03', .05), ('s03', .27), ('s03', .49), ('s07', .1), ('s07', .45), ('s09', .1)),
                        impacts=(('s08', .1), ('end', .05)))
