"""m95 He taught her to drive in one lot - 16:9, People You Know 7."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

CAR = (.80, .28, .26)
def car(x, w, looks=('dad', 'woman'), t=0.0, roll=0.0, face=1, a=1.0): b = 2 * math.sin(t * 9); car2(x, F + b, w, CAR, a, face, roll); riders(x, F + b, w, looks, LOOKS, a, face)

def s0(t):
    lot(); x = lerp(560, 760, seg(t, 0, 2.4)); car(x, 760, t=t, roll=t * 6); k, a = pop(t, .1); cone(1460, F, 280 * k, a); cone(1740, F, 200 * k, a); ring(1460, F - 170, 200, t, .5, .6, GOLD)
def s1(t):      # Sundays stack up while they pull in
    c = Q(1, 'empty') - .4
    if t < c: street(); x = lerp(300, 900, seg(t, S(1), c)); car(x, 720, t=t, roll=t * 9); k, a = Q.pop(t, 1, 'sunday'); cal_page(1560, 460, 330 * k, a, .04 * math.sin(t * 4), 'SUN', 'SUN'); return
    lot(); x = lerp(300, 760, eo(seg(t, c, S(2)))); car(x, 700, t=t, roll=x * .02); k, a = Q.pop(t, 1, 'closed'); boxed('CLOSED', 1385, 500, 430 * k, 150 * k, 130, RED, a, 20, edge=RED, fill=(.12, .05, .05))
def s2(t):      # 52
    lot(store=False); n = 1 + int(51 * eo(seg(t, S(2), S(2) + 1.6))); p = (t * .45) % 1; [cone(x, F, 120) for x in (260, 700, 1140, 1580)]; car(lerp(420, 1460, p) , 300, t=t, roll=t * 9) if False else None
    text(str(n), 960, 430, 330, GOLD, 1, outline=16); text('SUNDAYS', 420, 470, 130, WHITE, 1, outline=10); u = seg(t, S(2), S(3)); car(lerp(480, 920, u), 420, t=t, roll=t * 8)
def s3(t):      # the cone flies; again
    lot(); h = Q(3, 'hit'); g = Q.u(t, 3, 'again', .4, .1); x = lerp(470, 850, eio(seg(t, S(3), h + .2))); x = lerp(x, 560, g); q = seg(t, h, h + 1.0); car(x, 720, t=t, roll=x * .02); cx, cy = lerp(1310, 1640, q), F - 300 * math.sin(q * math.pi) * (q < 1); cone(cx, cy, 200, 1, q * 5.0 if q < 1 else 1.57) if q < 1 else cone(1640, F - 60, 200, 1, 1.45)
    if g > 0: bubble('AGAIN.', x + 10, 330, 420 * (.8 + .2 * g), 160, g)
def s4(t):      # she passed
    lot(); p = Q.u(t, 4, 'passed', .4, .15); car(1500, 560, ('', ''), t=0); person(1130, F, 540, 'stand', look='dad', to='cheer', u=.6 * p, mood=1 if p > 0 else None)
    r = seg(t, Q(4, 'ran') - .1, S(5)); x = lerp(330, 720, r); person(x, F, 550, 'run' if 0 < r < .98 else 'stand', look='woman', to=None if 0 < r < .98 else 'cheer', u=.7 * p, mood=1); licence(x + 150, 400 + 8 * math.sin(t * 6), 330 * max(.01, p), p, -.06 + .04 * math.sin(t * 5)) if p > 0 else None
def s5(t):      # inside the car: her calm at the wheel, him gripping the handle
    frect(-40, TOP - 40, W + 80, H, 0, (.10, .11, .14), 1); P.quiet += 1; box(960, 480, 1640, 330, (.30, .32, .37), 1, 16, (.13, .17, .27), 40); [frect(((i * 330 - t * 700) % 2000) - 60, 420, 120, 220, 0, (.18, .22, .33), .7) for i in range(6)]; P.quiet -= 1
    s = Q.u(t, 5, 'scared', .4, .2); j = 7 * math.sin(t * 34) * (.3 + .7 * s); person(560 + j, F + 90, 620, 'sit', look='dad', to='refuse', u=.75, mood=-1); person(1160, F + 90, 600, 'sit', look='woman', to='point', u=.75, mood=1)
    ln(560 + 180 + j * .3, 330, 560 + 330 + j * .3, 330, (.75, .76, .80), 1, 22); circle(1470, 600, 120, (.75, .76, .80), 1, 24); ln(1400, 600, 1540, 600, (.75, .76, .80), 1, 18)
    frect(-40, F + 40, W + 80, 300, 0, (.16, .17, .21), 1)
def s6(t):      # he lets go
    lot(night=.3, store=False); l = Q.u(t, 6, 'let', .5, .2); x = lerp(900, 1500, eio(seg(t, S(6) + .3, S(6) + 2.6))); stage_glow(x, F - 150, 460, GOLD, .5 * l); car(x, 620, (None, 'woman'), t=t, roll=x * .02); person(360, F, 580, 'stand', look='dad', to='cheer' if l > 0 else 'carry', u=.45 + .25 * math.sin(t * 7) if l > 0 else .8, mood=1)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): lot(store=False); car2(400, F, 620, CAR); riders(400, F, 620, ('dad', 'woman'), LOOKS); cone(880, F, 200)
