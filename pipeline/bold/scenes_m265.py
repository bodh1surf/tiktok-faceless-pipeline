"""m265 The leftovers spa - 16:9, It Really Happened 44. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def dip(x, y, look, t, h=560, to='cheer', m=1, face=1):      # someone up to the chest in the blue water
    if P.glow: return
    P.c.save(); P.c.rectangle(-40, 0, W + 80, y); P.c.clip(); person(x, y + h * .50, h, 'stand', look=look, face=face, to=to, u=.35 + .25 * math.sin(t * 5 + x), mood=m); P.c.restore(); q = (t * .6 + x * .001) % 1; c = P.c; c.save(); c.translate(x, y); c.scale(1, .16); c.new_path(); c.arc(0, 0, 90 + 70 * q, 0, 7); c.restore(); rgba(WHITE, .7 * (1 - q)); c.set_line_width(7); c.stroke()
def s0(t):      # bathers with the plant behind
    lava(1, t, 1); powerplant(1380, F - 26, 640, 1, t, 0); [dip(x, F + 6, l, t, 560, 'cheer', 1, f) for x, l, f in ((330, 'woman', 1), (640, 'man', -1), (910, 'friend', 1))]; sparkles(t, 18, GOLD, .7)
def s1(t):      # hot water from underground
    lava(1, t, 0); powerplant(1160, F - 26, 700, 1, t, 0); person(330, F, 580, 'stand', look='engineer', to='point', u=.5 + .25 * math.sin(t * 6), mood=1); pipe(1000, t); sparkles(t, 18, GOLD, .7)
def pipe(x, t):
    if P.glow: return
    frect(x - 40, F - 30, 80, 330, 0, (.40, .44, .52), 1); frect(x - 26, F - 30, 52, 330, 0, (.92, .44, .24), 1); [path(P.c, [(x - 16, F + 280 - (t * 230 + i * 80) % 300 + 20), (x, F + 280 - (t * 230 + i * 80) % 300), (x + 16, F + 280 - (t * 230 + i * 80) % 300 + 20)], (1, .84, .50), 1, 9) for i in range(4)]
def s2(t):      # lets it run out over the lava
    u = seg(t, Q(2, 'run'), S(3)); lava(1, t, .30 + .25 * u); powerplant(760, F - 26, 760, 1, t, 1); person(260, F, 560, 'stand', look='engineer', to='refuse', u=.3 + .2 * math.sin(t * 6), mood=0) if False else person(1650, F, 570, 'stand', look='engineer', face=-1, to='point', u=.5 + .25 * math.sin(t * 6), mood=0); sparkles(t, 18, GOLD, .7)
def s3(t):      # it doesn't drain
    u = seg(t, S(3), S(4)); lava(1, t, .55 + .30 * u); g = Q.u(t, 3, 'drain', .3, .1); [circle(420 + 240 * i + 30 * math.sin(t * 2 + i), F + 70 + 40 * math.sin(t * 3 + i * 2), 30, WHITE, .9) if not P.glow else None for i in range(5)]; person(1500, F - 10, 580, 'stand', look='engineer', face=-1, to='think', u=.5 + .25 * math.sin(t * 5), mood=-1); text('?', 1080, 470, 260 * max(.4, g), GOLD, g, outline=16) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s4(t):      # milky blue lake
    g = eo(Q.u(t, 4, 'lake', .5, .3)); lava(1, t, .85 + .15 * g); powerplant(1450, F - 26, 480, 1, t, 0); person(470, F - 6, 590, 'stand', look='woman', to='cheer', u=.4 + .35 * math.sin(t * 7), mood=1); stage_glow(1000, F + 40, 330, (.60, .90, 1), .5); sparkles(t, 18, GOLD, .7)
def s5(t):      # they climb in
    lava(1, t, 1); g = eio(Q.u(t, 5, 'climbed', .7, .1)); dip(520, F + 6, 'man', t, 560); dip(lerp(860, 860, g), F + 6 , 'nonna', t, lerp(1, 560, 1)) if g > .5 else person(lerp(1160, 900, g * 2), F - 10, 560, 'walk', look='nonna', face=-1, mood=1); person(1520, F - 6, 570, 'stand', look='woman', face=-1, to='think', u=.45 + .25 * math.sin(t * 5), mood=1); sparkles(t, 18, GOLD, .7)
def s6(t):      # skin got better
    lava(1, t, 1); g = Q.u(t, 6, 'better', .4, .1); arm(1060, 500, t, g); dip(480, F + 6, 'man', t, 580, 'cheer', 1); tick(1590, 480, 120, g, ACC, 1, 34) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def arm(x, y, t, g):
    if P.glow: return
    path(P.c, [(x - 330, y + 70), (x + 180, y + 10)], (.95, .80, .68), 1, 150); path(P.c, [(x + 180, y + 10), (x + 300, y - 10)], (.95, .80, .68), 1, 120); [path(P.c, [(x + 330, y - 40 + 26 * i), (x + 410, y - 58 + 30 * i)], (.95, .80, .68), 1, 30) for i in range(4)]; [circle(x - 280 + 82 * i, y + 62 - 11 * i + 34 * math.sin(i * 2.2), 26 - 5 * (i % 3), (.88, .40, .36), 1 - g) for i in range(7)]
def s7(t):      # tourists fly in
    lava(1, t, 1); u = seg(t, S(7), S(7) + 2.2); jumbo(lerp(260, 1250, u), lerp(330, 400, u), 460, 1, .05); [dip(x, F + 6, l, t, 550, 'cheer', 1, f) for x, l, f in ((360, 'friend', 1), (690, 'woman', 1), (1020, 'student', -1), (1350, 'nonna', -1), (1660, 'man', -1))]; sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): lava(1, 0, 1); powerplant(660, F - 26, 520, 1, 1, 0); dip(270, F + 6, 'woman', 0, 540, 'cheer', 1, 1); dip(620, F + 6, 'man', 1, 520, 'cheer', 1, -1)
