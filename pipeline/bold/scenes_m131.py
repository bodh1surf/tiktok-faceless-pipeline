"""m131 Annie Edson Taylor - 16:9, It Really Happened 13. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # the barrel is already going over
    lx, ry, py = falls(); u = seg(t, 0, 2.6); q = (u * 1.25) % 1; barrel(lx + 60 + 220 * q, ry + 20 + 300 * q * q, 210, 1, -.3 + 1.6 * q, cut=1, inside=lambda x, y, w: person(x - w * .04, y + w * .42, w * .86, 'sit', look='annie', to='huddle', u=.3, mood=-1)); text('AGE', 1620, 270, 120, WHITE, 1, outline=10); text('63', 1620, 440, 280, GOLD, 1, outline=16); [person(120 + 150 * i, ry + 10, 200, 'stand', look=l, to='cheer', u=.6 + .3 * math.sin(t * 8 + i), mood=1) for i, l in enumerate(('boss', 'dealer', 'mom', 'man'))]
def s1(t):      # a teacher counting coins
    classroom(board='2 + 2'); m = Q.u(t, 1, 'running', .3, .1); person(520, F, 580, 'stand', look='annie', to='talk' if m <= 0 else 'slump', u=.5 + .2 * math.sin(t * 5) if m <= 0 else .5, mood=0 if m <= 0 else -1); n = 5 - int(4.99 * seg(t, Q(1, 'running'), Q(1, 'money') + .4)) if m > 0 else 5; desk(1330, F, 520); [coin(1330, F - 175 - 26 * i, 52, 1) for i in range(n)]
def s2(t):      # a barrel, a mattress, a pillow
    bareroom(); a1 = Q.u(t, 2, 'mattress', .3, .1); k, a = Q.pop(t, 2, 'pillow'); barrel(1080, F - 285, 420, 1, 0, cut=1, inside=lambda x, y, w: (frect(x - w * .33, y - w * .42, w * .14, w * .90, 20, (.90, .88, .80), a1), frect(x - w * .33, y + w * .32, w * .68, w * .15, 20, (.90, .88, .80), a1), heart(x + w * .08, y + w * .10, w * .42 * max(.01, k), a))); person(480, F, 580, 'stand', look='annie', to='point', u=.7 + .15 * math.sin(t * 5), mood=1); stage_glow(1110, F - 260, 260, RED, .5 * a); person(1560, F, 560, 'stand', look='worker', face=-1, to='carry', u=.5 + .2 * math.sin(t * 6), mood=0)
def s3(t):      # the cat goes first
    lx, ry, py = falls(); v = Q.u(t, 3, 'survived', .25, .15); u = seg(t, S(3) + .2, Q(3, 'falls') + .5)
    if v <= 0: barrel(lerp(180, lx + 40, min(1, u * 1.6)) + 230 * max(0, u - .62) / .38, ry - 10 + 330 * (max(0, u - .62) / .38) ** 2, 210, 1, .06 * math.sin(t * 9) + 1.3 * max(0, u - .62), cut=1, inside=lambda x, y, w: cat(x, y + w * .40, w * .50, 1, t))
    else: barrel(1480, py + 20 + 10 * math.sin(t * 3), 260, 1, 1.45 + .05 * math.sin(t * 3)); cat(1480, py - 100 + 10 * math.sin(t * 3), 260 * min(1, .5 + .5 * v), 1, t, -1)
    person(330 if u > .3 else 60 + 270 * u / .3, ry + 10, 250, 'stand', look='annie', to='cheer' if v > 0 else 'think', u=.6, mood=1 if v > 0 else 0)
def s4(t):      # she climbs in
    lx, ry, py = falls(x0=.70); i_ = eo(seg(t, Q(4, 'climbed') - .1, Q(4, 'in') + .3)); cake(1060, ry + 14, 160, 1 - i_, t, 3) if i_ < 1 else None
    barrel(700 + 160 * seg(t, Q(4, 'in'), S(5)), ry - 90 + 5 * math.sin(t * 5), 230, 1, .05 * math.sin(t * 5), cut=1, inside=(lambda x, y, w: person(x - w * .04, y + w * .42, w * .86, 'sit', look='annie', mood=0)) if i_ > .5 else None)
    if i_ <= .5: person(420 + 200 * i_, ry + 10, 250, 'stand', look='annie', to='cheer', u=.4 + .2 * math.sin(t * 6), mood=1, a=1 - i_)
def s5(t):      # alive, one plaster
    lx, ry, py = falls(x0=.22); c_ = Q.u(t, 5, 'cut', .2, .1); al = Q.u(t, 5, 'alive', .25, .1); b = 12 * math.sin(t * 2.6); person(1060, py + 60 + b, 560, 'stand', look='annie', to='cheer', u=.35 + .4 * al + .08 * math.sin(t * 7), mood=1); frect(-40, py + 40, 1, 1, 0, WHITE, 0); barrel(1060, py + 70 + b, 440, 1, .03 * math.sin(t * 2.6)); waves_front(py + 150, t); k, a = Q.pop(t, 5, 'alive'); text('ALIVE', 1550, 330, 210 * k, ACC, a, outline=15)
    if c_ > 0: plaster(1108, py + 60 + b - 505, 60 * c_)
def waves_front(y, t): c = P.c; c.new_path(); c.move_to(400, H + 40); [c.line_to(x, y + 12 * math.sin(x * .012 + t * 2)) for x in range(400, W + 90, 24)]; c.line_to(W + 80, H + 40); c.close_path(); rgba((.12, .34, .46), 1 if not P.glow else 0); c.fill()
def plaster(x, y, w): c = P.c; c.save(); c.translate(x, y); c.rotate(-.5); frect(-w / 2, -w * .17, w, w * .34, w * .16, (.90, .66, .50), 1); frect(-w * .16, -w * .17, w * .32, w * .34, 0, (.80, .54, .40), 1); c.restore()
def s6(t):      # the manager runs
    street(); r = seg(t, Q(6, 'manager') - .1, Q(6, 'barrel') + .9); g = Q.u(t, 6, 'manager', .2, .15); person(400, F, 580, 'stand', look='annie', to='refuse' if g > 0 else 'slump', u=.6 + .2 * math.sin(t * 7) if g > 0 else .4, mood=-1); x = lerp(860, 1500, r); barrel(x + 170, F - 330 + 14 * math.sin(t * 12), 250, 1, .35 + .06 * math.sin(t * 12)); person(x, F, 560, 'run' if g > 0 else 'stand', look='boss', to=None if g > 0 else 'carry', u=0 if g > 0 else .8, mood=1)
    if g <= 0: k, a = Q.pop(t, 6, 'rich'); text('$0', 660, 330, 1, RED, 0)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): bareroom(); barrel(560, F - 270, 400, 1, 0, cut=1, inside=lambda x, y, w: person(x - w * .04, y + w * .42, w * .86, 'sit', look='annie', mood=1))
