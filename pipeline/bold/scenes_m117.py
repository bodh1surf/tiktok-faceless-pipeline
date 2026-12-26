"""m117 A NASA engineer invented the Super Soaker - 16:9, It Really Happened 6. True: Lonnie Johnson."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def kidgun(x, look, face, t, s=1.0, h=430):
    p = person(x, F, h, 'stand', look=look, face=face, to='carry', u=.8, mood=1)
    if p: watergun(p[0][0] + face * 40, p[0][1] - 10, 230, 1, t, s * (.6 + .4 * math.sin(t * 7 + x)), face)
def s0(t):      # the gun fires in frame one
    lab(); person(440, F, 590, 'stand', look='engineer', to='carry', u=.8, mood=1); watergun(750, 430, 680, 1, t, .45 + .4 * abs(math.sin(t * 3 + .8)), 1, -.05 + .02 * math.sin(t * 7)); k, a = Q.pop(t, 0, 'nasa'); text('NASA', 440, 262, 130 * k, WHITE, 0, outline=10); rocket(1720, F, 420)
def s1(t):      # Galileo on its way to Jupiter
    space(); j = Q.u(t, 1, 'jupiter', .5, .3); jupiter(1500, 480, 230 + 40 * j, 1, t); u = seg(t, S(1), S(2)); probe(lerp(760, 1010, u), 470 + 14 * math.sin(t * 2), 430, 1, .06 * math.sin(t * 1.6)); person(330, F, 590, 'stand', look='engineer', to='cheer', u=.35 + .15 * math.sin(t * 6), mood=1)
def s2(t):      # a pipe, a pump, a jet
    lab(); g = Q.u(t, 2, 'water', .3, .2); person(420, F, 590, 'stand', look='engineer', to='point' if g > 0 else 'think', u=.75, mood=1 if g > 0 else 0); desk(1000, F, 700); frect(760, F - 330, 200, 180, 14, (.44, .52, .60), 1); j_ = 4 * math.sin(t * 32); frect(790 + j_, F - 352, 60, 24, 6, (.60, .66, .72), 1); circle(860, F - 240, 58, (.86, .88, .90), 1); a_ = t * 5; ln(860, F - 240, 860 + 44 * math.cos(a_), F - 240 + 44 * math.sin(a_), RED, 1, 9); ln(960, F - 240, 1190, F - 240, (.76, .46, .28), 1, 34); frect(1180, F - 270, 60, 60, 6, (.86, .66, .30), 1)
    if g > 0: [oval(1250 + 62 * i, F - 240 + 1.6 * i * i + 6 * math.sin(t * 24 + i), 38, 17 + 2 * i, (.56, .82, .98), g * (1 - .06 * i)) for i in range(10)]; k, a = Q.pop(t, 2, 'gun'); text('!', 420, 262, 1, GOLD, 0); bulb_(640, 330, 1.0 * k, a)
def bulb_(x, y, k, a): stage_glow(x, y, 190 * k, GOLD, .7 * a); circle(x, y, 62 * k, (1.0, .86, .42), a); frect(x - 26 * k, y + 54 * k, 52 * k, 40 * k, 6, (.66, .70, .76), a)
def s3(t):      # kids everywhere, $200M
    street(); m = Q.u(t, 3, 'two', .3, .1); kidgun(300, 'kid', 1, t); kidgun(1620, 'girl', -1, t); n = int(200 * eo(seg(t, S(3) + .3, Q(3, 'million') + .2))); person(700, F, 350, 'run', look='friend', face=-1, mood=1); person(1230, F, 350, 'run', look='student2', mood=1); text(f'${max(1, n)}M', 960, 300, 230, GOLD, 1, outline=16)
def s4(t):      # the ruling
    hall(); r = Q.u(t, 4, 'seventy', .4, .2); person(400, F, 590, 'stand', look='engineer', to='cheer' if r > 0 else 'stand', u=.4 + .1 * math.sin(t * 6), mood=1 if r > 0 else 0); gavel(1500, F, 380, 1, abs(math.sin(t * 4))); cheque(990, 480, 640 * max(.05, r), r, '$73M', .04 * math.sin(t * 4)); stage_glow(990, 480, 420, GOLD, .6 * r)
def s5(t):      # Jupiter paid less than the toy
    g = Q.u(t, 5, 'rich', .4, .2); space(); person(960, F, 590, 'stand', look='engineer', to='cheer', u=.4 + .15 * math.sin(t * 5), mood=1); probe(420, 460 + 12 * math.sin(t * 2), 480, 1, .05 * math.sin(t * 2)); stage_glow(1500, 460, 360, GOLD, .7 * g); watergun(1480, 460, 560 * max(.05, g), g, t, .55 * g, -1, .08 + .04 * math.sin(t * 5))
SCENES = [s0, s1, s2, s3, s4, s5]
def cover(F, T): lab(); person(230, F, 520, 'stand', look='engineer', to='carry', u=.8, mood=1); watergun(610, F - 270, 480, 1, 1, .3, 1, -.05)
