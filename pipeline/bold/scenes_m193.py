"""m193 The one-cent stamp - 16:9, The Real Price 12. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # the stamp under a spotlight
    hall(seats=False); stage_glow(960, 460, 380, GOLD, .6); n = lerp(3.0, 9.5, eo(seg(t, .3, 2.0))); pedestal(960, F, 380, 130); magenta(960, 470, 330, 1, .04 * math.sin(t * 4)); person(430, F, 590, 'stand', look='boss', to='cheer', u=.45 + .2 * math.sin(t * 7), mood=1); text(f'${n:.1f}M', 1500, 460, 230, GOLD, 1, outline=16)
def s1(t):      # out of stamps
    office(); g = Q.u(t, 1, 'newspaper', .4, .2); person(420, F, 590, 'stand', look='officer', to='refuse' if g <= 0 else 'point', u=.45 + .2 * math.sin(t * 6), mood=-1 if g <= 0 else 1); drawer(860, t) if g < 1 else None; press(1330, F, 520 * max(.02, eb(g)), t) if g > 0 else None
def drawer(x, t):
    if P.glow: return
    frect(x - 190, F - 300, 380, 300, 8, (.46, .33, .22), 1); frect(x - 160, F - 270, 320, 110, 4, (.14, .10, .08), 1); frect(x - 170, F - 170, 340, 60, 6, (.58, .42, .28), 1); circle(x, F - 140, 14, GOLD, 1)
def press(x, y, w, t):
    if P.glow: return
    u = abs(math.sin(t * 4)); [frect(x + s * w * .42 - w * .05, y - w * .85, w * .10, w * .85, 4, (.26, .28, .34), 1) for s in (-1, 1)]; frect(x - w * .47, y - w * .92, w * .94, w * .12, 6, (.34, .37, .44), 1); frect(x - w * .04, y - w * .82, w * .08, w * (.20 + .14 * u), 2, (.62, .66, .72), 1); frect(x - w * .30, y - w * (.62 - .14 * u), w * .60, w * .08, 4, (.46, .50, .58), 1); frect(x - w * .40, y - w * .30, w * .80, w * .10, 4, (.40, .28, .18), 1); [magenta(x - w * .22 + w * .22 * i, y - w * .37, w * .14) for i in range(3)]
def s2(t):      # only one
    hall(seats=False); k, a = Q.pop(t, 2, 'one'); g = 1 - Q.u(t, 2, 'one', .4, .1); [magenta(500 + 230 * (i % 5), 330 + 170 * (i // 5), 150, g, .1 * math.sin(t * 3 + i)) for i in range(10)] if g > 0 else None; stage_glow(960, 480, 330, GOLD, .7 * a); magenta(960, 480, 380 * max(.02, k), a, .04 * math.sin(t * 4)); person(330, F, 590, 'stand', look='engineer', to='point', u=.5 + .2 * math.sin(t * 5), mood=1); sparkles(t, 18, GOLD, .7)
def s3(t):      # the boy
    livingroom(night=1); g = Q.u(t, 3, 'found', .3, .1); person(600, F, 460, 'stand', look='kid', to='cheer' if g > 0 else 'push', u=.45 + .2 * math.sin(t * 7), mood=1); trunk(1200, F, 520, 1, 1); [envelope(1060 + 95 * i, F - 300 - 30 * abs(math.sin(t * 5 + i)), 130, 1, (.92, .88, .78)) for i in range(4)]; magenta(840, 400 - 10 * math.sin(t * 5), 170 * max(.02, g), g)
def s4(t):      # six shillings
    street(); g = Q.u(t, 4, 'six', .4, .1); d = Q.u(t, 4, 'ten', .3, .1); person(430, F, 460, 'stand', look='kid', to='carry', u=.8 + .1 * math.sin(t * 6), mood=1); person(1040, F, 590, 'stand', look='dealer', face=-1, to='carry', u=.7 + .1 * math.sin(t * 6), mood=1); magenta(lerp(580, 860, eio(g)), 470, 120); [coin(640 + 62 * (i % 3), 610 - 60 * (i // 3) , 34, cl(g * 6 - i), (.80, .84, .90), '') for i in range(6)]; text('$10', 1500, 450, 330 * max(.01, d), WHITE, d, outline=19)
def s5(t):      # sold again and again
    hall(seats=False); a_, b = Q.pop(t, 5, 'million'), Q.pop(t, 5, 'nine'); gavel(480, 560, 330, 1, abs(math.sin(t * 6))); person(230, F, 580, 'stand', look='boss', to='point', u=.5 + .2 * math.sin(t * 6), mood=1); magenta(860, 470, 260, 1, .05 * math.sin(t * 4)); (text('$935,000', 1400, 460, 200 * max(.01, a_[0]), WHITE, a_[1], outline=15) if b[1] <= 0 else text('$9.5M', 1400, 460, 340 * max(.01, b[0]), GOLD, b[1], outline=20))
def s6(t):      # the bin
    bedroom(bed_x=-900); g = Q.u(t, 6, 'throw', .5, .2); person(560, F, 600, 'stand', kind='you', to='think', u=.5 + .15 * math.sin(t * 4)); bin_(1200, F, 300); [envelope(1200 + 90 * (i - 1), F - 330 - 16 * math.sin(t * 4 + i), 150, 1, (.92, .88, .78)) for i in range(3)]; magenta(1180, lerp(260, F - 420, g), 130, 1, .3 * math.sin(t * 3))
def bin_(x, y, w):
    if P.glow: return
    path(P.c, [(x - w * .46, y - w), (x + w * .46, y - w), (x + w * .36, y), (x - w * .36, y)], (.40, .46, .54), 1); [ln(x - w * .30 + w * .15 * i, y - w * .92, x - w * .24 + w * .12 * i, y - w * .06, (.30, .35, .42), 1, 8) for i in range(5)]; frect(x - w * .50, y - w * 1.04, w, w * .08, 6, (.56, .62, .70), 1)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): hall(seats=False); stage_glow(500, F - 300, 330, GOLD, .6); pedestal(500, F, 420, 120); magenta(500, F - 320, 380, 1, -.04)
