"""m91 They shocked themselves rather than think - 16:9, What People Really Do 4."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def subject(x, look, **k): chair(x, F); return person(x, F, 580, 'sit', look=look, **k)
def zap(x, y, t, a, r=190):
    for i in range(6): q = i * 1.047 + int(t * 14) * .5; ln(x + math.cos(q) * r * .55, y + math.sin(q) * r * .55, x + math.cos(q) * r, y + math.sin(q) * r, GOLD, a, 12)
def tally(t, t0, n, m, look, cols, x0, dx, h, y1=None):
    """m little people; n of them jump as they press."""
    for i in range(m):
        x = x0 + dx * (i % cols); y = F - (h * 1.12 if i < m - cols else 0) if m > cols else F; q = seg(t, t0 + .055 * i, t0 + .055 * i + .2); on = i < n and q > 0
        person(x, y - (26 * math.sin(q * math.pi) + 9 * abs(math.sin(t * 7 + i)) * (q >= 1)) * on, h, 'cheer' if on else 'stand', 'white' if on else 'dim', look=look if on else None)

def s0(t):      # he presses it himself
    bareroom(); p = abs(math.sin(t * 5)); subject(470, 'man', to='point', u=.9); y = table(850, F, 420, 190); button(800, y, 230, 1, p); zap(470, 470, t, eo(seg(p, .6, .9)), 230) if p > .6 else None; k, a = pop(t, .15)
    stage_glow(800, y - 40, 300, RED, .5)
    with at(1480, 480, k): bolt(1480, 480, 400, a)
def s1(t):      # fifteen minutes, nothing in the room; the phone is taken away
    bareroom(); c = Q(1, 'phone') - .2; subject(480 + 5 * math.sin(t * 5), 'man', to='slump', u=(.6 + .15 * math.sin(t * 4)) * eo(seg(t, S(1) + .4, S(1) + 1.2))); left = 900 - int(260 * seg(t, S(1), c + 1.6)); circle(1330, 530, 245, (.10, .11, .13), 1); arc_ = 1 - .3 * seg(t, S(1), S(2))
    circle(1330, 530, 245, GOLD, 1, 14); text(f'{left // 60}:{left % 60:02d}', 1330, 530, 190, WHITE, 1)
    if t > c: k, a = pop(t, c); x = lerp(700, 860, eo(seg(t, c, c + .6))); phone_call(870, F - 40, 110 * k, a, '', 0, True); cross(870, F - 150, 95, seg(t, c + .2, c + .5), RED, a, 34)
def s2(t):      # they'd pay to avoid it
    bareroom(); u = Q.u(t, 2, 'pay', .4, .1); g = eo(seg(t, S(2), S(2) + .4)); person(480, F, 580, 'stand', look='man', to='refuse' if u <= 0 else 'carry', u=.9 * g if u <= 0 else .5 + .5 * u, mood=-1); bolt(1340 + 10 * math.sin(t * 20), 510, 420 * (.7 + .3 * g), 1)
    if u > 0: note(lerp(680, 830, u) + 8 * math.sin(t * 5), F - 300, 290, u, -.06); note(lerp(680, 800, u), F - 215, 290, u, .08)
def s3(t):      # the button arrives
    bareroom(); b = Q.u(t, 3, 'button', .4, .1); pr = Q.u(t, 3, 'press', .15, .05); subject(420, 'man', to='think' if pr <= 0 else 'point', u=.7 if pr <= 0 else .9); y = table(1010, F, 660, 190); stage_glow(1010, y - 60, 420, RED, .5 * b); button(1010, y, 400 * (.7 + .3 * b), max(.02, b), pr); s = Q.pop(t, 3, 'shock'); bolt(1580, 510, 380 * s[0], s[1])
def s4(t):
    bareroom(); tally(t, S(4), 12, 18, 'man', 9, 165, 108, 195); n = min(12, int((t - S(4)) / .055)); text(f'{n}', 1420, 470, 400 + 8 * math.sin(t * 5), GOLD, 1, outline=16); text('OF 18 MEN', 1420, 710, 120, WHITE, 1, outline=9)
def s5(t):
    bareroom(); tally(t, S(5), 6, 24, 'woman', 12, 120, 84, 175); n = min(6, int((t - S(5)) / .055)); text(f'{n}', 1450, 470, 400 + 8 * math.sin(t * 5), GOLD, 1, outline=16); text('OF 24 WOMEN', 1450, 710, 120, WHITE, 1, outline=9)
def s6(t):      # lights out, only the button glows; his hand goes to it
    d = eo(seg(t, S(6), S(6) + .5)); bareroom(dark=d); w = .5 + .5 * math.sin(t * 6); u = Q.u(t, 6, 'more', .8, .2); subject(560, 'man', to='point', u=.95 * u, mood=-1); y = table(1100, F, 620, 190); stage_glow(1100, y - 60, 420 + 60 * w, RED, .5 + .3 * w * d); button(1060, y, 380, 1, Q.u(t, 6, 'shock', .15, .05))
    for i in range(3): text('?', 1500 + 130 * i, 520 - 90 * (i % 2) + 14 * math.sin(t * 3 + i), 190, WHITE, eo(seg(t, S(6) + .25 * i, S(6) + .3 + .25 * i)), outline=10)
def s7(t):      # you put it down and sit
    livingroom(night=.7, window=False); c = Q(7, 'sit') - .15; u = eo(seg(t, S(7) + .1, c)); chair(430); person(430, F, 580, 'sit', 'you', to='carry', u=1 - u); y = table(760, F, 300, 190); phone_call(lerp(640, 760, u), lerp(F - 240, y, u), 95, 1, '', 0, True); g = eo(seg(t, c, c + .4))
    if g > 0: stage_glow(1370, 530, 400, ACC, .4 * g); circle(1370, 530, 245 * g, (.06, .12, .09), 1); circle(1370, 530, 245 * g, ACC, 1, 14); s = 60 - int((t - c) * 1.0); text('1:00' if s >= 60 else f'0:{s}', 1370, 530, 210 * g, WHITE, 1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): bareroom(); person(270, F, 500, 'stand', look='man', to='point', u=.9); y = table(700, F, 500, 170); stage_glow(700, y - 60, 340, RED, .6); button(700, y, 330)
