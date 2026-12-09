"""c06 'You're not productive, you're busy' (growth, Ava). LOOK v3 pilot (quality-gap fixes, 9 Dec): one idea per frame,
solid hero ~40% of height, labels >= 60 px, gold accent only, nothing below y 660 (TikTok UI). Script: scripts/batch-05/c06.json."""
from stage import *

TOP, BOT = 280, 650            # v3 content band under the caption
TASKS = ('EMAIL', 'TABS', 'TIDY', 'REPLY', 'CALL', 'SORT')
INK = (.05, .05, .05)

def card(ctx, s, x, y, a=1., col=WHITE, w=300, h=110, size=64, fill=False):
    if a <= 0: return
    ctx.new_path(); ctx.rectangle(x - w / 2, y - h / 2, w, h); rgba(ctx, col, a)
    if fill: ctx.fill(); text_c(ctx, s, x, y + size * .36, size, INK, a, NUM, 1)
    else: ctx.set_line_width(8); ctx.stroke(); big(ctx, s, x, y + size * .36, size, col, a, 1)

def hero(ctx, x, t, pose=STAND, a=1., col=WHITE, h=380):
    person(ctx, x, h, pose, t, a, col, yg=BOT)

def sc_hook(ctx, u, d, t):
    sp = .7 + 1.4 * seg(u, 0, d)
    for i in range(6):
        an = t * sp + i * math.pi / 3
        card(ctx, TASKS[i], CX + 560 * math.cos(an), 470 + 150 * math.sin(an), eo(seg(u, .05 * i, .05 * i + .3)), WHITE, 250, 96, 54)
    hero(ctx, CX, t, mix(STAND, SHRUG, .5 + .5 * math.sin(t * 7)), 1, WHITE)

def sc_s02(ctx, u, d, t):
    for i, x in enumerate((460, 1460)): person(ctx, x, 300, mix(STAND, POINT if i == 0 else flip(POINT), eo(seg(u, .2, .6))), t + i, 1, GREY, yg=BOT)
    hero(ctx, CX, t, ARMSUP, 1, ACC)

def sc_s03(ctx, u, d, t):
    off = 140 * u
    ctx.save(); ctx.rectangle(0, TOP, W, BOT - TOP); ctx.clip()
    for k in range(30):
        y = TOP + 60 + k * 120 - off
        if TOP - 60 < y < BOT + 60: check(ctx, 620, y, 1, 30, WHITE); big(ctx, f'{TASKS[k % 6]} #{k + 1}', 1020, y + 24, 70, WHITE, .9)
    ctx.restore()

def battery(ctx, x, y, p, a=1.):
    ctx.new_path(); rrect(ctx, x - 300, y - 120, 600, 240, 26); rgba(ctx, WHITE, a); ctx.set_line_width(12); ctx.stroke()
    rrect(ctx, x + 300, y - 45, 34, 90, 8); ctx.fill()
    if p > 0: rrect(ctx, x - 278, y - 98, 556 * p, 196, 14); rgba(ctx, ACC if p > .3 else RED, a); ctx.fill()

def sc_s04(ctx, u, d, t):
    p = 1 - .95 * eio(seg(u, .1, d * .8))
    hero(ctx, 520, t, mix(STAND, SLUMP, 1 - p), 1, WHITE)
    battery(ctx, 1260, 400, p); big(ctx, f'{p * 100:.0f}%', 1260, 640, 110, RED if p < .3 else WHITE)

def sc_s06(ctx, u, d, t):
    for i in range(4): card(ctx, TASKS[i], 330 + (i % 2) * 290, 380 + (i // 2) * 150 + 8 * math.sin(t * 2 + i), eo(seg(u, .08 * i, .08 * i + .4)), WHITE, 250, 110, 56)
    q = eo(seg(u, d * .4, d * .7)); card(ctx, 'THE ONE THING', 1340, 460 + 6 * math.sin(t), q, ACC, 640, 300, 84, True)

def sc_s07(ctx, u, d, t):
    k = min(3, int(u / max(d, .1) * 3.5))
    for i in range(4): calendar(ctx, 390 + 380 * i, 530, 300, 260, 'DEC', str(10 + i), 1, WHITE if i == k else GREY, WHITE if i == k else GREY, 120)
    f = (u / max(d, .1) * 3.5) % 1; x = 390 + 380 * k + 380 * eio(seg(f, .6, 1)) * (k < 3)
    card(ctx, 'THE ONE THING', x, 330, 1, ACC, 360, 80, 46, True)

def sc_s08(ctx, u, d, t):
    card(ctx, 'THE ONE THING', CX, 465, 1, ACC, 640, 300, 84, True)
    q = eio(seg(u, .1, d * .6)); r = lerp(520, 280, q)
    ctx.new_path(); ctx.arc(CX, 465, r, 0, 7); rgba(ctx, WHITE, .5 + .5 * q); ctx.set_line_width(10); ctx.stroke()
    for an in range(4):
        a_ = an * math.pi / 2; line(ctx, CX + math.cos(a_) * (r - 50), 465 + math.sin(a_) * (r - 50), CX + math.cos(a_) * (r + 60), 465 + math.sin(a_) * (r + 60), 12, WHITE, 1)

def sc_s09(ctx, u, d, t):
    s = 3599 - int(u * 1.6 * 60) % 3600
    big(ctx, f'{s // 60}:{s % 60:02d}', 700, 560, 280, ACC)
    icon(ctx, 'phone', 1420, 470, 2.6, 1, GREY); cross(ctx, 1420, 470, 120, eo(seg(u, d * .3, d * .6)))

def sc_s10(ctx, u, d, t):
    f = eo(seg(u, d * .2, d * .6))
    for i in range(4): card(ctx, TASKS[i], 330 + (i % 2) * 290, 380 + (i // 2) * 150, 1 - .75 * f, GREY, 250, 110, 56)
    ctx.new_path(); ctx.rectangle(1340 - 320, 460 - 150, 640, 300); rgba(ctx, ACC, 1); ctx.fill()
    check(ctx, 1340, 470, f, 110, INK)
    if f < 1: text_c(ctx, 'THE ONE THING', 1340, 490, 84, INK, 1 - f, NUM, 1)

def sc_end(ctx, u, d, t):
    s = eio(seg(u, 0, d * .6))
    for i in range(6): card(ctx, TASKS[i], CX - 150 + 300 * (i % 2), 330 + 110 * (i // 2), 1 - .6 * s, GREY, 280, 96, 52)
    hero(ctx, lerp(CX, CX + 560, s), t, STAND if s > .95 else walk_pose(t * 4, 18), 1, ACC)
    end_cmd(ctx, 'DO THE ONE THING.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s03', 's09'), pops=(('s06', .5), ('s07', .3), ('s07', .55), ('s07', .8)),
                        impacts=(('s08', .5), ('s10', .4)))
