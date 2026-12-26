"""m275 The embarrassing shirt - 16:9, What People Really Do 31. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def tee(x, t, h=590, face=1, to='slump', m=-1, u=None, look='student'):      # someone wearing the face shirt
    _, _, hd = person(x, F, h, 'stand', look=look, face=face, to=to, u=.3 + .15 * math.sin(t * 6) if u is None else u, mood=m); badge(hd[0] - face * h * .012, hd[1] + h * .235, h * .062, t); return hd
def badge(x, y, r, t):
    if P.glow: return
    circle(x, y, r, (.95, .80, .66), 1); c = P.c; c.new_path(); c.arc(x, y - r * .1, r * 1.14, math.pi * .95, math.pi * 2.05); c.curve_to(x + r * .5, y - r * .6, x - r * .4, y - r * .6, x - r * 1.1, y + r * .1); c.close_path(); rgba((.86, .62, .26), 1); c.fill(); [circle(x + s_ * r * .36, y + r * .1, r * .13, INK, 1) for s_ in (-1, 1)]; path(c, [(x - r * .4, y + r * .45), (x, y + r * .75), (x + r * .4, y + r * .45)], (.70, .20, .20), 1, r * .16)
def s0(t):      # red-faced in the shirt, crowd on phones
    hallway() if False else campus(); tee(620, t, 610, 1, 'refuse', -1, .3 + .25 * math.sin(t * 8)); [person(x, F, 560, 'phone', look=l, face=f, mood=0) for x, l, f in ((1080, 'woman', 1), (1360, 'worker', 1), (1640, 'friend', 1))]; sparkles(t, 18, GOLD, .7)
def s1(t):      # the shirt itself
    lab(); g = Q.u(t, 1, 'face', .3, .1); facetee(1050, 760, 560 + 12 * math.sin(t * 4), 1); person(430, F, 590, 'stand', look='chemist', to='point', u=.5 + .3 * math.sin(t * 7), mood=1); person(1640, F, 580, 'stand', look='student', face=-1, to='refuse', u=.45 + .3 * math.sin(t * 8), mood=-1); sparkles(t, 18, GOLD, .7)
def s2(t):      # into the room
    classroom(''); u = seg(t, S(2), S(3)); [(desk(x, F, 300), person(x - 30, F, 500, 'write', look=l, mood=0)) for x, l in ((980, 'student2'), (1330, 'friend'), (1680, 'woman'))]; tee(lerp(300, 600, u), t, 590, 1, 'slump', -1); sparkles(t, 18, GOLD, .7)
def s3(t):      # guess half
    classroom(''); k, a = Q.pop(t, 3, 'half'); tee(420, t, 600, 1, 'think', -1, .5 + .2 * math.sin(t * 5)); crowd(4, t); text('HALF', 1170, 390, 230 * max(.4, k), GOLD, a, outline=16); sparkles(t, 18, GOLD, .7)
def crowd(n, t): [(circle(880 + 82 * i, 640, 32, GOLD if i < n else (.44, .48, .56), 1), frect(850 + 82 * i, 678, 60, 92, 24, GOLD if i < n else (.44, .48, .56), 1)) if not P.glow else None for i in range(8)]
def s4(t):      # really a quarter
    classroom(''); k, a = Q.pop(t, 4, 'quarter'); tee(420, t, 600, 1, 'cheer' if a > 0 else 'think', 1 if a > 0 else -1, .45 + .3 * math.sin(t * 7)); crowd(2 if a > 0 else 4, t); text('A QUARTER', 1170, 390, fit('A QUARTER', 760, 220) * max(.4, k), WHITE, a, outline=16); sparkles(t, 18, GOLD, .7)
def s5(t):      # spotlight
    hall(); spotlight(960, F, 260, 1, 960 + 40 * math.sin(t * 2)); tee(960, t, 610, 1, 'refuse', -1, .4 + .3 * math.sin(t * 7)); sparkles(t, 18, GOLD, .7)
def s6(t):      # everyone worries about themselves
    campus(); g = Q.u(t, 6, 'busy', .3, .1); L = ((340, 'woman', 'MY HAIR'), (960, 'worker', 'MY HAT'), (1580, 'friend', 'MY SHOES')); [(person(x, F, 560, 'stand', look=l, to='think', u=.45 + .25 * math.sin(t * 5 + x), mood=-1), bubble(s, x + 190 if x < 1500 else x - 240, 360, 330, 140, max(.4, g), tail=-1 if x < 1500 else 1) if g > 0 else None) for x, l, s in L]; sparkles(t, 18, GOLD, .7)
def s7(t):      # you, still cringing at night
    livingroom(night=1.0); g = Q.u(t, 7, 'embarrassed', .3, .1); person(560, F, 610, 'stand', kind='you', to='think', u=.55 + .2 * math.sin(t * 5)); facetee(1130, 760, 420, .9); text('?', 1560, 470, 320 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): hall(); spotlight(300, F, 200, 1); tee(300, 0, 560, 1, 'refuse', -1, .5); facetee(740, F - 60, 420, 1)
