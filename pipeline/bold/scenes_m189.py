"""m189 Six jams beat twenty-four - 16:9, What People Really Do 23. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

JC = ((.80, .20, .26), (.92, .56, .18), (.42, .20, .50), (.86, .36, .46), (.30, .52, .28))
def jams(x, n, cols, w=62): rows = -(-n // cols); table(x, F, cols * w * 1.25 + 70); [jam(x + (i % cols - (min(cols, n) - 1) / 2) * w * 1.25, F - 150 - (i // cols) * w * 1.30, w, JC[(i * 7) % 5]) for i in range(n)]
def s0(t):      # two tables
    canteen(); jams(520, 24, 8); jams(1330, 6, 3, 80); person(960, F, 580, 'stand', look='woman', to='think', u=.5 + .2 * math.sin(t * 5), mood=1); k = eb(seg(t, .4, .8)); text('6', 1330, 300, 230 * max(.4, k), GOLD, k, outline=17); sparkles(t, 18, GOLD, .7)
def s1(t):      # sometimes 24, sometimes 6
    canteen(); s6_ = t > Q(1, 'six') - .1; k, a = Q.pop(t, 1, 'six') if s6_ else Q.pop(t, 1, 'twenty-four'); person(330, F, 590, 'stand', look='waitress', to='point', u=.5 + .2 * math.sin(t * 5), mood=1); jams(960, 6 if s6_ else 24, 3 if s6_ else 8, 82 if s6_ else 74); text('6' if s6_ else '24', 1560, 440, 340 * max(.01, k), GOLD, a, outline=20)
def s2(t):      # bigger crowd
    canteen(); u = eo(seg(t, S(2), Q(2, 'crowd') + .2)); [person(lerp(-200 - 150 * i, 1380 + 112 * (i - 4), u) if i > 3 else lerp(-200 - 100 * i, 130 + 112 * i, u), F, 540, 'walk' if u < 1 else 'stand', look=l, face=1 if i < 4 else (1 if u < 1 else -1), to=None if u < 1 else 'point', u=.45 + .2 * math.sin(t * 6 + i), mood=1) for i, l in enumerate(('woman', 'dad', 'student', 'gran', 'cook', 'man', 'friend', 'student2'))]; jams(960, 24, 8, 66)
def s3(t):      # three in a hundred
    canteen(); k, a = Q.pop(t, 3, 'three'); jams(470, 24, 8, 60); crowd_(1330, 3, t, k); text('3%', 1330, 330, 260 * max(.01, k), RED, a, outline=17); person(890, F, 560, 'stand', look='man', to='slump', u=.45 + .2 * math.sin(t * 6), mood=-1)
def crowd_(x, n, t, k):      # one hundred little shoppers, n of them gold
    if P.glow: return
    for i in range(100): xx = x - 360 + 40 * (i % 20) - 20; yy = 480 + 62 * (i // 20); on = (i * 37) % 100 < n and k > 0; col = GOLD if on else (.34, .40, .50); circle(xx, yy, 11, col, 1); frect(xx - 9, yy + 12, 18, 28, 8, col, 1)
def s4(t):      # thirty in a hundred
    canteen(); k, a = Q.pop(t, 4, 'thirty'); jams(420, 6, 3, 82); person(780, F, 560, 'stand', look='woman', to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1); crowd_(1330, 30, t, k); text('30%', 1330, 330, 260 * max(.01, k), ACC, a, outline=17)
def s5(t):      # not always
    office(); g = Q.u(t, 5, 'always', .3, .1); person(380, F, 590, 'stand', look='engineer', to='refuse' if g > 0 else 'point', u=.45 + .2 * math.sin(t * 6), mood=0); [monitor(x, F, 470, 1, s, '', c, t + i) for i, (x, s, c) in enumerate(((840, 'YES', ACC), (1500, 'NO', RED)))]
def s6(t):      # movie night
    livingroom(night=1); g = Q.u(t, 6, 'scroll', .4, .2); tv(1220, F, 680, 1, 0); reel(1220, F - 335, 530, t); person(520, F, 600, 'stand', kind='you', to='point', u=.45 + .12 * math.sin(t * 7))
def reel(x, y, w, t):
    if P.glow: return
    c = P.c; c.save(); c.rectangle(x - w / 2, y - w * .25, w, w * .5); c.clip(); d = (t * 170) % 170
    for i in range(-1, 6): xx = x - w / 2 + 170 * i + 10 - d; j = i + int(t * 170 // 170); [(frect(xx, y - w * .23 + 128 * r, 150, 114, 8, JC[(j + 2 * r) % 5], 1), circle(xx + 75, y - w * .23 + 128 * r + 57, 26, WHITE, .35)) for r in range(2)]
    c.restore()
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): canteen(); jams(330, 24, 7, 62); jams(800, 6, 3, 74)
