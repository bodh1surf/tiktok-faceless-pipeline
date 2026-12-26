"""m273 The noodle inventor - 16:9, Started Late 16. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def an(x, t, h=590, face=1, to='carry', m=0, u=None): return person(x, F, h, 'stand', look='ando', face=face, to=to, u=.6 + .2 * math.sin(t * 6) if u is None else u, mood=m)
def s0(t):      # empty wallet turns to noodles
    kitchen(); g = Q.u(t, 0, 'noodles', .4, .5); an(420, t, 600, 1, 'refuse' if g <= 0 else 'cheer', -1 if g <= 0 else 1, .4 + .3 * math.sin(t * 7)); (wallet(1050, 560, 460, 1, 0) if g <= 0 else ramenbowl(1080, F, 600 * max(.6, g), 1, t)); sparkles(t, 18, GOLD, .7)
def s1(t):      # money flies off
    office(); an(420, t, 590, 1, 'slump', -1, .4 + .25 * math.sin(t * 6)); [note(800 + 170 * i + 260 * ((t * .5 + i * .2) % 1), 640 - 330 * ((t * .5 + i * .2) % 1), 330, 1 - ((t * .5 + i * .2) % 1), .3 * math.sin(t * 3 + i), '') for i in range(5)]; sparkles(t, 18, GOLD, .7)
def s2(t):      # shed
    farm(1, 1); g = eb(Q.u(t, 2, 'shed', .4, .2)); cottage(560, F, 420) if False else house2(470, F); shed(1180, F, 520 * max(.5, g), max(.3, g)); an(820, t, 560, 1, 'point', 1, .5 + .25 * math.sin(t * 7)); sparkles(t, 18, GOLD, .7)
def house2(x, y): cottage(x, y, 430)
def s3(t):      # four hours a night, a year
    k, a = Q.pop(t, 3, 'four'); farm(1, 1); shed(1280, F, 560); clock(700, 460, 150, t, 1, WHITE, 1.2); an(300, t, 570, 1, 'slump', -1, .3 + .25 * math.sin(t * 4)); text('4 H', 1000, 400, 1, GOLD, 0) if False else None; moon2(1700, 330); sparkles(t, 18, GOLD, .7)
def moon2(x, y): circle(x, y, 56, (.96, .94, .82), 1) if not P.glow else None
def s4(t):      # wet noodles
    kitchen(); an(420, t, 600, 1, 'refuse', -1, .45 + .3 * math.sin(t * 7)); noodlebrick(1100, 480, 560, 1, .03 * math.sin(t * 4), 1, t); sparkles(t, 18, GOLD, .7)
def s5(t):      # wife frying tempura
    kitchen(); g = Q.u(t, 5, 'tempura', .3, .2); tempura(1160, F, 480, 1, t); person(1640, F, 580, 'stand', look='masako', face=-1, to='carry', u=.65 + .2 * math.sin(t * 7), mood=1); an(420, t, 600, 1, 'think', 0, .5 + .25 * math.sin(t * 5)); bulb2(640, 330, g); sparkles(t, 18, GOLD, .7)
def bulb2(x, y, g):
    if g <= 0 or P.glow: return
    circle(x, y, 62 * g, (1, .88, .44), 1); frect(x - 24, y + 50, 48, 38, 8, (.60, .64, .72), g); [ln(x + 84 * math.cos(k), y + 84 * math.sin(k), x + 120 * math.cos(k), y + 120 * math.sin(k), (1, .88, .44), g, 9) for k in (-3.1, -2.5, -.65, 0)]
def s6(t):      # noodles into the oil
    kitchen(); g = Q.u(t, 6, 'worked', .3, .1); u = eio(Q.u(t, 6, 'fried', .5, .1)); wok(1100, t); noodlebrick(1100, lerp(330, 470, u) + 6 * math.sin(t * 8), 300, 1, .05 * math.sin(t * 6), 0, t); an(440, t, 600, 1, 'carry' if g <= 0 else 'cheer', 1, .6 + .3 * math.sin(t * 8)); tick(1590, 480, 120, g, ACC, 1, 34) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def wok(x, t): tempura(x, F, 560, 1, t)
def s7(t):      # 48 years / minutes
    kitchen(); k, a = Q.pop(t, 7, 'forty-eight'); m = Q.u(t, 7, 'minutes', .3, .1); an(350, t, 600, 1, 'cheer', 1, .4 + .3 * math.sin(t * 7)); text('48', 760, 420, 280 * max(.4, k), GOLD, a, outline=18); text('YEARS', 760, 620, 130, WHITE, a, outline=11); ramenbowl(1320, F, 560, 1, t); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): kitchen(); person(230, F, 550, 'stand', look='ando', to='cheer', u=.6, mood=1); ramenbowl(670, F, 480, 1, 0)
