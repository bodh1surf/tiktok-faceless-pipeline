"""m295 The pricey fake pill - 16:9, What People Really Do 33. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
CENT = '10¢'
def s0(t):      # two bottles, one winner
    lab(); stage_glow(980, 580, 260, GOLD, .5); pilljar(980, F, 370 + 14 * math.sin(t * 5), 1, '$2.50'); pilljar(1440, F, 300, 1, CENT, (.60, .64, .72)); st(430, t, 'volunteer', 590, 1, 'cheer'); sparkles(t, 26, GOLD, .8)
def s1(t):      # the shock
    lab(); table(1080, F, 620, 160); wristshock(1080, F - 162, 330, 1, t); g = Q.u(t, 1, 'shocks', .3, .1); st(470, t, 'volunteer', 580, 1, 'point', -1, .75 + .12 * math.sin(t * 30) * g); path(P.c, [(680, 560), (760, 640, 850, 640, 920, 560)], (.72, .74, .80), 1, 9) if not P.glow else None; bolt(760, 470, 150, .6 + .4 * abs(math.sin(t * 12))) if g > 0 else None; st(1600, t, 'labcoat', 580, -1, 'point'); sparkles(t, 26, GOLD, .8)
def s2(t):      # nothing in it
    lab(); g = eb(Q.u(t, 2, 'fake', .3, .1)); st(400, t, 'labcoat', 590, 1, 'carry', 1, .6 + .2 * math.sin(t * 6)); st(1520, t, 'volunteer', 590, -1, 'carry', 0, .55 + .2 * math.sin(t * 6)); pill(960, 560 + 10 * math.sin(t * 4), 330, 1, -.2); boxed('FAKE', 960, 372, 330 * max(.5, g), 130, 110, WHITE, g, 20, edge=RED, fill=RED) if g > 0 else None; sparkles(t, 26, GOLD, .8)
def s3(t):      # full price
    lab(); k, a = Q.pop(t, 3, 'two'); pilljar(1000, F, 420, 1, '$2.50'); big('$2.50', 1470, 480, 480, 230, k, a); st(430, t, 'volunteer', 590, 1, 'cheer'); sparkles(t, 26, GOLD, .8)
def s4(t):      # marked down
    lab(); g = Q.u(t, 4, 'marked', .3, .1); k, a = Q.pop(t, 4, 'ten'); pilljar(1000, F, 420, 1, CENT if a > 0 else '$2.50', (.60, .64, .72)); saletag(1470, 500, 470, '$2.50', CENT if a > 0 else '', 1, .04 * math.sin(t * 4)) if g > 0 else None; st(430, t, 'friend', 590, 1, 'think', 0); sparkles(t, 26, GOLD, .8)
def ten(n, x0, y0, t, col):      # out of twenty little faces
    if P.glow: return
    [circle(x0 + 88 * (i % 10), y0 + 92 * (i // 10) + 3 * math.sin(t * 5 + i), 36, col if i < n else (.26, .29, .36), 1) for i in range(20)]
def s5(t):      # 85
    lab(); k, a = Q.pop(t, 5, 'eighty-five'); pilljar(560, F, 260, 1, '$2.50'); st(300, t, 'volunteer', 590, 1, 'cheer'); big('85%', 1200, 390, 620, 250, k, a, ACC); ten(int(17 * eo(seg(t, S(5), S(5) + 1.3))), 800, 600, t, ACC); sparkles(t, 26, GOLD, .8)
def s6(t):      # 61
    lab(); k, a = Q.pop(t, 6, 'sixty-one'); pilljar(560, F, 260, 1, CENT, (.60, .64, .72)); st(300, t, 'friend', 590, 1, 'think', -1); big('61%', 1200, 390, 620, 250, k, a); ten(int(12 * eo(seg(t, S(6), S(6) + 1.3))), 800, 600, t, GOLD); sparkles(t, 26, GOLD, .8)
def s7(t):      # same pill, your brain
    livingroom(); g = Q.u(t, 7, 'brain', .3, .1); person(440, F, 610, 'stand', kind='you', to='think', u=.5 + .25 * math.sin(t * 4)); [pill(900 + 480 * i, 520 + 8 * math.sin(t * 4 + i), 300, 1, -.15) for i in range(2)] if g <= 0 else (brain(1120, 500, 420, 1, .2, t), saletag(1510, 560, 290, '', '$2.50', 1, .05 * math.sin(t * 4))); text('=', 1140, 520, 170, WHITE, 1 if g <= 0 else 0, outline=12) if g <= 0 else None; sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): lab(); pilljar(480, F, 400, 1, '$2.50'); pilljar(790, F, 290, 1, CENT, (.60, .64, .72)); person(170, F, 520, 'stand', look='volunteer', to='point', u=.6, mood=1)
