"""m149 Marathon training in a suit - 16:9, Started Late 6. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def jog(t, xs, looks, h=520): [person(x, F, h, 'run', look=l, mood=0) for x, l in zip(xs, looks)]
def s0(t):      # everyone in running kit, one three-piece suit
    park(); stage_glow(960, 470, 330, GOLD, .5); u = eo(seg(t, 0, 1.2)); [person(x, F, 520, 'run', look=l, mood=0) for x, l in ((250, 'driver'), (520, 'friend'))]; person(lerp(820, 980, u), F, 600, 'walk' if u < .98 else 'stand', look='fauja', mood=1); person(1560, F, 560, 'stand', look='engineer', face=-1, to='refuse', u=.45 + .2 * math.sin(t * 6), mood=0)
def s1(t):      # the passport
    office(); k, a = Q.pop(t, 1, 'eighty'); passport(700, 480, 760, 1, lambda: person(0, 0, 900, 'stand', look='fauja', mood=1), -.04 + .015 * math.sin(t * 3)); text('89', 1480, 460, 430 * max(.01, k), GOLD, a, outline=22)
def s2(t):      # the boy who couldn't walk
    farm(); g = Q.u(t, 2, 'stick', .25, .1); w = Q.u(t, 2, 'walk', .3, .1); [person(x + 30 * math.sin(t * 2 + x), F, 420, 'run' if g <= 0 else 'point', look=l, face=f, mood=1) for x, l, f in ((330, 'villager', 1), (1520, 'villageboy', -1), (1730, 'villager', -1))]; person(930, F, 400, 'huddle', look='villageboy', mood=-1); cane(1060, F, 300, 1, .10 * math.sin(t * 3))
    if g > 0: bubble('STICK', 640, 330, 330, 150, g, tail=-1)
def s3(t):      # ten weeks to London
    park(); n = max(1, 10 - int(9.9 * seg(t, Q(3, 'ten') + .1, Q(3, 'marathon') + .3))); person(520, F, 580, 'run', look='faujarun', mood=1); person(900, F, 540, 'run', look='engineer', mood=1); cal_stack(1290, 540, 290, 4, 1, 'WEEKS', str(n)); signpost(1690, F, 330, 'LONDON', Q.u(t, 3, 'london', .3, .1))
def s4(t):      # London, 6:54
    london(); u = seg(t, S(4), Q(4, 'minutes') + .4); hh = min(6, int(1 + 6 * u * 1.02)); mm = 54 if u >= .99 else int(60 * ((u * 6.9) % 1)); finish(1100, F, 620, 560, top=f'{hh}:{mm:02d}'); person(lerp(300, 1100, eio(u)), F, 400, 'run' if u < .99 else 'cheer', look='faujarun', mood=1); [person(x, F, 470, 'cheer', look=l, face=f, u=.5, mood=1) for x, l, f in ((1590, 'woman', -1), (1750, 'driver', -1))]
def s5(t):      # at a hundred, again
    street(); k, a = Q.pop(t, 5, 'hundred'); finish(1220, F, 640, 560); person(lerp(560, 1230, eio(seg(t, S(5), Q(5, 'another') + .3))), F, 420, 'run', look='faujarun', mood=1); text('100', 480, 330, 330 * max(.01, k), GOLD, a, outline=18); sparkles(t, 20, GOLD, .7) if a > 0 else None
def s6(t):      # the record book says no
    office(); c_ = Q.u(t, 6, 'certificate', .3, .1); n = Q.u(t, 6, 'never', .25, .1); tome(1130, F, 330, 1, 'RECORDS'); person(1640, F, 580, 'stand', look='boss', face=-1, to='refuse', u=.55 + .15 * math.sin(t * 6), mood=-1); person(300, F, 580, 'stand', look='fauja', to='refuse' if n > 0 else 'stand', u=.3 + .06 * math.sin(t * 4), mood=0)
    if c_ > 0: diploma(660, 480, 400 * max(.02, c_), c_, -.05, 'BIRTH', ''); cross(660, 480, 200, n, RED, 1, 34) if n > 0 else None
def s7(t):      # older than the paperwork
    office(); g = Q.u(t, 7, 'paperwork', .3, .2); stage_glow(760, 480, 360, GOLD, .7); [frect(1160 + 14 * math.sin(i * 2.3), F - 21 * (i + 1), 330, 18, 3, (.93, .91, .84) if i % 3 else (.80, .77, .68), 1) for i in range(min(18, int((t - S(7)) * 26)))]; person(760, F, 610, 'stand', look='fauja', to='cheer', u=.25 + .12 * math.sin(t * 5), mood=1); medal(420, 500, 210, 1, '1')
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): park(); person(250, F, 470, 'run', look='driver', mood=0); stage_glow(690, F - 260, 280, GOLD, .5); person(690, F, 560, 'stand', look='fauja', mood=1)
