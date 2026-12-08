"""c06 'You're not productive, you're busy' (growth, Ava, mono). Script: scripts/batch-05/c06.json. Opinion, no statistics."""
from stage import *

TASKS = ('EMAIL', 'TIDY', 'TABS', 'REPLY', 'FILE', 'CALL', 'SORT', 'CHAT')

def small_card(ctx, s, x, y, a=1., col=WHITE, w=200):
    if a <= 0: return
    ctx.new_path(); ctx.rectangle(x - w / 2, y - 40, w, 80); rgba(ctx, col, .85 * a); ctx.set_line_width(4); ctx.stroke()
    lab(ctx, s, x, y + 12, a, col, 16)

def big_card(ctx, x, y, a=1., col=WHITE, done=0., s='THE ONE THING'):
    if a <= 0: return
    ctx.new_path(); ctx.rectangle(x - 230, y - 140, 460, 280); rgba(ctx, col, .95 * a); ctx.set_line_width(9); ctx.stroke()
    lab(ctx, s, x, y + 10, a * (1 - done), col, 24)
    if done > 0: check(ctx, x, y, done * a, 70, ACC)

def orbit(ctx, cx, cy, t, a=1., r=420, speed=.6, n=8):
    for i in range(n):
        an = t * speed + i * 2 * math.pi / n
        small_card(ctx, TASKS[i % len(TASKS)], cx + r * math.cos(an), cy + .45 * r * math.sin(an), a)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); orbit(ctx, CX, 620, t, eo(seg(u, 0, .5)), speed=.6 + .8 * seg(u, 0, d))
    person(ctx, CX, 280, mix(STAND, SHRUG, .5 + .5 * math.sin(t * 6)), t, 1, WHITE)

def sc_s02(ctx, u, d, t):
    floor(ctx, t); crowd(ctx, [420, 600, 1320, 1500], t, 1)
    you(ctx, CX, t, ARMSUP, h=280); orbit(ctx, CX, 540, t, .6, 360)
    pill(ctx, "THAT'S FINE", CX, 330, eo(seg(u, d * .2, d * .5)), 30, True, WHITE)

def sc_s03(ctx, u, d, t):
    floor(ctx, t, .5); off = 80 * u
    ctx.save(); ctx.rectangle(560, 300, 800, 620); ctx.clip()
    for k in range(30):
        y = 340 + k * 72 - off
        if 280 < y < 960: check(ctx, 640, y, 1, 16, WHITE); lab(ctx, TASKS[k % 8] + f' #{k + 1}', 960, y + 12, .8, WHITE, 18)
    ctx.restore(); lab(ctx, '30 THINGS', 1560, 620, eo(seg(u, d * .5, d * .8)), ACC)

def battery(ctx, x, y, p, a=1.):
    ctx.new_path(); rrect(ctx, x - 200, y - 80, 400, 160, 18); rgba(ctx, WHITE, .9 * a); ctx.set_line_width(7); ctx.stroke()
    rrect(ctx, x + 200, y - 30, 24, 60, 6); ctx.fill()
    if p > 0: rrect(ctx, x - 186, y - 66, 372 * p, 132, 10); rgba(ctx, mix_col(RED, ACC, p), a); ctx.fill()

def sc_s04(ctx, u, d, t):
    floor(ctx, t); p = 1 - .95 * eio(seg(u, .1, d * .8))
    battery(ctx, 1200, 600, p); big(ctx, f'{p * 100:.0f}%', 1200, 790, 90, WHITE)
    person(ctx, 600, 280, mix(STAND, SLUMP, 1 - p), t, 1, WHITE)

def sc_s06(ctx, u, d, t):
    floor(ctx, t)
    for i in range(6): small_card(ctx, TASKS[i], 360 + 180 * (i % 3), 520 + 110 * (i // 3) + 10 * math.sin(t * 2 + i), eo(seg(u, .08 * i, .08 * i + .4)))
    lab(ctx, 'EASY', 540, 780, eo(seg(u, d * .2, d * .5)))
    big_card(ctx, 1300, 600 + 6 * math.sin(t), eo(seg(u, d * .4, d * .7)), ACC); lab(ctx, 'HARD', 1300, 820, eo(seg(u, d * .6, d * .85)), ACC)

def sc_s07(ctx, u, d, t):
    floor(ctx, t, .6); k = int(u / max(d, .1) * 3.5)
    for i in range(4): calendar(ctx, 420 + 360 * i, 640, 280, 280, 'DEC', str(10 + i), 1, WHITE if i == k else GREYF, WHITE, 100)
    f = (u / max(d, .1) * 3.5) % 1; x = 420 + 360 * min(3, k) + 360 * eio(seg(f, .6, 1)) * (k < 3)
    small_card(ctx, 'THE ONE THING', x, 420, 1, ACC, 400)
    lab(ctx, 'TOMORROW', CX, 880, eo(seg(u, d * .3, d * .6)), ACC)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); big_card(ctx, CX, 620, 1, ACC)
    q = eio(seg(u, .1, d * .6)); r = lerp(420, 260, q)
    ctx.new_path(); ctx.arc(CX, 620, r, 0, 7); rgba(ctx, WHITE, .4 + .5 * q); ctx.set_line_width(5); ctx.stroke()
    for an in range(4):
        a_ = an * math.pi / 2; line(ctx, CX + math.cos(a_) * (r - 40), 620 + math.sin(a_) * (r - 40), CX + math.cos(a_) * (r + 50), 620 + math.sin(a_) * (r + 50), 7, WHITE, .9)
    lab(ctx, 'FIRST', CX, 960, eo(seg(u, d * .5, d * .8)), ACC)

def sc_s09(ctx, u, d, t):
    floor(ctx, t)
    m = 60 - int(60 * seg(u, 0, d) * .1); big(ctx, f'{m}:{59 - int(u * 7) % 60:02d}', 700, 680, 200, ACC)
    lab(ctx, 'ONE HOUR', 700, 760, 1)
    ctx.new_path(); ctx.rectangle(1180, 420, 380, 360); rgba(ctx, WHITE, .5); ctx.set_line_width(5); ctx.stroke()
    icon(ctx, 'phone', 1370, 620, 1.2, 1, GREYF); lab(ctx, 'OTHER ROOM', 1370, 850, eo(seg(u, d * .3, d * .6)))

def sc_s10(ctx, u, d, t):
    floor(ctx, t); f = eo(seg(u, d * .2, d * .6))
    for i in range(6): small_card(ctx, TASKS[i], 360 + 180 * (i % 3), 520 + 110 * (i // 3), 1 - .8 * f, GREYF)
    big_card(ctx, 1300, 600, 1, ACC, f)
    big(ctx, 'LESS', 540, 860, 80, GREYF, eo(seg(u, d * .3, d * .6))); big(ctx, 'MORE', 1300, 860, 80, ACC, eo(seg(u, d * .5, d * .8)))

def sc_end(ctx, u, d, t):
    floor(ctx, t); s = eio(seg(u, 0, d * .6))
    you(ctx, lerp(CX, CX + 380, s), t, STAND, h=290)
    for i in range(8): small_card(ctx, TASKS[i], CX - 150 + 150 * (i % 2), 420 + 90 * (i // 2), 1 - .5 * s, GREYF, 140)
    end_cmd(ctx, 'DO THE ONE THING.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s03', 's09'), pops=(('s06', .5), ('s07', .3), ('s07', .55), ('s07', .8)),
                        impacts=(('s08', .5), ('s10', .4)))
