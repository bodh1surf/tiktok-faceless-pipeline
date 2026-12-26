"""m89 The waitress and table six - 16:9, People You Know 5."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def six(x=900, w=560, h=200, q=.36):
    y = table(x, F, w, h); box(x + w * q, y - 62, 92, 100, GOLD, 1, 6, (.10, .10, .12), 8); text('6', x + w * q, y - 62, 84, GOLD, 1); return y
def seat(x, look, face=1, **k): chair(x, F, 1, face); return person(x, F, 580, 'sit', look=look, face=face, **k)

def s0(t):      # she brings it before he asks
    diner(nx=790); seat(420, 'grandad', mood=1); y = six(760, q=.10); u = eo(seg(t, 0, .9)); x = lerp(1330, 1210, u); person(x, F, 590, 'walk' if u < .9 else 'stand', look='waitress', face=-1, to='carry', u=.9, mood=1); eggs(x - 190, F - 290, 230, 1, t); k, a = pop(t, .15)
    with at(1620, 480, k): text('11', 1620, 440, 330, GOLD, a, outline=16); text('YEARS', 1620, 640, 125, WHITE, a, outline=11)
def s1(t):      # eggs, toast, coffee land one by one
    diner(nx=1000); seat(470, 'grandad', to='carry', u=.4, mood=1); y = six(1000, 860); k, a = Q.pop(t, 1, 'eggs'); eggs(830, y, 330 * k, a, t); k, a = Q.pop(t, 1, 'black'); mug(1130, y, 150 * k, a, (.86, .38, .36), t=t); k, a = Q.pop(t, 1, 'never')
    with at(1640, 480, k): text('SAME', 1640, 420, 150, GOLD, a, outline=11); text('ORDER', 1640, 570, 150, WHITE, a, outline=11)
def s2(t):      # no name on her pad, only the order
    diner(name=''); person(480, F, 590, 'stand', look='waitress', to='carry', u=.8, mood=1); g = Q.u(t, 2, 'knew', .4, .2); x, y = 1180, 500
    with at(x, y, 1, .03 * math.sin(t * 3)):
        box(x, y, 720, 440, (.70, .66, .55), 1, 8, CREAM, 16); text('NAME', x - 190, y - 120, 120, INK, 1); text('?', x + 170, y - 120, 150, RED, 1); ln(x - 310, y - 30, x + 310, y - 30, (.70, .66, .55), 1, 5)
        eggs(x - 160, y + 175, 270 * max(.01, g), g, t); mug(x + 180, y + 170, 125 * max(.01, g), g, (.86, .38, .36), t=t)
def s3(t):      # the chair is empty, the Tuesdays go
    diner(nx=800); chair(470); y = six(800); person(1330, F, 590, 'stand', look='waitress', face=-1, to='think', u=.8 * eo(seg(t, S(3), S(3) + .5)), mood=-1); eggs(720, y, 260, 1 - Q.u(t, 3, 'next', .5), 0)
    for i, (w, n) in enumerate((('tuesday', 0), ('next', 0))): k, a = Q.pop(t, 3, w, .25); xx = 1660; r = (-.06, .07)[i]; cal_page(xx, 400 + 215 * i, 220 * k, a, r, 'TUE', 'TUE'); cross(xx, 420 + 215 * i, 62 * k, 1, RED, a, 20)
def s4(t):      # one clean cup, all year
    diner(nx=1000); v = seg(t, S(4), S(5) - 1.1); w = math.sin(t * 8); person(420, F, 590, 'stand', look='waitress', to='carry', u=.7 + .15 * w); u = Q.u(t, 4, 'clean', .5, .2); y = six(980, 700); stage_glow(900, y - 60, 300, GOLD, .5 * u); cupdown(870, y, 210, u); n = 1 + int(51 * v); cal_stack(1640, F, 210, 2 + int(16 * v), 1, 'WEEK', str(n))
def s5(t):      # his son sits down
    diner(name=''); u = eo(seg(t, S(5), S(5) + .8)); x = lerp(120, 440, u)
    if u > .96: seat(440, 'man', to='talk', u=.7 * Q.u(t, 5, 'moved', .3))
    else: chair(440); person(x, F, 580, 'walk', look='man')
    y = six(820); cupdown(790, y, 170); person(1520, F, 590, 'stand', look='waitress', face=-1, to='think', u=.7); k, a = Q.pop(t, 5, 'moved')
    if a > 0: bubble("HE SAID YOU'D REMEMBER", 965, 310, 790 * k, 140 * k, a)
def s6(t):      # the same order, set down again
    diner(nx=1000); seat(470, 'man', mood=1); y = six(980, 800); p = Q.u(t, 6, 'eggs', .5, .3); person(1590, F, 590, 'stand', look='waitress', face=-1, to='carry', u=.95, mood=1); eggs(lerp(1400, 800, p), lerp(F - 290, y, p), 320, 1, t); k, a = Q.pop(t, 6, 'black'); stage_glow(1060, y - 60, 260, GOLD, .5 * a); mug(1080, y, 155 * k, a, (.86, .38, .36), t=t)
def s7(t):      # a postcard from Walt on the table, both of them smile
    diner(nx=950); w = abs(math.sin(t * 5)); seat(400, 'man', mood=1, to='cheer', u=.25 + .2 * w); person(1500, F, 590, 'stand', look='waitress', face=-1, mood=1, to='cheer', u=.2 + .3 * w); y = six(950, 760); stage_glow(900, y - 130, 380, GOLD, .6); eggs(700, y, 230, 1, t); postcard(1000, y - 122, 345, 1, .03 * math.sin(t * 3), 'HI MARLA!')
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): diner(nx=2500); y = table(560, F, 760, 190); stage_glow(440, y - 80, 320, GOLD, .5); cupdown(400, y, 270); box(800, y - 100, 150, 160, GOLD, 1, 8, (.10, .10, .12), 10); text('6', 800, y - 100, 140, GOLD, 1)
