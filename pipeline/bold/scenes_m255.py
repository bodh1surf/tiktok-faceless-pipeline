"""m255 The confident ones - 16:9, What People Really Do 29. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def paper(x, y, w, s, col=RED, r=0.0): grade(x, y, w, 1, s, r)
def s0(t):      # an F, held proudly
    classroom(''); person(620, F, 610, 'stand', look='student', to='cheer', u=.6 + .3 * math.sin(t * 8), mood=1); grade(1010, 450, 300, 1, 'F', .05 * math.sin(t * 6)); person(1560, F, 600, 'stand', look='woman', face=-1, to='think', u=.5 + .2 * math.sin(t * 5), mood=-1); sparkles(t, 18, GOLD, .7)
def s1(t):      # the test
    classroom(''); [(desk(x, F, 330), person(x - 40, F, 520, 'write', look=l, mood=0)) for x, l in ((420, 'student'), (870, 'student2'), (1320, 'friend'))]; clock(1690, 420, 110, t, 1, WHITE, 1); sparkles(t, 18, GOLD, .7)
def s2(t):      # how do you think you did
    campus(); g = Q.u(t, 2, 'think', .3, .1); person(420, F, 600, 'stand', look='woman', to='point', u=.45 + .2 * math.sin(t * 6), mood=0); person(1340, F, 600, 'stand', look='student', face=-1, to='think' , u=.45 + .25 * math.sin(t * 5), mood=1); bubble('HOW DID YOU DO?', 860, 350, 640, 190, max(.4, g), tail=-1) ; sparkles(t, 18, GOLD, .7)
def rank(t, v, x=1000, a=1.0, col=RED):      # ten figures in a line, v beaten
    pass
def bar(x, w, v, col, s, k, a=1.0):
    if P.glow or a <= .01: return
    h = 400 * v / 100 * k; frect(x - w / 2, F - h, w, h, 8, col, a); text(s, x, F - h - 70, 130, col, a, outline=12)
def s3(t):      # really beat 12
    classroom(''); k, a = Q.pop(t, 3, 'twelve'); person(400, F, 600, 'stand', look='student', to='slump' if a > 0 else 'stand', u=.4 + .2 * math.sin(t * 5), mood=-1 if a > 0 else 1); frect(1005, F - 400, 170, 400, 8, (.20, .25, .34), 1) if not P.glow else None; bar(1090, 170, 12, RED, '12%', max(.05, min(1, k)), a); label2('REAL', 1090); person(1700, F, 590, 'stand', look='woman', face=-1, to='point', u=.5 + .25 * math.sin(t * 6), mood=0); sparkles(t, 18, GOLD, .7)
def label2(s, x): text(s, x, F + 62, 74, WHITE, 1, outline=9)
def s4(t):      # they guessed 62
    classroom(''); k, a = Q.pop(t, 4, 'guessed'); [frect(x - 85, F - 400, 170, 400, 8, (.20, .25, .34), 1) if not P.glow else None for x in (1090, 1430)]; bar(1090, 170, 12, RED, '12%', 1); bar(1430, 170, 62, GOLD, '62%', eo(seg(t, S(4), S(4) + .7))); label2('REAL', 1090); label2('GUESS', 1430); person(440, F, 610, 'stand', look='student', to='cheer', u=.6 + .3 * math.sin(t * 9), mood=1); sparkles(t, 18, GOLD, .7)
def s5(t):      # the best guess too low
    classroom(''); g = Q.u(t, 5, 'low', .3, .15); person(560, F, 600, 'stand', look='student2', to='slump' if g > 0 else 'think', u=.45 + .2 * math.sin(t * 5), mood=-1); grade(1010, 450, 300, 1, 'A', .04 * math.sin(t * 5)); bubble('I FAILED', 1480, 380, 420, 180, max(.4, g), tail=-1) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s6(t):      # you, worrying at night
    bedroom(bed_x=None) if False else livingroom(night=1.0); g = Q.u(t, 6, 'worrying', .3, .1); person(760, F, 610, 'stand', kind='you', to='think', u=.55 + .25 * math.sin(t * 4)); [text('?', x, y + 12 * math.sin(t * 5 + x), 190, (.60, .70, .90), max(.35, g), outline=12) for x, y in ((470, 380), (1080, 340), (1320, 520))]; sparkles(t, 18, GOLD, .7)
def s7(t):      # good sign
    classroom(''); g = Q.u(t, 7, 'good', .3, .1); stage_glow(700, 470, 330, GOLD, .7); person(700, F, 620, 'stand', kind='you', to='cheer', u=.35 + .3 * g + .15 * math.sin(t * 7)); grade(1240, 450, 330, 1, 'A', .04 * math.sin(t * 5)); tick(1560, 480, 120, g, ACC, 1, 34) if g > 0 else None; sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): classroom(''); person(330, F, 560, 'stand', look='student', to='cheer', u=.8, mood=1); grade(720, F - 300, 320, 1, 'F', .05)
