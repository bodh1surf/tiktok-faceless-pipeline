"""m225 Sixty-eight years of hiccups - 16:9, It Really Happened 35. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def hic(x, y, t, w=300, per=.9, s='HIC!'):
    q = (t / per) % 1; bubble(s, x, y, w * (.86 + .14 * eo(min(1, q * 5))), w * .46, 1 if q < .72 else max(0, 1 - (q - .72) * 6), tail=-1) if q < .88 else None
def oz(x, t, per=.9, to=None, m=0, h=590, u=None): q = (t / per) % 1; person(x, F - 34 * math.sin(math.pi * min(1, q * 4)) * (1 if q < .25 else 0), h, 'stand', look='osborne', to=to or 'cheer', u=u if u is not None else (.42 if q < .25 else .18) + .1 * math.sin(t * 6), mood=m)
def s0(t):      # hic
    farm(); n = int(lerp(1, 68, eo(seg(t, .1, 1.5)))); oz(560, t, .7, None, -1); hic(960, 330, t, 340, .7); text(f'{n}', 1450, 480, 420, GOLD, 1, outline=22); sparkles(t, 18, GOLD, .7)
def s1(t):      # hog
    farm(); u = Q.u(t, 1, 'fell', .4, .2); hog(1130 + 6 * math.sin(t * 14), F - 60 * (1 - u) * seg(t, Q(1, 'picked'), Q(1, 'picked') + .3), 640, 1, t, -1); person(600, F, 590, 'stand', look='osborne', to='push', u=.3 + .15 * math.sin(t * 9), mood=0) if u < .5 else person(470, F, 590, 'stand', look='osborne', to='slump', u=1, mood=-1); sparkles(t, 18, GOLD, .7)
def s2(t):      # started
    farm(); g = Q.u(t, 2, 'hiccups', .3, .1); oz(560, t, .8, None if g > 0 else 'think', -1 if g > 0 else 0, u=None if g > 0 else .5); hic(1010, 380, t, 440, .8) if g > 0 else None; hog(1540, F, 380, 1, t, -1); sparkles(t, 18, GOLD, .7)
def s3(t):      # forty a minute, day and night
    n = Q.u(t, 3, 'night', .3, .1); farm(1, n); oz(430, t, .5, None, -1); hic(800, 300, t, 280, .5); text('40', 1200, 470, 380, GOLD, 1, outline=20); text('A MINUTE', 1200, 690, 110, WHITE, 1, outline=9); (circle(1660, 400, 90, (.96, .94, .82), n) if n > 0 else circle(1660, 400, 90, (1, .78, .30), 1)) if not P.glow else None; sparkles(t, 18, GOLD, .7)
def s4(t):      # shotgun behind him
    farm(1, .6); b = Q.u(t, 4, 'shotgun', .2, .1); person(520, F, 580, 'stand', look='dealer', to='carry', u=.95, mood=1); shotgun(600, 420, 420, 1, -.95); [ln(730 + 40 * math.cos(k), 235 + 40 * math.sin(k), 730 + 90 * math.cos(k), 235 + 90 * math.sin(k), GOLD, max(0, 1 - ((t * 1.3) % 1) * 2), 12) for k in (-2.6, -1.9, -1.2, -.5)] if b > 0 else None; oz(1250, t, .7, 'cheer' if b > 0 else None, -1); hic(1560, 330, t, 300, .7); sparkles(t, 18, GOLD, .7)
def s5(t):      # still hiccuping
    farm(1, .6); g = Q.u(t, 5, "didn't", .3, .1); oz(620, t, .7, 'slump' if g > 0 else 'cheer', -1, u=.55 + .3 * math.sin(t * 9) if g <= 0 else .4); hic(1010, 380, t, 420, .7) if g > 0 else text('!', 1010, 420, 380, RED, 1, outline=20); person(1570, F, 580, 'stand', look='dealer', face=-1, to='cheer', u=.4 + .2 * math.sin(t * 6), mood=-1 if g > 0 else 1); sparkles(t, 18, GOLD, .7)
def s6(t):      # wives and kids
    livingroom(); g = Q.u(t, 6, 'eight', .3, .1); oz(330, t, .8, None, 1); hic(620, 270, t, 250, .8); person(560, F, 560, 'stand', look='woman', mood=1); [person(790 + 125 * i, F, 300 + 26 * ((i * 5) % 4), 'stand', look=('kid', 'girl')[i % 2], a=seg(t, Q(6, 'eight') - .1 + .05 * i, Q(6, 'eight') + .05 + .05 * i), to='cheer', u=.4 + .3 * math.sin(t * 8 + i), mood=1) for i in range(8)]; text('8', 1240, 320, 210 * max(.4, g), GOLD, g, outline=15); sparkles(t, 18, GOLD, .7)
def s7(t):      # stopped
    farm(); g = Q.u(t, 7, 'stopped', .3, .1); oz(620, t, .7, None, 0) if g <= 0 else person(620, F, 590, 'stand', look='osborne', to='cheer', u=.5 + .35 * math.sin(t * 7), mood=1); hic(1000, 370, t, 340, .7) if g <= 0 else (bubble('...', 1040, 370, 340, 170, 1, tail=-1), stage_glow(620, 480, 320, GOLD, .6)); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): farm(); person(260, F, 560, 'stand', look='osborne', to='cheer', u=.6, mood=-1); bubble('HIC!', 660, F - 330, 480, 230, 1, tail=-1); hog(760, F, 330, 1, 1, -1)
