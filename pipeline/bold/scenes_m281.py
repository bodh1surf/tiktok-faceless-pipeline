"""m281 The loneliest spot - 16:9, It Really Happened 47. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def lone(x, t, look='fisher', w=520, h=440, to='cheer', m=0, y=None): boat(x, (F + 30) if y is None else y, w, 1, t, lambda x_, y_: person(x_, y_, h, 'stand', look=look, to=to, u=.45 + .35 * math.sin(t * 7), mood=m))
def s0(t):      # a sailor looks up at the station
    sea(1, .55); station(1230 + 60 * math.sin(t * .7), 420, 560, 1, t); lone(460, t, m=1); seafront(1, .55); sparkles(t, 26, GOLD, .8)
def buoy(x, y, t, s=1.0):
    if P.glow: return
    y += 9 * math.sin(t * 2.3); path(P.c, [(x - 70 * s, y), (x - 26 * s, y - 210 * s), (x + 26 * s, y - 210 * s), (x + 70 * s, y)], (.90, .34, .24), 1); frect(x - 90 * s, y - 14 * s, 180 * s, 60 * s, 20 * s, (.94, .70, .24), 1); circle(x, y - 232 * s, 24 * s, (1, .90, .50), .5 + .5 * abs(math.sin(t * 3)))
def s1(t):      # nothing around
    y = sea(1, .25); buoy(1290, y + 40, t, 1.3); lone(520, t, to='think'); g = Q.u(t, 1, 'lonely', .3, .1); seafront(1, .25); sparkles(t, 26, GOLD, .8)
def s2(t):      # how far
    y = sea(1, .15); k, a = Q.pop(t, 2, 'twenty-seven'); poly([(1500, y + 10), (1620, y - 130), (1760, y - 180), (1990, y - 120), (1990, y + 10)], (.24, .42, .28), 1, 0, (.24, .42, .28)) if not P.glow else None; palm(1680, y - 130, 200); lone(300, t, w=460, to='point'); arrow(620, 650, 1440, 650, eo(seg(t, S(2) + .2, S(2) + 1.6)), WHITE, 1, 14, 40); big('2,700 KM', 1030, 470, 720, 220, k, a); seafront(1, .15); sparkles(t, 26, GOLD, .8)
def s3(t):      # three faces at the station windows
    space(); station(1010, 340, 520, .001, t); hullw(t); sparkles(t, 26, GOLD, .8)
def hullw(t):
    if P.glow: return
    frect(120, 330, 1680, 410, 190, (.86, .88, .92), 1); frect(120, 640, 1680, 34, 0, (.62, .66, .74), 1); [frect(260 + 340 * i, 330, 10, 410, 0, (.70, .73, .80), 1) for i in range(5)]
    for i, l in enumerate(('labwoman', 'engineer', 'nurse')):
        x = 460 + 500 * i; c = P.c; circle(x, 525, 158, (.36, .40, .50), 1); c.save(); c.new_path(); c.arc(x, 525, 134, 0, 7); c.clip(); frect(x - 140, 380, 280, 300, 0, (.14, .22, .36), 1); person(x - 30, 1010, 560, 'stand', look=l, to='cheer', u=.35 + .3 * math.sin(t * 7 + i * 2), mood=1); c.restore()
def s4(t):      # captain and his submarine
    y = sea(1, .45); g = Q.u(t, 4, 'no', .3, .1); nautilus(1230, F - 60, 820, 1, t); st(420, t, 'captain', 540, 1, 'cheer', 0, None, F + 20) if False else lone(400, t, 'captain', 480, 430, 'point', 0); k, a = Q.pop(t, 4, 'no'); big('NEMO = NO ONE', 1200, 400, 900, 170, k, a); seafront(1, .45); sparkles(t, 26, GOLD, .8)
def s5(t):      # they steer one down
    office(); st(300, t, 'engineer', 580, 1, 'point', 0); desk(560, F, 330); button(560, F - 152, 130, 1, abs(math.sin(t * 4))); u = (t * .42) % 1; c = P.c
    if not P.glow: frect(884, 316, 832, 428, 16, (.30, .34, .42), 1); c.save(); rrect(900, 332, 800, 396, 6); c.clip(); frect(900, 332, 800, 396, 0, (.10, .15, .30), 1); frect(900, 650, 800, 90, 0, (.16, .38, .56), 1); debris(lerp(1180, 1500, u), lerp(400, 700, u), 190, 1, t); c.restore()
    sparkles(t, 26, GOLD, .8)
def s6(t):      # the pile on the sea floor
    y = sea(1, .5); [debris(480 + 420 * i + 300 * ((t * .45 + i * .31) % 1), lerp(300, F + 60, (t * .45 + i * .31) % 1), 150, 1, t) for i in range(3)]; k, a = Q.pop(t, 6, 'two'); lone(330, t, 'fisher', 480, 430, 'refuse', -1); big('260+', 1250, 480, 700, 330, k, a); seafront(1, .5); sparkles(t, 26, GOLD, .8)
def s7(t):      # you, alone
    sea(1, .35); buoy(1330, F, t, 1.2); boat(620, F + 30, 560, 1, t, lambda x_, y_: person(x_, y_, 500, 'stand', kind='you', to='think', u=.5 + .25 * math.sin(t * 4))); seafront(1, .35); sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): sea(1, .55); station(560, F - 330, 560, 1, .3); boat(330, F + 20, 440, 1, 0, lambda x_, y_: person(x_, y_, 330, 'stand', look='fisher', to='cheer', u=.8, mood=1)); seafront(1, .55)
