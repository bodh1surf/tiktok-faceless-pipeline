"""m239 The Great Stink - 16:9, It Really Happened 38. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def fly2(x, y, t, i): 
    if not P.glow: circle(x + 60 * math.sin(t * 3 + i * 2), y + 40 * math.sin(t * 4.3 + i), 8, (.08, .08, .08), 1)
def s0(t):      # politicians gagging in Parliament
    parliament(); [stink(x, 560, 260, .9, t + x, 2) for x in (700, 1230)]; [person(x, F, 570, 'stand', look=l, face=f, to='refuse', u=.5 + .3 * math.sin(t * 7 + x), mood=-1) for x, l, f in ((420, 'mp', 1), (960, 'mp2', 1), (1520, 'mp', -1))]; sparkles(t, 18, GOLD, .7)
def s1(t):      # the river = a toilet
    river(t); g = Q.u(t, 1, 'toilet', .3, .15); toilet(1080, F + 30, 520 * max(.4, g), g) if g > 0 else None; stink(990, 440, 210, max(.5, g), t, 4); person(380, F, 580, 'stand', look='worker', to='refuse', u=.5 + .3 * math.sin(t * 7), mood=-1); sparkles(t, 18, GOLD, .7)
def river(t):
    london(); frect(-40, F - 40, W + 80, H, 0, (.34, .34, .18), 1) if not P.glow else None
    [ln((i * 211 + 120 * t) % (W + 200) - 100, F - 10 + 30 * (i % 5), (i * 211 + 120 * t) % (W + 200) + 10, F - 10 + 30 * (i % 5), (.50, .50, .26), 1, 7) for i in range(16)] if not P.glow else None
def s2(t):      # years go by, a politician shrugs
    parliament(); n = int(max(0, t - S(2)) * 5); person(520, F, 590, 'stand', look='mp', to='refuse', u=.45 + .25 * math.sin(t * 6), mood=0); cal_stack(1180, 470, 420, 4, 1, 'YEARS', str(1 + n)); sparkles(t, 18, GOLD, .7)
def s3(t):      # smell crawls in through the window
    parliament(); u = eo(Q.u(t, 3, 'reached', .6, .2)); [stink(lerp(520 + 0 * i, 700 + 250 * i, u), lerp(560, 600, u), 230 + 80 * u, .95, t + i, 3) for i in range(3)]; person(1560, F, 590, 'stand', look='mp2', face=-1, to='refuse', u=.35 + .4 * u + .1 * math.sin(t * 9), mood=-1); person(250, F, 580, 'stand', look='mp', to='refuse', u=.3 + .4 * u + .1 * math.sin(t * 8), mood=-1); sparkles(t, 18, GOLD, .7)
def s4(t):      # soaked curtains, smell still there
    g = Q.u(t, 4, 'soaked', .4, .1); w = Q.u(t, 4, 'work', .25, .15); parliament(1, g); h = person(960, F, 580, 'stand', look='worker', to='slump' if w > 0 else 'carry', u=.6 + .2 * math.sin(t * 6), mood=-1 if w > 0 else 0); bucket(1130, F, 180, 1, (.62, .70, .52)); [stink(x, 600, 250, w, t + x, 2) for x in (700, 1230)] if w > 0 else None; sparkles(t, 18, GOLD, .7)
def s5(t):      # out he goes, handkerchief to nose
    parliament(1, 1); u = seg(t, S(5), S(6) if len(SCENES) > 6 else S(5) + 2.5); x = lerp(560, 1250, u); a_, b_, hd = person(x, F, 600, 'walk', look='mp', mood=-1); hankie(hd[0] + 40, hd[1] + 28, 120, t); [stink(x - 260 - 170 * i, 600, 230, .8, t + i, 2) for i in range(2)]; sparkles(t, 18, GOLD, .7)
def hankie(x, y, w, t):
    if P.glow: return
    q = 8 * math.sin(t * 9); path(P.c, [(x - w * .36, y - w * .24), (x + w * .34, y - w * .20), (x + w * .42 + q, y + w * .30), (x + w * .08, y + w * .74 + q), (x - w * .30, y + w * .34)], (.96, .96, .98), 1); path(P.c, [(x - w * .20, y - w * .1), (x + w * .06, y + w * .52)], (.74, .78, .86), 1, 6); path(P.c, [(x + w * .16, y - w * .1), (x + w * .14, y + w * .48)], (.74, .78, .86), 1, 6); limb_(x, y, w)
def limb_(x, y, w): path(P.c, [(x + w * .30, y + w * .9), (x + w * .02, y + w * .16)], (.95, .95, .92), 1, 30)
def s6(t):      # money, then sewers
    sewer(); m = Q.u(t, 6, 'money', .3, .1); k, a = Q.pop(t, 6, 'miles'); person(330, F, 580, 'stand', look='baza', to='point', u=.5 + .25 * math.sin(t * 6), mood=1)
    if a <= 0: [note(1040 + 130 * (i % 3) - 60, 640 - 95 * (i // 3) + 6 * math.sin(t * 5 + i), 250, m, .05 * (i % 3 - 1), '100') for i in range(6)] if m > 0 else None
    else: text('82 MILES', 1130, 500, fit('82 MILES', 900, 260) * max(.4, k), GOLD, a, outline=18)
    sparkles(t, 18, GOLD, .7)
def s7(t):      # the boss has to smell it
    office(); g = Q.u(t, 7, 'boss', .3, .1); s_ = Q.u(t, 7, 'smell', .3, .1); desk(1240, F, 420); binbag(620, F, 260); stink(620, 540, 250, .6 + .4 * s_, t, 3); person(1560, F, 600, 'stand', look='boss', face=-1, to='refuse', u=.3 + .4 * g + .15 * math.sin(t * 8), mood=-1); person(300, F, 570, 'stand', look='janitor', to='point', u=.4 + .15 * math.sin(t * 5), mood=1); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): parliament(); stink(620, 560, 300, 1, 1.0, 3); a_, b_, hd = person(330, F, 570, 'stand', look='mp', mood=-1); hankie(hd[0] + 40, hd[1] + 28, 115, 0); person(880, F, 550, 'stand', look='mp2', face=-1, to='refuse', u=.7, mood=-1)
