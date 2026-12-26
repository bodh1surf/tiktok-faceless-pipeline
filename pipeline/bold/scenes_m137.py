"""m137 Grace Bedell - 16:9, It Really Happened 16. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def paper(x, y, w, h, u, rot, draw):
    """a sheet that slides up from below, u 0-1; draw() works around (0, 0)."""
    c = P.c; c.save(); c.translate(x, y + 520 * (1 - u)); c.rotate(rot); frect(-w / 2, -h / 2, w, h, 8, (.96, .94, .88), 1); draw(); c.restore()
INK2 = (.14, .15, .20)
def s0(t):      # bare chin, then a beard
    whitehouse(); b = Q.u(t, 0, 'beard', .15, .15); person(480, F, 430, 'stand', look='girl', to='point', u=.75 + .15 * math.sin(t * 6), mood=1); stage_glow(1230, 480, 440, GOLD, .7 * b); portrait(1230, 480, 560, 580, b > 0, 1, .02 * math.sin(t * 3) + .05 * (1 - b) * (b > 0), t); q = seg(t, .1, Q(0, 'beard') - .1); letter(lerp(620, 1130, eio(q)), 520 - 170 * math.sin(math.pi * q), 190, 1 - seg(q, .85, 1), .5 * math.sin(t * 5), '')
def portrait(x, y, w, h, beard, a=1, rot=0.0, t=0.0):
    """Lincoln close up in a gold frame."""
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); frect(-w / 2 - 22, -h / 2 - 22, w + 44, h + 44, 12, (.74, .56, .28), a); frect(-w / 2, -h / 2, w, h, 4, (.62, .70, .72), a); c.rectangle(-w / 2, -h / 2, w, h); c.clip(); person(-w * .06, h * 1.63, h * 1.95, 'stand', look='lincolnb' if beard else 'lincoln', mood=1 if beard else 0, bob=False); c.restore()
def s1(t):      # she writes
    bedroom(); p_ = Q.u(t, 1, 'president', .3, .2); desk(760, F, 420); person(470, F, 420, 'stand', look='girl', to='point', u=.55 + .1 * math.sin(t * 11), mood=1); pencil(640 + 14 * math.sin(t * 11), F - 235, 150, 1, -.7); letter(790, F - 230, 230, 1, -.05, ' '); [ln(705, F - 285 + 26 * j, 705 + 165 * seg(t, S(1) + .3 + .75 * j, S(1) + 1.0 + .75 * j), F - 285 + 26 * j - 9 * seg(t, S(1) + .3 + .75 * j, S(1) + 1.0 + .75 * j), (.2, .22, .3), 1, 7) for j in range(4) if t > S(1) + .3 + .75 * j]; k, a = Q.pop(t, 1, 'eleven'); text('AGE 11', 480, 262, 120 * k, GOLD, a, outline=11); sign(1420, 470, 620, 'LINCOLN', max(.001, p_), col=(.93, .90, .80), ink=(.18, .26, .48), sub='FOR PRESIDENT', rot=.03 * math.sin(t * 3))
def s2(t):      # thin face, more votes
    office(); w = Q.u(t, 2, 'whiskers', .2, .1); v = Q.u(t, 2, 'votes', .3, .4); u = eo(seg(t, S(2), S(2) + .4)); person(330, F, 430, 'stand', look='girl', to='point', u=.7 + .1 * math.sin(t * 5), mood=1)
    portrait(890, 480 + 500 * (1 - u), 480, 540, w > 0, 1, .02 * math.sin(t * 3))
    if w <= 0: arrow(1290, 480, 1130, 480, Q.u(t, 2, 'thin', .2, .1), RED, 1, 20, 54); text('TOO THIN', 1520, 480, 130, RED, Q.u(t, 2, 'thin', .2, .1), outline=11)
    else: [(frect(1290 + 160 * i, F - 60 - h * v, 120, h * v, 8, col, 1)) for i, (h, col) in enumerate(((160, (.40, .46, .60)), (250, (.40, .46, .60)), (400, ACC)))]
def crumple(x, y, r, rot):
    """a letter he threw away: crumpled paper ball with creases."""
    p = [(x + r * k * math.cos(rot + i * .785), y + r * k * math.sin(rot + i * .785)) for i, k in enumerate((1, .82, 1.02, .86, .98, .80, 1.04, .88))]; poly(p, (.93, .91, .83), 1, 0, (.93, .91, .83)); [ln(x + r * .1 * i, y, *p[2 * i + 1], (.62, .60, .54), 1, 5) for i in range(4)]; [ln(*p[2 * i], x - r * .2, y + r * .1 * i, (.74, .72, .66), 1, 4) for i in range(3)]
def s3(t):      # he worries
    office(); si = Q.u(t, 3, 'silly', .2, .1); desk(1000, F, 520); letter(1000, F - 235, 260, 1, .04, ' '); [ln(905, F - 300 + 30 * j, 905 + 180 * seg(t, S(3) + .1 + .5 * j, S(3) + .6 + .5 * j), F - 300 + 30 * j + 7 * seg(t, S(3) + .1 + .5 * j, S(3) + .6 + .5 * j), (.2, .22, .3), 1, 7) for j in range(4) if t > S(3) + .1 + .5 * j]; person(560, F, 490, 'stand', look='lincoln', to='think' if si > 0 else 'point', u=.75, mood=-1 if si > 0 else 0); [crumple(760 + 900 * q, F - 330 - 260 * math.sin(math.pi * q) + 330 * q * q, 46, 9 * q) for q in (seg(t, S(3) + .5 + .7 * i, S(3) + 1.2 + .7 * i) for i in range(5)) if 0 < q < 1]; bubble('SILLY?', 1370, 330, 440, 180, max(.001, si), tail=-1) if si > 0 else pencil(870 + 14 * math.sin(t * 11), F - 240, 150, 1, -.7)
def s4(t):      # the beard grows
    livingroom(); stage_glow(640, 420, 320, GOLD, .6 * Q.u(t, 4, 'beard', .2, .1)); g = eo(seg(t, S(4) + .1, Q(4, 'beard'))); b = t >= Q(4, 'beard') - .1; person(640, F, 500, 'stand', look='lincolnb' if b else 'lincoln', to='cheer' if b else 'think', u=.3 + .12 * math.sin(t * 6), mood=1); [cal_page(1340 + 300 * q, 460 + 420 * q * q - 90 * q, 300, 1 - q, 1.2 * q, 'DAY', '') for q in ((t * 1.6 + i / 3) % 1 for i in range(3)) if t < Q(4, 'beard')]; cal_page(1340, 460, 380, 1, .03 * math.sin(t * 3), 'DAY', str(1 + int(29 * g)))
def s5(t):      # the train stops for one girl
    oldtown(); u = eo(seg(t, S(5) - .4, Q(5, 'stopped') + .2)); steamer(lerp(420, 1010, u), F, 1000, 1, t, 24 * u); a_ = Q.u(t, 5, 'asked', .25, .1); person(620, F + 40, 490, 'stand', look='lincolnb', a=seg(t, Q(5, 'stopped') + .1, Q(5, 'stopped') + .4), to='point' if a_ > 0 else 'stand', u=.7 + .15 * math.sin(t * 6), mood=1); bubble('GRACE?', 1030, 330, 420, 170, max(.001, a_), tail=-1) if a_ > 0 else None; person(1690, F + 40, 410, 'stand', look='girl', face=-1, to='cheer' if a_ > 0 else 'stand', u=.5 + .3 * math.sin(t * 8), mood=1)
def s6(t):      # look at my whiskers
    oldtown(); steamer(1010, F, 1000, 1, t, 24); w = Q.u(t, 6, 'whiskers', .2, .1); y = Q.u(t, 6, 'you', .3, .1); person(620, F + 40, 500, 'stand', look='lincolnb', to='cheer', u=.25 + .1 * math.sin(t * 5), mood=1); person(1330, F + 40, 410, 'stand', look='girl', face=-1, to='cheer', u=.35 + .5 * w + .1 * math.sin(t * 8), mood=1); heart(990, 340 + 10 * math.sin(t * 4), 190 * max(.01, y), y)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): whitehouse(); person(330, F, 400, 'stand', look='girl', to='point', u=.85, mood=1); person(720, F, 500, 'stand', look='lincolnb', face=-1, mood=1)
