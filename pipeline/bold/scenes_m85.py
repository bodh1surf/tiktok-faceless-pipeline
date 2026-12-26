"""m85 Her first cookbook came at forty-nine - 16:9, Started Late 2."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def eiffel(x, y, h, a=1.0):
    c = (.62, .50, .36); poly([(x - h * .05, y - h * .62), (x + h * .05, y - h * .62), (x + h * .012, y - h * .97), (x - h * .012, y - h * .97)], c, a, 0, c)
    for s in (-1, 1): shape([('M', x + s * h * .05, y - h * .62), ('C', x + s * h * .08, y - h * .30, x + s * h * .16, y - h * .10, x + s * h * .24, y), ('L', x + s * h * .13, y), ('C', x + s * h * .09, y - h * .14, x + s * h * .04, y - h * .22, x, y - h * .22), ('L', x, y - h * .62)], c, a)
    for q, w in ((.24, .27), (.46, .17), (.62, .13)): frect(x - h * w * .5, y - h * q - h * .02, h * w, h * .035, 3, (.75, .62, .44), a)
def fry(x, t, burn, w=340): y = stove(x, F, w, 1, 1, t); pan(x - 20, y, w * .8, 1, burn, t, rise=.10, drift=.75)

def s0(t):
    kitchen(); u = eo(seg(t, 0, .4)); stage_glow(800, 500, 420, GOLD, .5 * u); person(470, F, 580, 'stand', look='cook', to='carry', u=.5 + .5 * u, mood=1); tome(790, F - 130 - 8 * math.sin(t * 4), 270, 1, 'COOKING', (.76, .24, .22), 'pot', .26); k, a = pop(t, .15)
    with at(1390, 430, k): text('49', 1390, 420, 440, GOLD, a, outline=16); text('FIRST BOOK', 1390, 690, 130, WHITE, a, outline=10)
def s1(t):      # an office job, and a stove she never touched
    office(); w = math.sin(t * 9); person(420, F, 580, 'sit', look='cook', to='write', u=.7 + .2 * w); chair(420); desk(670, F, 420); papers(735, F - 205, 80); papers(830, F - 205, 80, 1, .1); u = Q.u(t, 1, 'cooked', .4, .2)
    if u > 0:
        stove(1370, F, 420, u, 0, t); k = Q.u(t, 1, 'much', .4); cross(1370, F - 200, 190, k, RED, 1, 50)
def s2(t):      # Paris, then a class full of chefs
    c = Q(2, 'cooking') - .2
    if t < c: street(); stage_glow(1290, 520, 460, GOLD, .4); eiffel(1290, F, 520); x = lerp(330, 760, seg(t, S(2), c)); person(x, F, 560, 'walk', look='cook', mood=1); frect(x - 175, F - 215, 130, 95, 14, (.56, .32, .20)); return
    kitchen(); u = Q.u(t, 2, 'surrounded', .5, .1)
    for i, (x, f) in enumerate(((330, 1), (1180, -1), (1560, -1))): person(x + (-60 if f > 0 else 60) * (1 - eo(seg(t, c + .12 * i, c + .5 + .12 * i))), F, 540, 'stand', look='chef', face=f, to='refuse' if i != 1 else 'point', u=.7 * u, a=eo(seg(t, c + .12 * i, c + .3 + .12 * i)))
    person(780, F, 480, 'stand', look='cook', to='carry', u=.6); pan(925, F - 215, 170, 1, 0, t, False)
def s3(t):      # smoke, she jumps back, returns
    kitchen(); b = Q.u(t, 3, 'burned', .4, .3); r = Q.u(t, 3, 'going', .5, .2); fry(1150, t, 1 - .55 * r, 350); x = lerp(lerp(800, 560, b), 760, r); person(x, F, 580, 'walk' if 0 < r < .95 else 'stand', look='cook', to='refuse' if r <= 0 else 'carry', u=b if r <= 0 else .9)
    k, a = Q.pop(t, 3, 'burned')
    if r <= 0:
        with at(1610, 440, k): text('BURNED!', 1610, 460, 150, RED, a, outline=11)
    else:
        with at(1610, 440, .8 + .2 * r): text('AGAIN', 1610, 460, 180, GOLD, r, outline=12)
def s4(t):      # same dish, over and over, then one thick book
    c = Q(4, 'one') - .1; kitchen()
    if t < c:
        n = 1 + int(23 * eio(seg(t, S(4), c))); w = abs(math.sin(t * 8)); fry(760, t, .5 * max(0, 1 - n / 12), 340); person(400, F, 580, 'stand', look='cook', to='carry', u=.5 + .4 * w); cal_stack(1430, F, 210, n, 1, 'TRY', str(n)); return
    k, a = pop(t, c); stage_glow(1050, 520, 480, GOLD, .5 * a); person(480, F, 580, 'stand', look='cook', to='cheer', u=.6 + .2 * math.sin(t * 6), mood=1)
    with at(1100, F, k): tome(1100, F, 330, a, 'COOKING', (.76, .24, .22), 'pot', .42)
def s5(t):
    street(); v = eo(seg(t, S(5), S(6) - .2))
    for i in range(16):
        q = seg(t, S(5) + .04 * i, S(5) + .04 * i + .3); x = 190 + (i % 8) * 220
        if q > 0: tome(x, lerp(430, F - (160 if i > 7 else 0), q * q), 112, 1, '', (.76, .24, .22), 'pot', .3)
    text('1,000,000+', 960, 372 + 6 * math.sin(t * 5), 190 * (.8 + .2 * v), GOLD, 1, outline=22)
def s6(t):      # the golden roast came from the burnt pan
    kitchen(); g = Q.u(t, 6, 'started', .4, .1); y = table(1200, F, 1180, 190); stage_glow(1530, 540, 330, GOLD, .5); person(380, F, 580, 'stand', look='cook', to='cheer', u=.6 + .2 * math.sin(t * 6), mood=1); k, a = pop(t, S(6) + .05); chicken(1530, y, 340 * k, a, t)
    if g > 0: pan(840, y, 320 * g, 1, 1, t, rise=.15, drift=.5); text('DAY 1', 700, 400, 130 * g, RED, g, outline=11); arrow_(1120, 1290, y - 95, g)
def arrow_(x0, x1, y, a): ln(x0 + 80, y, x1 - 30, y, GOLD, a, 16); poly([(x1 - 40, y - 38), (x1 + 25, y), (x1 - 40, y + 38)], GOLD, a, 0, GOLD)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): kitchen(); stage_glow(720, F - 240, 420, GOLD, .5); person(300, F, 500, 'stand', look='cook', to='carry', u=.8, mood=1); tome(760, F, 300, 1, 'COOKING', (.76, .24, .22), 'pot', .3)
