"""m201 The town that was a trap - 16:9, It Really Happened 28. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def store(x, y, w, a=1.0, s='AGLOE'):
    if P.glow or a <= 0: return
    h = w * .62; frect(x - w / 2, y - h, w, h, 4, (.66, .44, .30), a); frect(x - w * .54, y - h - w * .20, w * 1.08, w * .22, 4, (.24, .34, .44), a); text(s, x, y - h - w * .09, fit(s, w * .9, w * .17), GOLD, a); [frect(x - w * .44 + w * .60 * i, y - h * .74, w * .27, h * .46, 4, (1, .88, .56), a) for i in range(2)]; frect(x - w * .10, y - h * .72, w * .20, h * .72, 4, (.36, .22, .16), a); [frect(x - w * .5 + w * .125 * i, y - h * .92, w * .125, h * .14, 0, ((.86, .30, .28), WHITE)[i % 2], a) for i in range(8)]
def s0(t):      # map turns into a town
    farm(); u = eb(seg(t, .5, 1.0)); roadmap(560, 480, 640, 1, t, 'AGLOE', eo(seg(t, .1, .5)), .02 * math.sin(t * 3)); arrow(920, 480, 1060, 480, 1, GOLD, 1, 18, 48); store(1400, F, 480 * max(.02, u), 1 if u > 0 else 0); person(1740, F, 540, 'stand', look='woman', face=-1, to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1); sparkles(t, 18, GOLD, .7)
def s1(t):      # the trap
    office(); g = Q.u(t, 1, 'copied', .3, .1); [person(x, F, 590, 'stand', look=l, to='point', u=.5 + .2 * math.sin(t * 5 + x), mood=1) for x, l in ((330, 'dealer'), (560, 'boss'))]; roadmap(1230, 480, 860, 1, t, 'AGLOE', eb(seg(t, S(1) + .3, S(1) + .7))); stamp('TRAP', 1230, 330, 420, g) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s2(t):      # initials
    office(); g = Q.u(t, 2, 'agloe', .3, .1); L = 'AGLOE'; person(300, F, 590, 'stand', look='dealer', to='point', u=.5 + .2 * math.sin(t * 6), mood=1); [tile(620 + 235 * i, 480 + (1 - g) * 90 * math.sin(t * 5 + i * 2), 200, q, (1 - g) * .5 * math.sin(t * 3 + i * 1.7)) for i, q in enumerate(L)]; sparkles(t, 18, GOLD, .7)
def tile(x, y, w, q, r):
    if P.glow: return
    with on_(x, y, r): frect(-w / 2, -w / 2, w, w, 16, (.93, .88, .74), 1); text(q, 0, 0, w * .78, INK, 1)
def s3(t):      # the rival has it too
    office(); g = Q.u(t, 3, 'too', .3, .1); roadmap(520, 480, 620, 1, t, 'AGLOE', 1); roadmap(1230, 480, 620, 1, t, 'AGLOE' if g > 0 else '', g, 0, (.76, .88, .92)); person(1720, F, 590, 'stand', look='major', face=-1, to='cheer' if g > 0 else 'point', u=.5 + .2 * math.sin(t * 6), mood=1); ring(1250, 480, 200, t, Q(3, 'too'), .8, RED)
def s4(t):      # there is a shop
    farm(); g = Q.u(t, 4, 'shop', .3, .15); person(420, F, 590, 'stand', look='major', to='point', u=.55 + .2 * math.sin(t * 6), mood=1); store(1180, F, 660 * max(.02, eb(g)), 1 if g > 0 else 0) if g > 0 else signpost(1180, F, 330, 'ROSCOE'); sparkles(t, 18, GOLD, .7)
def s5(t):      # they got the name off a map
    farm(); person(480, F, 580, 'stand', look='man', to='carry', u=.8 + .1 * math.sin(t * 6), mood=1); roadmap(860, 440, 470, 1, t, 'AGLOE', Q.u(t, 5, 'name', .3, .1)); store(1470, F, 520); sparkles(t, 18, GOLD, .7)
def s6(t):      # gone
    farm(); g = Q.u(t, 6, 'closed', .5, .1); o = eio(Q.u(t, 6, 'off', .6, .2)); store(620, F, 520, 1 - .75 * g); sign(620, F - 200, 260, 'CLOSED', g) if g > 0 else None; roadmap(1400, 470, 640, 1, t, 'AGLOE' if o < .5 else '', 1 - o); person(1010, F, 560, 'stand', look='man', to='slump', u=.35 + .2 * math.sin(t * 5), mood=-1)
def s7(t):      # a lie with an address
    farm(); g = Q.u(t, 7, 'address', .3, .15); stage_glow(1130, 500, 380, GOLD, .7 * g); person(420, F, 600, 'stand', kind='you', to='point', u=.45 + .15 * math.sin(t * 5)); store(1130, F, 620); mailbox(1640, F, 200, g) if g > 0 else None; sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): farm(); roadmap(330, F - 260, 520, 1, 1, 'AGLOE', 1, -.05); store(790, F, 360)
