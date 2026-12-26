"""m237 Two neighbors and a beach - 16:9, It Really Happened 37. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def duo(t, x=1230, to='cheer', m=0, h=570): person(x, F, h, 'stand', look='shah', face=-1, to=to, u=.42 + .2 * math.sin(t * 6), mood=m); person(x + 210, F, h - 14, 'stand', look='neighbor', face=-1, to=to, u=.42 + .2 * math.sin(t * 6 + 1), mood=m)
def s0(t):      # two people, a mountain
    beach(1, .92); trashpile(620, F, 1000, 1, 1, t, .50); duo(t, 1330, 'point', 0); sparkles(t, 18, GOLD, .7)
def s1(t):      # window view
    livingroom(window=False); person(430, F, 590, 'stand', look='shah', to='slump', u=.4 + .2 * math.sin(t * 5), mood=-1); view(1150, 480, 860, t); sparkles(t, 18, GOLD, .7)
def view(x, y, w, t):
    if P.glow: return
    c = P.c; h = w * .56; frect(x - w / 2 - 18, y - h / 2 - 18, w + 36, h + 36, 6, (.74, .68, .58), 1); c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); frect(x - w / 2, y - h / 2, w, h * .5, 0, (.96, .66, .46), 1); circle(x + w * .3, y - h * .08, 50, (1, .84, .50), 1); frect(x - w / 2, y - h * .02, w, h * .22, 0, (.22, .46, .58), 1); [ln(x - w * .4 + 120 * i + 20 * math.sin(t * 2 + i), y + h * .08 + 10 * (i % 3), x - w * .4 + 120 * i + 70 + 20 * math.sin(t * 2 + i), y + h * .08 + 10 * (i % 3), (.80, .88, .92), .7, 5) for i in range(7)]; frect(x - w / 2, y + h * .18, w, h * .4, 0, (.80, .64, .42), 1); [trashpile(x - w * .30 + w * .30 * i, y + h * .5, w * .42, 1, 1, t, .42, 3 + i) for i in range(3)]; c.restore(); ln(x, y - h / 2, x, y + h / 2, (.74, .68, .58), 1, 16)
def s2(t):      # five feet
    beach(1, .92); g = Q.u(t, 2, 'five', .3, .1); trashpile(1050, F, 860, 1, 1, t, .56, 5); person(380, F, 560, 'stand', look='shah', to='cheer', u=.4 + .2 * math.sin(t * 6), mood=-1); arrow(1580, F - 10, 1580, F - 480, max(.05, g), GOLD, 1 if g > 0 else 0, 20, 56); text('5 FT', 1720, 450, 130 * max(.6, g), GOLD, g, outline=10); sparkles(t, 18, GOLD, .7)
def s3(t):      # with the neighbor, 84
    beach(1, .92); k, a = Q.pop(t, 3, 'eighty-four'); person(420, F, 580, 'stand', look='shah', to='carry', u=.4 + .1 * math.sin(t * 6), mood=1); binbag(560, F, 170, 1, .05 * math.sin(t * 5)); person(860, F, 566, 'stand', look='neighbor', to='carry', u=.4 + .1 * math.sin(t * 6 + 1), mood=1); binbag(1000, F, 160, 1, .05 * math.sin(t * 5 + 1)); text('84', 1470, 450, 400 * max(.4, k), GOLD, a, outline=21); sparkles(t, 18, GOLD, .7)
def s4(t):      # a mile and a half
    beach(1, .95); [trashpile(x, F, 520, 1, 1, t, .34, i + 2) for i, x in enumerate((260, 720, 1180, 1640))]; [person(x, F, 420, 'stand', look=l, face=f, to='push', u=.3 + .3 * math.sin(t * 6 + x), mood=0) for x, l, f in ((480, 'shah', 1), (960, 'neighbor', -1))]; g = Q.u(t, 4, 'mile', .3, .1); text('1.5 MILES', 960, 330, 170 * max(.5, g), GOLD, g, outline=13); sparkles(t, 18, GOLD, .7)
def s5(t):      # more people
    beach(1, .92); n = int(lerp(1, 7.99, seg(t, S(5) + .1, Q(5, 'weekend')))); trashpile(960, F, 620, 1, lerp(1, .35, seg(t, S(5), S(6))), t, .42, 5); [(person(x, F, 550, 'stand', look=l, face=1 if x < 960 else -1, to='push', u=.35 + .3 * math.sin(t * 6 + i), mood=1)) for i, (x, l) in enumerate(((520, 'shah'), (1390, 'neighbor'), (330, 'woman'), (1560, 'student'), (170, 'nurse'), (1740, 'dad'), (680, 'girl'))) if i < n]; sparkles(t, 18, GOLD, .7)
def s6(t):      # hatched
    beach(1, .80); g = Q.u(t, 6, 'turtles', .4, .15); person(330, F, 580, 'stand', look='shah', to='cheer', u=.45 + .3 * math.sin(t * 8), mood=1); shape_e(880, F + 4, 210, 34, (.62, .48, .30), 1) if not P.glow else None; [babyturtle(760 + 130 * i, F + 10 * (i % 2) - 4, 200 * max(.05, eb(g)), g, t + i) for i in range(3)]; sparkles(t, 18, GOLD, .7)
def s7(t):      # eighty to the sea
    beach(1, .62); k, a = Q.pop(t, 7, 'eighty'); u = t - S(7); [babyturtle(560 + 125 * (i % 6) + 60 * u - 60 * (i // 6), F + 4 + 62 * (i // 6), 150, 1, t + i) for i in range(12)]; person(230, F, 570, 'stand', look='shah', to='cheer', u=.45 + .3 * math.sin(t * 7), mood=1); person(420, F, 556, 'stand', look='woman', to='cheer', u=.45 + .3 * math.sin(t * 7 + 1), mood=1); text('80', 1480, 390, 320 * max(.4, k), GOLD, a, outline=19); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): beach(1, .95); trashpile(620, F, 760, 1, 1, 1, .50, 5); person(170, F, 520, 'stand', look='shah', mood=0)
