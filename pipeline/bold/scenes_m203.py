"""m203 The billion dollar pizza - 16:9, It Really Happened 29. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # two pizzas, a silly number
    kitchen(); n = lerp(.1, 1.1, eo(seg(t, .1, 1.4))); [pizza(x, 520, 165, 1, t + x) for x in (820, 1170)]; person(420, F, 600, 'stand', look='student2', to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1); text(f'${n:.1f}B', 1580, 470, 260, GOLD, 1, outline=17); sparkles(t, 18, GOLD, .7)
def s1(t):      # forty-one dollars then
    bedroom(bed_x=-900); k, a = Q.pop(t, 1, 'forty-one'); person(380, F, 590, 'stand', look='student2', to='carry', u=.7 + .15 * math.sin(t * 6), mood=0); [bitcoin(700 + 130 * (i % 4), 640 - 125 * (i // 4) + 6 * math.sin(t * 4 + i), 58, 1, t) for i in range(12)]; text('$41', 1510, 460, 370 * max(.4, k), WHITE, a, outline=20)
def s2(t):      # the post
    bedroom(bed_x=-900); g = Q.u(t, 2, 'pizzas', .3, .1); desk(760, F, 420, laptop=True); person(430, F, 590, 'stand', look='student2', to='carry', u=.55 + .1 * math.sin(t * 13), mood=1); bubble('PIZZA?', 1330, 370, 560, 190, 1, tail=-1); [pizza(1210 + 260 * i, 620, 110 * max(.02, g), g, t + i) for i in range(2)]
def s3(t):      # ordered by a stranger
    street(); u = eo(seg(t, S(3) + .1, Q(3, 'ordered') + .3)); person(420, F, 570, 'stand', look='friend', to='phone', u=.85 + .06 * math.sin(t * 6), mood=1); [pizzabox(lerp(560, 1260, u), F - 260 - 60 * i + 6 * math.sin(t * 7), 300) for i in range(2)]; person(1560, F, 590, 'stand', look='student2', face=-1, to='cheer', u=.4 + .3 * math.sin(t * 8), mood=1); text('19', 700, 400, 230, GOLD, Q.u(t, 3, 'nineteen-year-old', .3, .1), outline=16)
def pizzabox(x, y, w):
    if P.glow: return
    frect(x - w / 2, y - 26, w, 54, 6, (.86, .70, .46), 1); frect(x - w / 2, y - 26, w, 12, 6, (.94, .80, .58), 1); frect(x - w * .16, y - 6, w * .32, 26, 4, (.80, .26, .20), 1)
def s4(t):      # over a billion
    livingroom(); u = eio(seg(t, S(4) + .2, Q(4, 'billion') + .1)); person(400, F, 590, 'stand', look='student2', to='cheer', u=.5 + .35 * math.sin(t * 10), mood=-1); monitor(1230, F, 820, 1, f'${int(lerp(41, 1100, u)):,}M' if u > .1 else '$41', '', GOLD, t); sparkles(t, 18, GOLD, .7)
def s5(t):      # a great deal
    kitchen(); g = Q.u(t, 5, 'deal', .3, .1); person(600, F, 600, 'stand', look='student2', to='cheer', u=.4 + .2 * math.sin(t * 6), mood=1); pizza(1130, 510, 215, 1, t, 8 - int(4 * seg(t, S(5), S(6)))); tick(1560, 430, 130, g, ACC, 1, 34) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s6(t):      # pizza day
    canteen(); [person(x, F, 560, 'stand', look=l, face=f, to='cheer', u=.4 + .25 * math.sin(t * 7 + x), mood=1) for x, l, f in ((300, 'woman', 1), (540, 'dad', 1), (1380, 'student', -1), (1620, 'cook', -1))]; table(960, F, 560); pizza(960, F - 300, 145, 1, t); bitcoin(960, 290, 62, 1, t); sparkles(t, 18, GOLD, .7)
def s7(t):      # your 41 dollars
    kitchen(); g = Q.u(t, 7, 'forty-one', .3, .1); person(520, F, 600, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); wallet(1060, 560, 380, 1, 3); text('$41', 1530, 460, 330 * max(.4, g), GOLD, g, outline=19); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): kitchen(); pizza(300, F - 230, 215, 1, 1); pizza(760, F - 230, 215, 1, 3); bitcoin(530, F - 90, 80)
