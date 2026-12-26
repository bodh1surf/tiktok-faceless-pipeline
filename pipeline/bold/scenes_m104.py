"""m104 Any reason worked. Even a pointless one - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
LK = ('man', 'woman', 'boss', 'friend')

def copier(x, y, w, a=1.0, eyes=0.0):
    """office copier standing on y; eyes 1 = it stares back."""
    frect(x - w / 2, y - w * .62, w, w * .62, 10, (.80, .81, .84), a); frect(x - w * .54, y - w * .72, w * 1.08, w * .12, 8, (.62, .64, .68), a)
    frect(x - w * .4, y - w * .50, w * .8, w * .08, 4, (.20, .55, .85), a); circle(x + w * .34, y - w * .30, w * .04, (.30, .85, .45), a)
    frect(x - w * .30, y - w * .72 - w * .06, w * .6, w * .05, 3, (.95, .95, .95), a)
    if eyes > 0:
        for dx in (-.16, .16): circle(x + w * dx, y - w * .36, w * .075, WHITE, a * eyes); circle(x + w * dx + w * .02, y - w * .36, w * .035, (.05, .05, .08), a * eyes)
def pbar(x, y, w, frac, col, a=1.0, label=''):
    rrect(x, y, w, 70, 20); rgba((.18, .19, .22), a); P.c.fill(); rrect(x, y, max(30, w * frac), 70, 20); rgba(col, a); P.c.fill(); text(label, x + w + 110, y + 36, 100, col, a, outline=8)
def queue(n=3, x0=820, h=340):
    for i in range(n): person(x0 + i * 200, F, h, 'stand', look=LK[i % 4], face=1)
def s0(t):
    office(); queue(3, 820); copier(1500, F, 380); k, a = pop(t, .3)
    with at(1150, 300, k): text('93%', 1150, 300, 120, GOLD, a, outline=9); text('60%', 1600, 300, 120, (.85, .85, .88), a, outline=9)
    with at(1000, 300, 1): pass
    bubble('BECAUSE', 640, 300, 420, 120, a, tail=-1); person(300, F, 360, 'stand', 'you', to='carry', u=.7)
def s1(t):
    office(); queue(3, 900); copier(1560, F, 360); x = lerp(150, 560, eo(seg(t, S(1) + .3, S(1) + 2.0))); person(x, F, 460, 'stand', 'you', to='carry', u=.8)
    k, a = Q.pop(t, 1, 'five'); papers(x + 150, F - 290, 140 * k, a, .1)
def s2(t):
    office(); queue(3, 900); copier(1560, F, 360); person(420, F, 460, 'stand', 'you', to='point', u=.7); bubble('...', 640, 470, 220, 110, 1, tail=-1)
    k, a = Q.pop(t, 2, 'sixty'); pbar(700, 280, 640, .60 * eo(seg(t, S(2) + .4, S(2) + 1.3)), GREY, 1, '60%')
def s3(t):
    office(); queue(3, 1000); copier(1650, F, 330); person(420, F, 360, 'stand', 'you', to='point', u=.7)
    k, a = Q.pop(t, 3, 'because'); bubble("BECAUSE I'M IN A RUSH", 700, 305, 900, 130, a, tail=-1)
    pbar(700, 250, 640, .94 * eo(seg(t, Q(3, 'ninety'), Q(3, 'ninety') + .6)), GOLD, 1, '94%'); clock(250, 330, 80, 6.28 * seg(t, S(3), S(3) + 3), 1, WHITE, 1.0)
def s4(t):
    office(); k, a = Q.pop(t, 4, 'copies'); copier(1500, F, 460, 1, eo(seg(t, Q(4, 'point') - .3, Q(4, 'point') + .3))); person(420, F, 360, 'stand', 'you', to='point', u=.7)
    bubble('BECAUSE I HAVE TO MAKE COPIES', 820, 305, 1300, 130, a, tail=-1)
def s5(t):
    office(); k, a = Q.pop(t, 5, 'ninety'); stage_glow(1100, 400, 600, GOLD, .5 * a); copier(1560, F, 340); person(420, F, 460, 'stand', 'you', to='cheer', u=.8)
    pbar(640, 330, 640, .93 * eo(seg(t, S(5), S(5) + .8)), GOLD, 1, '93%'); tick(1000, 560, 150 * k, 1, ACC, a, 50)
def s6(t):
    office(); k, a = Q.pop(t, 6, 'because'); stage_glow(960, 440, 600, GOLD, .5 * a); copier(1560, F, 340)
    with at(1000, 440, k): text('BECAUSE', 1000, 440, 230, GOLD, a, outline=16)
    person(300, F, 400, 'stand', 'you', to='point', u=.8)
def s7(t):
    office(); k, a = Q.pop(t, 7, 'say'); person(520, F, 520, 'stand', 'you', to='point', u=eo(seg(t, S(7) + .2, S(7) + .8)))
    with at(1150, 470, k): text('BECAUSE', 1150, 470, 210, GOLD, a, outline=14)
    copier(1650, F, 300)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
def cover(F, T): office(); stage_glow(540, F - 300, 480, GOLD, .5); copier(540, F, 700); bubble('BECAUSE', 540, F - 880, 560, 150, 1, tail=-1)
