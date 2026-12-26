"""m147 The smoky room - 16:9, What People Really Do 16. True: papers in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def sitter(x, look, t, to=None, u=0.0, mood=0, face=1, h=520, a=1.0): chair(x - face * 6, F, a, face); return person(x, F, h, 'sit', look=look, to=to, u=u, mood=mood, face=face, a=a)
def form(x, t, look, mood=0, h=520, face=1):
    p = sitter(x, look, t, 'write', .7 + .1 * math.sin(t * 9 + x), mood, face, h); frect(x + face * 62, F - 218, 130, 14, 4, (.94, .93, .88), 1) if face > 0 else frect(x - 170, F - 218, 130, 14, 4, (.94, .93, .88), 1); return p
def s0(t):      # smoke everywhere, three people writing
    vx, vy = waiting(vent=1640); smoke(vx, vy, t + 4, 1, -1100, 120, 34, 1.3); [form(x, t, l) for x, l in ((560, 'student'), (900, 'cook'), (1240, 'student2'))]; haze(t, .45 + .1 * t)
def s1(t):      # out of the wall
    vx, vy = waiting(vent=1600); g = Q.u(t, 1, 'smoke', .6, .1); [form(x, t, l) for x, l in ((480, 'student'), (820, 'cook'), (1160, 'student2'))]; smoke(vx, vy, t, g, -500, 60); [ring(vx, vy, 170, t, Q(1, 'wall') - .1, .7, RED)] if t > Q(1, 'wall') - .1 else None
def s2(t):      # alone: up and out
    vx, vy = waiting(vent=1600); r = t > Q(2, 'three') - .2; u = seg(t, Q(2, 'three') - .2, Q(2, 'help') + .4); smoke(vx, vy, t, 1, -620, 120); chair(1000, F) if r else None
    person(lerp(1000, 420, u), F, 560, 'run', look='student', face=-1, mood=-1) if r else form(1000, t, 'student'); k, a = Q.pop(t, 2, 'three'); text('3 OF 4', 1080, 330, 230 * k, ACC, a, outline=15)
def s3(t):      # two calm actors
    vx, vy = waiting(vent=1660); g = Q.u(t, 3, 'actors', .3, .1); smoke(vx, vy, t, 1, -700, 100); stage_glow(520, 500, 260, GOLD, .5 * g); stage_glow(1240, 500, 260, GOLD, .5 * g); form(520, t, 'boss'); form(1240, t, 'woman'); sitter(880, 'student', t, 'think', .6, -1, 1 if math.sin(t * 3) > 0 else -1); [text('ACTOR', x, 310, 120, GOLD, g, outline=11) for x in (520, 1240)]
def s4(t):      # one in ten
    waiting(vent=1700); g = Q.u(t, 4, 'ten', .3, .1); L = ('student', 'cook', 'student2', 'dad', 'woman', 'friend', 'mom', 'man', 'girl', 'boss')
    stage_glow(960, 520, 260, GOLD, .7 * g)
    for i, l in enumerate(L): on = i == 4; person(400 + 140 * i, F, 410, 'stand', look=l, to='cheer' if on and g > 0 else 'stand', u=.55 + .3 * math.sin(t * 8), mood=-1 if on else 0)
    haze(t, .55); k, a = Q.pop(t, 4, 'one'); text('1 IN 10', 960, 260, 150 * k, RED, a, outline=13)
def s5(t):      # waving it away
    vx, vy = waiting(vent=1640); smoke(vx, vy, t + 6, 1, -1000, 130, 34, 1.3); w = Q.u(t, 5, 'waved', .3, .1); e = Q.u(t, 5, 'rubbed', .2, .1); haze(t, .35)
    for i, (x, l) in enumerate(((560, 'student'), (900, 'cook'), (1240, 'student2'))): sitter(x, l, t, 'cheer' if w > 0 else 'think' if e > 0 else 'talk', (.62 + .35 * math.sin(t * 10 + i)) if w > 0 else .8 + .15 * math.sin(t * 9 + i), -1)
    if e <= 0: [text('COUGH', x, 300 + 14 * math.sin(t * 9 + x), 105, WHITE, eo(seg(t, S(5) + .15 + d, S(5) + .3 + d)), outline=10) for x, d in ((650, 0), (1200, .3))]
def s6(t):      # just a kettle
    waiting(vent=1700); g = Q.u(t, 6, 'steam', .3, .3); person(480, F, 580, 'stand', look='student', to='refuse', u=.5 + .15 * math.sin(t * 5), mood=1); person(1660, F, 580, 'stand', look='engineer', face=-1, to='think', u=.6, mood=0); haze(t, .3)
    if g > 0: [circle(640 + 70 * i, 330 + 14 * i, 16 + 9 * i, WHITE, g) for i in range(3)]; oval(1090, 440, 270 * g, 200 * g, WHITE, g); kettle(1060, 560, 260 * g, g, t)
def s7(t):      # you, between two calm people
    vx, vy = waiting(vent=1640); smoke(vx, vy, t + 5, 1, -1000, 130, 34, 1.3); form(480, t, 'boss'); form(1330, t, 'woman'); chair(900, F); y = Q.u(t, 7, 'you', .3, .1); person(900, F, 540, 'sit', kind='you', to='think', u=.6 + .1 * math.sin(t * 4)); haze(t, .4); k, a = Q.pop(t, 7, 'fool'); text('?', 1110, 340, 250 * k, GOLD, a, outline=15)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): vx, vy = waiting(vent=880); [form(x, 1, l) for x, l in ((330, 'student'), (660, 'cook'))]; smoke(vx, F - 380, 6, 1, -700, 130, 34, 1.3); haze(2, .4)
