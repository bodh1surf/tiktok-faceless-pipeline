"""m133 Grandma Gatewood - 16:9, It Really Happened 14. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def hike(x, t, h=560, look='hiker', mood=1, pose='walk', to=None, u=0.0):
    b = 6 * math.sin(t * 7); oval(x - 92, F - h * .60 + b, h * .115, h * .16, (.24, .34, .56), 1); p = person(x, F, h, pose, look=look, mood=mood, to=to, u=u)
    if p: ln(x - 60, F - h * .74 + b, x + 6, F - h * .62 + b, (.18, .26, .46), 1, 12)
    return p
def s0(t):      # sneakers on a mountain trail
    trail(u=t * .22); hike(620, t); shoes(1330, F - 20 + 8 * math.sin(t * 7), 500, (.86, .30, .28)); text('2,000 MILES', 1330, 330, 170, GOLD, 1, outline=14)
def s1(t):      # eleven children
    livingroom(); n = Q.u(t, 1, 'eleven', .3, .2); person(330, F, 580, 'stand', look='hiker', to='cheer', u=.25 + .1 * math.sin(t * 4), mood=1)
    L = ('kid', 'girl', 'friend', 'student', 'cook', 'student2', 'kid', 'mom', 'woman', 'dad', 'man')
    for i, l in enumerate(L):
        a = eo(seg(t, Q(1, 'raised') + .09 * i, Q(1, 'raised') + .09 * i + .2))
        if a > 0: person(580 + 118 * i, F, (230 + 21 * i) * (.6 + .4 * a), 'stand', look=l, face=-1, a=a, to='cheer', u=.3 + .3 * math.sin(t * 6 + i), mood=1)
def s2(t):      # just a walk
    street(); w = Q.u(t, 2, 'walk', .2, .1); hike(lerp(560, 1010, seg(t, S(2), S(3) + .3)), t); [person(x, F, 480, 'stand', look=l, to='cheer', u=.45 + .35 * math.sin(t * 8 + x), mood=1) for x, l in ((150, 'mom'), (340, 'man'))]; bubble('JUST A WALK', 1400, 330, 560, 170, max(.001, eo(seg(t, S(2) + .5, S(2) + .7))), tail=-1)
def s3(t):      # what she packed
    bareroom(); nt = Q.u(t, 3, 'no', .2, .05); person(360, F, 580, 'stand', look='hiker', to='carry', u=.4 + .15 * math.sin(t * 4), mood=1); k, a = Q.pop(t, 3, 'shower'); k2, a2 = Q.pop(t, 3, 'homemade')
    if nt <= 0: curtain(870, 470, 330 * k, a, t); sack(1430, F - 60, 330 * k2, a2)
    else: tent(960, F - 60, 460); cross(960, F - 210, 190, nt, RED, 1, 32); z = Q.u(t, 3, 'sleeping', .2, .25); frect(1360, F - 190, 400 * z, 120, 56, (.34, .56, .46), z); frect(1360, F - 190, 110 * z, 120, 50, (.24, .42, .34), z); cross(1560, F - 210, 190, Q.u(t, 3, 'bag', .2, .15) if t > Q(3, 'sleeping') else 0, RED, 1, 32)
def curtain(x, y, w, a, t):
    if a <= .01 or P.glow: return
    ln(x - w * .6, y - w * .60, x + w * .6, y - w * .60, (.70, .72, .78), a, 12); [frect(x - w * .5 + w * .125 * i, y - w * .56, w * .128, w * (1.12 + .02 * math.sin(t * 3 + i)), 4, (.56, .80, .86) if i % 2 else (.70, .88, .92), a) for i in range(8)]; [circle(x - w * .37 + w * .25 * i, y - w * .25 + w * .30 * (j) + w * .12 * (i % 2), w * .045, (.94, .62, .42), a) for i in range(4) for j in range(3)]
def sack(x, y, w, a):
    if a <= .01: return
    oval(x, y - w * .45, w * .44, w * .48, (.26, .36, .58), a); frect(x - w * .20, y - w * .98, w * .40, w * .20, 10, (.22, .31, .52), a); ln(x - w * .22, y - w * .84, x + w * .22, y - w * .84, (.86, .78, .58), a, 12); frect(x - w * .16, y - w * .55, w * .32, w * .28, 10, (.33, .44, .68), a)
def tent(x, y, w): poly([(x - w * .5, y), (x, y - w * .62), (x + w * .5, y)], (.86, .56, .26), 1, 0, (.86, .56, .26)); poly([(x - w * .14, y), (x, y - w * .56), (x + w * .14, y)], (.36, .22, .14), 1, 0, (.36, .22, .14))
def s4(t):      # Georgia to Maine, along a line
    trail(u=(t - S(4)) * .5); u = seg(t, Q(4, 'georgia') - .1, Q(4, 'maine') + .2); hike(620, t); ln(980, 420, 1700, 300, (.10, .12, .18), 1, 34); ln(980, 420, lerp(980, 1700, u), lerp(420, 300, u), GOLD, 1, 20); circle(980, 420, 26, WHITE, 1); circle(1700, 300, 26, ACC if u >= 1 else WHITE, 1); text('GEORGIA', 1010, 510, 100, WHITE, Q.u(t, 4, 'georgia', .2, .1), outline=10); text('MAINE', 1700, 395, 100, WHITE, Q.u(t, 4, 'maine', .2, .1), outline=10)
def s5(t):      # a nightmare
    nm = Q.u(t, 5, 'nightmare', .25, .35); storm(flash=max(0, math.sin(t * 9)) ** 8 if nm > 0 else 0) if t > Q(5, 'called') - .1 else trail(u=(t - S(5)) * .4); hike(480, t, mood=-1 if nm > 0 else 0, to='huddle' if nm > 0 else None, u=.25); n = int(146 * eo(seg(t, S(5), Q(5, 'days')))); text(str(max(1, n)), 1330, 360, 290, GOLD, 1, outline=17); text('DAYS', 1330, 560, 140, WHITE, 1, outline=11)
def s6(t):      # again, and again
    trail(u=t * .3); w = Q.u(t, 6, 'twice', .2, .1); hike(480, t); x3 = ((1010, 'did'), (1330, 'again'), (1650, 'twice'))
    for i, (x, q) in enumerate(x3): k, a = Q.pop(t, 6, q); medal(x, 470 + 8 * math.sin(t * 4 + i), 250 * max(.01, k), a, str(i + 1))
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): trail(u=.3); hike(430, .3, 500); shoes(790, F - 10, 330, (.86, .30, .28))
