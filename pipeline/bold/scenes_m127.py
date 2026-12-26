"""m127 Home in a box - 16:9, It Really Happened 11. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def inbox(look='man', pose='sit', to='huddle', u=.35, mood=0, h=1.1): return lambda x, y, w: person(x - w * .10, y + w * .27, w * h * .55, pose, look=look, to=to, u=u, mood=mood)
def s0(t):      # a man in a box rides to the plane
    airport(); u = seg(t, 0, 2.4); j = 5 * math.sin(t * 16); x = 620 + 130 * u; frect(-40, F - 60, W + 80, 62, 0, (.22, .24, .28), 1); [circle((i * 90 + t * 60) % (W + 90) - 40, F - 30, 24, (.42, .45, .50), 1) for i in range(23)]; crate(x, F - 62 + j * .4, 720, 1, .008 * j, .62, cut=1, inside=inbox(mood=1)); sign(1560, 360, 520, 'AUSTRALIA', 1, col=(.24, .42, .34), ink=(.96, .96, .92), rot=.03 * math.sin(t * 3))
def s1(t):      # javelin, then empty pockets
    street(); m = Q.u(t, 1, 'now', .3, .1); e = Q.u(t, 1, 'money', .3, .4); th = eo(seg(t, S(1) + .3, S(1) + 1.5)); person(560, F, 580, 'stand', look='man', to='cheer' if m <= 0 else 'slump', u=(.75 - .5 * th) if m <= 0 else .5, mood=1 if m <= 0 else -1)
    if m <= 0: javelin(lerp(760, 1500, th), 420 - 130 * math.sin(math.pi * th) + 40 * th, 620, 1, lerp(-.45, .2, th))
    else: signpost(1010, F, 500 * m, 'LONDON', m); (wallet(1520, 430, 380 * max(.01, e), e), text('$0', 1520, 650, 170, RED, e, outline=13))
def s2(t):      # her birthday
    livingroom(); g = Q.u(t, 2, 'birthday', .3, .2); person(620, F, 400, 'stand', look='girl', to='cheer', u=.3 + .3 * abs(math.sin(t * 4)), mood=1); table(1220, F, 560); cake(1220, F - 150, 300 * (.9 + .1 * g), 1, t); photo(1620, F - 300, 200, 1, 'dad', person=person)
def s3(t):      # five feet, six foot one
    bareroom(); k5, a5 = Q.pop(t, 3, 'five'); k6, a6 = Q.pop(t, 3, 'six'); hit = abs(math.sin(t * 9)); crate(920, F, 520, 1, 0, .60); p = person(480, F, 520, 'stand', look='friend', to='point', u=.5 + .35 * hit * (a5 <= 0), mood=1)
    if p: ln(p[0][0], p[0][1], p[0][0] + 26, p[0][1] - 100, (.58, .38, .22), 1, 18); frect(p[0][0] - 20, p[0][1] - 130, 100, 44, 8, (.62, .66, .72), 1)
    text('5 FT', 920, 390, 160 * k5, GOLD, a5, outline=13); person(1370, F, 590, 'stand', look='man', face=-1, to='think', u=.6, mood=-1 if a6 > 0 else 0); text('6 FT 1', 1630, 440, 130 * k6, RED, a6, outline=12)
def s4(t):      # upside down in the sun
    launchpad(sky=1.0); d = Q.u(t, 4, 'upside', .5, .3); n = Q.u(t, 4, 'four', .3, .1); stage_glow(1500, 380, 300, GOLD, .6); circle(1500, 380, 110 + 6 * math.sin(t * 5), (1, .86, .42), 1); rays(1500, 380, t); crate(760, F, 680, 1, math.pi * d + .012 * math.sin(t * 20), .62, cut=1, inside=inbox(mood=-1)); k, a = Q.pop(t, 4, 'four'); text('4 HOURS', 1480, 620, 190 * k, GOLD, a, outline=14)
def rays(x, y, t): [ln(x + 150 * math.cos(q), y + 150 * math.sin(q), x + 195 * math.cos(q), y + 195 * math.sin(q), (1, .86, .42), .9, 16) for q in (t * .5 + i * math.pi / 5 for i in range(10))]
def s5(t):      # suit on, walk out
    airport(plane=False); on = t >= Q(5, 'suit') - .1; w = seg(t, Q(5, 'walked') - .2, S(6) + .2); crate(500, F, 560, 1, 0, .62, cut=1); person(lerp(900, 1250, w), F, 580, 'walk' if 0 < w < 1 else 'stand', look='boss' if on else 'man', to=None if w > 0 else 'cheer', u=0 if w > 0 else .2 + .1 * math.sin(t * 6), mood=1); k, a = Q.pop(t, 5, 'sixty'); text('60 HOURS', 500, 310, 140 * k, GOLD, a, outline=13); stage_glow(900, 480, 330, GOLD, .7 * Q.u(t, 5, 'suit', .2, .1) * (1 - w)); sign(1620, 345, 450, 'AUSTRALIA', eo(seg(t, S(5) + .2, S(5) + .5)), col=(.24, .42, .34), ink=(.96, .96, .92))
def s6(t):      # home, and the bill
    livingroom(); g = Q.u(t, 6, 'never', .35, .3); person(330, F, 580, 'stand', look='boss', to='cheer', u=.4 + .15 * math.sin(t * 6), mood=1); person(640, F, 370, 'stand', look='girl', face=-1, to='cheer', u=.55 + .35 * math.sin(t * 7), mood=1)
    if g <= 0: table(1300, F, 560); cake(1300, F - 150, 330, 1, t)
    else: c = P.c; c.save(); c.translate(1300, 480 + 420 * (1 - g)); c.rotate(-.03 + .02 * math.sin(t * 2)); frect(-310, -270, 620, 540, 8, (.96, .94, .88), 1); text('DELIVERY', 0, -185, 130, (.14, .15, .2), 1); [frect(-240, -80 + 60 * i, (480, 400, 440)[i], 18, 6, (.70, .70, .70), 1) for i in range(3)]; c.restore(); k, a = Q.pop(t, 6, 'delivery'); k2, a2 = Q.pop(t, 6, 'paid'); stamp('NEVER PAID', 1300, 610, 560, k2) if a2 > 0 else None
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): airport(plane=False); crate(520, F, 780, 1, 0, .60, cut=1, inside=inbox(mood=1, h=1.0))
