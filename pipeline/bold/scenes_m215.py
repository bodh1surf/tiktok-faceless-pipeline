"""m215 The oldest bodybuilder - 16:9, Started Late 12. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def lift(x, t, h=590, m=1): u = .5 + .5 * math.sin(t * 4); barbell(x + 6, F - h * (.86 + .22 * u) - 10, 560, 1, .03 * math.sin(t * 6)); person(x, F, h, 'cheer', look='ernestine', mood=m)
def ern(x, t, to='cheer', m=1, h=590, face=1): person(x, F, h, 'stand', look='ernestine', to=to, u=.45 + .2 * math.sin(t * 6), mood=m, face=face)
def s0(t):      # weights and a trophy
    hall(seats=False); k = eb(seg(t, .3, .7)); stage_glow(700, 480, 380, GOLD, .7); ern(700, t, 'cheer', 1, 560); barbell(700, 560, 520, 1, .06 * math.sin(t * 6)); text('74', 1400, 450, 420 * max(.4, k), GOLD, 1, outline=22); sparkles(t, 18, GOLD, .7)
def s1(t):      # the picnic
    park(); k, a = Q.pop(t, 1, 'fifty-six'); basket(980, F, 330); ern(480, t, 'point'); person(720, F, 570, 'stand', look='sister', to='cheer', u=.4 + .2 * math.sin(t * 7), mood=1); text('56', 1480, 440, 360 * max(.4, k), GOLD, a, outline=20)
def s2(t):      # swimsuits and a mirror
    bedroom(bed_x=-900); g = Q.u(t, 2, 'on', .3, .3); mirror(1230, t); ern(480, t, 'slump' if g > 0 else 'carry', -1 if g > 0 else 0); person(740, F, 570, 'stand', look='sister', to='refuse' if g > 0 else 'think', u=.45 + .2 * math.sin(t * 6), mood=-1 if g > 0 else 0); suit(1590, 500, 230, (.86, .30, .44), t); sparkles(t, 18, GOLD, .7)
def suit(x, y, w, col, t):
    if P.glow: return
    with on_(x, y, .08 * math.sin(t * 3), w) as c: path(c, [(-.24, -.62), (-.30, -.30), (-.16, .0), (-.34, .34), (-.04, .52), (.04, .52), (.34, .34), (.16, .0), (.30, -.30), (.24, -.62), (.14, -.62), (.12, -.36, -.12, -.36, -.14, -.62)], col, 1); [shape_e(dx, dy, .045, .045, WHITE, .8) for dx, dy in ((-.1, -.2), (.1, -.08), (-.06, .12), (.14, .24), (-.14, .32))]
def mirror(x, t):
    if P.glow: return
    shape_e(x, F - 300, 170, 285, (.56, .40, .24), 1); shape_e(x, F - 300, 146, 260, (.56, .72, .82), 1); path(P.c, [(x - 70, F - 180), (x + 40, F - 440)], WHITE, .4, 20); person(x, F - 66, 420, 'stand', look='ernestine', face=-1, to='slump', u=.4, mood=-1, bob=False)
def s3(t):      # something about this
    livingroom(); g = Q.u(t, 3, 'this', .3, .1); ern(560, t, 'talk'); person(1560, F, 570, 'stand', look='sister', face=-1, to='cheer' if g > 0 else 'think', u=.45 + .25 * math.sin(t * 7), mood=1); bubble("LET'S GO", 1010, 330, 560, 190, 1, tail=-1); sparkles(t, 18, GOLD, .7)
def s4(t):      # aerobics
    hallway(); u = math.sin(t * 6); [person(x, F - 26 * abs(math.sin(t * 6 + x)), 560, 'cheer' if math.sin(t * 6 + i) > 0 else 'stand', look=l, to=None if math.sin(t * 6 + i) > 0 else 'refuse', u=.8, mood=1) for i, (x, l) in enumerate(((420, 'ernestine'), (760, 'sister'), (1140, 'woman'), (1500, 'gran')))]; sparkles(t, 18, GOLD, .7)
def s5(t):      # the weights
    hallway(); g = Q.u(t, 5, 'weights', .3, .15); stage_glow(700, 480, 360, GOLD, .6 * g); ern(700, t, 'cheer' if g > 0 else 'point', 1, 560); barbell(700 if g > 0 else 1180, 560 if g > 0 else F - 90, 560, 1, .06 * math.sin(t * 6) * g); [rack(1420, t)]; sparkles(t, 18, GOLD, .7)
def rack(x, t):
    if P.glow: return
    [frect(x - 200, F - 150 - 150 * r, 440, 20, 4, (.34, .38, .48), 1) for r in range(2)]; [ln(x + s * 200 + 20, F, x + s * 200 + 20, F - 320, (.34, .38, .48), 1, 16) for s in (-1, 1)]; [barbell(x - 100 + 210 * i + 10, F - 186 - 150 * r, 170, 1, 0, ((.86, .34, .30), (.94, .72, .26), (.34, .70, .50), (.36, .58, .84))[i + 2 * r]) for r in range(2) for i in range(2)]
def s6(t):      # egg whites
    kitchen(); g = Q.u(t, 6, 'liquid', .3, .1); q = abs(math.sin(t * 3)); ern(520, t, 'cheer' if g > 0 else 'carry'); table(1130, F, 640); eggs(980, F - 150, 280, 1, t); wglass(1330, F - 150, 260, .8 - .3 * seg(t, S(6), S(7))); arrow(1130, 470, 1250, 470, 1, GOLD, .5 + .5 * q, 16, 44); sparkles(t, 18, GOLD, .7)
def wglass(x, y, h, fill):
    if P.glow: return
    w = h * .5; frect(x - w / 2, y - h, w, h, 10, (.80, .90, .96), .35); frect(x - w * .43, y - h * fill, w * .86, h * fill - 8, 8, (.98, .97, .90), 1); frect(x - w * .40, y - h * .94, w * .10, h * .8, 6, WHITE, .5)
def s7(t):      # a number
    hall(seats=False); g = Q.u(t, 7, 'number', .3, .1); ern(560, t, 'cheer'); text('74', 1280, 440, 380, GOLD, 1 - .75 * g, outline=20); cross(1280, 440, 230, g, RED, 1, 40) if g > 0 else None; stage_glow(560, 480, 330, GOLD, .7); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): hall(seats=False); stage_glow(500, F - 300, 330, GOLD, .7); person(500, F, 560, 'stand', look='ernestine', to='cheer', u=.55, mood=1); barbell(500, F - 230, 640, 1, .04)
