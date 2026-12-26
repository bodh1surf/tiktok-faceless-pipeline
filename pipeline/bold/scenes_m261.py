"""m261 The lost cave - 16:9, It Really Happened 42. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def ho(x, t, h=560, face=1, to='point', u=None, m=0): return person(x, F, h, 'stand', look='hokhanh', face=face, to=to, u=.45 + .25 * math.sin(t * 6) if u is None else u, mood=m)
def s0(t):      # tiny man, giant cave
    bigcave(1, t); g = Q.u(t, 0, 'lost', .3, .1); ho(420, t, 560, 1, 'cheer' if g <= 0 else 'refuse', None, 1 if g <= 0 else -1); text('?', 1160, 520, 380 * max(.4, g), GOLD, g, outline=20) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s1(t):      # storm in the jungle
    jungle(1, .7); rain(t); g = Q.u(t, 1, 'storm', .25, .1); bolt(1450, 400, 230, .5 + .5 * abs(math.sin(t * 11))) if g > 0 else None; person(lerp(500, 900, seg(t, S(1), S(2))), F, 580, 'run', look='hokhanh', mood=-1); sparkles(t, 18, GOLD, .7)
def rain(t): [ln((i * 137 + 260 * t) % W, 310 + (i * 91 + 1100 * t) % 460, (i * 137 + 260 * t) % W - 22, 370 + (i * 91 + 1100 * t) % 460, (.70, .82, .94), .7, 5) for i in range(34)] if not P.glow else None
def s2(t):      # wind roaring out
    jungle(1, .5); cavemouth(1230, F, 590, 1, t); person(420, F, 580, 'stand', look='hokhanh', to='refuse', u=.45 + .3 * math.sin(t * 9), mood=-1); [leafy(1000 - ((t * 420 + i * 170) % 760), 470 + 60 * i, t + i) for i in range(4)]; sparkles(t, 18, GOLD, .7)
def leafy(x, y, t): leaf(x, y, 54, math.sin(t * 6) * .8, (.44, .66, .32), 1) if not P.glow else None
def s3(t):      # goes home
    jungle(1, .5); u = seg(t, S(3), S(4)); cavemouth(1420, F, 560, 1, t, .7); person(lerp(960, 560, u), F, 580, 'walk', look='hokhanh', face=-1, mood=-1); sparkles(t, 18, GOLD, .7)
def s4(t):      # seventeen years
    jungle(1, .3); k, a = Q.pop(t, 4, 'seventeen'); ho(420, t, 580, 1, 'think', None, -1); text('?', 760, 460, 230, WHITE, 1 - a, outline=14) if a < 1 else None; text('17 YEARS', 1190, 450, fit('17 YEARS', 860, 260) * max(.4, k), GOLD, a, outline=18); sparkles(t, 18, GOLD, .7)
def s5(t):      # jungle inside
    g = eo(Q.u(t, 5, 'jungle', .7, .1)); bigcave(1, t, max(.25, .25 + .95 * g)); ho(380, t, 540, 1, 'cheer', None, 1); sparkles(t, 18, GOLD, .7)
def s6(t):      # a jumbo jet through it
    bigcave(1, t); u = seg(t, S(6), S(7)); jumbo(lerp(620, 1420, u), 440 + 14 * math.sin(t * 2), 620, 1, .02 * math.sin(t * 3)); ho(280, t, 540, 1, 'cheer', .5 + .35 * math.sin(t * 9), 1); sparkles(t, 18, GOLD, .7)
def s7(t):      # you at the dark mouth
    jungle(1, .4); g = Q.u(t, 7, 'scary', .3, .1); cavemouth(1230, F, 590, 1, t); [circle(1236 + dx, 600, 17 * (.3 + .7 * (abs(math.sin(t * 1.3)) > .12)), GOLD, g) if not P.glow and g > 0 else None for dx in (-44, 44)]; person(480, F, 610, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): jungle(1, .4); cavemouth(660, F, 620, 1, .4); person(210, F, 540, 'stand', look='hokhanh', to='refuse', u=.6, mood=-1)
