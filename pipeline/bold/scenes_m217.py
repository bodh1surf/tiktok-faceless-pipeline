"""m217 One girl, one station - 16:9, It Really Happened 31. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def girl(x, t, to=None, m=0, h=520, face=1): person(x, F, h, 'stand', look='schoolgirl', to=to, u=.4 + .2 * math.sin(t * 5), mood=m, face=face)
def tr(x, t, w=760):
    if P.glow: return
    y = F + 66; frect(x - w / 2, y - w * .36, w, w * .30, 22, (.90, .92, .95), 1); frect(x - w / 2, y - w * .17, w, w * .05, 0, (.30, .60, .44), 1); [frect(x - w * .44 + w * .15 * i, y - w * .31, w * .10, w * .10, 8, (1, .86, .52), 1) for i in range(6)]; [circle(x + dx * w, y - w * .035, w * .04, (.16, .17, .22), 1) for dx in (-.36, -.22, .22, .36)]; circle(x - w * .47, y - w * .11, w * .018, (1, .95, .7), 1)
def s0(t):      # girl and train
    snowstation(); stage_glow(820, 480, 260, GOLD, .5); girl(820, t, 'cheer', 1); tr(lerp(-500, 250, eo(seg(t, -.3, 1.4))), t, 620)
def s1(t):      # seventeen, to school
    snowstation(); k, a = Q.pop(t, 1, 'seventeen'); u = eo(Q.u(t, 1, 'train', 1.0, .2)); girl(620, t, 'point', 1); text('17', 940, 400, 260 * max(.4, k), GOLD, a * (1 - u), outline=17); tr(lerp(2400, 1180, u), t, 760) if u > 0 else None
def s2(t):      # round the world
    livingroom(night=1); g = Q.u(t, 2, 'world', .3, .2); globe_(1240, 490, 220, t); [phone_i(x, y, t, i) for i, (x, y) in enumerate(((930, 360), (1560, 330), (1570, 640)))]; person(430, F, 590, 'stand', look='woman', to='phone', u=.85 + .05 * math.sin(t * 6), mood=1); [heart(660 + 60 * math.sin(i * 2) + 30 * i, 640 - 330 * ((t * .5 + i / 5) % 1), 64, math.sin(math.pi * ((t * .5 + i / 5) % 1))) for i in range(5)]
def phone_i(x, y, t, i): smartphone(x, y, 190, 1, .08 * math.sin(t * 4 + i), lambda w, h: heart(0, 0, w * .5, 1))
def globe_(x, y, r, t):
    if P.glow: return
    c = P.c; circle(x, y, r, (.26, .50, .74), 1); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip()
    for i in range(4): xx = x - r * 1.6 + ((i * r * .95 + t * 70) % (r * 3.6)); shape_e(xx, y - r * .3 + r * .5 * (i % 2), r * .36, r * .28, (.40, .64, .38), 1); shape_e(xx + r * .2, y - r * .1 + r * .5 * (i % 2), r * .22, r * .30, (.40, .64, .38), 1)
    c.restore()
def s3(t):      # but is it true
    livingroom(night=1); g = Q.u(t, 3, 'true', .3, .15); person(430, F, 590, 'stand', look='galton', to='think', u=.5 + .2 * math.sin(t * 5), mood=-1); newspaper(1010, 490, 420, 1, 'ONE GIRL', .04 * math.sin(t * 3)); text('?', 1530, 430, 400 * max(.4, g), RED, g, outline=22); sparkles(t, 18, GOLD, .7)
def s4(t):      # others too, other stations
    snowstation(); g = Q.u(t, 4, 'closed', .3, .1); [person(x, F, h, 'stand', look=l, mood=0, to='refuse' if g > 0 else None, u=.4 + .2 * math.sin(t * 5 + x)) for x, h, l in ((300, 560, 'gran'), (540, 580, 'man'), (1040, 580, 'dad'))]; girl(790, t, None, 0); sign(1610, F - 250, 330, 'CLOSED', g) if g > 0 else None
def s5(t):      # the timetable
    snowstation(); g = Q.u(t, 5, 'timetable', .3, .15); person(420, F, 590, 'stand', look='officer', to='point', u=.5 + .25 * math.sin(t * 6), mood=0); board(960, 470, 560 * max(.05, g), t) if g > 0 else None
def board(x, y, w, t):
    if P.glow: return
    frect(x - w / 2, y - w * .38, w, w * .76, 10, (.12, .15, .22), 1); frect(x - w / 2, y - w * .38, w, w * .17, 10, (.30, .60, .44), 1); text('NEW TIMES', x, y - w * .295, fit('NEW TIMES', w * .84, w * .14), WHITE, 1); [(circle(x - w * .36, y - w * .08 + w * .16 * i, w * .045, (ACC, ACC, RED)[i], 1), frect(x - w * .26, y - w * .11 + w * .16 * i, w * (.34, .28, .38)[i], w * .06, 5, GOLD, 1), frect(x + w * .20, y - w * .11 + w * .16 * i, w * .20, w * .06, 5, WHITE, .8)) for i in range(3)]
def s6(t):      # the added part
    snowstation(); g = Q.u(t, 6, 'added', .3, .15); girl(560, t, 'refuse', 0); newspaper(1000, 495, 460, 1, 'ONE GIRL', .03 * math.sin(t * 4)); heart(1000, 610, 105 + 9 * math.sin(t * 6), 1); stamp('ADDED', 1000, 440, 440, g, -.08) if g > 0 else None
def s7(t):      # you
    bedroom(bed_x=-900); g = Q.u(t, 7, 'checking', .3, .1); person(480, F, 600, 'stand', kind='you', to='phone', u=.85 + .05 * math.sin(t * 5)); smartphone(1060, 490, 500, 1, .04 * math.sin(t * 3), lambda w, h: (heart(0, -h * .08, w * .6, 1), frect(-w * .32, h * .26, w * .64, h * .10, 12, (.30, .56, .90), 1))); text('?', 1530, 430, 360 * max(.4, g), GOLD, g, outline=20); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): c = P.c; snowstation(); person(330, F, 540, 'stand', look='schoolgirl', mood=1); tr(790, 1, 560)
def hut_(x):
    if P.glow: return
    frect(x - 170, F - 300, 340, 300, 0, (.48, .34, .24), 1); frect(x - 55, F - 210, 110, 210, 2, (.30, .20, .15), 1); frect(x + 76, F - 200, 66, 66, 2, (1, .84, .48), 1); path(P.c, [(x - 215, F - 290), (x, F - 400), (x + 215, F - 290)], (.93, .96, 1), 1)
