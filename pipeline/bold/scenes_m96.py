"""m96 One weekly meeting costs five work weeks - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
LK = ('man', 'woman', 'boss', 'friend', 'kid', 'man', 'woman', 'friend')

def room(t, n=8, a=1.0, h=340):
    """eight people behind a long table."""
    for i in range(n): person(330 + i * 180, F - 10, h, 'stand', look=LK[i], face=1)
    table(960, F, 1500, 130)
def s0(t):
    office(); room(t); k, a = pop(t, .3)
    with at(960, 300, k): text('208 HOURS', 960, 300, 130, GOLD, a, outline=10)
    ring(960, F - 250, 130, t, 1.2, .7, GOLD)
def s1(t):
    office(); t0 = Q(1, 'eight')
    for i in range(8):
        k, a = pop(t, t0 + .18 * i); 
        if a > 0: person(330 + i * 180, F - 10, 340, 'stand', look=LK[i], a=a)
    table(960, F, 1500, 130); k2, a2 = Q.pop(t, 1, 'thirty')
    with at(960, 330, k2): clock(780, 330, 90, 6.28 * seg(t, t0, t0 + 3), 1, WHITE, 1.0); text('30 MIN', 1130, 330, 120, WHITE, a2, outline=9)
def s2(t):
    office(); room(t); 
    for i, x in enumerate((420, 960, 1500)):
        k, a = pop(t, S(2) + .5 + .6 * i)
        with at(x, F - 470, k): bubble('...', x, F - 470, 220, 110, a, tail=-1 if i < 2 else 1)
def s3(t):
    office(); room(t); k, a = Q.pop(t, 3, 'four'); k1, a1 = Q.pop(t, 3, 'eight')
    with at(960, 300, k1): text('8 × 0.5 =', 640, 300, 130, WHITE, a1, outline=10)
    with at(1260, 300, k): text('4 HOURS', 1260, 300, 130, GOLD, a, outline=10)
def s4(t):
    office(); n = int(lerp(4, 208, eo(seg(t, S(4) + .5, S(4) + 3.5)))); k, a = Q.pop(t, 4, 'every')
    text(f'{n} H', 1150, 560, 300, GOLD, 1, outline=16)
    for i in range(6):
        q = (t * .5 + i / 6) % 1; cal_page(640 + (i % 2) * 1020 + 40 * math.sin(i), 360 + q * 380, 120, math.sin(q * math.pi), q * 4)
    person(330, F, 480, 'stand', 'you', to='think', u=.5)
def s5(t):
    office(); y = table(960, F, 800, 170); person(420, F, 540, 'stand', 'you', to='point', u=.7)
    for i in range(5):
        k, a = pop(t, Q(5, 'five') - .6 + .25 * i); cal_page(900 + (i % 3) * 190 - 190, y - 110 - (i // 3) * 190, 170, a, .05 * i, 'WEEK', '40H') if a > 0 else None
    text('5 WEEKS', 1500, 330, 120, GOLD, Q.pop(t, 5, 'five')[1], outline=10)
def s6(t):
    office(); k, a = Q.pop(t, 6, 'salary'); table(960, F, 1000, 150); stage_glow(960, F - 300, 600, GOLD, .4 * a)
    for i in range(8):
        q = (t * .8 + i / 8) % 1; coin(560 + i * 110, F - 150 - 380 * (1 - q) + 120, 55, math.sin(q * math.pi) * a)
    coin_stack(400, F, 6, 60, 1); coin_stack(1620, F, 8, 60, 1); person(190, F, 400, 'stand', 'you', face=1)
def s7(t):
    office(); k, a = Q.pop(t, 7, 'cancel'); calendar(1000, 470, 620, 440, 'MONDAY', '9:00', 1, WHITE, WHITE, 200)
    with at(1000, 470, k): cross(1000, 470, 230, eo(seg(t, S(7) + .5, S(7) + 1.1)), RED, 1, 64)
    person(330, F, 520, 'stand', 'you', to='point', u=.7)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
def cover(F, T): office(); stage_glow(540, F - 260, 480, GOLD, .5); [person(160 + i * 190, F - 10, 330, 'stand', look=LK[i]) for i in range(5)]; table(540, F, 960, 130)
