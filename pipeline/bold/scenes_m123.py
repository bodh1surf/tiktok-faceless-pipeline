"""m123 The fake captain - 16:9, It Really Happened 9. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def bars(x, w, a=1.0): [frect(x + i * w / 8, 300, 20, F - 300, 6, (.42, .46, .54), a) for i in range(9)]; frect(x - 14, 290, w + 48, 26, 6, (.50, .54, .62), a); frect(x - 14, F - 40, w + 48, 26, 6, (.50, .54, .62), a)
def march(x0, n, h, t, pose='walk', gap=150, mood=0): [person(x0 - gap * i, F, h, pose, look='guard', mood=mood) for i in range(n)]
def s0(t):      # fake points at real
    oldtown(dx=1500); person(430, F, 450, 'stand', look='officer', to='point', u=.7 + .15 * math.sin(t * 5), mood=0); person(980, F, 450, 'stand', look='boss', face=-1, to='refuse', u=.7 + .2 * math.sin(t * 6), mood=-1); person(1210, F, 420, 'stand', look='guard', face=-1, to='carry', u=.6, mood=0); text('FAKE', 430, 232, 115, RED, 1, outline=11); k, a = Q.pop(t, 0, 'real'); text('REAL', 980, 232, 115 * k, GOLD, a, outline=11)
def s1(t):      # out of prison, out of Berlin
    b = Q.u(t, 1, 'berlin', .3, .7); u = eo(seg(t, Q(1, 'prison') + .2, Q(1, 'prison') + 1.6))
    oldtown(); frect(80, 280, 620, F - 280, 0, (.20, .21, .25), 1); bars(110, 540); person(lerp(390, 1010, u), F, 560, 'walk' if 0 < u < .98 else 'stand', look='poor', mood=-1)
    if b > 0: signpost(1500, F, 520 * min(1, .6 + .4 * b), 'BERLIN', b); cross(1500, 420, 150, Q.u(t, 1, 'berlin', .3, 0), RED, 1, 28)
def capart(x, y, q, a):
    if P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.new_path(); c.move_to(-q * .98, 0); c.line_to(-q * 1.2, -q * .75); c.curve_to(-q * .3, -q * 1.1, q * .6, -q * 1.05, q * 1.2, -q * .7); c.line_to(q * .98, 0); c.close_path(); rgba((.20, .27, .52), a); c.fill(); rrect(-q, -q * .26, q * 2, q * .28, q * .06); rgba((.80, .22, .22), a); c.fill(); rrect(q * .5, -q * .04, q * .95, q * .18, q * .09); rgba((.06, .06, .09), a); c.fill(); c.new_path(); c.arc(0, -q * .54, q * .13, 0, 7); rgba(GOLD, a); c.fill(); c.restore()
def s2(t):      # a coat here, a cap there
    oldtown(); stage_glow(520, 480, 330, GOLD, .5 * Q.u(t, 2, 'uniform', .3, 0)); d = Q.u(t, 2, 'different', .3, .2); on = t >= Q(2, 'uniform') + .15; person(520, F, 580, 'stand', look='officer' if on else 'poor', to='cheer' if d > 0 else 'stand', u=.2 * d, mood=1 if on else 0)
    for i, (x, w) in enumerate(((960, 'bought'), (1290, 'old'), (1620, 'captain'))):
        k, a = Q.pop(t, 2, w)
        if a <= 0: continue
        y = 440 + 10 * math.sin(t * 3 + i); frect(x - 140 * k, y - 150 * k, 280 * k, 300 * k, 16, (.12, .13, .17), a * .85)
        if i == 0: capart(x, y + 40, 90 * k, a)
        elif i == 1: [tshirt(x, y, 230 * k, a, (.20, .27, .52)), [circle(x + q * 26 * k, y - 60 * k + 42 * j * k, 9 * k, GOLD, a) for q in (-1, 1) for j in range(4)], frect(x - 52 * k, y - 104 * k, 104 * k, 18 * k, 6, (.80, .22, .22), a)]
        else: shoes(x, y + 60, 230 * k, (.16, .15, .18), a)
def s3(t):      # follow me
    oldtown(); f = seg(t, Q(3, 'followed') - .2, S(4)); dx = 330 * f; mv = f > 0; person(900 + dx, F, 580, 'walk' if mv else 'stand', look='officer', to=None if mv else 'point', u=0 if mv else .8, mood=0, face=1 if mv else -1); march(640 + dx, 4, 480, t, 'walk' if mv else 'stand')
    if not mv: bubble('HALT!', 1290, 380, 420, 170, eo(seg(t, S(3) + .3, S(3) + .5)), tail=-1)
def s4(t):      # into the town hall
    oldtown(dx=1330); m = Q.u(t, 4, 'mayor', .25, .45); u = seg(t, S(4), Q(4, 'arrested')); person(lerp(420, 640, u), F, 540, 'walk' if u < 1 else 'stand', look='officer', to=None if u < 1 else 'point', u=.7, mood=0); march(lerp(290, 440, u), 3, 440, t, 'walk' if u < 1 else 'stand', 110)
    if m > 0: person(1240, F, 480, 'stand', look='boss', a=m, face=-1, to='refuse', u=.8, mood=-1); person(1430, F, 460, 'stand', look='guard', a=m, face=-1, to='carry', u=.6); text('ARRESTED', 1335, 640, 170 * (1 + .4 * (1 - m)), GOLD, m, outline=15)
def s5(t):      # money and a cheeky receipt
    office(); r = Q.u(t, 5, 'receipt', .35, .3); w = Q.u(t, 5, 'warden', .25, .4); person(420, F, 580, 'stand', look='officer', to='carry', u=.7 + .1 * math.sin(t * 4), mood=1); bag(730, F - 40, 1.1, 1, 'M'); n = Q.u(t, 5, 'four', .3, .1); text('4,000', 960, 300, 150, GOLD, n if r <= 0 else 0, outline=13); text('MARKS', 960, 430, 110, GOLD, n if r <= 0 else 0, outline=11)
    if r > 0: c = P.c; c.save(); c.translate(1290, 480 + 520 * (1 - r)); c.rotate(-.03 + .02 * math.sin(t * 2)); frect(-330, -280, 660, 570, 8, (.96, .94, .88), 1); text('RECEIPT', 0, -200, 130, (.14, .15, .2), 1); text('4,002 MARKS', 0, -50, 110, (.14, .15, .2), 1); ln(-250, 190, 250, 190, (.4, .4, .42), 1, 6); text('THE WARDEN', 0, 125, 110, (.20, .30, .72), w); c.restore()
def s6(t):      # caught, then forgiven
    p_ = Q.u(t, 6, 'pardoned', .12, .06); g = eo(seg(t, Q(6, 'emperor') - .2, Q(6, 'emperor') + .2)); bareroom(dark=.3); person(480, F, 580, 'stand', look='poor', to='cheer' if g > 0 else 'slump', u=.5 + .2 * math.sin(t * 6) if g > 0 else .5, mood=1 if g > 0 else -1); bars(180, 600, 1 - g)
    if g > 0: letter(1280, 470 + 400 * (1 - g), 700, g, .03 * math.sin(t * 2), ' '); stamp('PARDONED', 1280, 480, 640, 1 + .5 * (1 - p_)) if p_ > 0 else None
    else: k, a = Q.pop(t, 6, 'ten'); text('10', 1240, 420, 330 * k, GOLD, a, outline=16); text('DAYS LATER', 1240, 640, 130, WHITE, a, outline=11)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): oldtown(dx=1330); person(560, F, 560, 'stand', look='officer', to='point', u=.85, mood=0); person(900, F, 470, 'stand', look='guard')
