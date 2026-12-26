"""m165 The lawn chair flight - 16:9, It Really Happened 21. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def larry(to=None, u=.5, m=1): return lambda x, y: person(x - 6, y, 330, 'sit', look='driver', to=to, u=u, mood=m, bob=False)
def fly(x, y, t, **k): flychair(x, y, 172, 1, t, **k)
def s0(t):      # chair, balloons, up
    sky(1, .12 + .10 * t); fly(960, 700 - 30 * t + 10 * math.sin(t * 3), t, rider=larry('cheer', .5 + .2 * math.sin(t * 7)), rope=.7); [person(x, F + 60, 420, 'cheer', look=l, face=f, mood=1) for x, l, f in ((300, 'friend', 1), (1620, 'woman', -1))]
def s1(t):      # the plan
    street(); g = Q.u(t, 1, 'three', .3, .1); s_, b = Q.u(t, 1, 'sandwich', .3, .1), Q.u(t, 1, 'beer', .3, .1); person(560, F, 590, 'stand', look='driver', to='carry', u=.6 + .1 * math.sin(t * 6), mood=1); lawnchair(900, F, 260); sandwich(1300, 640, 260 * max(.01, s_), s_, .05 * math.sin(t * 5)); bottle(1610, F, 330 * max(.01, b), b); text('300 FEET', 1340, 370, 230 * max(.01, g), GOLD, g, outline=16)
def lawnchair(x, y, s):
    if P.glow: return
    [ln(x + p * s * .4, y, x - p * s * .35, y - s * .5, (.86, .88, .90), 1, 13) for p in (-1, 1)]; ln(x - s * .42, y - s * .5, x + s * .42, y - s * .5, (.86, .88, .90), 1, 12); [ln(x - s * .34 + s * .17 * i, y - s * .53, x - s * .26 + s * .17 * i, y - s * .53, ((.30, .62, .46), WHITE)[i % 2], 1, 20) for i in range(5)]; ln(x - s * .42, y - s * .5, x - s * .62, y - s * 1.15, (.30, .62, .46), 1, 26)
def bottle(x, y, h, a):
    if a <= .02 or P.glow: return
    frect(x - h * .15, y - h * .62, h * .30, h * .62, 14, (.46, .26, .10), a); frect(x - h * .06, y - h, h * .12, h * .45, 8, (.46, .26, .10), a); frect(x - h * .15, y - h * .45, h * .30, h * .26, 2, (.95, .90, .76), a); frect(x - h * .075, y - h * 1.02, h * .15, h * .06, 4, GOLD, a)
def s2(t):      # snap
    g = t > Q(2, 'snapped') - .05; d = t - Q(2, 'snapped'); u = seg(d, 0, .9); sky(1, .10 + .35 * u); fly(1000, 730 - (150 * u if g else 0) + 6 * math.sin(t * 9), t, rider=larry('cheer' if g else None, .8, -1 if g else 1), rope=.8 if g else 1.6); bolt(1350, 560, 260, max(0, 1 - 2 * abs(d - .3))) if g else None; person(420, F + 60 + 800 * u, 460, 'stand', look='friend', to='cheer', u=.6 + .3 * math.sin(t * 9), mood=-1)
def s3(t):      # sixteen thousand feet
    u = eio(seg(t, S(3), Q(3, 'feet') + .1)); sky(1, .45 + .55 * u); fly(620, 720 + 10 * math.sin(t * 3), t, rider=larry('huddle', .3, -1), rope=.8); text(f'{int(lerp(300, 16000, u)):,}', 1390, 400, 270, GOLD, 1, outline=18); text('FEET', 1390, 600, 170, WHITE, 1, outline=13)
def s4(t):      # a chair at the window
    sky(1, 1); plane(lerp(1900, 1420, eo(seg(t, S(4) - .2, S(4) + 1.2))), 560, 760, t); fly(480, 720 + 10 * math.sin(t * 3), t, rider=larry('cheer', .45 + .2 * math.sin(t * 7), 1), rope=.7); g = Q.u(t, 4, 'chair', .3, .3); bubble('A CHAIR?', 1420, 330, 430, 150, g, tail=1) if g > 0 else None
def plane(x, y, w, t):
    if P.glow: return
    y += 8 * math.sin(t * 2)
    with on_(x, y, 0, -w, w) as c: path(c, [(-.42, -.06), (-.56, -.28), (-.44, -.28), (-.28, -.08)], (.86, .34, .30), 1); path(c, [(-.50, -.06), (.30, -.12), (.44, -.12, .50, -.02, .50, .01), (.48, .07, .40, .08, .30, .08), (-.30, .08), (-.50, -.06)], (.93, .94, .96), 1); path(c, [(-.48, -.02), (.49, -.02)], (.30, .48, .72), 1, .020); [shape_e(-.26 + .07 * i, -.055, .015, .018, (.20, .30, .44), 1) for i in range(8)]; path(c, [(.37, -.09), (.44, -.07), (.45, -.03), (.36, -.03)], (.20, .30, .44), 1); path(c, [(.06, .03), (-.16, .24), (-.06, .24), (.18, .05)], (.74, .78, .84), 1)
def s5(t):      # pop, pop, dropped it
    sky(1, .9); d = Q.u(t, 5, 'dropped', .1, .05); n = 0 if t < Q(5, 'popped') else min(5, 1 + int((t - Q(5, 'popped')) * 5)); fly(700, 720 + 10 * math.sin(t * 3), t, rider=larry('point' if d <= 0 else 'cheer', .8, -1 if d > 0 else 1), rope=.6, popped=n); q = t - Q(5, 'dropped'); popgun(870 if d <= 0 else 900 + 60 * q, 610 if d <= 0 else 610 + 380 * q * q, 260, 1, -.5 if d <= 0 else -.5 + 4 * q)
    [text('POP', x, y, 150, RED, max(0, 1 - 2.2 * abs(t - Q(5, 'popped') - .2 - .35 * i)), outline=11) for i, (x, y) in enumerate(((1250, 330), (1480, 480)))]
def s6(t):      # the wires, and the police
    street(); [pylon(x, F, 560) for x in (560, 1780)]; w = 5 * math.sin(t * 6); [path(P.c, [(660, y0_), (900, y0_ + 70 + w, 1400, y0_ + 70 + w, 1680, y0_)], (.12, .12, .15), 1, 7) for y0_ in (250, 316)] if not P.glow else None; p_ = Q.u(t, 6, 'police', .3, .1); wf = Q.u(t, 6, 'what', .3, .1); lawnchair(1160, 590 + w, 190); person(1160, 590 + w + 40, 330, 'sit', look='driver', to='cheer' if p_ <= 0 else 'refuse', u=.5, mood=-1); [balloon(1010 + 62 * i, 250 + 26 * (i % 2) + w, 36, (RED, GOLD, WHITE, (.36, .62, .84))[i % 4]) for i in range(6)] if not P.glow else None
    person(300, F, 590, 'stand', look='police', a=max(.001, p_), to='think' if wf > 0 else 'point', u=.7 + .08 * math.sin(t * 5), mood=0)
def s7(t):      # just sit around
    sky(1, .75); fly(960, 720 + 14 * math.sin(t * 2.4), t, rider=larry('cheer', .3 + .15 * math.sin(t * 5), 1), rope=.7); sandwich(1500, 520 + 20 * math.sin(t * 2), 200, 1, .2 * math.sin(t * 2)); bottle(420, 640 + 20 * math.sin(t * 2.3), 260, 1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): sky(1, .3); flychair(520, F - 20, 172, 1, 1, larry('cheer', .5), rope=.5)
