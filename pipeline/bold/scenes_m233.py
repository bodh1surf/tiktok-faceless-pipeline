"""m233 Five pence - 16:9, The Real Price 16. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def bagwall(n, x0, y0, t, a=1.0, s='', w=118, cols=7, dx=150, dy=170): [plasticbag(x0 + dx * (i % cols), y0 + dy * (i // cols), w, a, t + i, 0, 0, s) for i in range(n)]
def s0(t):      # coin beats bags
    mall(); u = seg(t, .5, 1.6); [plasticbag(820 + 150 * (i % 7) + 900 * u * (1 if i % 2 else .7) * (i % 3 + 1) / 3, 470 + 170 * (i // 7) - 260 * u, 118, 1 - u, t + i, u * 2, 0, '') for i in range(14)]; fivepence(440, 500, 200 * (1 + .04 * math.sin(t * 6)), 1); text('-7 BILLION', 1240, 480, 230 * max(.4, eb(seg(t, .9, 1.3))), GOLD, seg(t, .9, 1.0), outline=16) if t > .9 else None; sparkles(t, 18, GOLD, .7)
def s1(t):      # free
    mall(); g = Q.u(t, 1, 'free', .3, .1); person(430, F, 580, 'stand', look='waitress', to='carry', u=.65 + .15 * math.sin(t * 6), mood=1); table(860, F, 520); [plasticbag(700 + 160 * i, F - 150, 140, 1, t + i, 0, 1, '') for i in range(3)]; person(1330, F, 580, 'stand', look='man', face=-1, to='cheer', u=.4 + .25 * math.sin(t * 7), mood=1); saletag(1680, 440, 300, '', 'FREE', g, .05 * math.sin(t * 4)); sparkles(t, 18, GOLD, .7)
def s2(t):      # 140 each
    livingroom(); k, a = Q.pop(t, 2, 'forty'); person(360, F, 580, 'stand', look='man', to='slump', u=.4 + .2 * math.sin(t * 5), mood=-1); bagwall(12, 640, 610, t, 1, '', 130, 6, 105, 165); text('140', 1540, 480, 380 * max(.4, k), GOLD, a, outline=20); sparkles(t, 18, GOLD, .7)
def s3(t):      # 5p at the till
    mall(); g = Q.u(t, 3, 'five', .3, .1); person(430, F, 580, 'stand', look='waitress', to='point', u=.5 + .2 * math.sin(t * 6), mood=0); table(860, F, 420); plasticbag(860, F - 150, 240, 1, t, 0, 0, ''); fivepence(1290, 470, 165 * max(.05, eb(g)), g, 1); person(1680, F, 580, 'stand', look='man', face=-1, to='cheer' if g > 0 else 'carry', u=.4 + .3 * math.sin(t * 9), mood=-1 if g > 0 else 1); sparkles(t, 18, GOLD, .7)
def s4(t):      # not banned
    mall(); g = Q.u(t, 4, 'buy', .3, .1); plasticbag(860, 690, 300, 1, t, 0, 0, '5p'); cross(860, 560, 190, 1 - g, RED, 1, 36) if g <= 0 else tick(1220, 480, 140, g, ACC, 1, 36); person(420, F, 580, 'stand', look='officer', to='refuse' if g <= 0 else 'cheer', u=.45 + .25 * math.sin(t * 6), mood=0 if g <= 0 else 1); person(1620, F, 580, 'stand', look='woman', face=-1, to='think', u=.5 + .2 * math.sin(t * 5), mood=0); sparkles(t, 18, GOLD, .7)
def s5(t):      # ten
    street(); k, a = Q.pop(t, 5, 'ten'); person(430, F, 590, 'stand', look='man', to='carry', u=.35 + .08 * math.sin(t * 6), mood=1); totebag(610, F - 90, 200, 1, t, .05 * math.sin(t * 4)); text('140', 1040, 480, 300, (.60, .66, .76), 1, outline=17); cross(1040, 480, 190, a, RED, 1, 32) if a > 0 else None; text('10', 1540, 480, 420 * max(.4, k), ACC, a, outline=21); sparkles(t, 18, GOLD, .7)
def s6(t):      # you
    mall(); g = Q.u(t, 6, 'time', .3, .15); person(480, F, 600, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); mug(900, F - 60, 230, 1); fivepence(1240, 520, 140, 1, math.cos(t * 2)); text('?', 1620, 450, 370 * max(.4, g), GOLD, g, outline=20); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): mall(); plasticbag(310, F - 30, 340, 1, 1, 0, 1, ''); fivepence(740, F - 210, 180)
