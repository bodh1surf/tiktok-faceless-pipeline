"""m94 One hotel sentence beat the environment - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def rack(x, y, w, a=1.0, used=0.0):
    """towel rack: used 0 = towel hangs neat, 1 = towel dropped in a heap."""
    ln(x - w * .55, y, x + w * .55, y, (.62, .64, .70), a, 12); circle(x - w * .55, y, 12, (.62, .64, .70), a); circle(x + w * .55, y, 12, (.62, .64, .70), a)
    if used < .5: frect(x - w * .42, y, w * .84, w * .8, 12, (.93, .93, .96), a); frect(x - w * .42, y + w * .55, w * .84, w * .08, 4, (.45, .62, .85), a)
    else: oval(x, F - 20, w * .45, w * .14, (.93, .93, .96), a, (.45, .62, .85), 6)
def hcard(x, y, w, s, a=1.0, col=WHITE, sub=None):
    box(x, y, w, w * .72, col, a, 7, (.93, .92, .88), 10); text(s, x, y - w * .06, w * .42, (.10, .10, .13), a); 
    if sub: text(sub, x, y + w * .26, w * .20, (.30, .30, .35), a)
def pbar(x, y, w, frac, col, a=1.0, label=''):
    rrect(x, y, w, 70, 20); rgba((.18, .19, .22), a); P.c.fill(); rrect(x, y, max(30, w * frac), 70, 20); rgba(col, a); P.c.fill(); text(label, x + w + 110, y + 36, 100, col, a, outline=8)
def s0(t):
    hallway(); k, a = pop(t, .3); person(330, F, 500, 'stand', 'you', to='carry', u=.7); rack(980, F - 330, 330)
    with at(1450, 340, k): text('49%', 1450, 340, 150, GOLD, a, outline=11)
    hcard(980, F - 190, 180, '?', 1); ring(980, F - 190, 140, t, 1.2, .7, GOLD)
def s1(t):
    hallway(); person(330, F, 500, 'stand', look='boss', to='carry', u=.6); rack(1100, F - 330, 330)
    xa = lerp(-200, 740, eo(seg(t, S(1) + .8, S(1) + 1.6))); xb = lerp(2100, 1060, eo(seg(t, S(1) + 2.0, S(1) + 2.8)))
    hcard(xa, F - 520, 210, 'A', 1); hcard(xb, F - 520, 210, 'B', 1)
def s2(t):
    hallway(); k, a = Q.pop(t, 2, 'environment'); hcard(450, F - 330, 460, 'A', 1, WHITE, 'THE EARTH'); circle(450, F - 560, 36, (.2, .7, .35), 1)
    u = Q.u(t, 2, 'thirty', 1.0); pbar(840, F - 400, 600, .37 * u, (.20, .70, .35), 1, '37%')
    rack(1450, F - 180, 220); person(1750, F, 300, 'stand', look='woman', face=-1)
def s3(t):
    hallway(); k, a = Q.pop(t, 3, 'room'); hcard(450, F - 330, 460, '412', 1, WHITE, 'MOST DO'); 
    u = Q.u(t, 3, 'most', 1.2); pbar(840, F - 400, 600, .49 * u, GOLD, 1, '49%')
    person(1750, F, 300, 'stand', look='man', face=-1)
def s4(t):
    hallway(); k, a = Q.pop(t, 4, 'forty'); pbar(300, F - 480, 900, .37, GREY, 1, '37%'); pbar(300, F - 320, 900, .49 * eo(seg(t, S(4), S(4) + .8)), GOLD, 1, '49%')
    stage_glow(740, F - 285, 600, GOLD, .4 * a); person(1650, F, 440, 'stand', 'you', face=-1, to='cheer', u=.8)
def s5(t):
    hallway(); k, a = Q.pop(t, 5, 'same'); rack(520, F - 330, 330); rack(1180, F - 330, 330)
    hcard(520, F - 130, 170, 'A', 1); u = eo(seg(t, Q(5, 'only') - .2, Q(5, 'only') + .6)); hcard(1180, F - 130, 170, 'B' if u > .5 else 'A', 1)
    person(1650, F, 440, 'stand', look='boss', face=-1, to='point', u=.6)
def s6(t):
    hallway(); k, a = Q.pop(t, 6, 'follow')
    for i in range(5): person(260 + i * 300, F, 440, 'stand', look=('man', 'woman', 'boss', 'friend', 'kid')[i], face=1, to='carry', u=.5 + .5 * math.sin(t * 3 + i))
    rack(1760, F - 330, 220, 1, 1); stage_glow(960, F - 300, 700, GOLD, .3 * a)
def s7(t):
    hallway(); k, a = Q.pop(t, 7, 'show'); stage_glow(960, F - 300, 700, GOLD, .4 * a); rack(960, F - 390, 520 * k); hcard(960, F - 130, 200, '49%', a)
    with at(1500, 400, k): tick(1500, 420, 170, 1, ACC, a, 56)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
def cover(F, T): hallway(); stage_glow(540, F - 300, 480, GOLD, .5); rack(540, F - 480, 640); hcard(540, F - 230, 300, '49%', 1)
