"""m199 The flask that stayed together - 16:9, It Really Happened 27. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # dropped, cracked, still one piece
    lab(); u = seg(t, .15, .8); y = lerp(330, F - 165, u * u) - 60 * abs(math.sin(max(0, t - .8) * 5)) * math.exp(-3 * max(0, t - .8)); person(560, F, 600, 'stand', look='chemist', to='cheer', u=.4 + .25 * math.sin(t * 8), mood=-1 if t < 1.4 else 1); flask(1080, y, 330, 1, .25 * math.sin(t * 6) * math.exp(-t), eo(seg(t, .75, 1.2))); sparkles(t, 18, GOLD, .7)
def s1(t):      # off the desk
    lab(); k = seg(t, Q(1, 'knocked') - .1, Q(1, 'knocked') + .7); person(520, F, 600, 'stand', look='chemist', to='refuse' if k > 0 else 'point', u=.4 + .2 * math.sin(t * 6), mood=-1 if k > 0 else 0); desk(1000, F, 520); flask(lerp(1130, 1450, k), lerp(F - 152 - 128, F - 128, k * k), 280, 1, 1.4 * k); sparkles(t, 18, GOLD, .7)
def s2(t):      # cracked, but together
    lab(); g = Q.u(t, 2, 'together', .3, .1); stage_glow(1080, 510, 330, ACC, .5 * g); person(420, F, 600, 'stand', look='chemist', to='cheer' if g > 0 else 'think', u=.45 + .2 * math.sin(t * 6), mood=1 if g > 0 else 0); flask(1080, 500, 470, 1, .05 * math.sin(t * 3), seg(t, S(2), Q(2, 'over') + .2)); sparkles(t, 18, GOLD, .7)
def s3(t):      # the film
    lab(); g = Q.u(t, 3, 'film', .5, .5); person(420, F, 600, 'stand', look='chemist', to='point', u=.55 + .2 * math.sin(t * 5), mood=1); flask(1080, 500, 470, 1, .05 * math.sin(t * 3), 1, g); arrow(1560, 330, 1310, 440, g, GOLD, 1, 18, 48) if g > 0 else None
def s4(t):      # a car crash in the news
    livingroom(); g = Q.u(t, 4, 'crash', .3, .1); person(430, F, 600, 'stand', look='chemist', to='slump' if g > 0 else 'carry', u=.4 + .25 * math.sin(t * 5), mood=-1); newspaper(820, 500, 330, 1, 'CAR CRASH', .05 * math.sin(t * 3)); car2(1460, F, 520, (.62, .26, .24)) ; cone(1130, F, 130, g); sparkles(t, 18, GOLD, .7)
def s5(t):      # the sandwich
    lab(); g = eio(Q.u(t, 5, 'plastic', .6, -.2)); person(360, F, 600, 'stand', look='chemist', to='push' if g < 1 else 'cheer', u=.3 + .2 * math.sin(t * 6), mood=1); stage_glow(1130, 500, 360, GOLD, .4); glasslayers(1130, 510, 760, 1, g); sparkles(t, 18, GOLD, .7)
def s6(t):      # slow and dear
    factory(); g = Q.u(t, 6, 'cheap', .3, .1); person(420, F, 590, 'stand', look='worker', to='push', u=.3 + .2 * math.sin(t * 5), mood=-1); table(880, F, 520); glasslayers(880, F - 200, 340, 1, 1); clock(1440, 480, 170, t, 1, WHITE, 5) if g <= 0 else saletag(1440, 480, 420, '', '$$$', g, .05 * math.sin(t * 4))
def s7(t):      # your windshield
    street(); g = Q.u(t, 7, 'sandwich', .3, .1); windscreen(1060, 480, 1060, 1, t); person(330, F, 600, 'stand', look='chemist', to='point', u=.5 + .2 * math.sin(t * 5), mood=1); glasslayers(1390, 420, 300 * max(.02, g), g, 1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): lab(); stage_glow(560, F - 260, 330, GOLD, .5); flask(560, F - 250, 480, 1, .06, 1, 1)
