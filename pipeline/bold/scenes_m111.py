"""m111 He fought a war for nearly 29 years after it ended - 16:9, It Really Happened 3. True: Hiroo Onoda."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # one man in the leaves, the years climb
    jungle(); person(520, F, 590, 'stand', look='soldier', to='think', u=.5 + .35 * math.sin(t * 5), mood=0); n = 20 + int(9.01 * eo(seg(t, 0, 1.5))); text(str(n), 1200, 420, 400, GOLD, 1, outline=18); text('YEARS', 1200, 660, 160, WHITE, 1, outline=12)
def s1(t):      # a small island
    k = Q.u(t, 1, 'small', .5, .3)
    if k <= 0: jungle(); person(lerp(300, 820, seg(t, S(1), Q(1, 'small'))), F, 590, 'walk', look='soldier'); plant(1500, F, 260)
    else: beach(sea=.10); poly([(480, F - 20), (740, F - 250), (1000, F - 400), (1260, F - 230), (1560, F - 20)], (.14, .30, .18), k, 0, (.18, .38, .22)); [palm(x, F - 10, 380, k) for x in (640, 1340)]; person(1000, F - 30, 330, 'stand', look='soldier', to='think', u=.45 + .35 * math.sin(t * 6), a=k); [(ln(bx, by, bx - 40, by - 14 - 22 * math.sin(t * 9 + i), WHITE, k, 8), ln(bx, by, bx + 40, by - 14 - 22 * math.sin(t * 9 + i), WHITE, k, 8)) for i in range(3) for bx, by in ((420 + 150 * i + 150 * (t - S(1)), 330 + 50 * (i % 2)),)]
def s2(t):      # leaflets
    jungle(); r = Q.u(t, 2, 'trick', .3); person(400, F, 590, 'stand', look='soldier', to='refuse' if r > 0 else 'think', u=.65 + .25 * math.sin(t * 6), mood=-1)
    for i in range(6): q = (t * .32 + i * .19) % 1; x = 760 + 200 * i + 40 * math.sin(t * 2 + i); letter(x, lerp(220, F - 40, q), 200, min(1, 5 * q * (1 - q)), .5 * math.sin(t * 2.4 + i), ' ')
    u = eo(seg(t, S(2) + .1, S(2) + .5)); letter(1160, 480, 600 * u, 1, .03 * math.sin(t * 3), 'THE WAR', 'IS OVER'); stamp('TRICK', 1160, 765, 360, r, -.06)
def s3(t):      # letters and family photos
    jungle(); r = Q.u(t, 3, 'trick', .3); person(400, F, 590, 'stand', look='soldier', to='slump' if r <= 0 else 'refuse', u=.6 + .25 * math.sin(t * 6), mood=-1); p = Q.u(t, 3, 'photos', .4); l = Q.u(t, 3, 'letters', .4, .1); letter(900, 500, 380 * max(.05, l), l, -.08 + .03 * math.sin(t * 3), 'COME', 'HOME'); photo(1420, 730, 380 * max(.05, p), p, 'mom', .06 + .03 * math.sin(t * 3 + 1), person); stamp('TRICK', 900, 705, 400, r)
def s4(t):      # the harm
    jungle(); d = Q.u(t, 4, 'died', .4); [person(x, F, 540, 'stand', look=l, face=f, to='slump', u=.55 + .3 * math.sin(t * 3 + x), mood=-1) for x, l, f in ((420, 'mom', 1), (640, 'kid', 1), (1300, 'gran', -1), (1530, 'man', -1))]
    for i, x in enumerate((870, 960, 1050)): frect(x - 20, F - 150, 40, 150, 6, (.94, .92, .86), max(.05, d)); flame(x, F - 150, 34 * max(.2, d), d, t + i)
    stage_glow(960, F - 180, 330, GOLD, .6 * d)
def s5(t):      # only his commander
    jungle(); c = Q.u(t, 5, 'commander', .4, .2); person(420, F, 590, 'stand', look='soldier', to='refuse', u=.6 + .25 * math.sin(t * 5), mood=0); u = eo(seg(t, S(5) + .1, S(5) + .5)); bubble('ONLY IF HE ORDERS IT', 880, 300, 640 * u, 150 * u, u); 
    if c > 0: photo(1430, 770, 430 * c, c, 'major', .04 * math.sin(t * 3), person)
def s6(t):      # a bookseller gives the order
    b = Q(6, 'flew') - .1; o = Q.u(t, 6, 'order', .4, .2)
    if t < b: shop('BOOKS', 1, 1180); k = Q.u(t, 6, 'selling', .4, .2); person(1700 - 190 * (t - S(6)), F + 40, 310, 'walk', look='girl', face=-1); person(520, F, 590, 'stand', look='major', to='carry', u=.8 * k + .12 * math.sin(t * 7), mood=1); books(700, F - 285 + 22 * math.sin(t * 7), 260, 4, k); k2 = Q.u(t, 6, 'found', .3); text('!', 330, 330, 230 * k2, GOLD, k2 * (1 - k), outline=14)
    else: jungle(); x = lerp(1900, 1380, eo(seg(t, b, b + .8))); person(x, F, 590, 'walk' if x > 1400 else 'stand', look='major', face=-1, to='carry', u=.7 + .15 * math.sin(t * 5)); person(520, F, 590, 'stand', look='soldier', to='cheer' if t > Q(6, 'over') - .2 else 'slump', u=.3, mood=1 if t > Q(6, 'over') - .2 else 0); letter(950, 480, 480 * max(.05, o), o, .03 * math.sin(t * 3), 'ORDER:', 'STOP'); stage_glow(950, 480, 380, GOLD, .6 * o)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): jungle(); person(280, F, 540, 'stand', look='soldier', to='think', u=.6, mood=0); letter(640, F - 230, 380, 1, -.06, 'THE WAR', 'IS OVER')
