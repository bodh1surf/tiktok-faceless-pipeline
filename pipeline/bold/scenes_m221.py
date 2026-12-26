"""m221 Two spoonfuls - 16:9, It Really Happened 33. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def crew(xs, t, h=560, to=None, m=0): [person(x, F, h, 'stand', look=('miner', 'foreman')[i % 3 == 1], face=1 if x < 960 else -1, to=to, u=.42 + .25 * math.sin(t * 6 + i * 1.7), mood=m) for i, x in enumerate(xs)]
def s0(t):      # two little cans for a crowd
    mine(); crew((260, 460, 660, 1260, 1460, 1660), t, 560, 'slump', -1); stage_glow(960, F - 90, 220, GOLD, .5); [tunacan(x, F, 170) for x in (870, 1050)]; tunacan(960, F - 75, 170); text('33', 960, 400, 260, GOLD, 1, outline=17); sparkles(t, 18, GOLD, .7)
def s1(t):      # collapsed
    farm(); u = eo(Q.u(t, 1, 'collapsed', .6, .1)); hill(960, t, u); person(330, F, 580, 'stand', look='worker', to='cheer', u=.4 + .35 * math.sin(t * 10), mood=-1); person(1640, F, 580, 'stand', look='woman', face=-1, to='slump', u=.45 + .2 * math.sin(t * 6), mood=-1); sparkles(t, 18, GOLD, .7)
def hill(x, t, u):
    if P.glow: return
    c = P.c; path(c, [(x - 520, F), (x - 300, 420), (x - 40, 300 + 40 * u), (x + 260, 400), (x + 520, F)], (.46, .34, .26), 1); path(c, [(x - 130, F), (x - 130, 600), (x - 130, 500, x + 130, 500, x + 130, 600), (x + 130, F)], (.08, .07, .07), 1); [frect(x + s * 140 - 16, 560, 32, F - 560, 3, (.52, .36, .22), 1) for s in (-1, 1)]; frect(x - 170, 540, 340, 34, 3, (.52, .36, .22), 1); r = random.Random(7)
    for i in range(16): px, py, q = x + r.uniform(-140, 140), F - r.uniform(0, 210), r.uniform(26, 58); y1 = lerp(260 - 40 * r.random(), py, min(1, u * 1.3)); path(c, [(px - q, y1 + q * .5), (px - q * .5, y1 - q * .6), (px + q * .6, y1 - q * .5), (px + q, y1 + q * .4), (px, y1 + q * .8)], ((.40, .30, .24), (.54, .42, .34))[i % 2], min(1, u * 3))
    [puff(x - 220 + 110 * i, F - 40 - 70 * u * (i % 3), 60 + 60 * u, (.62, .54, .46), .55 * u) for i in range(5)]
def s2(t):      # two spoons
    mine(); g = Q.u(t, 2, 'day', .3, .2); q = .5 + .5 * math.sin(t * 3); tunacan(980, F, 330); person(430, F, 580, 'stand', look='foreman', to='carry', u=.85 + .05 * q, mood=0); person(1530, F, 580, 'stand', look='miner', face=-1, to='carry', u=.85 + .05 * q, mood=-1); spoon(570, 470 - 14 * q, 260, 1, -.12 + .06 * math.sin(t * 4)); spoon(1390, 470 - 14 * q, 260, 1, math.pi + .12 - .06 * math.sin(t * 4)); sparkles(t, 18, GOLD, .7)
def s3(t):      # families up top
    farm(1, 1); g = Q.u(t, 3, 'alive', .3, .15); [person(x, F, 570, 'stand', look=l, face=f, to=p, u=.45 + .2 * math.sin(t * 5 + x), mood=-1) for x, l, f, p in ((330, 'mom', 1, 'think'), (590, 'gran', 1, 'slump'), (1360, 'man', -1, 'think'), (1620, 'girl', -1, 'slump'))]; [candle(x, F, 130, 1, t + x) for x in (820, 960, 1100)]; text('?', 970, 400, 300 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
def s4(t):      # rationing
    mine(); k, a = Q.pop(t, 4, 'two'); crew((330, 560), t, 570, 'carry', 0); tunacan(870, F, 270, 1, max(.12, 1 - .85 * seg(t, S(4), S(5)))); cal_stack(1390, 520, 300 * max(.4, k), 4, a, 'WEEKS', '2+'); sparkles(t, 18, GOLD, .7)
def s5(t):      # the drill
    mine(); u = eo(Q.u(t, 5, 'broke', .5, .15)); n = eb(Q.u(t, 5, 'note', .3, .15)); crew((330, 560, 1400, 1640), t, 570, 'cheer' if u > .3 else 'think', 1 if u > .3 else 0); drill(975, lerp(330, 640, u), 230, 1, t, max(0, min(1, n))); [puff(975 + 90 * math.sin(i * 2.2), 330 + 30 * (i % 3), 40, (.50, .42, .36), .6 * (1 - n)) for i in range(5)]; sparkles(t, 18, GOLD, .7)
def s6(t):      # the note
    farm(); g = Q.u(t, 6, 'okay', .3, .1); letter33(1020, 480, 700, t); person(360, F, 580, 'stand', look='mom', to='cheer', u=.45 + .35 * math.sin(t * 9), mood=1); tick(1620, 470, 130, g, ACC, 1, 34) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def letter33(x, y, w, t):
    if P.glow: return
    with on_(x, y, -.03 + .02 * math.sin(t * 3)): frect(-w / 2, -w * .28, w, w * .56, 6, (.97, .95, .86), 1); text("WE'RE OK.", 0, -w * .11, w * .18, (.74, .20, .18), 1); text('ALL 33', 0, w * .11, w * .20, (.74, .20, .18), 1)
def s7(t):      # boss last
    farm(1, .6); b = Q.u(t, 7, 'last', .4, .5); crew((260, 470, 1480, 1690), t, 560, 'cheer', 1); y = lerp(F + 420, F, eo(min(1, (t - S(7)) / 1.0))) if b <= 0 else F; pit(970); capsule(970, y - 6, 500, 1, lambda x, y_, h: person(x, y_, h, 'stand', look='foreman', mood=1, bob=False)); wheel3(970, 230, 40, 1, t * 3); sparkles(t, 18, GOLD, .7)
def pit(x):
    if P.glow: return
    frect(x - 130, F - 14, 260, 20, 4, (.40, .42, .48), 1)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): mine(); [tunacan(x, F, 230) for x in (400, 640)]; tunacan(520, F - 100, 230); person(180, F, 520, 'stand', look='miner', to='slump', u=.4, mood=-1); person(860, F, 520, 'stand', look='foreman', face=-1, to='slump', u=.4, mood=-1)
