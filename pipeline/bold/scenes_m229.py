"""m229 Thirty-two dollars - 16:9, What People Really Do 27. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def play(x, t, h=590, m=1, suit=False): person(x, F, h, 'stand', look='bell', to='carry', u=.82 + .05 * math.sin(t * 6), mood=m); violin(x + 88, F - h * .60, h * .54, 1, -.30, math.sin(t * 5))
def x_(x, sp, t): return (x + sp * t) % 2300 - 180
def walkers(t, xs, sp=230, h=540): [person(((x + sp * t) % 2300) - 180, F, h, 'walk', look=l, a=max(0, min(1, (x_(x, sp, t) - 110) / 110, (1810 - x_(x, sp, t)) / 110)), u=(t * 1.6 + i * .3) % 1, mood=0) for i, (x, l) in enumerate(zip(xs, ('boss', 'woman', 'worker', 'student', 'nurse', 'man', 'cook')))]
def s0(t):      # the case and the number
    subway(); play(480, t); violincase(880, F, 400, 1, 1, t); k = eb(seg(t, .15, .5)); text('$32', 1480, 470, 400 * max(.4, k), GOLD, 1, outline=21); sparkles(t, 18, GOLD, .7)
def s1(t):      # old violin
    hall(seats=False); k, a = Q.pop(t, 1, 'three'); stage_glow(720, 480, 380, GOLD, .7); violin(760, 500, 880, 1, -.10 + .05 * math.sin(t * 3), None); text('300', 1560, 380, 260 * max(.4, k), GOLD, a, outline=17); text('YEARS', 1560, 570, 130, WHITE, a, outline=10); sparkles(t, 18, GOLD, .7)
def s2(t):      # concert hall
    hall(); stage_glow(960, 470, 380, GOLD, .8); play(930, t, 560); [note_(620 + 230 * i, 380 - 60 * math.sin(t * 2 + i), t, i) for i in (0, 3)]; sparkles(t, 18, GOLD, .7)
def note_(x, y, t, i):
    if P.glow: return
    shape_e(x, y + 60, 26, 19, GOLD, 1); ln(x + 23, y + 56, x + 23, y - 30, GOLD, 1, 9); ln(x + 23, y - 30, x + 58, y - 8, GOLD, 1, 11)
def s3(t):      # walk past
    subway(); play(460, t, 580, 0); walkers(t, (760, 1060, 1360, 1680, 1990, 2250), 330, 540); sparkles(t, 18, GOLD, .7)
def s4(t):      # seven
    subway(); play(400, t, 580, 1); violincase(700, F, 260, 1, .6, t); k, a = Q.pop(t, 4, 'seven'); [person(960 + 125 * i, F, 500 + 24 * (i % 3), 'stand', look=l, face=-1, a=seg(t, S(4) + .08 * i, S(4) + .1 + .08 * i), to='think', u=.45 + .2 * math.sin(t * 5 + i), mood=1) for i, l in enumerate(('woman', 'dad', 'student', 'gran', 'nurse', 'kid', 'man'))]; sparkles(t, 18, GOLD, .7)
def s5(t):      # one
    subway(); g = Q.u(t, 5, 'knew', .3, .1); play(520, t, 590, 1); stage_glow(1260, 480, 320, GOLD, .7 * g); person(1260, F, 580, 'stand', look='mom', face=-1, to='cheer', u=.45 + .35 * math.sin(t * 9), mood=1); text('!', 1620, 440, 340 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
def s6(t):      # billboard
    street(); g = Q.u(t, 6, 'joshua', .3, .15); billboard(1130, F, 740, 1, 'JOSHUA BELL'); violin(1150, 365, 460, 1, -.08 + .04 * math.sin(t * 3), None); play(400, t, 590, 1); sparkles(t, 18, GOLD, .7)
def s7(t):      # you
    subway(); g = Q.u(t, 7, 'today', .3, .15); person(1150, F, 600, 'stand', kind='you', to='phone', u=.85 + .05 * math.sin(t * 5)); play(480, t, 560, 0); text('?', 1580, 440, 370 * max(.4, g), GOLD, g, outline=20); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): subway(); person(290, F, 560, 'stand', look='bell', to='carry', u=.85, mood=1); violin(376, F - 336, 310, 1, -.3, .2); violincase(740, F, 420)
