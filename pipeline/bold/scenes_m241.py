"""m241 The birthday country - 16:9, It Really Happened 39. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def fort(t, x=1120, w=800, fl=1.0): sea(); seafort(x, F + 110, w, 1, t, fl); waves(F + 8, (.20, .46, .64), 1, 9, 1.4, 0) if not P.glow else None
def small(x, y, h, look, **k): person(x, y, h, 'stand', look=look, bob=True, **k)
def s0(t):      # fort with a birthday cake and two people on deck
    fort(t, 1200, 640, 1); g = eo(seg(t, .5, 1.0)); person(260, F + 40, 560, 'stand', look='bates', to='cheer', u=.45 + .3 * math.sin(t * 7), mood=1); person(520, F + 40, 540, 'stand', look='joan', to='cheer', u=.5 + .3 * math.sin(t * 7 + 1), mood=1); sparkles(t, 18, GOLD, .7)
def s1(t):      # he rows out to it
    fort(t, 1330, 630, 0); u = eio(seg(t, S(1), Q(1, 'coast') + .4)); boat(lerp(360, 700, u), F + 30, 420, 1, t, lambda x, y: person(x, y, 520, 'stand', look='bates', to='point', u=.5 + .2 * math.sin(t * 5), mood=1)); sparkles(t, 18, GOLD, .7)
def s2(t):      # flag goes up
    sea(); u = eo(Q.u(t, 2, 'flag', .8, .1)); deck(); ln(1230, F, 1230, 230, (.86, .86, .88), 1, 16) if not P.glow else None; sealflag(1238, lerp(620, 250, u), 480, 1, t); person(860, F, 600, 'stand', look='bates', to='cheer', u=.5 + .25 * math.sin(t * 9), mood=1); g = Q.u(t, 2, 'independent', .3, .1); ln(980, 420, 1230, 400, (.80, .76, .66), .9, 6) if u < 1 else None; sparkles(t, 26, GOLD, .9) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def deck():
    if P.glow: return
    frect(-40, F, W + 80, H, 0, (.36, .32, .30), 1); [ln(-40, F + 40 * i, W + 40, F + 40 * i, (.28, .25, .24), 1, 6) for i in range(1, 6)]; ln(-40, 640, W + 40, 640, (.60, .54, .48), 1, 10); [ln(x, 640, x, F, (.60, .54, .48), 1, 10) for x in range(60, W, 210)]
def s3(t):      # two tennis courts
    sea(); deck(); g = Q.u(t, 3, 'two', .3, .1); [court(x, 520, 520, max(.5, g) if i else 1) for i, x in enumerate((840, 1430))]; person(330, F, 580, 'stand', look='bates', to='think', u=.5 + .2 * math.sin(t * 5), mood=0); q = (t * .8) % 1; circle(lerp(640, 1040, abs(2 * q - 1)), 480 - 90 * math.sin(math.pi * ((2 * q) % 1)), 20, (.84, .94, .30), 1) if not P.glow else None; sparkles(t, 18, GOLD, .7)
def court(x, y, w, a):
    if P.glow: return
    h = w * .56; frect(x - w / 2, y - h / 2, w, h, 4, (.22, .52, .38), a); c = P.c; [frect(x + dx * w - ww / 2, y + dy * h - hh / 2, ww, hh, 0, WHITE, a) for dx, dy, ww, hh in ((0, -.44, w * .92, 8), (0, .44, w * .92, 8), (-.46, 0, 8, h * .88), (.46, 0, 8, h * .88), (0, -.32, w * .92, 6), (0, .32, w * .92, 6), (-.24, 0, 6, h * .64), (.24, 0, 6, h * .64), (0, 0, w * .48, 6))]; frect(x - 5, y - h * .5, 10, h, 0, (.12, .14, .18), a)
def s4(t):      # princess
    sea(); deck(); u = eb(Q.u(t, 4, 'princess', .35, .2)); _, _, hd = person(960, F, 600, 'stand', look='joan', to='cheer', u=.3 + .2 * math.sin(t * 6), mood=1); stage_glow(960, 460, 330, GOLD, .5); crown(hd[0], lerp(hd[1] - 230, hd[1] - 78, u) if u > 0 else hd[1] - 230 + 14 * math.sin(t * 7), 150); person(470, F, 580, 'stand', look='bates', to='cheer', u=.45 + .3 * math.sin(t * 8), mood=1); cake(1480, F, 300, 1, t, 3); sparkles(t, 18, GOLD, .7)
def s5(t):      # papers, anthem, football team
    sea(); deck(); a_ = Q.u(t, 5, 'anthem', .25, .1); f_ = Q.u(t, 5, 'football', .25, .1); diploma(560, 440, 420, 1, -.05, 'RULES', ''); [note8(980 + 120 * i, 400 + 40 * math.sin(t * 6 + i), 90, a_) for i in range(3)] if a_ > 0 else None; person(1510, F, 570, 'stand', look='schoolgirl', to='cheer', u=.45 + .3 * math.sin(t * 9), mood=1) if False else person(1540, F, 580, 'stand', look='friend', face=-1, to='cheer', u=.45 + .3 * math.sin(t * 9), mood=1); football(1290, F - 80 - 190 * abs(math.sin(t * 5)) * f_, 74, 1, t * 4); person(270, F, 580, 'stand', look='bates', to='point', u=.4 + .2 * math.sin(t * 5), mood=1); sparkles(t, 18, GOLD, .7)
def note8(x, y, w, a):
    if P.glow: return
    circle(x - w * .3, y + w * .5, w * .24, GOLD, a); circle(x + w * .3, y + w * .4, w * .24, GOLD, a); ln(x - w * .10, y + w * .5, x - w * .10, y - w * .5, GOLD, a, 11); ln(x + w * .50, y + w * .4, x + w * .50, y - w * .6, GOLD, a, 11); ln(x - w * .10, y - w * .5, x + w * .50, y - w * .6, GOLD, a, 22)
def s6(t):      # an official says no
    office(); g = Q.u(t, 6, 'recognizes', .3, .1); passport(880, 500, 600, 1, None, .02 * math.sin(t * 4)); cross(880, 500, 190, g, RED, 1, 34) if g > 0 else None; person(1520, F, 600, 'stand', look='officer', face=-1, to='refuse', u=.5 + .3 * math.sin(t * 7), mood=-1); person(330, F, 580, 'stand', look='bates', to='refuse', u=.35 + .15 * math.sin(t * 5), mood=0); sparkles(t, 18, GOLD, .7)
def s7(t):      # one person waving
    fort(t, 1120, 640, 1); g = Q.u(t, 7, 'one', .3, .1); person(700, F - 610, 210, 'stand', look='guard', to='cheer', u=.5 + .4 * math.sin(t * 9), mood=1) if False else None; person(480, F + 30, 1, 'stand') if False else None; person(330, F + 40, 570, 'stand', look='guard', to='cheer', u=.5 + .4 * math.sin(t * 9), mood=1); text('1', 640, 560, 300 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): sea(); seafort(690, F + 10, 560, 1, 1, 1); waves(F + 8, (.20, .46, .64), 1, 9, 1.4, 0) if not P.glow else None; _, _, hd = person(230, F + 40, 560, 'stand', look='joan', to='cheer', u=.5, mood=1); crown(hd[0], hd[1] - 74, 140)
