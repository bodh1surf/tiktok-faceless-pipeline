"""m181 The dog walk that made Velcro - 16:9, It Really Happened 23. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def furry(x, w, t, face=1): dog(x, F, w, 1, t, face); [burr(x + face * dx * w, F - dy * w, .085 * w, 1, i) for i, (dx, dy) in enumerate(((-.28, .52), (-.05, .60), (.12, .46), (-.16, .38)))]
def s0(t):      # man, dog, burrs
    trail(1, .06 * t); person(560, F, 600, 'walk', look='mestral', mood=0); furry(1010, 430, t); g = eb(seg(t, .3, .8)); burr(1540, 480, 190 * g, 1, .4 * math.sin(t * 2))
def s1(t):      # both covered
    trail(1, .3); g = Q.u(t, 1, 'burrs', .3, .1); k = Q.u(t, 1, 'dog', .3, .1); person(620, F, 600, 'stand', look='mestral', to='refuse', u=.4 + .2 * math.sin(t * 6), mood=-1); [burr(620 + dx, F - dy, 26 * g, 1, i) for i, (dx, dy) in enumerate(((-26, 90), (30, 150), (-6, 210), (22, 60), (-20, 280)))]; dog(1240, F, 470, 1, t, -1) if k <= 0 else furry(1240, 470, t, -1)
def s2(t):      # microscope
    lab(); g = Q.u(t, 2, 'microscope', .4, .3); table(1250, F, 620); person(640, F, 600, 'stand', look='mestral', to='point', u=.5 + .2 * math.sin(t * 5), mood=1); microscope(1250, F - 150, 330) if g > 0 else None; burr(lerp(900, 1235, eio(g)), lerp(420, F - 262, eio(g)), lerp(80, 26, g), 1, t)
def s3(t):      # hooks everywhere
    lab(); g = Q.u(t, 3, 'hooks', .4, .3); stage_glow(1130, 540, 330, ACC, .5); person(360, F, 600, 'stand', look='mestral', to='cheer' if g > 0 else 'think', u=.5 + .2 * math.sin(t * 7), mood=1); burr(1150, 540, 200 + 30 * g, 1, .12 * t, zoom=True); arrow(1580, 370, 1420, 440, g, GOLD, 1, 18, 48) if g > 0 else None
def s4(t):      # cotton wears out, nylon
    lab(); o = Q.u(t, 4, 'out', .4, .2); n = Q.u(t, 4, 'nylon', .3, .1); person(330, F, 590, 'stand', look='mestral', to='point' if n > 0 else 'slump', u=.5 + .25 * math.sin(t * 6), mood=1 if n > 0 else -1 if o > 0 else 0); hooks(1130, 540, 620, 1, t, 1 - .9 * n + .25 * o * (1 - n)); [ln(900 + 60 * i, 580 + 40 * ((t + i * .3) % 1), 915 + 60 * i, 610 + 40 * ((t + i * .3) % 1), (.92, .80, .74), 1 - ((t + i * .3) % 1), 6) for i in range(8)] if o > 0 and n <= 0 and not P.glow else None; tick(1620, 420, 110, n, ACC, n, 30) if n > 0 else None
def s5(t):      # nobody took him seriously
    office(); k, a = Q.pop(t, 5, 'years'); person(620, F, 590, 'stand', look='mestral', to='carry', u=.7 + .15 * math.sin(t * 6), mood=0); hooks(850, 500, 200, 1, t, .6); [person(x, F, 580, 'stand', look=l, face=-1, to='refuse', u=.45 + .3 * math.sin(t * 7 + x), mood=-1 if k <= 0 else 0) for x, l in ((1200, 'boss'), (1700, 'man'))]; cal_stack(1450, 440, 250 * max(.02, k), 4, a, 'YEARS', '8') if k > 0 else None
def s6(t):      # velvet and hook
    livingroom(); v, h_ = Q.u(t, 6, 'velvet', .3, .1), Q.u(t, 6, 'hook', .3, .1); person(300, F, 590, 'stand', look='mestral', to='point', u=.6 + .2 * math.sin(t * 5), mood=1); velvet(820, 500, 340 * max(.02, v), t); text('+', 1120, 500, 200, GOLD, h_, outline=14); hook(1440, 500, 330 * max(.02, h_), h_, .1 * math.sin(t * 4))
def velvet(x, y, w, t):
    if P.glow or w < 9: return
    frect(x - w / 2, y - w * .36, w, w * .72, 12, (.52, .14, .28), 1); [path(P.c, [(x - w * .4 + w * .2 * i, y - w * .34), (x - w * .34 + w * .2 * i + 8 * math.sin(t * 2 + i), y, x - w * .46 + w * .2 * i, y + w * .1, x - w * .38 + w * .2 * i, y + w * .34)], (.72, .26, .42), .8, w * .05) for i in range(5)]
def s7(t):      # you
    trail(1, .6); g = Q.u(t, 7, 'annoyed', .3, .1); person(620, F, 610, 'stand', kind='you', to='think', u=.6 + .2 * math.sin(t * 4)); furry(1160, 480, t, -1); burr(1640, 460, 120 * max(.02, g), g, t)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): trail(1, .3); furry(420, 560, 1); burr(850, F - 330, 130, 1, .3)
