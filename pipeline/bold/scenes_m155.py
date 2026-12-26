"""m155 Two melons, one auction - 16:9, The Real Price 6. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def pair(x, y, r, a=1.0): melon(x - r * 1.04, y, r, a); melon(x + r * 1.04, y, r, a)
def s0(t):      # two melons on a pedestal
    hall(seats=False); stage_glow(960, 480, 360, GOLD, .7); k = 1 + .10 * math.exp(-4 * t) * math.cos(t * 16); pedestal(960, F, 540, 200); pair(960, F - 200, 104 * k); sparkles(t, 22, GOLD, .7); person(1560, F, 580, 'stand', look='boss', face=-1, to='cheer', u=.6 + .15 * math.sin(t * 7), mood=1); person(330, F, 580, 'stand', look='cook', to='refuse', u=.45 + .15 * math.sin(t * 6), mood=-1); text('$45,000', 960, 262, 160, GOLD, eo(seg(t, Q(0, 'forty') - .1, Q(0, 'forty') + .1)), outline=13)
def s1(t):      # the ordinary one
    farm(); [melon(150 + 175 * i, F + 40 + 26 * (i % 2), 62, 1) for i in range(11)]; person(480, F, 580, 'stand', look='planter', to='carry', u=.85 + .05 * math.sin(t * 4), mood=1); melon(700, F - 290, 105); n = Q.u(t, 1, 'normal', .3, .1); e = Q.u(t, 1, 'forty', .3, .1); text('$40 TO $90', 1310, 400, 220 * max(.01, e), ACC, e, outline=15)
def s2(t):      # hands go up
    hall(); g = Q.u(t, 2, 'auction', .25, .1); pedestal(560, F, 420, 200); pair(560, F - 200, 92); person(200, F, 580, 'stand', look='boss', to='point', u=.7 + .15 * math.sin(t * 7), mood=1); gavel(960, 640, 300, 1, abs(math.sin(t * 5)) if g > 0 else 0); [person(x, F, 540, 'stand', look=l, face=-1, to='cheer', u=.5 + .4 * abs(math.sin(t * 3 + i * 1.3)), mood=1) for i, (x, l) in enumerate(((1260, 'cook'), (1500, 'driver'), (1740, 'woman')))]
def s3(t):      # not for eating
    diner(name=''); e = Q.u(t, 3, 'eat', .25, .1); table(1080, F, 760); melon(1080, F - 170, 170 + 5 * math.sin(t * 5)); [ln(x, F - 170, x, F - 330, (.86, .88, .92), 1, 16) for x in (800, 1360)]; [ln(800 + q * 18, F - 330, 800 + q * 18, F - 400, (.86, .88, .92), 1, 9) for q in (-1, 0, 1)]; frect(1348, F - 430, 30, 110, 12, (.86, .88, .92), 1); person(440, F, 580, 'stand', look='boss', to='refuse', u=.5 + .15 * math.sin(t * 6), mood=0); cross(1080, F - 330, 250, e, RED, 1, 40) if e > 0 else None
def s4(t):      # a stadium, then an airport
    ap = t > Q(4, 'airport') - .25
    airport() if ap else arena(); sparkles(t, 18, GOLD, .6); stage_glow(960, 470, 320, GOLD, .6); pedestal(960, F, 520, 230); pair(960, F - 230, 112); poly([(700, F - 230), (700, F - 520), (1220, F - 520), (1220, F - 230)], (.84, .93, 1), .6, 8, None) if not P.glow else None
    [person(x, F, 550, 'stand', look=l, face=f, to='point', u=.7 + .12 * math.sin(t * 5 + x), mood=1) for x, l, f in (((330, 'captain', 1), (1610, 'girl', -1)) if ap else ((330, 'friend', 1), (1610, 'student2', -1)))]; suitcase(1810, F, 150) if ap else None
def s5(t):      # the soda company
    office(); k, a = Q.pop(t, 5, 'soda'); stage_glow(960, 470, 340, ACC, .5 * a); soda(960, F, 560 * max(.01, k), a, t); person(1420, F, 580, 'stand', look='boss', face=-1, to='cheer', u=.45 + .15 * math.sin(t * 6), mood=1); g = Q.u(t, 5, 'ten', .3, .1); sparkles(t, 14, ACC, .5); cake(480, F - 40, 380 * max(.01, g), g, t, 5); text('10', 480, 330, 230 * max(.01, g), GOLD, g, outline=15)
def s6(t):      # the price of an advert
    street(); g = Q.u(t, 6, 'advert', .3, .1); [ln(x, F - 180, x, F, (.40, .43, .50), 1, 30) for x in (780, 1500)]; frect(560, 215, 1160, 400, 14, (.30, .33, .40), 1); frect(582, 237, 1116, 356, 8, (.95, .84, .50) if g > 0 else (.16, .20, .28), 1); pair(850, 575, 122); soda(1440, 585, 330 * max(.01, g), g, t) if g > 0 else None; text('$45,000', 1370, 420, 160, WHITE, 1 - g, outline=12) if g < 1 else None; person(320, F, 580, 'stand', look='woman', to='point', u=.75 + .1 * math.sin(t * 5), mood=1)
def s7(t):      # and it worked on you
    livingroom(night=1); g = Q.u(t, 7, 'hearing', .3, .2); person(620, F, 590, 'stand', kind='you', to='phone', u=1); pair(1130, 470 + 12 * math.sin(t * 5), 100 * max(.05, g)); sparkles(t, 14, GOLD, .6); [circle(800 + 62 * i, 330 + 14 * i, 12 + 8 * i, WHITE, g) for i in range(3)]; soda(1500, F, 520 * max(.05, g), g, t)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): hall(seats=False); stage_glow(500, F - 300, 330, GOLD, .6); pedestal(500, F, 640, 230); pair(500, F - 230, 145)
