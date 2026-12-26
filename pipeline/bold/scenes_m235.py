"""m235 The seventy-seven year degree - 16:9, Started Late 13. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def no(x, t, to='cheer', m=1, h=590, face=1, look='nola'): person(x, F, h, 'stand', look=look, to=to, u=.45 + .22 * math.sin(t * 6), mood=m, face=face)
def s0(t):      # count up to the diploma
    hall(seats=False); n = int(lerp(1, 77, eo(seg(t, .1, 1.5)))); stage_glow(560, 480, 360, GOLD, .7); no(500, t); diploma(900, 520, 360, 1, .04 * math.sin(t * 4), 'DIPLOMA', 'COLLEGE'); text(f'{n}', 1480, 460, 420, GOLD, 1, outline=22); sparkles(t, 18, GOLD, .7)
def s1(t):      # by mail at eighteen
    farm(); k, a = Q.pop(t, 1, 'eighteen'); no(480, t, 'carry', 1, 580, 1, 'nolayoung'); mailbox(900, F, 230, 1, 1); letter(720, 440 + 8 * math.sin(t * 5), 230, 1, -.08, 'LESSON 1'); text('18', 1440, 470, 400 * max(.4, k), GOLD, a, outline=21); sparkles(t, 18, GOLD, .7)
def s2(t):      # farm and sons
    farm(); g = Q.u(t, 2, 'four', .3, .1); no(400, t, 'carry', 1, 580, 1, 'nolayoung'); hog(840, F, 380, 1, t, 1); [person(1150 + 180 * i, F, 330 + 50 * i, 'stand', look=l, face=-1, a=seg(t, Q(2, 'four') - .1 + .1 * i, Q(2, 'four') + .1 * i), to='cheer', u=.4 + .3 * math.sin(t * 8 + i), mood=1) for i, l in enumerate(('kid', 'student', 'student2', 'friend'))]; sparkles(t, 18, GOLD, .7)
def s3(t):      # dorm
    hallway(); g = Q.u(t, 3, 'dorm', .3, .15); door_(1080, t); no(520, t, 'cheer', 1); suitcase(740, F, 210); person(1560, F, 570, 'stand', look='student2', face=-1, to='cheer', u=.4 + .3 * math.sin(t * 7), mood=1); sparkles(t, 18, GOLD, .7)
def door_(x, t):
    if P.glow: return
    frect(x - 130, F - 500, 260, 500, 4, (.44, .30, .20), 1); frect(x - 104, F - 470, 208, 200, 3, (.50, .35, .24), 1); frect(x - 104, F - 240, 208, 210, 3, (.50, .35, .24), 1); circle(x + 96, F - 250, 13, GOLD, 1); frect(x - 90, F - 440, 180, 84, 5, (.96, .93, .84), 1); text('DORM', x, F - 398, 72, INK, 1)
def s4(t):      # class with granddaughter
    classroom(); no(560, t, 'think', 1, 580); desk(560 + 170, F, 300); books(760, F - 128, 170, 3); person(1130, F, 580, 'stand', look='schoolgirl', to='cheer', u=.45 + .25 * math.sin(t * 7), mood=1); heart(850, 330, 70 + 6 * math.sin(t * 6), Q.u(t, 4, 'granddaughter', .3, .1)); person(1640, F, 590, 'stand', look='galton', face=-1, to='point', u=.5 + .2 * math.sin(t * 6), mood=0); sparkles(t, 18, GOLD, .7)
def s5(t):      # both graduate
    hall(seats=False); k, a = Q.pop(t, 5, 'ninety-five'); stage_glow(640, 480, 380, GOLD, .7); gradp(460, 'nola', t); gradp(780, 'schoolgirl', t + .5); text('95', 1460, 460, 420 * max(.4, k), GOLD, a, outline=22); sparkles(t, 18, GOLD, .7)
def gradp(x, look, t, h=570):
    person(x, F, h, 'stand', look=look, to='cheer', u=.5 + .3 * math.sin(t * 7), mood=1)
    if P.glow: return
    y = F - h * .985; path(P.c, [(x - 92, y - 6), (x, y - 40), (x + 92, y - 6), (x, y + 28)], (.12, .16, .32), 1); ln(x + 60, y - 4, x + 66, y + 54, GOLD, 1, 8)
def s6(t):      # to a hundred
    classroom(); k, a = Q.pop(t, 6, 'hundred'); g = Q.u(t, 6, "master's", .3, .1); no(460, t, 'cheer', 1); diploma(830, 480, 330, g, .04 * math.sin(t * 4), 'MASTER', 'DEGREE'); text('100', 1440, 470, 380 * max(.4, k), GOLD, a, outline=21); sparkles(t, 18, GOLD, .7)
def s7(t):      # you
    bedroom(bed_x=-900); g = Q.u(t, 7, 'finish', .3, .15); person(470, F, 600, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); table(1060, F, 460); books(1000, F - 150, 230, 4); notebook(1180, F - 250, 170, 1, .4); text('?', 1580, 440, 370 * max(.4, g), GOLD, g, outline=20); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): hall(seats=False); stage_glow(330, F - 300, 330, GOLD, .7); gradp(330, 'nola', 1); diploma(740, F - 260, 380, 1, 0, 'DIPLOMA', 'COLLEGE')
