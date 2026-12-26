"""m187 28,000 bath toys at sea - 16:9, It Really Happened 26. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

KD = ('duck', 'turtle', 'beaver', 'frog')
def s0(t):      # ducks everywhere
    y = sea(1, .15); [bathtoy(150 + 235 * i, y - 34 + 14 * math.sin(t * 2 + i), 150, KD[(i * 3) % 4], 1, t + i) for i in range(8)]; seafront(1, .15); [bathtoy(230 + 300 * i, F + 40 + 16 * math.sin(t * 2.2 + i), 250, KD[i % 4], 1, t + i * 2) for i in range(4)]; boat(1520, y + 30, 420, 1, t, lambda x, yy: person(x, yy, 420, 'stand', look='sailor', face=-1, to='cheer', u=.5 + .2 * math.sin(t * 8), mood=-1))
def s1(t):      # container falls
    y = sea(1, .85); g = Q.u(t, 1, 'knocked', .9, .1); cargoship(760, y + 6, 1050, 1, t, .05 * math.sin(t * 2.2), g); n = Q.u(t, 1, 'ducks', .3, .2); [bathtoy(1330 + 125 * i, y + 40 - 120 * math.sin(math.pi * eb(k)) , 150, KD[i], k, t + i) for i, w in enumerate(('ducks', 'turtles', 'beavers', 'frogs')) for k in (Q.u(t, 1, w, .35, .1),) if k > 0]; seafront(1, .85); [ln((i * 173 + 700 * t) % 2100 - 60, 230 + (i * 97 + 900 * t) % 560, (i * 173 + 700 * t) % 2100 - 74, 264 + (i * 97 + 900 * t) % 560, (.70, .80, .90), .45, 5) for i in range(26)] if not P.glow else None; person(495, y - 128, 190, 'stand', look='captain', to='cheer', u=.6, mood=-1)
def s2(t):      # Alaska
    icebay(); k, a = Q.pop(t, 2, 'two'); person(360, F, 580, 'stand', look='hiker', to='point', u=.45 + .2 * math.sin(t * 5), mood=1); [bathtoy(lerp(2100, 700 + 270 * i, eo(seg(t, S(2) + .2 * i, S(2) + 1.6 + .2 * i))), F - 8 + 8 * math.sin(t * 3 + i), 210, KD[i], 1, t + i, -1) for i in range(4)]; text('2,000 MILES', 1200, 380, 210 * max(.01, k), GOLD, a, outline=15)
def s3(t):      # scientists with a map
    office(); person(330, F, 590, 'stand', look='engineer', to='point', u=.55 + .2 * math.sin(t * 5), mood=1); map_(1130, 500, 900, t, 0); person(1740, F, 580, 'stand', look='cook', face=-1, to='think', u=.4 + .2 * math.sin(t * 5), mood=1)
def map_(x, y, w, t, ice):
    if P.glow: return
    with on_(x, y, 0, w) as c:
        path(c, [(-.5, -.30), (.5, -.30), (.5, .30), (-.5, .30)], (.90, .86, .74), 1); path(c, [(-.47, -.27), (.47, -.27), (.47, .27), (-.47, .27)], (.42, .64, .74), 1)
        path(c, [(-.47, -.27), (-.22, -.27), (-.20, -.12, -.36, .0, -.34, .14), (-.40, .27, -.44, .27, -.47, .27)], (.62, .66, .42), 1); path(c, [(.47, -.20), (.24, -.22), (.12, -.20), (.10, -.10, .22, -.08, .26, .02), (.28, .16, .34, .24, .47, .27)], (.62, .66, .42), 1); path(c, [(-.18, -.27), (.10, -.27), (.06, -.22, -.12, -.21, -.18, -.27)], WHITE, 1)
    for i in range(3): q = (t * .28 + i / 3) % 1; g = 2.6 + q * 6.0; bathtoy(x - w * .04 + w * .20 * math.cos(g), y + w * .06 + w * .13 * math.sin(g), w * .13, KD[i], 1, t + i)
    [path(P.c, [(x - w * .04 + w * .27 * math.cos(g), y + w * .05 + w * .19 * math.sin(g)), (x - w * .04 + w * .27 * math.cos(g + .45), y + w * .05 + w * .19 * math.sin(g + .45))], WHITE, .75, 8) for g in [j * .785 + .4 * t for j in range(8)]]
def s4(t):      # into the ice
    y = sea(1, .3); g = Q.u(t, 4, 'ice', .4, .2); [iceberg(x + 14 * math.sin(t + x), y + 30, w) for x, w in ((560, 420), (1010, 540), (1560, 480))]; [bathtoy(x + 14 * math.sin(t + x), yy, 170, k, 1, t * .5 + i) for i, (x, yy, k) in enumerate(((500, y - 90, 'duck'), (960, y - 130, 'frog'), (1180, y - 60, 'turtle'), (1500, y - 120, 'duck')))]; seafront(1, .3); boat(210, y + 40, 330, 1, t, lambda x, yy: person(x, yy, 420, 'stand', look='engineer', to='point', u=.5 + .2 * math.sin(t * 5), mood=1))
def s5(t):      # fading to white
    icebay(); u = eio(seg(t, S(5) + .2, Q(5, 'white') + .3)); [bathtoy(x, F - 10 + 8 * math.sin(t * 3 + i), 330, k, 1, t + i, white=u if k == 'duck' else 0) for i, (x, k) in enumerate(((760, 'duck'), (1160, 'turtle'), (1560, 'frog')))]; person(330, F, 580, 'stand', look='hiker', to='think', u=.4 + .2 * math.sin(t * 5), mood=0); sparkles(t, 18, WHITE, .7)
def s6(t):      # the reward
    icebay(); g = Q.u(t, 6, 'hundred', .3, .1); person(420, F, 580, 'stand', look='friend', to='carry', u=.85 + .1 * math.sin(t * 6), mood=1); bathtoy(660, 500 + 10 * math.sin(t * 4), 220, 'duck', 1, t, white=.9); text('$100', 1240, 460, 380 * max(.01, g), ACC, g, outline=20); [note(1000 + 220 * i, 680 + 12 * math.sin(t * 4 + i), 190, g, .15 * math.sin(t * 3 + i), '$') for i in range(3)]
def s7(t):      # yours
    beach(); g = Q.u(t, 7, 'up', .3, .15); person(560, F, 600, 'stand', kind='you', to='point', u=.4 + .15 * math.sin(t * 4)); [bathtoy(lerp(2100, x, eo(seg(t, S(7) - .2 + .15 * i, S(7) + 1.0 + .15 * i))), F - 6 + 8 * math.sin(t * 3 + i), 250, k, 1, t + i, -1) for i, (x, k) in enumerate(((960, 'duck'), (1290, 'frog'), (1620, 'beaver')))]
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): y = sea(1, .15); [bathtoy(110 + 230 * i, y - 30, 170, KD[(i * 3 + 1) % 4], 1, i) for i in range(4)]; bathtoy(420, F + 10, 560, 'duck', 1, 1); bathtoy(840, F + 40, 270, 'turtle', 1, 1); seafront(1, .15)
