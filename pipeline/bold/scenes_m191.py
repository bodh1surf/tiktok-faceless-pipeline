"""m191 Ten minutes, two lies - 16:9, What People Really Do 24. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

PR = ((640, 'student', 1), (1240, 'cook', -1))
def pair(t, talk=True, m=1): [chair(x - 10 * f, F, 1, f) for x, l, f in PR]; [person(x, F, 540, 'sit', look=l, face=f, to='talk' if talk else None, u=.4 + .3 * math.sin(t * 6 + x), mood=m) for x, l, f in PR]
def nose(x, y, f, k):
    if P.glow or k <= 0: return
    path(P.c, [(x, y - 12), (x + f * 190 * k, y), (x, y + 12)], (.95, .80, .66), 1)
def s0(t):      # chat, and noses growing
    office(); k = eo(seg(t, .3, 1.4)); pair(t); nh = [person(x, F, 540, 'sit', look=l, face=f, to='talk', u=.4 + .3 * math.sin(t * 6 + x), mood=1)[2] for x, l, f in PR]; [nose(h[0] + f * 50, h[1] + 14, f, k * (.8 + .1 * math.sin(t * 5))) for h, (x, l, f) in zip(nh, PR)]; clock(1660, 440, 150, t, 1, WHITE, 4)
def s1(t):      # hidden camera
    office(); g = Q.u(t, 1, 'camera', .4, .2); pair(t); plant(1640, F, 330, 1, 1); plant(250, F, 300, 1, 1); cctv(1610, 440, 260 * max(.02, g), g, t, -1); [path(P.c, [(1480, 440), (420, 330), (420, 700)], RED, .10 * g)] if not P.glow else None
def s2(t):      # marking lies
    office(); g = Q.u(t, 2, 'lie', .3, .1); tv(1050, F, 680, 1, 0); shot(1050, F - 335, t); person(420, F, 590, 'stand', look='student', to='point', u=.5 + .2 * math.sin(t * 6), mood=0); [flag(1440 + 130 * i, 430, max(0, Q.u(t, 2, w, .2, .1)), t + i) for i, w in enumerate(('marked', 'every', 'lie'))]
def shot(x, y, t):
    if P.glow: return
    frect(x - 268, y - 140, 536, 282, 8, (.16, .20, .28), 1); [person(x + dx, y + 140, 235, 'stand', look=l, face=f, to='talk', u=.4 + .3 * math.sin(t * 6 + dx), mood=1) for dx, l, f in ((-150, 'student', 1), (150, 'cook', -1))]
def flag(x, y, k, t):
    if P.glow or k <= 0: return
    ln(x, y + 90, x, y - 60, (.86, .88, .92), 1, 8); path(P.c, [(x, y - 60), (x + 100 * k, y - 34 + 6 * math.sin(t * 6)), (x, y - 6)], RED, 1)
def s3(t):      # sixty percent
    hallway(); u = eio(seg(t, S(3), Q(3, 'percent') + .1)); text(f'{int(lerp(42, 60, u))}%', 1440, 440, 380, GOLD, 1, outline=22); [(person(170 + 185 * i, F, 540, 'stand', look=l, to='refuse' if i < 3 else None, u=.4 + .2 * math.sin(t * 6 + i), mood=0), cross(170 + 185 * i, 185 + 20, 0, 0)) for i, l in enumerate(('student', 'cook', 'man', 'gran', 'nurse'))]; [nose(170 + 185 * i + 56, F - 474, 1, .55 * u) for i in range(3)]; g = Q.u(t, 3, 'two', .4, .1); [flag(1240 + 190 * i, 690, cl(g * 2 - .5 * i), t + i) for i in range(3)]
def s4(t):      # rock band
    hall(seats=False); g = Q.u(t, 4, 'rock', .3, .1); stage_glow(1150, 480, 380, GOLD, .7 * g); person(480, F, 590, 'stand', look='student', to='cheer', u=.5 + .25 * math.sin(t * 7), mood=1); person(1180, F, 600, 'stand', look='rocker', a=max(.001, g), to='cheer', u=.5 + .35 * math.sin(t * 10), mood=1); mic(1370, F, 430, g); sparkles(t, 20, GOLD, .7)
def mic(x, y, h, a):
    if P.glow or a <= 0: return
    ln(x - 70, y, x + 70, y, (.66, .70, .76), a, 14); ln(x, y, x, y - h, (.66, .70, .76), a, 12); circle(x - 10, y - h - 14, 34, (.30, .32, .38), a); circle(x - 18, y - h - 22, 12, (.62, .66, .72), a)
def s5(t):      # kind, and better
    office(); m = Q.u(t, 5, 'men', .3, .1); person(330, F, 580, 'stand', look='cook', to='cheer', u=.35 + .15 * math.sin(t * 6), mood=1); bubble('LOVE IT!', 660, 350, 420, 160, 1, tail=-1); person(1580, F, 580, 'stand', look='student', face=-1, to='cheer' if m > 0 else None, u=.6 + .3 * math.sin(t * 7), mood=1); bubble('I RUN 10K', 1220, 520, 440, 160, m, tail=1) if m > 0 else None; heart(820, 600, 120 + 14 * math.sin(t * 6), 1)
def s6(t):      # you, today
    bedroom(bed_x=-900); g = Q.u(t, 6, 'today', .3, .1); h = person(560, F, 600, 'stand', kind='you', to='phone', u=.8 + .05 * math.sin(t * 6)); bubble("I'M FINE", 1130, 380, 560, 190, 1, tail=-1); bubble('ON MY WAY', 1230, 620, 620, 190, g, tail=-1) if g > 0 else None
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): office(); h = person(330, F, 560, 'stand', look='student', to='talk', u=.5, mood=1)[2]; nose(h[0] + 50, h[1] + 14, 1, 1.6); person(860, F, 540, 'stand', look='cook', face=-1, to='think', u=.6, mood=-1)
