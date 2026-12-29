"""m130 A film star patented a secret radio trick - 16:9, It Really Happened 51."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def radio(x, y, w, a=1.0, hop=0.0):
    h = w * .62; frect(x - w / 2, y - h, w, h, 14, (.55, .36, .22), a); frect(x - w * .44, y - h * .86, w * .5, h * .70, 8, (.20, .16, .12), a)
    for i in range(8): ln(x - w * .40 + i * w * .06, y - h * .80, x - w * .40 + i * w * .06, y - h * .22, (.60, .52, .30), a, 3)
    circle(x + w * .28, y - h * .62, w * .09, (.85, .82, .70), a); circle(x + w * .28, y - h * .30, w * .09, (.85, .82, .70), a)
    ln(x - w * .40 + w * .06 * (int(hop * 8) % 8), y - h * .86, x - w * .40 + w * .06 * (int(hop * 8) % 8), y - h * .16, RED, a, 5)
def piano(x, y, w, a=1.0, roll=0.0):
    h = w * .75; frect(x - w / 2, y - h, w, h * .62, 10, (.30, .20, .14), a); frect(x - w / 2, y - h * .38, w, h * .14, 4, (.95, .94, .90), a)
    for i in range(9): ln(x - w * .46 + i * w * .115, y - h * .38, x - w * .46 + i * w * .115, y - h * .24, (.10, .10, .12), a, 3)
    frect(x - w * .42, y - h * .95, w * .84, h * .32, 6, (.92, .86, .70), a)
    for i in range(10): oval(x - w * .35 + (i * .37 + roll) % 1 * w * .70, y - h * .80 + 14 * math.sin(i * 2), 7, 7, (.15, .12, .08), a)
def mark(x, y, a, s='?'): text(s, x, y, 160, GOLD, a, outline=11)
def s0(t):
    office(); k, a = pop(t, .3); desk(1100, F, 520); radio(1150, F - 230, 340, 1, t); person(480, F, 560, 'stand', look='woman', to='carry', u=.8); paper = None
    mark(1700, 400, a); ring(1700, 410, 120, t, 1.2, .7, GOLD)
def s1(t):
    hall(a=1.0, seats=False); curtains_ = None; k, a = Q.pop(t, 1, 'actress'); stage_glow(700, F - 300, 480, GOLD, .5 * a); person(700, F, 560, 'stand', look='woman', to='cheer', u=.7)
    frect(1300, 380, 300 * k, 420 * k, 6, (.12, .12, .20), a); text('FILM', 1450, 560, 110, GOLD, a, outline=9)
def s2(t):
    office(); k, a = Q.pop(t, 2, 'frequencies'); person(300, F, 540, 'stand', look='woman', to='point', u=.7); radio(1100, F - 300, 440 * k, a, t * 3)
    for i in range(5): text('♪' if False else '~', 1550 + 30 * math.sin(t * 3 + i), 380 + i * 90, 100, GOLD, a, outline=8)
def s3(t):
    office(); k, a = Q.pop(t, 3, 'enemy'); radio(900, F - 300, 380, 1, t * 3); person(340, F, 520, 'stand', look='officer', to='carry', u=.6)
    cross(1500, 600, 220 * eo(seg(t, S(3) + .6, S(3) + 1.4)), 1, RED, 1, 22); text('JAM', 1500, 600, 90, WHITE, a, outline=8)
def s4(t):
    livingroom(); k, a = Q.pop(t, 4, 'piano'); piano(1100, F, 640 * k, a, t * .3); person(420, F, 520, 'stand', look='woman', to='point', u=.7)
def s5(t):
    office(); k, a = Q.pop(t, 5, 'navy'); person(500, F, 540, 'stand', look='officer', to='carry', u=.6); frect(1000, 420, 300 * k, 340 * k, 6, (.95, .94, .88), a)
    for i in range(5): ln(1040, 480 + i * 50, 1260, 480 + i * 50, GREY, a, 5)
    cross(1150, 560, 220 * eo(seg(t, S(5) + .8, S(5) + 1.6)), 1, RED, 1, 24)
def s6(t):
    office(); k, a = Q.pop(t, 6, 'bluetooth'); person(300, F, 520, 'stand', 'you', to='point', u=.7); phone(960, F - 300, 220 * k, a) if False else None
    frect(780, 400, 360 * k, 480 * k, 36, (.12, .13, .18), a); text('Wi-Fi', 960, 560, 100, ACC, a, outline=8); text('Bluetooth', 960, 700, 70, (.35, .60, .95), a, outline=7)
def s7(t):
    office(); k, a = Q.pop(t, 7, 'movies'); stage_glow(1000, F - 300, 520, GOLD, .5 * a); radio(1350, F - 230, 340, 1, t); frect(560, F - 420, 280 * k, 220 * k, 12, (.15, .15, .22), a)
    circle(640, F - 310, 70 * k, (.30, .30, .38), a); circle(780, F - 310, 70 * k, (.30, .30, .38), a); person(300, F, 520, 'stand', look='woman', to='cheer', u=.7)
def cover(F, T):
    office(); stage_glow(540, F - 400, 520, GOLD, .4); radio(540, F - 100, 600, 1, 0); person(200, F, 640, 'stand', look='woman', to='point', u=.8)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
