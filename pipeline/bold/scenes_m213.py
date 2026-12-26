"""m213 The penny that cost too much - 16:9, The Real Price 15. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # the machine loses
    factory(); person(360, F, 590, 'stand', look='worker', to='cheer', u=.45 + .2 * math.sin(t * 8), mood=-1); mint(980, t); [penny(1220 + 190 * q, 470 + 260 * q * q, 48, 1, math.cos(t * 6 + i)) for i, q in ((i, (t * .8 + i / 4) % 1) for i in range(4))]; text('-$', 1610, 420, 330, RED, 1, outline=19)
def mint(x, t):
    if P.glow: return
    u = abs(math.sin(t * 5)); frect(x - 220, F - 300, 440, 300, 12, (.36, .42, .52), 1); frect(x - 190, F - 270, 380, 120, 8, (.14, .17, .23), 1); frect(x - 60, F - 470 + 90 * u, 120, 200, 8, (.62, .68, .76), 1); frect(x - 160, F - 520, 320, 60, 10, (.80, .30, .28), 1); [circle(x - 130 + 60 * i, F - 80, 18, (GOLD, ACC, RED)[i % 3], .6 + .4 * math.sin(t * 6 + i)) for i in range(3)]; frect(x + 200, F - 330, 60, 50, 6, (.28, .33, .42), 1)
def s1(t):      # one and a half
    office(); g = Q.u(t, 1, 'half', .3, .1); person(300, F, 590, 'stand', look='boss', to='point', u=.5 + .2 * math.sin(t * 6), mood=-1 if g > 0 else 0); penny(760, 500, 180, 1); text('COSTS', 1330, 330, 150, WHITE, 1, outline=12); text('1.6c', 1330, 540, 330 * max(.4, g), RED, g, outline=19); sparkles(t, 18, GOLD, .7)
def s2(t):      # eleven million
    office(); n = int(lerp(3, 11, eo(seg(t, S(2) + .2, Q(2, 'million') + .1)))); person(330, F, 590, 'stand', look='boss', to='slump', u=.4 + .25 * math.sin(t * 5), mood=-1); monitor(1160, F, 860, 1, f'-${n}M', '', RED, t, True)
def s3(t):      # stopped
    factory(); g = Q.u(t, 3, 'stopped', .25, .1); person(380, F, 590, 'stand', look='worker', to='push' if g <= 0 else 'refuse', u=.4 + .2 * math.sin(t * 6), mood=0); mint(1000, 0 if g > 0 else t); stamp('STOP', 1000, 420, 520, g) if g > 0 else None; penny(1560, 560, 150, 1, math.cos(t * 3))
def s4(t):      # rounded coffee
    diner(name=''); up, dn = Q.u(t, 4, 'up', .3, .1), Q.u(t, 4, 'down', .3, .1); person(330, F, 590, 'stand', look='waitress', to='point', u=.5 + .2 * math.sin(t * 6), mood=1); table(860, F, 460); mug(860, F - 150, 230); [arrow(1330, 620, 1330, 360, up, ACC, 1, 30, 80), text('+1c', 1330, 700, 110, ACC, up, outline=9)] if up > 0 else None; [arrow(1620, 360, 1620, 620, dn, RED, 1, 30, 80), text('-1c', 1620, 700, 110, RED, dn, outline=9)] if dn > 0 else None; sparkles(t, 18, GOLD, .7)
def s5(t):      # back to the bank
    street(); building(1330, F, 420, 3, 1, (.40, .44, .54)); text('BANK', 1330, F - 90, 130, GOLD, 1, outline=11); person(420, F, 590, 'stand', look='woman', to='carry', u=.7 + .1 * math.sin(t * 6), mood=1); [penny(lerp(600, 1250, q), 470 - 200 * math.sin(math.pi * q) + 200 * q, 42, 1, math.cos(t * 7 + i)) for i, q in ((i, (t * .7 + i / 5) % 1) for i in range(5))]
def pjar(x, y, w, n):
    if P.glow: return
    frect(x - w / 2, y - w * 1.25, w, w * 1.25, w * .14, (.80, .90, .94), .32); r = random.Random(3); [penny(x + r.uniform(-.38, .38) * w, y - w * (.10 + .075 * (i // 4)), w * .10, 1, r.uniform(.5, 1)) for i in range(n)]; frect(x - w * .42, y - w * 1.36, w * .84, w * .15, 8, (.60, .64, .70), 1); frect(x - w * .40, y - w * 1.10, w * .08, w * .9, 8, WHITE, .4)
def s6(t):      # except the jars
    bedroom(bed_x=-900); frect(620, F - 200, 1150, 24, 6, (.46, .33, .22), 1); [pjar(x, F - 200, 230, n) for x, n in ((780, 34), (1140, 44), (1500, 26))]; person(360, F, 590, 'stand', look='dad', to='point', u=.5 + .25 * math.sin(t * 5), mood=1); sparkles(t, 18, GOLD, .7)
def s7(t):      # yours
    bedroom(bed_x=-900); g = Q.u(t, 7, 'yours', .3, .1); person(520, F, 600, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); table(1160, F, 460); pjar(1160, F - 150, 270, 40); text('?', 1590, 420, 330 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): office(); stage_glow(500, F - 260, 330, GOLD, .4); penny(500, F - 250, 260)
