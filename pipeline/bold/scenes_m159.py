"""m159 The red paperclip - 16:9, It Really Happened 18. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # a paperclip and a house
    farm(); u = eo(seg(t, 0, .5)); cottage(1330, F, 540); paperclip(470, 330, 420, 1, .10 * math.sin(t * 5) - .1); person(640, F, 560, 'stand', look='friend', to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1)
    arrow(740, 330, 740 + 220 * max(.3, u), 330, 1, GOLD, 1, 18, 48)
    sparkles(t, 18, GOLD, .7)
def s1(t):      # the offer online
    bedroom(bed_x=-900); g = Q.u(t, 1, 'bigger', .3, .1); desk(640, F, 420, laptop=True); person(400, F, 570, 'stand', look='friend', to='carry', u=.6 + .22 * math.sin(t * 9), mood=1); paperclip(1010, 400, 260, 1, .12 * math.sin(t * 4)); arrow(1190, 400, 1330, 400, 1, GOLD, 1, 16, 44); gift(1560, F, lerp(180, 420, g)) if g > 0 else text('?', 1530, 420, 260, GOLD, 1, outline=16)
def s2(t):      # the fish pen
    street(); k, a = Q.pop(t, 2, 'pen'); person(360, F, 580, 'stand', look='friend', to='carry', u=.85, mood=1); [person(x, F, 550, 'stand', look=l, face=-1, to='cheer', u=.35 + .15 * math.sin(t * 6 + x), mood=1) for x, l in ((1500, 'woman'), (1720, 'cook'))]; fishpen(940, 430, 620 * max(.05, k), a, .10 * math.sin(t * 5))
    sparkles(t, 18, GOLD, .7)
def s3(t):      # doorknob, stove, snowmobile, truck
    street(); W4 = [('doorknob', lambda x, k: doorknob(x, 420, 260 * k)), ('stove', lambda x, k: campstove(x, F, 330 * k, 1, t)), ('snowmobile', lambda x, k: snowmobile(x, F, 430 * k)), ('truck', lambda x, k: van(x, F, 470 * k, 1, 1, (.93, .92, .88), 0, ''))]
    for (w, f), x in zip(W4, (510, 780, 1130, 1550)): k, a = Q.pop(t, 3, w); f(x, max(.02, k)) if a > 0 else None
    person(230, F, 570, 'stand', look='friend', to='point', u=.8 + .22 * math.sin(t * 6), mood=1)
def s4(t):      # a rock star for a snow globe
    hall(seats=False); g = Q.u(t, 4, 'globe', .3, .1); fu = Q.u(t, 4, 'furious', .25, .1); person(400, F, 600, 'stand', look='rocker', to='cheer', u=.6 + .25 * math.sin(t * 8), mood=1); arrow(560, 330, 720, 330, 1, GOLD, 1 - fu, 16, 44); snowglobe(960, F, 215 * max(.05, g), g, t, lambda x, y, h: person(x, y, h, 'cheer', look='rocker', u=.5, mood=1)) if g > 0 else None
    [person(x, F, 550, 'stand', look=l, face=-1, to='cheer' if fu > 0 else 'think', u=(.55 + .35 * math.sin(t * 12 + x)) if fu > 0 else .5, mood=-1) for x, l in ((1420, 'driver'), (1610, 'student2'), (1790, 'woman'))]
def s5(t):      # six thousand of them
    livingroom(); n = int(lerp(5200, 6000, eo(seg(t, Q(5, 'six') - .5, Q(5, 'thousand') + .1)))); g = Q.u(t, 5, 'six', .4, .4); [frect(730, F - 30 - 200 * r, 1080, 18, 4, (.46, .33, .22), 1) for r in range(2)]; [snowglobe(815 + 182 * i, F - 30 - 200 * r, 62, 1, t + i * 3 + r) for r in range(2) for i in range(6)]
    person(420, F, 590, 'stand', look='actor', to='cheer', u=.35 + .15 * math.sin(t * 6), mood=1); text(f'{n:,}', 1270, 290, 220, GOLD, g, outline=16)
def s6(t):      # movie role, then the house
    h = Q.u(t, 6, 'house', .3, .15); farm() if t > Q(6, 'small') - .3 else hall(seats=False); clapboard(1000 if h <= 0 else 760, 430, 330, 1, 'ACTION', t); person(420, F, 590, 'stand', look='friend', to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1); cottage(1380, F, 540 * max(.05, eb(h))) if h > 0 else person(1450, F, 590, 'stand', look='actor', face=-1, to='carry', u=.8, mood=1)
    sparkles(t, 18, GOLD, .7)
def s7(t):      # the drawer
    livingroom(night=1); g = Q.u(t, 7, 'desk', .4, .3); person(520, F, 590, 'stand', kind='you', to='point', u=.55 + .22 * math.sin(t * 5)); frect(860, F - 300, 760, 300, 10, (.46, .33, .22), 1); frect(890, F - 268, 700, 110, 6, (.36, .25, .16), 1); frect(890 - 14 * g, F - 268 + 60 * g, 700 + 28 * g, 116, 6, (.58, .42, .28), 1); circle(1240, F - 210 + 60 * g, 16, GOLD, 1); paperclip(1240, 380 + 14 * math.sin(t * 5), 380 * max(.02, g), g, .1 * math.sin(t * 3))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): farm(); cottage(690, F, 500); paperclip(250, F - 330, 330, 1, -.1)
