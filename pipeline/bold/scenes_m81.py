"""m81 She published her first book at sixty-five - 16:9, Started Late 1."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # she holds up her first book
    livingroom(night=.8, window=False); u = eo(seg(t, 0, .4)); stage_glow(780, 470, 420, GOLD, .5 * u)
    person(480, F, 580, 'stand', look='gran', to='carry', u=.5 + .5 * u, mood=1); tome(790, F - 130 - 8 * math.sin(t * 4), 270, 1, 'LITTLE|HOUSE', art='cabin'); k, a = pop(t, .15)
    with at(1390, 430, k): text('65', 1390, 420, 440, GOLD, a, outline=16); text('FIRST BOOK', 1390, 690, 130, WHITE, a, outline=10)
def s1(t):      # four lives before the book, one cut each
    a, b, c = Q(1, 'teacher') - .1, Q(1, 'mother') - .1, Q(1, 'farm', 1) - .1
    if t < a:
        farm(); x = lerp(380, 900, seg(t, S(1), a)); person(x, F, 580, 'walk', look='mom'); groceries(x + 135, F - 210, 170); mailbox(1580, F, 230, 1, 0)
    elif t < b:
        classroom('A B C'); person(560, F, 580, 'stand', look='mom', to='point', u=eo(seg(t, a, a + .3))); [(desk(x, F, 250), person(x - 90, F, 380, 'sit', look='kid', to='cheer', u=.3 * (.5 + .5 * math.sin(t * 7 + x)))) for x in (1240, 1620)]
    elif t < c:
        bedroom(night=True, bed_x=1500); w = math.sin(t * 6); person(640, F, 580, 'stand', look='mom', to='carry', u=.8, mood=1); person(1010 + 10 * w, F, 360, 'cheer', look='kid', face=-1, to='stand', u=.5 + .5 * w, mood=1)
    else:
        livingroom(night=1, window=False); person(420, F, 580, 'sit', look='mom', to='write', u=.8); chair(420); desk(640, F, 360); k, q = pop(t, c); stage_glow(1350, 480, 400, GOLD, .3)
        with at(1350, 500, k): newspaper(1350, 500, 440, q, 'FARM NEWS', .05 * math.sin(t * 3))
def s2(t):      # she checks the mailbox: nothing
    farm(night=.7); u = eo(seg(t, S(2), S(2) + .5)); mailbox(1160, F, 370, 1, u); x = lerp(480, 700, u); person(x, F, 580, 'walk' if u < .95 else 'think', look='gran', mood=-1)
    k, a = Q.pop(t, 2, 'nobody')
    with at(1600, 470, k): text('0', 1600, 420, 330, RED, a, outline=14); text('LETTERS', 1600, 640, 110, WHITE, a, outline=9)
def s3(t):      # she writes the farm down, page fills, memories rise off it
    livingroom(night=1, window=False); u = seg(t, S(3) + .3, S(4) - .3); w = math.sin(t * 13)
    person(360, F, 580, 'sit', look='gran', to='write', u=.9 + .1 * w); chair(360); desk(600, F, 380); pencil(585 + 8 * w, F - 205, 130, 1, -.9)
    stage_glow(1320, 540, 480, GOLD, .4); notebook(1320, 560, 760, 1, u); q = (u * 9) % 1; pencil(1055 + 190 * q + (330 if u > .5 else 0), 440 + 200 * ((u * 2) % 1), 300, 1, -.85 + .08 * w)
def s4(t):      # the book arrives, big
    hall(); k, a = pop(t, S(4) + .05); stage_glow(660, 500, 500, GOLD, .55 * a)
    with at(660, F, k): tome(660, F, 330, a, 'LITTLE|HOUSE', art='cabin')
    person(1080, F, 540, 'stand', look='gran', face=-1, to='cheer', u=.5 + .4 * abs(math.sin(t * 5)), mood=1); k, a = Q.pop(t, 4, 'sixty', .15)
    with at(1530, 440, k): text('65', 1530, 440, 360, GOLD, a, outline=14)
def s5(t):      # sequels pile up, then three generations read
    c = Q(5, 'generations') - .15
    if t < c:
        shop('BOOKS', x=960); v = seg(t, S(5), c); n = 1 + int(7 * eo(v)); books(620 + 5 * math.sin(t * 4), F, 420, n); books(1310 - 5 * math.sin(t * 4), F, 420, max(1, n - 2)); b = 22 * math.sin(t * 5); person(960, F, 520, 'stand', look='man', to='carry', u=.85 + b / 150, mood=1); tome(1075, F - 215 - b, 120, 1, '', art='cabin'); return
    livingroom(night=.8, window=False); sofa(960, F, 1240)
    for i, (x, l, h) in enumerate(((560, 'gran', 560), (960, 'mom', 550), (1330, 'kid', 430))):
        k, a = pop(t, c + .35 * i); person(x, F, h, 'sit', look=l, to='write', u=.4, mood=1, a=a)
        with at(x + 165, F - 215, k): tome(x + 165, F - 215 + 5 * math.sin(t * 3 + i), 130, a, '', ((.22, .42, .36), (.74, .30, .26), (.24, .46, .56))[i], 'cabin')
def s6(t):      # her trunk is full
    livingroom(night=1, window=False); o = Q.u(t, 6, 'loaded', .5, .25); person(420, F, 580, 'stand', look='gran', to='point' if o < .1 else 'cheer', u=.5 + .2 * math.sin(t * 6), mood=1); trunk(1050, F, 640, 1, o)
    if o > 0:
        for i, d in enumerate((lambda x, y: photo(x, y, 150, 1, person=person), lambda x, y: tome(x, y, 130, 1, '', art='cabin'), lambda x, y: papers(x, y - 90, 130), lambda x, y: books(x, y, 190, 3))): dx = (-265, -90, 95, 270)[i]; d(1050 + dx * o, F - 250 - 160 * o + (14 * math.sin(t * 3 + i * 1.7)) * o + (28 if i in (0, 3) else 0))
def s7(t):      # the clock becomes a notebook
    livingroom(night=1, window=False); f = Q.u(t, 7, 'something', .5, .2); stage_glow(1130, 540, 480, GOLD, .3 + .3 * f); person(420, F, 580, 'stand', look='gran', to='point', u=.8 * eo(seg(t, S(7), S(7) + .4)), mood=1)
    if f < .5: circle(1130, 540, 235 * (1 - f), (.12, .10, .05), 1); clock(1130, 540, 235 * (1 - f), t * 5, 1, GOLD, 5)
    else: notebook(1130, 550, 820 * (.5 + .5 * f), 1, seg(t, Q(7, 'something'), S(8)), .02 * math.sin(t * 3))
def s8(t):      # your turn
    livingroom(night=.9, window=False); w = math.sin(t * 13); g = Q.u(t, 8, 'write', .4, .2); person(420, F, 580, 'sit', 'you', to='think' if g <= 0 else 'write', u=.6 if g <= 0 else g); chair(420); desk(650, F, 380); notebook(700, F - 178, 230, 1, g)
    if g > 0: pencil(655 + 8 * w, F - 215, 140, 1, -.9)
    stage_glow(1330, 520, 460, GOLD, .3 + .3 * g); k, a = pop(t, S(8) + .2)
    if g <= 0:
        for i in range(3): photo(1090 + 240 * i, 640 + 14 * math.sin(t * 3 + i * 2), 190, a, person=person, rot=.06 * (i - 1))
    else: tome(1330, F - 40, 330 * (.6 + .4 * g), 1, 'YOUR|STORY', (.20, .44, .60), 'heart')
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
def cover(F, T): livingroom(night=1, window=False); stage_glow(720, F - 240, 420, GOLD, .5); person(300, F, 500, 'stand', look='gran', to='carry', u=.8, mood=1); tome(760, F, 300, 1, 'LITTLE|HOUSE', art='cabin')
