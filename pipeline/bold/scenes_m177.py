"""m177 The candle problem - 16:9, What People Really Do 19. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def wall(): livingroom(window=False)
def s0(t):      # the prize slows them down
    classroom(); g = Q.u(t, 0, 'slower', .3, .1); [note(1500 + 70 * (i % 3), 300 + 60 * (i // 3) + 8 * math.sin(t * 5 + i), 200, 1, .2 * math.sin(i * 2 + t), '20') for i in range(6)]; person(560, F, 600, 'stand', look='student', to='think', u=.6 + .22 * math.sin(t * 5), mood=1 if g <= 0 else -1); desk(980, F, 460); candle(890, F - 152, 200, 1, t); tackbox(1100, F - 152, 190); clock(1560, 610, 120, t, 1, WHITE, 1 if g > 0 else 4)
def s1(t):      # a candle on a wall
    wall(); g = Q.u(t, 1, 'candle', .3, .2); person(520, F, 600, 'stand', look='student', to='carry', u=.8 + .22 * math.sin(t * 5), mood=0); candle(1160, 610, 270 * max(.02, g), g, t); ring(1160, 440, 220, t, Q(1, 'wall'), .8, GOLD); arrow(800, 470, 1010, 470, 1, GOLD, .5 + .5 * abs(math.sin(t * 4)), 16, 46)
    stage_glow(960, 520, 520, GOLD, .28 + .24 * math.sin(t * 5)); sparkles(t, 18, GOLD, .8)
def s2(t):      # the three things
    classroom(); desk(1130, F, 1160); c_, m, b = Q.u(t, 2, 'candle', .3, .1), Q.u(t, 2, 'matches', .3, .1), Q.u(t, 2, 'box', .3, .1); person(330, F, 590, 'stand', look='student', to='point', u=.75 + .22 * math.sin(t * 5), mood=0); candle(760, F - 152, 330 * max(.02, c_), c_, t, False); matches(1080, F - 152, 230 * max(.02, m), m); tackbox(1470, F - 152, 340 * max(.02, b), b)
    stage_glow(960, 520, 520, GOLD, .28 + .24 * math.sin(t * 5)); sparkles(t, 18, GOLD, .8)
def s3(t):      # twenty dollars for speed
    classroom(); g = Q.u(t, 3, 'twenty', .3, .1); person(420, F, 590, 'stand', look='engineer', to='point', u=.75 + .22 * math.sin(t * 5), mood=1); text('$20', 1060, 390, 330 * max(.01, g), ACC, g, outline=19); clock(1540, 440, 190, t, 1, WHITE, 5); note(1060, 640, 300 * max(.02, g), g, .08 * math.sin(t * 6), '20')
    stage_glow(960, 520, 520, GOLD, .28 + .24 * math.sin(t * 5)); sparkles(t, 18, GOLD, .8)
def s4(t):      # they took longer
    classroom(); u = eio(seg(t, S(4), Q(4, 'longer') + .2)); [person(330, F + 0, 560, 'stand', look='cook', to='cheer', u=.4 * u, mood=1), person(330 + 860, F, 560, 'stand', look='student', to='think', u=.6 + .22 * math.sin(t * 9), mood=-1)]; frect(520, 400, 260, 90, 10, (.42, .76, .98), 1); frect(1360, 400, lerp(120, 420, u), 90, 10, RED, 1); note(1500, 620, 230, 1, .06 * math.sin(t * 6), '20')
def s5(t):      # pin it, melt it, it falls
    wall(); m, f = t > Q(5, 'melt') - .1, seg(t, Q(5, 'falls') - .05, Q(5, 'falls') + .45); person(520, F, 600, 'stand', look='student', to='point' if f <= 0 else 'cheer', u=.8 if f <= 0 else .5, mood=0 if f <= 0 else -1); y = lerp(590, F - 40, f * f); candle(1100, y, 300, 1, t, m and f <= 0, 1.45 * f); [tack(1100 + dx, 480 + dy, 26, 1 - f) for dx, dy in ((-46, 0), (46, 26), (-46, 60))] if f < 1 else None; [shape_e(1100 + 22 * i, 600 + 26 * ((t * 1.2 + i * .4) % 1), 9, 14, (.95, .92, .82), (1 - f) * m) for i in (-1, 0, 1)] if not P.glow else None
    stage_glow(960, 520, 520, GOLD, .28 + .24 * math.sin(t * 5)); sparkles(t, 18, GOLD, .8)
def s6(t):      # the box is the shelf
    wall(); b, e, p_, s_ = Q.u(t, 6, 'box', .3, .1), Q.u(t, 6, 'empty', .3, .1), eio(seg(t, Q(6, 'pin') - .1, Q(6, 'pin') + .5)), Q.u(t, 6, 'stand', .4, .1); stage_glow(1180, 420, 360, GOLD, .7 * s_); person(500, F, 600, 'stand', look='student', to='point', u=.75 + .22 * math.sin(t * 5), mood=1); tackbox(1180, lerp(F, 610, p_), 360, 1, e <= 0)
    if p_ >= 1: [tack(1180 + dx, 545, 22) for dx in (-140, 140)]; candle(1180, 505, 250 * max(.02, s_), s_, t) if s_ > 0 else None
    [tack(960 + 84 * i + 10 * math.sin(i * 3), F - 16, 17, e, ((.88, .30, .28), (.94, .76, .30), (.34, .60, .82))[i % 3]) for i in range(6)]
    stage_glow(960, 520, 520, GOLD, .28 + .24 * math.sin(t * 5)); sparkles(t, 18, GOLD, .8)
def s7(t):      # did you see it
    wall(); stage_glow(1230, 400, 330, GOLD, .7); person(620, F, 610, 'stand', kind='you', to='think', u=.65 + .22 * math.sin(t * 5)); tackbox(1230, 620, 350, 1, False); candle(1230, 515, 250, 1, t); k, a = Q.pop(t, 7, 'see'); text('?', 1600, 420, 330 * max(.01, k), GOLD, a, outline=18)
    stage_glow(960, 520, 520, GOLD, .28 + .24 * math.sin(t * 5)); sparkles(t, 18, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): livingroom(window=False); candle(280, F, 330, 1, 1); tackbox(570, F, 300); matches(840, F, 210)
