"""m163 The forest man - 16:9, It Really Happened 20. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # one man, a whole forest
    u = eo(seg(t, 0, 1.5)); sandbar(1, .25 + .75 * u); stage_glow(760, 480, 300, GOLD, .5); person(760, F, 600, 'walk' if u < 1 else 'stand', look='payeng', mood=1); plant(1000, F, 200, 1, 1); elephant(lerp(2300, 1500, u), F, 560, 1, t, -1)
    sparkles(t, 18, GOLD, .7)
def s1(t):      # bare sand
    sandbar(1, 0); person(460, F, 590, 'stand', look='payeng', to='slump', u=.3 + .22 * math.sin(t * 5), mood=-1); [snake(820 + 300 * i + 22 * math.sin(t * 4 + i), F - 6 + 26 * (i % 2), 330, 1, ((.30, .44, .22), (.62, .36, .20))[i % 2]) for i in range(4)]; stage_glow(1480, 330, 260, GOLD, .7); [ln(1400 + 60 * i, 420 + 20 * math.sin(t * 5 + i), 1400 + 60 * i, 520 + 20 * math.sin(t * 5 + i), (1, .84, .5), .35, 9) for i in range(5)]
    sparkles(t, 18, GOLD, .7)
def s2(t):      # the first bamboo
    sandbar(1, 0); g = Q.u(t, 2, 'bamboo', .8, .2); person(660, F, 580, 'kneel', look='payeng', to='push', u=.25 + .22 * math.sin(t * 6), mood=0); [bamboo(960 + 210 * i, F, 420 * eb(cl(g * 1.5 - .16 * i)), t + i) for i in range(4)]
    sparkles(t, 18, GOLD, .7)
def bamboo(x, y, h, t):
    if P.glow or h < 6: return
    for j in range(3): sw = 8 * math.sin(t * 1.6 + j); ln(x + 24 * j, y, x + 24 * j + sw * 2, y - h * (.8 + .1 * j), (.42, .60, .28), 1, 13); [ln(x + 24 * j + sw * q * 2, y - h * q, x + 24 * j + sw * q * 2 + (48 if (j + k) % 2 else -48), y - h * q - 26, (.36, .62, .30), 1, 10) for k, q in enumerate((.35, .52, .70))]
def s3(t):      # forty years
    u = seg(t, S(3), Q(3, 'years') + .2); sandbar(1, .15 + .6 * u); person(480, F, 590, 'walk', look='payeng', mood=1); cal_stack(1280, 500, 330, 5, 1, 'YEARS', str(int(lerp(28, 39, u))))
def s4(t):      # thirteen hundred acres
    u = eio(seg(t, Q(4, 'thirteen') - .4, Q(4, 'acres') + .2)); sandbar(1, .75 + .25 * u); person(400, F, 580, 'stand', look='payeng', to='cheer', u=.45 + .2 * math.sin(t * 6), mood=1); text(f'{int(lerp(900, 1300, u)):,}', 1200, 330, 290, GOLD, 1, outline=20); text('ACRES', 1200, 580, 170, WHITE, 1, outline=13)
    sparkles(t, 18, GOLD, .7)
def s5(t):      # shocked foresters
    sandbar(1, 1); g = Q.u(t, 5, 'shocked', .25, .1); [person(x, F, 580, 'stand' if g > 0 else 'walk', look='forester', to='cheer' if g > 0 else None, u=.6 + .3 * math.sin(t * 9 + x), mood=-1 if g > 0 else 0) for x in (420, 700)]; signpost(1230, F, 330, 'FOREST'); person(1620, F, 580, 'stand', look='payeng', face=-1, to='refuse', u=.35 + .22 * math.sin(t * 6), mood=1)
def s6(t):      # elephants, tigers
    sandbar(1, .8); e = eo(seg(t, S(6) - .1, S(6) + .9)); g = Q.u(t, 6, 'tigers', .6, .4); person(270, F, 580, 'stand', look='payeng', to='cheer', u=.4 + .15 * math.sin(t * 6), mood=1); elephant(lerp(2200, 1330, e), F, 660, 1, t, -1); tiger(lerp(-300, 720, eo(g)), F, 460, 1, t * 1.4, 1) if g > 0 else None
def s7(t):      # boat, then bike
    sandbar(1, .55); k = t > Q(7, 'then') - .1
    if not k: boat(lerp(500, 1150, seg(t, S(7), Q(7, 'then'))), F - 6, 720, 1, t, lambda x, y: (person(x - 60, y, 500, 'stand', look='payeng', to='push', u=.25 + .15 * math.sin(t * 4), mood=1), ln(x + 40, y - 330, x + 260, y + 70, (.72, .54, .34), 1, 14)))
    else: u = t - Q(7, 'then'); bicycle(600 + 320 * u, F, 640, 1, t, lambda x, y: person(x - 6, F - 146, 540, 'sit', look='payeng', to='carry', u=.72, mood=1), (.26, .50, .66)); elephant(1660, F, 420, 1, t, -1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): sandbar(1, .9); elephant(640, F, 600, 1, 1); stage_glow(200, F - 260, 230, GOLD, .5); person(200, F, 540, 'stand', look='payeng', mood=1)
