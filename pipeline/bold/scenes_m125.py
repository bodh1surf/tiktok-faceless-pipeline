"""m125 Eiffel Tower for sale - 16:9, It Really Happened 10. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # the tower has a price tag
    paris(); eiffel(980, F, 590, 1, 1); sw = .06 * math.sin(t * 4); person(380, F, 560, 'stand', look='conman', to='talk', u=.6 + .3 * math.sin(t * 5), mood=1); person(1580, F, 560, 'stand', look='dealer', face=-1, to='carry', u=.7, mood=1); sign(980, 500, 470, 'FOR SALE', 1, rot=sw)
    for i in range(4): q = (t * .6 + i / 4) % 1; note(lerp(1440, 520, q), 640 - 40 * math.sin(math.pi * q), 130, min(1, 6 * q * (1 - q)), .2 * math.sin(t * 4 + i), '')
def s1(t):      # dealers arrive at the hotel
    paris(); building(1340, F, 620, 6, 1, (.42, .32, .30)); k = Q.u(t, 1, 'hotel', .3, .3); sign(1340, 262, 460, 'HOTEL', max(.001, k), col=(.24, .20, .30), ink=(1, .88, .58)); u = seg(t, S(1), S(2)); person(1010, F, 540, 'stand', look='conman', face=-1, to='cheer', u=.25 + .1 * math.sin(t * 5), mood=1); [person(-60 + 700 * u - 190 * i + 90, F, 470, 'walk', look='dealer' if i != 1 else 'boss', mood=0) for i in range(3)]
def s2(t):      # official story
    office(); s_ = Q.u(t, 2, 'scrap', .3, .2); g = Q.u(t, 2, 'government', .3, .2); desk(960, F, 560); eiffel(960, F - 165, 330, 1); person(360, F, 580, 'stand', look='conman', to='talk', u=.7 + .25 * math.sin(t * 6), mood=1); [person(x, F, 500, 'stand', look=l, face=-1, to='think' if s_ <= 0 else 'cheer', u=.6 if s_ <= 0 else .2, mood=0 if s_ <= 0 else 1) for x, l in ((1420, 'dealer'), (1690, 'boss'))]; sign(960, 520, 360, 'SCRAP', max(.001, s_), rot=-.06 + .03 * math.sin(t * 4)) if s_ > 0 else None
def s3(t):      # the money moves
    paris(); g = eio(seg(t, Q(3, 'handed') - .1, Q(3, 'thousand') + .4)); person(420, F, 580, 'stand', look='conman', to='carry', u=.3 + .6 * g, mood=1); person(1520, F, 580, 'stand', look='dealer', face=-1, to='carry', u=.9 - .3 * g, mood=1); bag(lerp(1330, 620, g), 560 - 90 * math.sin(math.pi * g), 1.7, 1, 'F'); n = Q.u(t, 3, 'seventy', .3, .1); text(f'{int(70 * eo(seg(t, Q(3, "seventy") - .1, Q(3, "francs"))) + .01)},000', 970, 290, 190, GOLD, n, outline=14); text('FRANCS', 970, 440, 120, GOLD, n * (1 - .0), outline=11) if n > 0 and g > .98 else None
def s4(t):      # nothing in the papers
    livingroom(night=1.0); n = Q.u(t, 4, 'nothing', .2, .1); i = int(max(0, t - Q(4, 'checked')) / .45); person(420, F, 580, 'run' if t < Q(4, 'away') + .3 else 'stand', look='conman', to='carry' if t >= Q(4, 'away') + .3 else None, u=.6, mood=1 if n > 0 else 0)
    if t < Q(4, 'checked') - .1: suitcase(600, F - 40, 200)
    else: newspaper(1220, 470, 700, 1, ('WEATHER', 'FOOTBALL', 'FASHION', 'WEATHER', 'CINEMA')[min(i, 4)], .03 * math.sin(i * 2.4 + t)); k, a = Q.pop(t, 4, 'nothing'); stamp('NOTHING', 1220, 520, 560, k) if a > 0 else None
def s5(t):      # too ashamed
    paris(); u = seg(t, S(5), S(6)); person(620, F, 580, 'stand', look='dealer', to='slump', u=.7 + .1 * math.sin(t * 3), mood=-1); person(1640 - 260 * u, F, 540, 'walk', look='police', face=-1, mood=0); k, a = Q.pop(t, 5, 'embarrassed'); text('SHHH', 1010, 300, 190 * k, GOLD, a, outline=14); eiffel(1180, F, 1, 0)
def s6(t):      # on sale again
    paris(); eiffel(980, F, 590, 1, 1); k, a = Q.pop(t, 6, 'sell'); person(380, F, 560, 'walk' if t < Q(6, 'back') else 'stand', look='conman', to=None if t < Q(6, 'back') else 'cheer', u=.35 + .15 * math.sin(t * 6), mood=1); sign(980, 480, 470 * max(.01, k), 'FOR SALE', max(a, .001), rot=.05 * math.sin(t * 5)); g = Q.u(t, 6, 'again', .3, .1); text('AGAIN', 980, 670, 150, GOLD, g, outline=13); [person(x, F, 500, 'stand', look=l, face=-1, to='think', u=.5, mood=0) for x, l in ((1480, 'boss'), (1720, 'major'))]
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): paris(); eiffel(1180, F, 590, 1, 1); person(520, F, 560, 'stand', look='conman', to='talk', u=.9, mood=1); sign(1180, 520, 430, 'FOR SALE', 1, rot=-.05)
