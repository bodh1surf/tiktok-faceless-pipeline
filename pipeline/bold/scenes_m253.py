"""m253 Too old at twenty-three - 16:9, Started Late 15. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def prof(x, t, face=-1, to='refuse', u=.5, m=-1): person(x, F, 600, 'stand', look='mestral' if False else 'boss', face=face, to=to, u=u, mood=m)
def s0(t):      # TOO OLD stamp over a young man's application
    campus(); g = eb(seg(t, 1.1, 1.4)); person(520, F, 600, 'stand', look='goodyoung', to='slump', u=.3 + .3 * g + .08 * math.sin(t * 5), mood=-1 if g > 0 else 0); prof(1560, t, u=.5 + .3 * math.sin(t * 7)); form(1030, 500, 420, t); stamp('TOO OLD', 1030, 500, 430, g, -.14) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def form(x, y, w, t):
    if P.glow: return
    with on_(x, y, .02 * math.sin(t * 3)): frect(-w / 2, -w * .58, w, w * 1.16, 6, (.96, .95, .90), 1); text('AGE 23', 0, -w * .42, w * .22, INK, 1); [frect(-w * .38, -w * .22 + w * .15 * i, w * (.76 if i % 2 else .60), w * .035, 0, (.72, .74, .78), 1) for i in range(5)]
def s1(t):      # blackboard, professor points at young geniuses
    classroom(''); g = Q.u(t, 1, 'great', .3, .1); atom(800, 440, 150, t); bubble('TOO LATE!', 1210, 420, 400, 170, max(.4, g), tail=1) if g > 0 else None; person(380, F, 600, 'stand', look='goodyoung', to='cheer' if g <= 0 else 'slump', u=.35 + .2 * math.sin(t * 6), mood=1 if g <= 0 else -1); prof(1560, t, u=.5 + .3 * math.sin(t * 7)); sparkles(t, 18, GOLD, .7)
def atom(x, y, r, t, a=1.0):
    if P.glow: return
    c = P.c
    for k in range(3):
        c.save(); c.translate(x, y); c.rotate(k * 1.047); c.scale(1, .34); c.new_path(); c.arc(0, 0, r, 0, 7); c.restore(); rgba((.50, .80, .96), a); c.set_line_width(9); c.stroke(); q = t * 3 + k * 2.1; ex, ey = r * math.cos(q), .34 * r * math.sin(q); an = k * 1.047; circle(x + ex * math.cos(an) - ey * math.sin(an), y + ex * math.sin(an) + ey * math.cos(an), 18, GOLD, a)
    circle(x, y, 32, RED, a)
def s2(t):      # studies anyway
    lab(); g = Q.u(t, 2, 'anyway', .3, .15); person(620, F, 600, 'stand', look='goodyoung', to='carry', u=.65 + .25 * math.sin(t * 7), mood=1); [tome(1130, F - 64 * i, 420, 1, '') for i in range(1)] if False else books(1150, F, 460, 5); atom(1500, 440, 150, t); sparkles(t, 18, GOLD, .7)
def s3(t):      # fifty-seven, battery part
    lab(); k, a = Q.pop(t, 3, 'fifty-seven'); g = Q.u(t, 3, 'battery', .3, .2); person(380, F, 600, 'stand', look='good57', to='carry', u=.75 + .15 * math.sin(t * 7), mood=1); text('57', 780, 380, 260 * max(.4, k), GOLD, a, outline=18); battery(1270, 560, 640, 1, 1, .02 * math.sin(t * 4), t, True); puff(1270, 380, 40, (1, .9, .4), g * (.5 + .5 * math.sin(t * 9))) if False else None; [boltz(1130 + 140 * i, 330 + 10 * math.sin(t * 8 + i), 90, g) for i in range(3)]; sparkles(t, 18, GOLD, .7)
def boltz(x, y, w, a): bolt(x, y, w, a) if a > 0 else None
def s4(t):      # phones everywhere, charging
    subway(); g = Q.u(t, 4, 'phone', .4, .2); [(person(x, F, 580, 'phone', look=l, face=f, mood=1)) for x, l, f in ((300, 'woman', 1), (620, 'student', 1), (1660, 'man', -1))]; smartphone(1130, 500, 480, 1, .03 * math.sin(t * 4), lambda w, h: battery(0, 0, h * .62, 1, max(.1, (t * .7) % 1.05), -math.pi / 2)); sparkles(t, 18, GOLD, .7)
def s5(t):      # empty pocket
    office(); g = Q.u(t, 5, 'penny', .3, .15); person(560, F, 600, 'stand', look='good57', to='refuse', u=.45 + .25 * math.sin(t * 6), mood=0); wallet(1060, 560, 420, 1, 0); penny(1060, 380, 100, 1 - .8 * g); cross(1060, 380, 110, g, RED, 1, 30) if g > 0 else None; [note(1480 + 60 * math.sin(i), F - 40 - 60 * i, 370, 1, .04 * math.sin(i * 3), '100') for i in range(4)]; sign(1480, 340, 330, 'THEM', 1, (.93, .90, .80), INK); sparkles(t, 18, GOLD, .7)
def s6(t):      # the Nobel
    hall(); k, a = Q.pop(t, 6, 'ninety-seven'); g = Q.u(t, 6, 'nobel', .3, .15); stage_glow(700, 460, 340, GOLD, .7); person(700, F, 600, 'stand', look='good97', to='cheer', u=.4 + .25 * math.sin(t * 6), mood=1); nobel(1040, 480, 130 * max(.5, g), g, t) if g > 0 else None; text('97', 1430, 450, 330 * max(.4, k), GOLD, a, outline=18); sparkles(t, 18, GOLD, .7)
def nobel(x, y, r, a, t):
    if P.glow: return
    path(P.c, [(x - r * .5, y - r * 1.7), (x, y - r * .8), (x + r * .5, y - r * 1.7)], (.24, .42, .78), a, r * .3); circle(x, y, r, (.80, .58, .20), a); circle(x, y, r * .86, (.97, .80, .36), a); circle(x - r * .08, y - r * .14, r * .30, (.74, .52, .16), a); path(P.c, [(x - r * .52, y + r * .56), (x - r * .4, y + r * .1, x + r * .3, y + r * .1, x + r * .44, y + r * .56)], (.74, .52, .16), a)
def s7(t):      # back to the lab
    lab(); g = Q.u(t, 7, 'retire', .3, .1); person(560, F, 600, 'stand', look='good97', to='carry', u=.7 + .25 * math.sin(t * 8), mood=1); battery(980, 560, 420, 1, 1, .02 * math.sin(t * 5), t, True); sign(1500, 430, 420, 'RETIRE?', 1, (.93, .90, .80), INK, .02 * math.sin(t * 4)); cross(1500, 430, 170, g, RED, 1, 34) if g > 0 else None; sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): lab(); person(270, F, 560, 'stand', look='good97', to='carry', u=.8, mood=1); battery(680, F - 260, 480, 1, 1, -.05, 0, True); nobel(680, F - 480, 80, 1, 0)
