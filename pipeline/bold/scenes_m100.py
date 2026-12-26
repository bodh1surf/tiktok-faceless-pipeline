"""m100 Passed over at Vogue, she started at forty - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def dress(x, y, h, a=1.0, col=(.93, .93, .96), bodice=None):
    """dress on a stand: shoulders, waist, flared skirt; standing on y, h tall, centred on x."""
    ec = tuple(c * .78 for c in col)
    ln(x, y, x, y - h * .2, (.45, .45, .5), a, max(4, h * .02)); frect(x - h * .16, y - h * .02, h * .32, h * .03, 3, (.45, .45, .5), a)
    shape([('M', x - h * .07, y - h * .60), ('C', x - h * .12, y - h * .35, x - h * .30, y - h * .18, x - h * .40, y - h * .16), ('L', x + h * .40, y - h * .16), ('C', x + h * .30, y - h * .18, x + h * .12, y - h * .35, x + h * .07, y - h * .60)], col, a, ec, 4) if False else None
    poly([(x - h * .07, y - h * .62), (x - h * .42, y - h * .14), (x + h * .42, y - h * .14), (x + h * .07, y - h * .62)], col, a, 5, ec)
    poly([(x - h * .12, y - h * .90), (x + h * .12, y - h * .90), (x + h * .07, y - h * .62), (x - h * .07, y - h * .62)], col, a, 5, ec)
    ln(x - h * .07, y - h * .625, x + h * .07, y - h * .625, GOLD, a, max(4, h * .018))
    poly([(x - h * .05, y - h * .90), (x, y - h * .84), (x + h * .05, y - h * .90)], ec, a, 3, ec)
def mag(x, y, w, a=1.0, rot=0.0):
    with at(x, y, 1, rot): box(x, y, w, w * 1.25, WHITE, a, 6, (.10, .10, .13), 8); text('VOGUE', x, y - w * .35, w * .26, (.95, .95, .95), a, outline=0)
def s0(t):
    office(); k, a = pop(t, .3); person(430, F, 560, 'stand', 'you', to='carry', u=.8); notebook(760, F - 250, 200, 1, 1, .1)
    for i in range(3): mag(1000 + 10 * i, F - 40 - i * 52, 260, 1, .05 * i)
    with at(1500, 480, k): text('40', 1500, 480, 400, GOLD, a, outline=20)
    ring(1500, 470, 240, t, 1.2, .7, GOLD)
def s1(t):
    office(); n = 1 + int(8 * seg(t, S(1) + .2, S(1) + 2.0)); person(330, F, 520, 'stand', look='woman', to='carry', u=.6)
    for i in range(n): mag(1000 + 12 * math.sin(i * 2), F - 40 - i * 52, 300, 1, .04 * math.sin(i * 3))
    k, a = Q.pop(t, 1, 'seventeen')
    with at(1560, 420, k): text('17', 1560, 420, 330, GOLD, a, outline=16); text('YEARS', 1560, 640, 110, WHITE, a, outline=9)
def s2(t):
    office(); desk(1350, F, 560); person(1230, F, 540, 'sit', look='woman', face=-1, to='point', u=.4); chair(1230, F, 1, -1)
    person(420, F, 540, 'stand', 'you', to='slump', u=.6); k, a = Q.pop(t, 2, 'wintour')
    with at(1450, F - 120, k): box(1450, F - 120, 360, 110, GOLD, a, 6, (.14, .12, .06), 10); text('EDITOR', 1450, F - 120, 84, GOLD, a, outline=0)
def s3(t):
    office(); person(430, F, 540, 'stand', 'you', to='carry', u=.7); k, a = Q.pop(t, 3, 'lauren')
    for i, c in enumerate(((.30, .45, .70), (.70, .30, .35), (.30, .60, .40), (.55, .35, .65))): dress(900 + i * 190, F - 40, 380 * k, 1, c)
    k2, a2 = Q.pop(t, 3, 'wedding'); books(1650, F, 260, 4, a2); heart(1650, F - 330, 70 * k2, a2)
def s4(t):
    office(); person(430, F, 540, 'stand', 'you', to='think', u=.6)
    for i in range(5):
        x = 930 + i * 190; dress(x, F - 40, 380, 1, ((.30, .45, .70), (.70, .30, .35), (.30, .60, .40), (.55, .35, .65), (.80, .60, .30))[i])
        k, a = pop(t, S(4) + .5 + .3 * i); cross(x, F - 260, 100 * k, 1, RED, a, 26)
def s5(t):
    office(); person(380, F, 560, 'stand', look='dad', to='carry', u=.8); person(1100, F, 540, 'stand', 'you', face=-1, to='think', u=.6)
    k, a = Q.pop(t, 5, 'father'); x = lerp(560, 860, eo(seg(t, S(5) + .5, S(5) + 1.4))); notebook(x, F - 270, 220 * k, 1, 1, 0)
    clock(1600, 480, 130, 6.28 * seg(t, S(5), S(5) + 6), 1, WHITE, 1.0)
def s6(t):
    shop('BRIDAL'); k, a = Q.pop(t, 6, 'company'); o = eo(seg(t, S(6) + .3, S(6) + 1.2)); stage_glow(1100, F - 300, 600, GOLD, .5 * a)
    dress(1380, F - 20, 480 * k, 1); person(420, F, 540, 'stand', 'you', to='cheer', u=.8); door(1750, F, 200, 400, 1, WHITE, o, True)
def s7(t):
    office(); k, a = Q.pop(t, 7, 'built'); stage_glow(960, F - 350, 760, GOLD, .6 * a); dress(960, F, 520 * k, 1); sparkles(t, 18, GOLD)
    person(360, F, 520, 'stand', 'you', to='cheer', u=.8)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
def cover(F, T): office(); stage_glow(540, F - 380, 520, GOLD, .6); dress(540, F, 820, 1)
