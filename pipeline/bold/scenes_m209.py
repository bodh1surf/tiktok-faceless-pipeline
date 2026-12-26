"""m209 The taxi driver brain - 16:9, What People Really Do 26. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # cab and a growing brain
    london(); u = eb(seg(t, .4, 1.3)); cab(560, F, 720, 1, t); brain(1330, 430, 480, 1, u, t); person(1720, F, 560, 'stand', look='cabbie', face=-1, to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1)
def s1(t):      # 25,000 streets
    livingroom(); n = int(lerp(18000, 25000, eo(seg(t, S(1) + .4, Q(1, 'streets') + .1)))); person(380, F, 590, 'stand', look='cabbie', to='think', u=.5 + .2 * math.sin(t * 5), mood=0); streets(930, 520, 640, t); text(f'{n:,}', 1510, 430, 230, GOLD, 1, outline=16); sparkles(t, 18, GOLD, .7)
def streets(x, y, w, t):
    if P.glow: return
    with on_(x, y, .02 * math.sin(t * 3)):
        frect(-w * .5, -w * .36, w, w * .72, 8, (.90, .87, .78), 1); r = random.Random(5); [path(P.c, [(-w * .48, -w * .32 + w * .09 * i), (w * .48, -w * .32 + w * .09 * i + r.uniform(-60, 60))], (.70, .66, .58), 1, 9) for i in range(8)]; [path(P.c, [(-w * .44 + w * .11 * i, -w * .34), (-w * .44 + w * .11 * i + r.uniform(-50, 50), w * .34)], (.70, .66, .58), 1, 9) for i in range(9)]; path(P.c, [(-w * .49, w * .12), (-w * .2, w * .30, w * .1, -w * .10, w * .49, w * .16)], (.46, .68, .84), 1, 34)
        q = (t * .35) % 1; P_ = [(-w * .4, -w * .2), (-w * .15, -w * .16), (-w * .08, w * .06), (w * .16, w * .02), (w * .22, -w * .22), (w * .42, -w * .16)]; n = q * 5; i = int(n); path(P.c, P_[:i + 1] + [tuple(lerp(a, b, n - i) for a, b in zip(P_[i], P_[i + 1]))], RED, 1, 15)
def s2(t):      # mopeds
    london(); u = (t - S(2)); k, a = Q.pop(t, 2, 'three'); moped(700 + 90 * math.sin(u * 1.4), F, 560, 1, t, lambda x, y: person(x, y, 480, 'sit', look='cabbie', to='carry', u=.7, mood=1)); cal_stack(1480, 470, 300 * max(.02, k), 4, a, 'YEARS', '4')
def s3(t):      # half pass
    office(); g = Q.u(t, 3, 'half', .4, .1); [person(330 + 210 * i, F, 540, 'stand', look=l, to=('cheer' if i % 2 == 0 else 'slump') if g > 0 else None, u=.4 + .15 * math.sin(t * 6 + i), mood=(1 if i % 2 == 0 else -1) if g > 0 else 0) for i, l in enumerate(('cabbie', 'man', 'student', 'dad', 'friend', 'woman'))]; sparkles(t, 18, GOLD, .7)
def s4(t):      # scanned
    hospital(); scanner(1130, t); person(400, F, 590, 'stand', look='nurse', to='point', u=.5 + .2 * math.sin(t * 6), mood=1); cal_page(1670, 470, 230, 1, .05 * math.sin(t * 4), 'YEAR', str(1 + int(seg(t, S(4), S(5)) * 3.99)))
def scanner(x, t):
    if P.glow: return
    circle(x, F - 260, 250, (.86, .89, .93), 1); circle(x, F - 260, 140, (.16, .20, .28), 1); frect(x - 260, F - 60, 520, 60, 8, (.70, .75, .82), 1); u = 60 * math.sin(t * 2); frect(x - 330 + u, F - 190, 480, 34, 8, (.60, .68, .78), 1); lie(x - 60 + u, F - 190, 420, 'white', 1, False); c = P.c; [ring(x, F - 260, 160 + 20 * i, t, S(4) + i, 1, ACC) for i in range(3)]
def s5(t):      # it grew
    lab(); u = eio(Q.u(t, 5, 'grown', .7, .3)); stage_glow(1080, 480, 380, GOLD, .6 * u); person(380, F, 590, 'stand', look='nurse', to='cheer' if u > 0 else 'point', u=.45 + .2 * math.sin(t * 6), mood=1); brain(1080, 480, 700, 1, u, t); arrow(1580, 640, 1130, 570, max(.05, u), GOLD, 1 if u > 0 else 0, 18, 48); sparkles(t, 18, GOLD, .7)
def s6(t):      # worse at another test
    classroom(); g = Q.u(t, 6, 'worse', .3, .1); person(480, F, 590, 'stand', look='cabbie', to='think' if g <= 0 else 'slump', u=.4 + .2 * math.sin(t * 5), mood=-1); figure_(1060, 480, 420); cross(1530, 480, 210, g, RED, 1, 42) if g > 0 else text('?', 1530, 480, 300, GOLD, 1, outline=18); sparkles(t, 18, GOLD, .7)
def figure_(x, y, w):
    if P.glow: return
    frect(x - w * .55, y - w * .45, w * 1.1, w * .9, 8, (.95, .94, .90), 1); k = (.22, .26, .36); path(P.c, [(x - w * .4, y - w * .25), (x + w * .25, y - w * .25), (x + w * .25, y + w * .25), (x - w * .4, y + w * .25), (x - w * .4, y - w * .25), (x + w * .25, y + w * .25)], k, 1, 9); path(P.c, [(x - w * .4, y + w * .25), (x + w * .25, y - w * .25), (x + w * .45, y), (x + w * .25, y + w * .25)], k, 1, 9); P.c.new_path(); P.c.arc(x + w * .02, y - w * .1, w * .08, 0, 7); rgba(k, 1); P.c.set_line_width(9); P.c.stroke()
def s7(t):      # you and the phone
    london(); g = Q.u(t, 7, 'phone', .3, .1); person(480, F, 600, 'stand', kind='you', to='phone', u=.85 + .05 * math.sin(t * 5)); smartphone(1110, 490, 500, 1, .04 * math.sin(t * 3), lambda w, h: (streets(0, 0, w * .84, t), None)); cab(1600, F, 420, 1, t)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): london(); brain(680, F - 270, 540, 1, 1, 1); person(210, F, 540, 'stand', look='cabbie', to='cheer', u=.4, mood=1)
