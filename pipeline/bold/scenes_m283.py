"""m283 Tiny animals in space - 16:9, It Really Happened 48. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def screen(x, y, w, h, draw):      # wall screen in the lab showing what happens in space
    if P.glow: return
    c = P.c; frect(x - w / 2 - 16, y - h / 2 - 16, w + 32, h + 32, 16, (.30, .34, .42), 1); c.save(); rrect(x - w / 2, y - h / 2, w, h, 6); c.clip(); frect(x - w / 2, y - h / 2, w, h, 0, (.03, .035, .09), 1); [circle(x - w / 2 + (i * 137 - P.t * 20) % w, y - h / 2 + (i * 71) % h, 2.6, WHITE, .7) for i in range(46)]; draw(x, y); c.restore()
def s0(t):      # one drifts beside the capsule, a scientist watches the screen
    lab(); screen(1140, 500, 1180, 440, lambda x, y: (satpod(x + 330, y + 40, 430, 1, t), tardigrade(x - 230, y + 140 + 14 * math.sin(t * 2), 470, 1, t))); st(280, t, 'labwoman', 590, 1, 'cheer'); sparkles(t, 26, GOLD, .8)
def s1(t):      # meet the water bear
    lab(); g = Q.u(t, 1, 'water', .3, .1); stage_glow(1180, 560, 380, GOLD, .4); tardigrade(1160, F, 860, 1, t); st(330, t, 'labwoman', 590, 1, 'point'); sparkles(t, 26, GOLD, .8)
def s2(t):      # strapped on, thousands
    lab(); table(1130, F, 900, 120); satpod(1130, F - 262, 640, 1, t); st(330, t, 'labcoat', 590, 1, 'carry', 1, .55 + .25 * math.sin(t * 6)); tardigrade(545, 560, 190, 1, t); n = int(9 * seg(t, S(2), S(3))); [tardigrade(790 + 110 * i, F - 122, 96, 1, t + i) for i in range(n)]; sparkles(t, 26, GOLD, .8)
def s3(t):      # days outside
    lab(); k, a = Q.pop(t, 3, 'days'); screen(1140, 500, 1180, 440, lambda x, y: (sunball(x - 450, y - 80, 70, 1, t), [tardigrade(x - 110 + 310 * i, y + 130 + 10 * math.sin(t * 2 + i), 270, 1, t + i, .25 * seg(t, S(3), S(4))) for i in range(2)], [ln(x - 350 + (t * 260 + 150 * j) % 700, y - 150 + 70 * j, x - 290 + (t * 260 + 150 * j) % 700, y - 130 + 70 * j, (1, .82, .36), .8, 8) for j in range(4)])); st(280, t, 'labcoat', 590, 1, 'think', -1); sparkles(t, 26, GOLD, .8)
def s4(t):      # the shaded ones
    lab(); g = Q.u(t, 4, 'survived', .3, .1); screen(1140, 500, 1180, 440, lambda x, y: (sunball(x - 450, y - 60, 76, 1, t), frect(x - 270, y - 170, 40, 350, 6, (.72, .75, .82), 1), frect(x - 230, y - 170, 900, 350, 0, (.02, .02, .06), .55), tardigrade(x + 40, y + 130, 400, 1, t))); tick(1560, 500, 130, g, ACC, 1, 34) if g > 0 else None; st(280, t, 'labwoman', 590, 1, 'cheer'); sparkles(t, 26, GOLD, .8)
def s5(t):      # waking up
    lab(); u = eio(Q.u(t, 5, 'back', .9, .2)); table(1150, F, 860, 130); beaker(1640, F, 200, .001); tardigrade(1150, F - 132, 640, 1, t, 1 - u); st(350, t, 'labcoat', 590, 1, 'cheer'); sparkles(t, 26, GOLD, .8)
def s6(t):      # full sun
    lab(); g = Q.u(t, 6, 'not', .3, .1); screen(1140, 500, 1180, 440, lambda x, y: (sunball(x - 390, y - 30, 130, 1, t), [tardigrade(x + 60 + 330 * i, y + 130, 300, 1, t, 1) for i in range(2)])); cross(1390, 520, 170, g, RED, 1, 36) if g > 0 else None; st(280, t, 'labwoman', 590, 1, 'refuse', -1); sparkles(t, 26, GOLD, .8)
def s7(t):      # you with sun cream, water bear too
    beach(1, .92); g = Q.u(t, 7, 'sunscreen', .35, .1); person(420, F, 610, 'stand', kind='you', to='point', u=.45 + .3 * math.sin(t * 6)); sunscreen(790, F, 330 * max(.5, g), 1, .06 * math.sin(t * 5)); tardigrade(1230, F, 520, 1, t); sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): space(); satpod(640, F - 390, 380, 1, 0); tardigrade(460, F - 20, 640, 1, .3)
