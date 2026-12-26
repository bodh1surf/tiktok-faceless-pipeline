"""m259 The mountain road - 16:9, It Really Happened 41. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def swing(x, t, h=590, face=1, m=0, look='manjhi'):      # Manjhi hammering the chisel into the rock in front of him
    q = abs(math.sin(t * 5)); h1, h2, hd = person(x, F, h, 'stand', look=look, face=face, to='cheer', u=.42 + .38 * q, mood=m); hammer(h1[0], h1[1] + 30, 190, 1, face * (.9 - .9 * q)); return hd
def s0(t):      # one man, one hammer, a whole ridge
    ridge(1, 0, t); swing(420, t, 600); chisel(690, 560, 170, 1, .1); rockbits(790, 560, 190, 1, t); stage_glow(420, 480, 260, GOLD, .4); sparkles(t, 18, GOLD, .7)
def s1(t):      # the village behind the hill
    ridge(1, 0, t); g = Q.u(t, 1, 'stuck', .3, .1); [cottage(x, F, 260) for x in (230, 480)]; person(720 - 60, F, 520, 'stand', look='manjhi', to='think', u=.45 + .25 * math.sin(t * 5), mood=-1); building(1600, F, 260, 4, 1, (.34, .40, .52), 'TOWN'); cross(960, 560, 130, g, RED, 1, 32) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s2(t):      # the long way round
    ridge(1, 0, t); u = (t * .28) % 1; pts = [(200 + 1500 * k / 24, F + 40 + 120 * math.sin(math.pi * k / 24)) for k in range(25)]; [circle(x, y, 9, WHITE, 1) if not P.glow else None for x, y in pts[::1]]; person(330 , F, 560, 'walk', look='villager', mood=-1); person(540, F, 540, 'walk', look='gran', mood=-1); building(1640, F, 250, 4, 1, (.34, .40, .52), 'TOWN'); k = int(u * 24); circle(*pts[k], 24, GOLD, 1) if not P.glow else None; sparkles(t, 18, GOLD, .7)
def s3(t):      # neighbours laugh
    ridge(1, 0, t); g = Q.u(t, 3, 'laughed', .3, .1); swing(560, t, 590); chisel(720, 580, 150, 1, .1); rockbits(790, 570, 150, 1, t); [person(x, F, 560, 'stand', look=l, face=-1, to='cheer', u=.3 + .35 * g * abs(math.sin(t * 9 + x)), mood=1) for x, l in ((1450, 'villager'), (1690, 'worker'))]; bubble('HA HA!', 1450, 330, 380, 170, max(.4, g), tail=1) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s4(t):      # twenty-two years
    k, a = Q.pop(t, 4, 'twenty-two'); ridge(1, .35 * seg(t, S(4), S(5)), t); swing(420, t, 590); rockbits(740, 580, 150, 1, t); text('22 YEARS', 1290, 400, fit('22 YEARS', 780, 230) * max(.4, k), GOLD, a, outline=18); sparkles(t, 18, GOLD, .7)
def s5(t):      # they bring food and tools
    ridge(1, .45, t); g = eio(Q.u(t, 5, 'brought', .5, .1)); person(420, F, 590, 'stand', look='manjhi', to='cheer', u=.4 + .25 * math.sin(t * 7), mood=1); x = lerp(1560, 1330, g); [person(x + 230 * i, F, 560, 'stand', look=l, face=-1, to='carry', u=.75 + .12 * math.sin(t * 6 + i), mood=1) for i, l in enumerate(('villager', 'worker'))]; basket(x - 190, 590, 200, 1); hammer(x + 60, 640, 190, 1, .5); sparkles(t, 18, GOLD, .7)
def s6(t):      # broken through
    u = eo(Q.u(t, 6, 'broke', .6, .1)); ridge(1, .45 + 1.35 * u, t); [puff(960 + (i - 3) * 110, F - 60 - 90 * (i % 3) * u, 90, (.80, .64, .50), .7 * (1 - seg(t, Q(6, 'through') + .4, Q(6, 'through') + 1.2))) for i in range(7)]; person(960, F, 560, 'stand', look='manjhi', to='cheer', u=.55 + .35 * math.sin(t * 8), mood=1); [person(x, F, 540, 'stand', look=l, face=f, to='cheer', u=.45 + .35 * math.sin(t * 8 + x), mood=1) for x, l, f in ((330, 'villager', 1), (1600, 'gran', -1))]; sparkles(t, 18, GOLD, .7)
def s7(t):      # his name on it
    ridge(1, 1.8, t); g = eb(Q.u(t, 7, 'name', .35, .2)); bicycle(960, F, 330, 1, t * 5, lambda x, y: person(x, y, 420, 'sit', look='villageboy', mood=1), (.88, .32, .26)) if False else person(960, F, 520, 'walk', look='villageboy', mood=1); signpost(1500, F, 470, 'MANJHI ROAD', max(.3, g)); person(380, F, 580, 'stand', look='villager', to='cheer', u=.4 + .3 * math.sin(t * 7), mood=1); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): ridge(1, 0, 0); h1, _, hd = person(270, F, 560, 'stand', look='manjhi', to='cheer', u=.75, mood=0); hammer(h1[0], h1[1] + 30, 200, 1, .1); rockbits(700, F - 240, 200, 1, .3)
