"""m83 Ray carried one photo - 16:9 story, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):
    bedroom(night=True, bed_x=1500); u = eo(seg(t, 0, .5)); stage_glow(960, F - 220, 420, GOLD, .35 * u)
    person(460, F, 560, 'stand', 'you', to='carry', u=u); wallet(960, F, 480, 1, 0, True)
    k, a = pop(t, .3)
    with at(1500, 580, k): text('1 PHOTO', 1500, 580, 130, GOLD, a, outline=14)
    ring(960, F - 220, 200, t, 1.2, .7, GOLD)
def s1(t):
    livingroom(night=.6); k, a = Q.pop(t, 1, 'wallet'); wallet(960, F, 640 * k, 1, 3, True); person(330, F, 520, 'stand', look='friend', to='carry', u=.6)
    u = Q.u(t, 1, 'found', .8); photo(960 + 20 * u, F - 250 * u - 70, 240, 1, 'mom', person=person)
def s2(t):
    livingroom(night=.6); k, a = pop(t, S(2) + .1); stage_glow(1000, F - 380, 520, GOLD, .3)
    with at(1000, F, k): photo(1000, F, 430, a, 'mom', person=person)
    frect(1440, F - 230, 260, 230, 6, (.86, .70, .42), a); poly([(1410, F - 230), (1570, F - 370), (1730, F - 230)], WHITE, a, 6, (.62, .28, .24), True); frect(1540, F - 120, 60, 120, 4, (.38, .24, .14), a); frect(1460, F - 190, 55, 55, 4, (1, .88, .45), a); stage_glow(1570, F - 150, 260, GOLD, .35)
    person(330, F, 360, 'stand', look='friend', to='point', u=.5)
def s3(t):
    livingroom(night=.6); fl = eo(seg(t, S(3) + .1, S(3) + .7)); w = abs(math.cos(fl * math.pi)) 
    with at(960, F - 380, 1): box(960, F - 290, 440 * max(.05, w), 560, (.55, .42, .25), 1, 8, (.90, .84, .68) if fl > .5 else (.62, .72, .74), 12)
    k, a = Q.pop(t, 3, 'mom')
    if fl > .6:
        for j in range(4): ln(780, F - 450 + j * 70, 1140 - 40 * (j % 2), F - 450 + j * 70, (.62, .58, .48), a, 4)
        with at(960, F - 300, k, -.08): text('Mom', 960, F - 300, 190 * k, (.10, .13, .45), a, outline=0)
        ln(820, F - 180, 1080, F - 195, (.10, .13, .45), a, 7)
    person(330, F, 400, 'stand', look='friend')
def s4(t):
    street(); building(1300, F, 360, 2, 1, (.55, .42, .30), name=''); circle(1300, F - 160, 20 + 6 * math.sin(t * 4), GOLD, 1); stage_glow(1300, F - 160, 300, GOLD, .4)
    person(1560, F, 440, 'stand', look='gran', face=-1)
    for i in range(6):
        q = (t * .4 + i / 6) % 1; cal_page(620 + q * 450, 330 + 50 * math.sin(q * 6 + i), 90, math.sin(q * math.pi), q * 4)
    person(380, F, 520, 'stand', look='dad', to='slump', u=.6)
def s5(t):
    kitchen(); y = table(960, F, 720, 170); meal(760, y, 220, .0); chair(560, F); chair(1360, F, 1, -1)
    person(560, F, 540, 'sit', look='friend', to='slump', u=.5); person(1360, F, 540, 'sit', look='dad', face=-1, to='slump', u=.5)
    u = Q.u(t, 5, 'never', .6); chair(960, F - 0, .9); photo(960, y, 260, 1, 'mom', person=person)
    ring(960, F - 200, 150, t, Q(5, 'never'), .8, RED)
def s6(t):
    kitchen(); person(420, F, 560, 'phone', look='friend', to='phone', u=1)
    u = Q.u(t, 6, 'shaky', .8); person(1500, F, 540, 'phone', look='gran', face=-1, a=max(.02, u)); phone_call(960, F, 310, 1, 'GRAN', t, t > Q(6, 'shaky'))
    stage_glow(1500, F - 300, 420, GOLD, .4 * u)
def s7(t):
    livingroom(night=.8); k, a = Q.pop(t, 7, 'carry'); stage_glow(960, F - 300, 700, GOLD, .55)
    with at(960, F, k): wallet(960, F, 760, a, 0, True)
def _w(f, i):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f, i) for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7))]
def cover(F, T): livingroom(night=.8); stage_glow(540, F - 260, 480, GOLD, .55); wallet(540, F, 820, 1, 0, True)
