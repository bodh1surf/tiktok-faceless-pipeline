"""m179 Sir penguin - 16:9, It Really Happened 22. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def guards(xs, t, to='stand', h=560): [person(x, F, h, 'stand', look='kingsguard', face=1 if x < 960 else -1, to=None if to == 'stand' else to, u=.45 + .15 * math.sin(t * 6), mood=0) for x in xs]
def s0(t):      # a sword over a penguin
    zoo(); d = .35 * abs(math.sin(t * 2.6)); stage_glow(1040, 520, 340, GOLD, .5); person(560, F, 600, 'stand', look='kingsguard', to='carry', u=.9, mood=0); sword(735, 400 - 60 * d, 400, 1, .02 + .3 * (.35 - d)); penguin(1090, F, 330, 1, t, sash=True); guards((1500, 1690), t)
    sparkles(t, 18, GOLD, .7)
def s1(t):      # mascot, lance corporal
    zoo(); g = Q.u(t, 1, 'mascot', .3, .1); c_ = Q.u(t, 1, 'lance', .3, .1); penguin(960, F, 400, 1, t, flap=.4 * abs(math.sin(t * 5)) * g); guards((380, 560), t, 'cheer' if g > 0 else 'stand'); chevrons(1480, 480, 280 * max(.02, c_), 1, c_)
    sparkles(t, 18, GOLD, .7)
def s2(t):      # promoted again
    zoo(); g = Q.u(t, 2, 'promoted', .3, .1); penguin(1000, F, 420, 1, t, flap=.6 * abs(math.sin(t * 6)) * g); person(480, F, 590, 'stand', look='kingsguard', to='point', u=.6 + .2 * math.sin(t * 6), mood=1); chevrons(1480, 470, 280, 1 if g < .5 else 2); ring(1480, 470, 200, t, Q(2, 'promoted'), .8, GOLD)
    sparkles(t, 18, GOLD, .7)
def s3(t):      # corporal, sergeant, colonel
    zoo(); [(chevrons(x, 350, 190 * max(.02, k), n, k, c_), penguin(x, F, h, max(.001, k), t + i, sash=c_)) for i, (x, w, n, h, c_) in enumerate(((420, 'corporal', 2, 270, False), (960, 'sergeant', 3, 290, False), (1500, 'colonel', 0, 310, True))) for k in (Q.u(t, 3, w, .25, .1),)]
    sparkles(t, 18, GOLD, .7)
def s4(t):      # guards in line
    zoo(); g = Q.u(t, 4, 'king', .3, .1); guards([170 + 130 * i for i in range(6)], t, 'stand', 540); guards([1230 + 130 * i for i in range(5)], t, 'stand', 540); stage_glow(1035, 560, 260, GOLD, .8 * g); penguin(1035, F, 300, 1, t); crown_(1035, 330 + 8 * math.sin(t * 4), 190 * max(.02, eb(g))) if g > 0 else None
def crown_(x, y, w):
    if P.glow: return
    path(P.c, [(x - w * .42, y + w * .30), (x - w * .50, y - w * .24), (x - w * .22, y + w * .02), (x, y - w * .36), (x + w * .22, y + w * .02), (x + w * .50, y - w * .24), (x + w * .42, y + w * .30)], GOLD, 1); [circle(x + dx * w, y + dy * w, w * .055, RED, 1) for dx, dy in ((-.5, -.26), (0, -.38), (.5, -.26))]
def s5(t):      # the sword, and the puddle
    zoo(); p_ = Q.u(t, 5, 'puddle', .4, .2); q = math.sin((t - S(5)) * 3.2); shape_e(1010, F + 26, 170 * p_, 30 * p_, (.97, .97, .94), 1) if not P.glow else None; penguin(1060, F, 400, 1, t, sash=True); person(560, F, 600, 'stand', look='kingsguard', to='refuse' if p_ > 0 else 'carry', u=.9 if p_ <= 0 else .45 + .1 * math.sin(t * 7), mood=-1 if p_ > 0 else 0); sword(720, 390 + 30 * q, 420, 1 - p_, .06 * q); bubble('OOPS', 1410, 330, 320, 150, p_, tail=-1) if p_ > 0 else None
def s6(t):      # major general
    zoo(); g = Q.u(t, 6, 'general', .3, .15); stage_glow(960, 500, 400, GOLD, .7 * g); penguin(960, F, 470, 1, t, sash=True, flap=.5 * abs(math.sin(t * 6))); guards((330, 520, 1400, 1590), t, 'cheer'); sparkles(t, 20, GOLD, .7)
def s7(t):      # the rank is passed on
    zoo(); g = Q.u(t, 7, 'rank', .3, .15); u = (t * .5) % 1; [penguin(x, F, h, 1, t + i, sash=i == 2 or g <= 0) for i, (x, h) in enumerate(((760, 360), (1140, 380), (1520, 400)))]; person(330, F, 590, 'stand', look='kingsguard', to='point', u=.6 + .2 * math.sin(t * 5), mood=1); crown_(lerp(760, 1520, eio(g)), 300 - 70 * math.sin(math.pi * eio(g)) + 6 * math.sin(t * 5), 150)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): zoo(); stage_glow(560, F - 260, 330, GOLD, .5); penguin(560, F, 480, 1, 1, sash=True); person(170, F, 540, 'stand', look='kingsguard', to='carry', u=.9)
