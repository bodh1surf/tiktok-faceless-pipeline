"""m257 Spotting lies - 16:9, What People Really Do 30. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def liar(x, t, face=-1, l=0.0, m=1, h=600, look='conman'):
    a_, b_, hd = person(x, F, h, 'stand', look=look, face=face, to='cheer', u=.25 + .15 * math.sin(t * 5), mood=m); longnose(hd[0] + face * 60, hd[1] + 6, l, 1, face); return hd
def s0(t):      # coin vs you at a liar
    livingroom(); liar(1420, t, -1, 150 * eo(seg(t, .4, 1.1))); person(420, F, 610, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 5)); coin2(840, 420 - 60 * abs(math.sin(t * 5)), 120, 1, math.cos(t * 7)); sparkles(t, 18, GOLD, .7)
def s1(t):      # piles of studies, crowd
    hall(); k, a = Q.pop(t, 1, 'twenty-four'); papers2(960, t); person(360, F, 600, 'stand', look='chemist', to='carry', u=.6 + .2 * math.sin(t * 7), mood=0); [person(1450 + 150 * i, F, 560 - 20 * i, 'stand', look=l, face=-1, to='cheer', u=.3 + .25 * math.sin(t * 6 + i), mood=0) for i, l in enumerate(('woman', 'worker', 'friend'))]; text('24,000', 1190, 330, fit('24,000', 620, 200) * max(.4, k), GOLD, a, outline=16); sparkles(t, 18, GOLD, .7)
def papers2(x, t): [papers(x + 14 * math.sin(i * 2), F - 40 - 50 * i, 360, 1, .05 * math.sin(i * 3)) for i in range(5)]
def s2(t):      # coin 50
    livingroom(); k, a = Q.pop(t, 2, 'fifty'); coin2(860, 470 - 40 * abs(math.sin(t * 5)), 170, 1, math.cos(t * 6)); person(380, F, 600, 'stand', look='man', to='carry', u=.7 + .25 * math.sin(t * 10), mood=0); text('50%', 1360, 470, 320 * max(.4, k), GOLD, a, outline=18); sparkles(t, 18, GOLD, .7)
def s3(t):      # people 54
    livingroom(); k, a = Q.pop(t, 3, 'fifty-four', .2); [person(x, F, 580, 'stand', look=l, to='think', u=.45 + .25 * math.sin(t * 5 + x), mood=0) for x, l in ((300, 'woman'), (560, 'worker'))]; text('54%', 1220, 460, 380 * max(.4, k), WHITE, a, outline=20); text('50%', 1220, 690, 120, GOLD, .9, outline=10); sparkles(t, 18, GOLD, .7)
def s4(t):      # police and judge shrug
    office(); g = Q.u(t, 4, 'better', .3, .15); p_ = .45 + .3 * math.sin(t * 7); person(520, F, 600, 'stand', look='police', to='refuse', u=p_, mood=-1); person(1400, F, 600, 'stand', look='priest' if False else 'boss', face=-1, to='refuse', u=1 - p_ if False else p_, mood=-1); gavel(1130, F - 200, 260, 1, .5 + .5 * math.sin(t * 8)); pedestal(1130, F, 260, 170); magnify(780, 470 + 12 * math.sin(t * 5), 110); text('54%', 960, 330, 200, WHITE, g, outline=14) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def magnify(x, y, r):
    if P.glow: return
    ln(x + r * .7, y + r * .7, x + r * 1.5, y + r * 1.5, (.52, .34, .20), 1, 28); circle(x, y, r, (.80, .84, .90), 1); circle(x, y, r * .82, (.36, .52, .66), 1); ln(x - r * .4, y + r * .1, x + r * .1, y - r * .45, WHITE, .6, 12)
def s5(t):      # muted tv
    livingroom(); g = Q.u(t, 5, 'sound', .3, .1); tvface(1080, 470, 660, t); mute(1560, 470, 120, max(.3, g)); person(420, F, 600, 'stand', look='woman', to='think', u=.5 + .25 * math.sin(t * 5), mood=-1); sparkles(t, 18, GOLD, .7)
def tvface(x, y, w, t):
    if P.glow: return
    h = w * .60; frect(x - w / 2, y - h / 2, w, h, 16, (.10, .11, .14), 1); frect(x - w * .47, y - h * .45, w * .94, h * .90, 8, (.36, .56, .70), 1); P.c.save(); P.c.rectangle(x - w * .47, y - h * .45, w * .94, h * .90); P.c.clip(); person(x, y + h * 1.42, w * 1.02, 'stand', look='conman', face=-1, mood=1 if math.sin(t * 12) > 0 else 0); P.c.restore(); frect(x - 30, y + h / 2, 60, F - y - h / 2, 0, (.16, .17, .21), 1); frect(x - 150, F - 18, 300, 18, 6, (.16, .17, .21), 1)
def mute(x, y, r, a):
    if P.glow: return
    path(P.c, [(x - r * .8, y - r * .3), (x - r * .35, y - r * .3), (x + r * .2, y - r * .8), (x + r * .2, y + r * .8), (x - r * .35, y + r * .3), (x - r * .8, y + r * .3)], WHITE, a); ln(x - r, y - r * .9, x + r * .8, y + r * .9, RED, a, 26)
def s6(t):      # headphones, listening
    livingroom(); g = Q.u(t, 6, 'listening', .3, .15); _, _, hd = person(640, F, 610, 'stand', kind='you', to='think' if g <= 0 else 'cheer', u=.35 + .2 * math.sin(t * 6)); headphones(hd[0], hd[1] + 6, 170); [ringw(1180 - 0 * i, 440, 70 + ((t * 170 + i * 80) % 240), i) for i in range(3)]; liar(1420, t, -1, 60, 0); sparkles(t, 18, GOLD, .7)
def ringw(x, y, r, i):
    if P.glow: return
    c = P.c; c.new_path(); c.arc(x + 120, y, r, math.pi * .8, math.pi * 1.2); rgba(GOLD, max(.1, 1 - r / 330)); c.set_line_width(14); c.stroke()
def s7(t):      # who fooled you
    livingroom(night=1.0); g = Q.u(t, 7, 'fooled', .3, .1); person(430, F, 610, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); u = seg(t, S(7), S(7) + 1.6); hd = liar(1480, t, -1, 60 + 260 * eo(u)); text('?', 880, 440, 330 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): livingroom(); _, _, hd = person(790, F, 560, 'stand', look='conman', face=-1, to='cheer', u=.3, mood=1); longnose(hd[0] - 56, hd[1] + 6, 230, 1, -1); person(210, F, 540, 'stand', kind='you', to='think', u=.6)
