"""m231 Lost wallets - 16:9, What People Really Do 28. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def bar(x, h, s, col, a=1.0, w=210):
    if P.glow or a <= .02: return
    frect(x - w / 2, F - h, w, h, 8, col, a); text(s, x, F - h - 62, 110, col, a, outline=9)
def s0(t):      # thin and fat wallets
    office(); wallet(520, 560, 330, 1, 0); wallet(1130, 500, 480, 1, 5); u = eb(seg(t, .4, .9)); arrow(1460, 650, 1460, 320, max(.05, u), ACC, 1, 32, 86); person(1730, F, 560, 'stand', look='woman', face=-1, to='carry', u=.6 + .2 * math.sin(t * 7), mood=1); sparkles(t, 18, GOLD, .7)
def s1(t):      # handed in at a counter
    waiting(); k, a = Q.pop(t, 1, 'seventeen'); person(420, F, 580, 'stand', look='student', to='carry', u=.7 + .15 * math.sin(t * 6), mood=0); table(960, F, 560); [wallet(810 + 150 * i, F - 210 + 5 * math.sin(t * 6 + i), 140, 1, i) for i in range(3)]; person(1440, F, 580, 'stand', look='officer', face=-1, to='carry', u=.6 + .15 * math.sin(t * 5), mood=1); text('17,000', 960, 380, 220 * max(.4, k), GOLD, a, outline=16); sparkles(t, 18, GOLD, .7)
def s2(t):      # 40%
    office(); g = eo(Q.u(t, 2, 'forty', .5, .1)); wallet(620, 520, 400, 1, 0); person(260, F, 580, 'stand', look='man', to='think', u=.5 + .2 * math.sin(t * 5), mood=0); bar(1130, max(20, 220 * g), '40%', (.60, .66, .76), 1 if g > 0 else 0); sparkles(t, 18, GOLD, .7)
def s3(t):      # 51%
    office(); g = eo(Q.u(t, 3, 'fifty-one', .5, .1)); wallet(620, 520, 400, 1, 1); text('$13', 640, 330, 170, GOLD, 1, outline=13); person(260, F, 580, 'stand', look='man', to='think', u=.5 + .2 * math.sin(t * 5), mood=0); bar(1130, 220, '40%', (.60, .66, .76)); bar(1390, max(20, 281 * g), '51%', GOLD, 1 if g > 0 else 0); sparkles(t, 18, GOLD, .7)
def s4(t):      # 72%
    office(); g = eo(Q.u(t, 4, 'seventy-two', .5, .1)); wallet(620, 540, 400, 1, 5); text('$94', 640, 330, 170, GOLD, 1, outline=13); person(260, F, 580, 'stand', look='man', to='cheer', u=.45 + .25 * math.sin(t * 7), mood=1); bar(1130, 220, '40%', (.60, .66, .76)); bar(1390, 281, '51%', GOLD); bar(1650, max(20, 396 * g), '72%', ACC, 1 if g > 0 else 0); sparkles(t, 18, GOLD, .7)
def s5(t):      # experts wrong
    classroom(); g = Q.u(t, 5, 'wrong', .3, .1); [person(x, F, 580, 'stand', look=l, face=f, to='cheer' if g > 0 else 'point', u=.45 + .25 * math.sin(t * 7 + x), mood=-1 if g > 0 else 1) for x, l, f in ((300, 'galton', 1), (540, 'doctor', 1), (1660, 'major', -1))]; arrow(1040, 340, 1040, 660, 1, RED, 1, 40, 104); cross(1040, 500, 210, g, WHITE, 1, 40) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s6(t):      # thief
    hallway(); g = Q.u(t, 6, 'thief', .3, .15); mirror_(1080, t); person(560, F, 590, 'stand', look='woman', to='carry', u=.6 + .1 * math.sin(t * 5), mood=-1); wallet(730, 470, 170, 1, 4); text('THIEF?', 1550, 420, 150, RED, g, outline=12); sparkles(t, 18, GOLD, .7)
def mirror_(x, t):
    if P.glow: return
    shape_e(x, F - 300, 180, 295, (.56, .40, .24), 1); shape_e(x, F - 300, 154, 268, (.56, .72, .82), 1); path(P.c, [(x - 80, F - 190), (x + 30, F - 460)], WHITE, .4, 20); person(x, F - 64, 430, 'stand', look='woman', face=-1, to='carry', u=.6, mood=-1, bob=False)
def s7(t):      # you
    street(); g = Q.u(t, 7, 'in', .3, .15); person(480, F, 600, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); stage_glow(1080, 560, 280, GOLD, .5); wallet(1080, 580, 400, 1, 5); text('?', 1580, 430, 360 * max(.4, g), GOLD, g, outline=20); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): office(); stage_glow(500, F - 220, 360, GOLD, .5); wallet(500, F - 190, 640, 1, 5)
