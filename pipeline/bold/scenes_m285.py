"""m285 The cube maker - 16:9, It Really Happened 49. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def s0(t):      # wombat and its neat row
    bush(); wombat(760, F, 640, 1, t, 1); [dungcube(1190 + 125 * i, F, 104, eo(seg(t, .15 * i - .3, .15 * i))) for i in range(3)]; dungcube(1255, F - 128, 104); st(1720, t, 'labcoat', 570, -1, 'think', 0); st(230, t, 'hiker', 570, 1, 'point'); sparkles(t, 26, GOLD, .8)
def s1(t):      # a hundred
    bush(); k, a = Q.pop(t, 1, 'hundred'); wombat(500, F, 600, 1, t, 1, .6); n = int(10 * eo(seg(t, S(1), S(2)))); [dungcube(900 + 118 * (i % 5) + 30 * (i // 5), F - 124 * (i // 5), 96) for i in range(n)]; big('100', 1180, 330, 520, 220, k, a) if False else None; st(1720, t, 'ranger', 570, -1, 'cheer'); big('100', 1180, 330, 400, 210, k, a); sparkles(t, 26, GOLD, .8)
def s2(t):      # they stay put on the log
    bush(); g = Q.u(t, 2, 'mark', .3, .1); fallenlog(1130, F, 860); [dungcube(900 + 170 * i, F - 172, 110, 1, .03 * math.sin(t * 9 + i)) for i in range(3)]; wombat(430, F, 520, 1, t, 1); st(1720, t, 'ranger', 560, -1, 'point', 1); sparkles(t, 26, GOLD, .8)
def s3(t):      # look inside
    lab(); g = Q.u(t, 3, 'intestine', .4, .2); table(1130, F, 900, 120); wombat(1100, F - 122, 660, 1, t, 1); st(330, t, 'labwoman', 590, 1, 'point'); circle(1050, 470, 128, WHITE, g, 12) if g > 0 and not P.glow else None; coil(1050, 470, 100, t, g); sparkles(t, 26, GOLD, .8)
def coil(x, y, r, t, a):
    if a <= 0 or P.glow: return
    circle(x, y, 122, (.30, .12, .14), a); path(P.c, [(x - 78, y - 66), (x + 40, y - 70), (x + 100, y - 60, x + 100, y - 14, x + 40, y - 18), (x - 40, y - 14), (x - 100, y - 14, x - 100, y + 32, x - 40, y + 30), (x + 40, y + 30), (x + 96, y + 34, x + 86, y + 78, x + 30, y + 78), (x - 30, y + 78)], (.92, .62, .60), a, 30); q = (t * .5) % 1; frect(x - 60 + 90 * q, y - 82, 26, 26, 4, (.48, .35, .23), a)
def s4(t):      # stiff and stretchy
    lab(); gut(1130, 520, 1160, 1, t); st(300, t, 'labwoman', 590, 1, 'point'); a_ = Q.u(t, 4, 'stiff', .25, .1); b_ = Q.u(t, 4, 'stretchy', .25, .1); big('STIFF', 860, 690, 400, 90, a_, a_, (1, .52, .48)); big('STRETCHY', 1400, 690, 500, 90, b_, b_, (1, .80, .78)); sparkles(t, 26, GOLD, .8)
def s5(t):      # the prize
    hall(seats=False); g = eb(Q.u(t, 5, 'nobel', .4, .2)); stage_glow(960, 560, 330, GOLD, .6); trophy(960, F, 430 * max(.7, g), 1, t, True); [st(x, t, l, 580, f, 'cheer') for x, l, f in ((420, 'labwoman', 1), (1500, 'labcoat', -1))]; sparkles(t, 26, GOLD, .8)
def s6(t):      # somebody's job
    bush(); wombat(1240, F, 600, 1, t, -1); dungcube(800, F, 110); h = person(430, F, 610, 'stand', kind='you', to='write', u=.5 + .15 * math.sin(t * 8)) if False else person(430, F, 610, 'stand', kind='you', to='carry', u=.6 + .2 * math.sin(t * 6)); notebook(h[0][0] + 20, h[0][1] - 20, 150, 1) if h else None; sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): bush(); wombat(380, F, 620, 1, .3, 1); [dungcube(800 + 118 * i, F, 100) for i in range(1)]; dungcube(740, F, 104) if False else None
