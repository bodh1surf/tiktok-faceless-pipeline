"""m129 Laura Dekker - 16:9, It Really Happened 12. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def paper(x, y, w, h, u, rot, draw):
    """a sheet that slides up from below, u 0-1; draw() works around (0, 0)."""
    c = P.c; c.save(); c.translate(x, y + 520 * (1 - u)); c.rotate(rot); frect(-w / 2, -h / 2, w, h, 8, (.96, .94, .88), 1); draw(); c.restore()
INK2 = (.14, .15, .20)
def boat(x, t, w, dark=0.0, rot=None, look='sailor', to='cheer', u=.5, y=0):
    b = 14 * math.sin(t * 1.7); sailboat(x, F - 6 + b * (1 + dark) + y, w, 1, (.05 + .07 * dark) * math.sin(t * 1.5) if rot is None else rot, t, crew=lambda cx, cy, h: person(cx, cy, h * 1.25, 'stand', look=look, to=to, u=u + .2 * math.sin(t * 6), mood=1, bob=False))
def s0(t):      # one small boat, one huge sea
    sea(dark=.25); boat(560 + 90 * seg(t, 0, 3), t, 560, .25); seafront(dark=.25); text('AGE', 1480, 245, 120, WHITE, 1, outline=11); text('14', 1480, 470, 280 * (1 + .04 * math.sin(t * 5)), GOLD, 1, outline=17)
def s1(t):      # six years old, a tiny dinghy
    sea(land=1); k, a = Q.pop(t, 1, 'six'); x = 520 + 60 * seg(t, S(1), S(2)); b = 10 * math.sin(t * 2); person(x - 20, F - 24 + b, 330, 'sit', look='sailor', mood=1); ln(x + 90, F - 40 + b, x + 90, F - 420 + b, (.5, .36, .24), 1, 12); poly([(x + 100, F - 410 + b), (x + 300, F - 110 + b), (x + 100, F - 90 + b)], (.94, .74, .24), 1, 0, (.94, .74, .24)); poly([(x - 190, F - 60 + b), (x + 230, F - 60 + b), (x + 170, F + 34 + b), (x - 140, F + 34 + b)], (.92, .92, .90), 1, 0, (.92, .92, .90)); seafront(); text('AGE 6', 1330, 330, 210 * k, GOLD, a, outline=15)
def s2(t):      # the court says stop
    office(); g = Q.u(t, 2, 'court', .2, .1); st = Q.u(t, 2, 'stopped', .15, .05); u = eo(seg(t, S(2), S(2) + .4)); person(400, F, 560, 'stand', look='sailor', to='point' if st <= 0 else 'slump', u=.6, mood=1 if st <= 0 else -1)
    def m(): text('MY PLAN', 0, -190, 110, INK2, 1); circle(0, 45, 150, (.30, .56, .72), 1); [oval(x, y, rx, ry, (.42, .62, .40), 1) for x, y, rx, ry in ((-60, 0, 46, 62), (56, 30, 50, 70), (-20, 120, 40, 22))]; q = seg(t, S(2) + .5, Q(2, 'court')) * 6.28; [circle(170 * math.cos(i * .22 - 1.6), 45 + 170 * math.sin(i * .22 - 1.6), 7, RED, 1) for i in range(int(q / .22))]
    paper(1010, 480, 520, 540, u, .02 * math.sin(t * 2), m); gavel(1600, F, 330, g, abs(math.sin(t * 5)) if st <= 0 else 0) if g > 0 else None
    if st > 0: stamp('STOPPED', 1010, 520, 560, 1 + .5 * (1 - st))
def s3(t):      # back in court, and she wins
    hall(); w = Q.u(t, 3, 'won', .25, .1); person(420, F, 560, 'stand', look='sailor', to='cheer' if w > 0 else 'stand', u=.6 + .15 * math.sin(t * 7), mood=1 if w > 0 else 0); person(720, F, 580, 'stand', look='dad', to='cheer' if w > 0 else 'talk', u=.5 + .25 * math.sin(t * 6), mood=1); gavel(1380, F, 460, 1, abs(math.sin(t * 3))); stage_glow(570, 440, 420, GOLD, .6 * w); k, a = Q.pop(t, 3, 'won'); text('YES', 1380, 310, 220 * k, ACC, a, outline=15)
def s4(t):      # leaving the harbour
    sea(land=1); boat(lerp(420, 900, eio(seg(t, S(4), S(5) + .4))), t, 600); seafront(); k, a = Q.pop(t, 4, 'forty'); text('40 FT', 1540, 330, 190 * k, GOLD, a, outline=14)
def s5(t):      # 518 days of weather
    d = .5 + .5 * math.cos(seg(t, S(5), Q(5, 'done')) * math.pi) if t < Q(5, 'done') else 0; sea(dark=d); boat(640, t, 560, d); seafront(dark=d); n = int(518 * eo(seg(t, S(5), Q(5, 'days') + .2))); text(str(max(1, n)), 1440, 350, 270, GOLD, 1, outline=16); text('DAYS', 1440, 540, 130, WHITE, 1, outline=11)
def s6(t):      # too young for the book
    hall(); n = Q.u(t, 6, 'count', .2, .1); y = Q.u(t, 6, 'young', .15, .05); person(440, F, 580, 'stand', look='sailor', to='refuse', u=.45 + .15 * math.sin(t * 5), mood=0 if y <= 0 else 1); tome(1240, F, 430, 1, 'WORLD RECORDS', (.22, .34, .56)); cross(1240, 510, 200, n, RED, 1, 34) if y <= 0 else stamp('TOO YOUNG', 1240, 540, 600, 1 + .5 * (1 - y))
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): sea(dark=.25); sailboat(520, F, 620, 1, .03, 1, crew=lambda cx, cy, h: person(cx, cy, h * 1.25, 'stand', look='sailor', to='cheer', u=.6, mood=1)); seafront(dark=.25)
