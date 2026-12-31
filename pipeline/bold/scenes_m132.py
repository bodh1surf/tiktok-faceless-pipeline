"""m132 Forer's same profile for everyone - 16:9, What People Really Do 35."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def star(x, y, r, a=1.0, col=GOLD, rot=0.0):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * .45; an = rot - math.pi / 2 + i * math.pi / 5; pts.append((x + rr * math.cos(an), y + rr * math.sin(an)))
    poly(pts, col, a, 0, col)
def sheet(x, y, w, a=1.0, rot=0.0, tag=''):
    with at(x, y, 1, rot):
        frect(x - w * .5, y - w * .65, w, w * 1.3, 4, CREAM, a)
        for k in range(5): ln(x - w * .36, y - w * (.40 - .17 * k), x + w * .30, y - w * (.40 - .17 * k), (.42, .42, .48), a, w * .04)
        if tag: text(tag, x, y - w * .50, max(30, w * .18), RED, a, outline=0)
def zodiac(x, y, r, a=1.0, rot=0.0):
    circle(x, y, r, (.10, .12, .28), a); circle(x, y, r * .78, (.16, .18, .40), a)
    for i in range(12):
        an = rot + i * math.pi / 6; ln(x, y, x + r * .78 * math.cos(an), y + r * .78 * math.sin(an), GOLD, a, 4); star(x + r * .90 * math.cos(an), y + r * .90 * math.sin(an), r * .09, a)
    circle(x, y, r * .14, GOLD, a)
def s0(t):
    classroom(); k, a = pop(t, .3)
    for i in range(8): sheet(1050 + i * 100, F - 250 + 20 * (i % 2), 130, a, .05 * (i - 4))
    person(380, F, 540, 'stand', 'you', to='carry', u=.8); sheet(620, F - 360, 160, a, -.1)
    mark = text('?', 1700, 470, 220, GOLD, a, outline=14); ring(1700, 450, 150, t, 1.2, .7, GOLD)
def s1(t):
    classroom(); k, a = Q.pop(t, 1, 'psychologist'); person(380, F, 560, 'stand', look='boss', to='carry', u=.7); clipboard(600, F - 330, 150, a) if False else sheet(640, F - 330, 130, a)
    for i in range(3):
        person(1000 + i * 260, F, 460, 'sit', look='kid', to='talk', u=.5)
def s2(t):
    classroom(); k, a = Q.pop(t, 2, 'profile'); person(420, F, 560, 'stand', look='boss', to='carry', u=.7); person(1250, F, 520, 'stand', look='kid', to='carry', u=.7)
    sheet(840, F - 380, 220 * k, a, .08); stamp('JUST FOR YOU', 840, F - 330, 300, k)
def s3(t):
    office(); k, a = Q.pop(t, 3, 'same')
    for i in range(10): sheet(700 + 90 * (i % 5) + 60 * (i // 5), F - 250 - 36 * (i // 5) - 8 * (i % 5), 300, a, .015 * (i % 3 - 1))
    person(260, F, 540, 'stand', 'you', to='point', u=.7); text('SAME', 1550, 460, 160, WHITE, a, outline=11)
def s4(t):
    street(); k, a = Q.pop(t, 4, 'astrology'); frect(940, F - 560, 700, 560, 8, (.46, .32, .22), a); frect(1000, F - 480, 580, 200, 6, (.20, .16, .12), a)
    zodiac(1290, F - 360, 100 * k, a, t * .4); books(1020, F - 100, 140, 4, a) if True else None; person(380, F, 540, 'stand', look='man', to='point', u=.7)
def s5(t):
    office(); k, a = Q.pop(t, 5, 'accuracy'); person(340, F, 540, 'stand', look='woman', to='carry', u=.7)
    frect(780, 400, 560 * k, 360 * k, 14, (.14, .15, .22), a)
    for i in range(5): star(860 + i * 100, 520, 44 * k, a, GOLD if i < 4 else (.35, .35, .42))
    text('4.3', 1060, 650, 150, WHITE, a, outline=10); text('/ 5', 1280, 660, 70, GREY, a, outline=6)
def s6(t):
    livingroom(); k, a = Q.pop(t, 6, 'horoscopes'); zodiac(1150, F - 330, 220 * k, a, t * .3); person(420, F, 540, 'stand', look='woman', to='point', u=.4 + .3 * math.sin(t * 4))
def s7(t):
    livingroom(); k, a = Q.pop(t, 7, 'horoscope'); stage_glow(1150, F - 330, 420, GOLD, .5 * a); zodiac(1150, F - 330, 200, a, t * .3); person(420, F, 560, 'stand', 'you', to='think', u=.8)
def cover(F, T):
    street(); zodiac(780, F - 460, 240, 1, .3); person(240, F, 600, 'stand', 'you', to='think', u=.8)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
