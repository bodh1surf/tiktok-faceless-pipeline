"""m110 His first film role came at forty-two - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
CURT = (.55, .12, .14)

def curtains(a=1.0, w=330):
    for i in range(7):
        frect(i * 140 - 10 if False else i * 60, TOP - 60, 62, FLOOR - TOP + 60, 0, tuple(c * (.75 + .25 * (i % 2)) for c in CURT), a)
        frect(W - (i + 1) * 60, TOP - 60, 62, FLOOR - TOP + 60, 0, tuple(c * (.75 + .25 * (i % 2)) for c in CURT), a)
def star(x, y, r, a=1.0, col=GOLD, rot=0.0):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * .45; an = rot - math.pi / 2 + i * math.pi / 5; pts.append((x + rr * math.cos(an), y + rr * math.sin(an)))
    poly(pts, col, a, 0, col)
def poster(x, y, w, a=1.0, s='', col=(.14, .18, .30)):
    h = w * 1.4; frect(x - w / 2, y - h / 2, w, h, 4, col, a); frect(x - w / 2 + 8, y - h / 2 + 8, w - 16, h - 16, 2, tuple(c * 1.3 for c in col), a)
    if s: text(s, x, y + h * .36, max(40, w * .16), WHITE, a, outline=6)
def s0(t):
    office(); k, a = pop(t, .3); desk(1100, F, 420); pencil(1020, F - 330, 220, 1, -.4); person(480, F, 560, 'stand', look='boss', to='carry', u=.8); clapboard(760, F - 330, 220, 1, 'TAKE 1')
    with at(1500, 460, k): text('42', 1500, 460, 340, GOLD, a, outline=20)
    ring(1500, 450, 210, t, 1.2, .7, GOLD)
def s1(t):
    office(); k, a = Q.pop(t, 1, 'graphic'); desk(1000, F, 480); person(940, F, 520, 'sit', look='man', to='carry', u=.7); chair(940, F, 1, 1)
    poster(1500, 560, 300 * k, a, '', (.20, .30, .50)); circle(1500, 520, 70 * k, GOLD, a); frect(1400, 640, 200 * k, 24, 4, WHITE, a); frect(1420, 690, 160 * k, 18, 4, GREY, a); text('STUDIO', 520, 440, 120, WHITE, a, outline=9)
def s2(t):
    livingroom(); k, a = Q.pop(t, 2, 'drama'); person(420, F, 540, 'stand', look='man', to='carry', u=.7); letter(1000, 520, 360 * k, a, .06 * math.sin(t * 2), 'ACCEPTED', 'DRAMA SCHOOL')
    text('26', 1560, 520, 360, GOLD, a, outline=18)
def s3(t):
    hall(a=1.0, seats=False); curtains(); k, a = Q.pop(t, 3, 'theaters'); stage_glow(960, F - 300, 420, WHITE, .5 * a); person(960, F, 540, 'stand', look='boss', to='carry', u=.7)
    for i in range(4): oval(240 + i * 480, F + 40, 120, 26, (.10, .08, .09), .8)
    text('SMALL', 360, 480, 100, WHITE, a, outline=9); text('STAGES', 360, 590, 100, GOLD, a, outline=9)
def s4(t):
    office(); k, a = Q.pop(t, 4, 'villain'); building(1560, F - 20, 220, 8, a, (.20, .27, .38)); text('DIE HARD', 1130, 420, 100, GOLD, a, outline=9); text('VILLAIN', 1130, 540, 80, WHITE, a, outline=8)
    person(520, F, 560, 'stand', look='boss', to='point', u=.8)
def s5(t):
    bareroom(); k, a = Q.pop(t, 5, 'film'); clapboard(640, F - 300, 300 * k, a, 'TAKE 1', t); cake(1300, F - 190, 360, 1, t, 4); text('42', 1300, 440, 220, GOLD, a, outline=14); person(220, F, 500, 'stand', look='boss', to='carry', u=.7)
def s6(t):
    hall(a=1.0, seats=False); curtains(); k, a = Q.pop(t, 6, 'remembers'); u = eo(seg(t, S(6) + .6, S(6) + 2.0)); stage_glow(960, F - 400, 520, GOLD, .5 * u)
    (pencil(960, F - 330, 320 * (1 - u), 1 - u, -.5) if u < .98 else None); star(960, F - 420, 150 * u * k, u, GOLD, t * .3); person(480, F, 560, 'stand', look='boss', to='cheer', u=.8)
def cover(F, T):
    office(); stage_glow(540, F - 400, 520, GOLD, .5); person(540, F, 760, 'stand', look='boss', to='carry', u=.8); clapboard(540, F - 420, 300, 1, 'TAKE 1')
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6)]
