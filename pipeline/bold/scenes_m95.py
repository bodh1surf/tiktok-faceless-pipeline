"""m95 He taught her to drive in one lot - 16:9, People You Know 7."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def ride(x, w, t, dad, mia, roll=0.0, turn=0.0): b = 2 * math.sin(t * 9); cabrio(x, F + b, w, [p for p in (dad, mia) if p], roll=roll, person=person, t=t, turn=turn)
DAD = dict(look='dad', mood=1); MIA = dict(look='woman', to='point', u=.68)

def s0(t):      # both of them in the open car, heading for a cone
    lot(store=False); x = lerp(620, 740, seg(t, 0, 2.0)); w = math.sin(t * 5); ride(x, 980, t, dict(DAD, to='point', u=.55 + .15 * w), MIA, t * 5, .5 * w); k, a = pop(t, .1); cone(1570, F, 270 * k, a); ring(1570, F - 170, 200, t, .5, .6, GOLD)
def s1(t):      # Sundays, then the closed store
    c = Q(1, 'empty') - .4
    if t < c: street(); x = lerp(480, 760, seg(t, S(1), c)); ride(x, 900, t, DAD, MIA, t * 8, .2 * math.sin(t * 4)); k, a = Q.pop(t, 1, 'sunday'); cal_page(1560, 480, 340 * k, a, .04 * math.sin(t * 4), 'SUN', 'SUN'); return
    lot(); x = lerp(420, 620, eo(seg(t, c, S(2)))); ride(x, 900, t, DAD, MIA, x * .02); k, a = Q.pop(t, 1, 'closed'); boxed('CLOSED', 1440, 470, 460 * k, 160 * k, 135, RED, a, 20, edge=RED, fill=(.12, .05, .05))
def s2(t):      # 52 times round the same cones
    lot(store=False); n = 1 + int(51 * eo(seg(t, S(2), S(2) + 1.6))); u = seg(t, S(2), S(3)); [cone(x, F, 110) for x in (1250, 1500, 1750)]; ride(lerp(480, 640, u), 880, t, dict(DAD, to='talk', u=.5 + .4 * math.sin(t * 5)), MIA, t * 7, .6 * math.sin(t * 5))
    text(str(n), 1420, 385, 280, GOLD, 1, outline=16); text('SUNDAYS', 1420, 560, 125, WHITE, 1, outline=10)
def s3(t):      # the cone flies; he stays calm; again
    lot(store=False); h = Q(3, 'hit'); g = Q.u(t, 3, 'again', .4, .1); x = lerp(480, 640, eio(seg(t, S(3), h + .2))); x = lerp(x, 560, g); q = seg(t, h, h + 1.0); o = t > h
    ride(x, 960, t, dict(DAD, to='talk', u=.8 * g), dict(look='woman', to='refuse' if o and g < .5 else 'point', u=.85, mood=-1 if o and g < .5 else None), x * .02)
    if q < 1: cone(lerp(1270, 1530, q), F - 330 * math.sin(q * math.pi), 230, 1, q * 5.0)
    else: cone(1530, F - 70, 230, 1, 1.45)
    if g > 0: bubble('AGAIN.', x + 520, 380, 430 * (.8 + .2 * g), 160, g)
def s4(t):      # she passed
    lot(store=False); p = Q.u(t, 4, 'passed', .4, .15); cabrio(1570, F, 560); person(1130, F, 560, 'stand', look='dad', to='cheer', u=.6 * p, mood=1 if p > 0 else None)
    r = seg(t, Q(4, 'ran') - .1, S(5)); x = lerp(330, 600, r); person(x, F, 560, 'run' if 0 < r < .98 else 'stand', look='woman', to=None if 0 < r < .98 else 'cheer', u=.7 * p, mood=1)
    if p > 0: licence(x + 305, 480 + 8 * math.sin(t * 6), 360 * p, p, -.06 + .04 * math.sin(t * 5))
def s5(t):      # inside: she smiles at the wheel, he hangs on to the handle
    frect(-40, TOP - 40, W + 80, H, 0, (.10, .11, .14), 1); P.quiet += 1; box(960, 480, 1640, 330, (.30, .32, .37), 1, 16, (.13, .17, .27), 40); [frect(((i * 330 - t * 700) % 2000) - 60, 420, 120, 220, 0, (.18, .22, .33), .7) for i in range(6)]; P.quiet -= 1
    s = Q.u(t, 5, 'scared', .4, .2); j = 7 * math.sin(t * 34) * (.3 + .7 * s); ln(655 + j, 330, 655 + j, 420, (.75, .76, .80), 1, 14); ln(600 + j, 425, 712 + j, 425, (.75, .76, .80), 1, 26); person(560 + j, F + 90, 620, 'sit', look='dad', to='refuse', u=.75, mood=-1); person(1160, F + 90, 600, 'sit', look='woman', to='point', u=.75, mood=1); wheel3(1480, 590, 130, 1, .35 * math.sin(t * 3))
    if s > 0: text('!', 330, 480, 300 * s, GOLD, s, outline=14)
    frect(-40, F + 40, W + 80, 300, 0, (.16, .17, .21), 1)
def s6(t):      # his hand is on her door; he lets go and she drives off
    lot(night=.3, store=False); l = Q.u(t, 6, 'let', .5, .2); go = eio(seg(t, Q(6, 'let'), Q(6, 'let') + 1.3)); x = lerp(960, 1270, go); stage_glow(x, F - 200, 460, GOLD, .5 * l)
    ride(x, 960, t, None, dict(look='woman', to='point' if l < .5 else 'cheer', u=.8 if l < .5 else .55 + .2 * math.sin(t * 7), mood=1), x * .02); person(lerp(430, 330, go), F + 8, 590, 'stand', look='dad', to='push' if l <= 0 else 'cheer', u=.62 if l <= 0 else .5 + .2 * math.sin(t * 7), mood=-1 if l <= 0 else 1)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): lot(store=False); cabrio(420, F, 740, [DAD, MIA], person=person); cone(930, F, 200)
