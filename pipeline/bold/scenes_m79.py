"""m79 The friend who never pays - 16:9 story, bold look, second-audit objects and clothes."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
YOU = dict(kind='you'); PAL = dict(look='friend')

def s0(t):
    diner(nx=960)
    for bx, f in ((455, 1), (1465, -1)): frect(bx - 110, F - 190, 220, 190, 24, (.66, .18, .17)); frect(bx - 110 if f > 0 else bx + 40, F - 400, 70, 400, 24, (.76, .22, .20))
    person(500, F, 640, 'sit', **YOU); person(1420, F, 640, 'sit', face=-1, to='refuse' if t > .5 else None, u=0, **PAL); y = table(960, F, 660, 230)
    p = eio(seg(t, .25, 1.0)); meal(1210, y, 230); mug(880, y, 95, t=t); bill(lerp(1000, 730, p), y, 172, 1, '$38', -.08 * math.sin(p * math.pi))
    k, a = Q.pop(t, 0, 'pays'); u = seg(t, Q(0, 'pays'), Q(0, 'pays') + .9); note(lerp(560, 985, u), 430 - 60 * math.sin(u * 3.1), 230, a * (1 - .0 * u), -.2 + .3 * u)
def s1(t):
    diner(name=''); u = Q.u(t, 1, 'next', .4)
    for key_, x, f in (('dinners', 260, lambda x, a: meal(x, F, 400, a)), ('drinks', 660, lambda x, a: mug(x, F, 210, a, t=t)), ('birthdays', 1040, lambda x, a: gift(x, F, 290, a))):
        k, a = Q.pop(t, 1, key_, .15)
        with at(x, F, k): f(x, a)
    person(1530, F, 560, 'stand', face=-1, to='refuse', u=u, **PAL)
    k, a = Q.pop(t, 1, "i'll", .1)
    with at(1000, 330, k): bubble('NEXT TIME!', 1000, 330, 560, 170, a, tail=1)
def s2(t):
    livingroom(window=False); wallet(480, F, 560, cash=3 if t < Q(2, 'three') else 1); v = eo(seg(t, S(2) + .2, Q(2, 'hundred') + .2))
    for i in range(6):
        u = seg(t, S(2) + .25 * i, S(2) + .25 * i + .9)
        if 0 < u < 1: note(lerp(560, 1240, u), 420 - 150 * math.sin(u * math.pi), 200, math.sin(u * math.pi), u * 2)
    text(f'~${int(300 * v + .5)}', 1330, 440, 350, GOLD, 1, outline=16); text('8 YEARS', 1330, 690, 130, WHITE, eo(seg(t, S(2) + .1, S(2) + .4)), outline=10)
def s3(t):
    office(); door(1640, F, 230, 440, 1, WHITE, eo(seg(t, S(3) + .8, S(3) + 1.4)), True); person(360, F, 580, 'stand', look='boss', to='point', u=eo(seg(t, Q(3, 'tuesday'), Q(3, 'tuesday') + .4)))
    p = eio(seg(t, Q(3, 'lose') - .1, Q(3, 'nobody') + .3)); x = lerp(820, 1240, p); person(x, F, 560, 'slump', to='carry', u=.75, **YOU)
    bx = x + 190; y = F - 270; mug(bx + 40, y - 60, 60, t=t); pencil(bx - 40, y - 90, 130, 1, -1.2); frect(bx - 100, y - 80, 200, 150, 6, TAN); frect(bx - 100, y - 80, 200, 26, 6, shade(TAN, .75))
def s4(t):
    street(); door(1500, F, 270, 480, 1, WHITE, Q.u(t, 4, 'door', .5, .3), True); o = Q.u(t, 4, 'door', .4, 0)
    if o > 0: person(1510, F, 440, 'slump', to='stand', u=o, a=o, face=-1, **YOU)
    p = eo(seg(t, S(4), Q(4, 'door'))); x = lerp(420, 960, p); person(x, F, 560, 'walk' if p < .96 else 'stand', to='carry', u=.75, mood=1, **PAL); k, a = 1, 1
    groceries(x + 185, F - 170, 190); text('6 AM', 420, 330, 230, GOLD, eo(seg(t, S(4) + .1, S(4) + .4)) * (1 - eo(seg(t, Q(4, 'door') - .3, Q(4, 'door')))), outline=12)
def s5(t):
    y = kitchen(); w = math.sin(t * 8); person(720, F, 580, 'carry', to='push', u=.18 + .12 * w, **PAL); sink(1040, y, 460, t=t); oval(935 + 14 * w, y - 90, 88, 88, (.95, .95, .93), 1, (.62, .66, .72), 7); oval(935 + 14 * w, y - 90, 50, 50, (.86, .88, .90))
    n = 1 + int(5 * seg(t, S(5) + .2, S(5) + 1.6)); plates(1500, y, 330, n)
    d = 1 + (t > Q(5, 'three') - .05) + (t > Q(5, 'days') - .05); k, a = Q.pop(t, 5, 'stays')
    with at(330, 420, k): cal_page(330, 420, 330, a, -.05, 'DAY', str(d))
def s6(t):
    livingroom(night=.8, window=False); u = Q.u(t, 6, 'time', .4); sofa(1240, F, 760); person(1090, F, 520, 'sit', to='slump' if t < Q(6, 'spent') else None, u=.25, **YOU); person(1400, F, 520, 'sit', face=-1, to='talk' if t > Q(6, 'spent') else None, u=.0, **PAL)
    if u < 1: wallet(430, F - 60, 480, 1 - u)
    if u > 0: stage_glow(430, 500, 400, GOLD, .5 * u); circle(430, 500, 240 * u, (.12, .10, .05), u); clock(430, 500, 240 * u, t, u, GOLD, 1.0)
    h = Q.pop(t, 6, 'spent', 0)[1]; stage_glow(1240, 480, 420, GOLD, .4 * h)
def s7(t):
    livingroom(window=False); u = eo(seg(t, Q(7, 'keeping') - .1, Q(7, 'keeping') + .8)); person(460, F, 560, 'stand', to='cheer', u=u, **YOU)
    torn(1200, F, 330, u, lambda: receipt(1200, F, 300, 1, '$300'))
def s8(t):
    street(); person(300, F, 540, 'stand', look='man', to='point', u=eo(seg(t, S(8), S(8) + .4))); note(640 + 12 * math.sin(t * 3), 500, 330, 1, -.06); note(690 + 12 * math.sin(t * 3), 560, 330, 1, .05)
    o = Q.u(t, 8, 'showing', .5, .4); stage_glow(1380, 540, 480, GOLD, .55 * o); door(1380, F, 320, 520, 1, WHITE, o, True); person(1370, F, 470, 'carry', a=max(0, o), face=-1, mood=1, **PAL)
    if o > .3: groceries(1190, F - 130, 170, o)
def s9(t):
    livingroom(night=.6); person(420, F, 560, 'phone', **YOU); a2 = Q.u(t, 9, 'already', .4); person(1500, F, 560, 'phone', face=-1, to='cheer', u=a2, **PAL)
    u = eio(seg(t, S(9) + .2, S(9) + 1.4)); x = lerp(760, 1060, u); bubble('THANK YOU.', x, 400 - 20 * math.sin(t * 2), 560, 190, eo(seg(t, S(9), S(9) + .3)), ACC, INK, -1 if u < .5 else 1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
def cover(F, T): diner(name=''); stage_glow(330, F - 250, 380, GOLD, .4); receipt(320, F, 280, total='$300'); person(790, F, 500, 'refuse', look='friend', face=-1)
