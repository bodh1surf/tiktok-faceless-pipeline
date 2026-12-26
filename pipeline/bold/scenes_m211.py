"""m211 The precious soda can - 16:9, The Real Price 14. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # can on a velvet stand
    hall(seats=False); stage_glow(960, 470, 380, GOLD, .7); pedestal(960, F, 340, 130); sodacan(960, F - 130, 350, 1, 0, .04 * math.sin(t * 5)); person(420, F, 600, 'stand', look='princess', to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1); person(1520, F, 600, 'stand', look='boss', face=-1, to='cheer', u=.4 + .2 * math.sin(t * 6), mood=1); sparkles(t, 18, GOLD, .7)
def s1(t):      # in the ground, stuck
    farm(); g = Q.u(t, 1, 'out', .3, .1); person(560, F, 590, 'stand', look='worker', to='push', u=.3 + .35 * abs(math.sin(t * 5)), mood=-1); rock(1130, F, 520, t); text('?', 1620, 420, 330 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
def rock(x, y, w, t):
    if P.glow: return
    path(P.c, [(x - w * .5, y), (x - w * .42, y - w * .34), (x - w * .12, y - w * .58), (x + w * .26, y - w * .50), (x + w * .48, y - w * .20), (x + w * .5, y)], (.52, .34, .26), 1); path(P.c, [(x - w * .12, y - w * .58), (x + w * .26, y - w * .50), (x + w * .48, y - w * .20), (x + w * .06, y - w * .26)], (.64, .44, .34), 1); [shape_e(x + dx * w, y - dy * w, 17, 11, (.92, .95, .98), .6 + .4 * math.sin(t * 5 + i)) for i, (dx, dy) in enumerate(((-.3, .18), (-.1, .36), (.12, .14), (.3, .24), (.0, .1), (-.22, .32)))]
def s2(t):      # the monument
    park(night=1); g = Q.u(t, 2, 'tip', .4, .2); obelisk(1060, F, 555, 1, g); person(480, F, 580, 'stand', look='conman', to='point', u=.55 + .2 * math.sin(t * 6), mood=1); person(1520, F, 580, 'stand', look='annie', face=-1, to='cheer', u=.4 + .2 * math.sin(t * 7), mood=1); sparkles(t, 18, GOLD, .7)
def s3(t):      # on show
    hall(seats=False); stage_glow(1060, 470, 380, (.6, .85, 1), .6); pedestal(1060, F, 360, 130); alutip(1060, F - 130, 330); [person(x, F, 580, 'stand', look=l, face=f, to='cheer', u=.4 + .25 * math.sin(t * 6 + x), mood=1) for x, l, f in ((330, 'annie', 1), (580, 'conman', 1), (1560, 'princess', -1))]; sparkles(t, 18, GOLD, .7)
def s4(t):      # two men, one idea
    lab(); g = Q.u(t, 4, 'electricity', .25, .1); person(420, F, 590, 'stand', look='student', to='cheer' if g > 0 else 'think', u=.5 + .2 * math.sin(t * 7), mood=1); person(1500, F, 590, 'stand', look='chemist', face=-1, to='cheer' if g > 0 else 'think', u=.5 + .2 * math.sin(t * 7 + 1), mood=1); waves_(960, t); [bolt(x, 440 + 14 * math.sin(t * 20 + x), 230 * max(.02, g), g) for x in (680, 1240)]
def waves_(x, t):
    if P.glow: return
    [path(P.c, [(x - 150, F - 20 - 34 * i + 8 * math.sin(t * 3 + i)), (x - 70, F - 50 - 34 * i, x + 70, F + 10 - 34 * i, x + 150, F - 20 - 34 * i - 8 * math.sin(t * 3 + i))], (.34, .60, .82), .9, 13) for i in range(5)]
def s5(t):      # the price falls
    office(); u = eio(seg(t, S(5) + .3, Q(5, 'two') + .15)); person(360, F, 590, 'stand', look='boss', to='cheer', u=.45 + .25 * math.sin(t * 8), mood=-1); monitor(1080, F, 740, 1, '', '', RED, t, True); text(f'${int(round(lerp(16, 2, u)))}', 1080, 430, 300, GOLD, 1, outline=18); cal_page(1660, 470, 220, Q.u(t, 5, 'five', .3, .1), .05 * math.sin(t * 4), 'YEARS', '5')
def s6(t):      # crush
    street(); u = eo(Q.u(t, 6, 'crush', .25, .05)); person(560, F, 600, 'stand', kind='you', to='push', u=.25 + .2 * math.sin(t * 6)); sodacan(1060, F, 370, 1, u, .05 * math.sin(t * 6) * (1 - u)); [sodacan(1420 + 130 * i, F, 170, 1, .85, .2 * (i - 1)) for i in range(3)]; sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): hall(seats=False); stage_glow(500, F - 300, 330, GOLD, .7); pedestal(500, F, 400, 120); sodacan(500, F - 120, 370)
