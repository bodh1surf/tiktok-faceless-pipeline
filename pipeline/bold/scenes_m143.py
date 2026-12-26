"""m143 The rigged wheel - 16:9, What People Really Do 14. True: papers in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def spin(t, t0, stop, turns=3.0, d=1.5): return -turns * math.tau * (1 - eo(seg(t, t0, t0 + d))) + .02 * math.sin(t * 3)
def s0(t):      # a wheel inside a head
    hall(); bighead(700, 470, 290, 1, lambda x, y, r: fortune(x, y, r * .80, 1, t * 5.5), 1, mood=-1); fortune(1480, 480, 230, 1, -t * 4.4); arrow(1210, 400, 1000, 380, .5 + .5 * abs(math.sin(t * 4)), GOLD, 1, 20, 50)
def s1(t):      # it only stops on two numbers
    hall(); second = t > Q(1, 'sixty') - .9; st = 65 if second else 10; t0 = Q(1, 'sixty') - .9 if second else S(1) + .1; fortune(960, 500, 255, 1, spin(t, t0, st, 2.0 if second else 3.0, .8 if second else Q(1, 'ten') - S(1) - .1), st); person(330, F, 560, 'stand', look='engineer', to='point', u=.8 + .1 * math.sin(t * 6), mood=1); [person(x, F, 520, 'stand', look=l, face=-1, to='think', u=.5 + .08 * math.sin(t * 4 + x), mood=0) for x, l in ((1580, 'student'), (1770, 'cook'))]
    k, a = Q.pop(t, 1, 'ten'); k2, a2 = Q.pop(t, 1, 'sixty'); text('10', 600, 330, 170 * k, GOLD, a, outline=14); text('65', 1350, 330, 170 * k2, GOLD, a2, outline=14)
def s2(t):      # the wheel is wheeled away
    hall(); u = eio(seg(t, S(2) + .3, Q(2, 'nothing') + .3)); fortune(lerp(960, 1560, u), 500, lerp(270, 170, u), 1, t * .8 + 5 * u); person(620, F, 580, 'stand', look='engineer', to='talk', u=.6 + .3 * math.sin(t * 6), mood=1); k, a = Q.pop(t, 2, 'nothing'); cross(1560, 500, 210, a, RED, a, 32) if a > 0 else None; bubble('?', 1010, 350, 230, 190, max(.001, eo(seg(t, S(2) + .3, S(2) + .5))), tail=-1)
def s3(t):      # the question
    office(); g = Q.u(t, 3, 'african', .3, .1); africa(1060, 480, 260, 1, g); person(470, F, 580, 'stand', look='engineer', to='point', u=.8 + .1 * math.sin(t * 5), mood=0); [ring(1060, 480, 290, t, Q(3, 'african'), .8, GOLD)] if g > 0 else None; k, a = Q.pop(t, 3, 'percentage'); text('% ?', 1560, 380, 230 * k, GOLD, a, outline=15)
def guess(t, st, look, val, i, w, col):
    hall(); stage_glow(470, 330, 260, GOLD, .6); fortune(470, 490, 250, 1, .02 * math.sin(t * 3), st); person(1010, F, 580, 'stand', look=look, to='talk', u=.5 + .3 * math.sin(t * 6), mood=0); k, a = Q.pop(t, i, w); text(val, 1490, 390, 300 * k, col, a, outline=17)
def s4(t): guess(t, 10, 'student', '25%', 4, 'twenty', (.42, .76, .98))      # low wheel, low guess
def s5(t): guess(t, 65, 'cook', '45%', 5, 'forty', GOLD)      # high wheel, high guess
def s6(t):      # the wheel pulls the number
    hall(); m = Q.u(t, 6, 'moved', .3, .1); bighead(1330, 470, 270, 1, lambda x, y, r: text('45' if m > 0 else '25', x, y, r * .95, GOLD, 1), -1, mood=-1 if m > 0 else 0); fortune(480, 490, 250, 1, t * (1.0 + 2.5 * m)); [arrow(790, 420 + 90 * i, 790 + 250 * m, 420 + 90 * i, 1, GOLD, m, 18, 46) for i in range(2)] if m > 0 else None
def s7(t):      # your sale tag
    mall(); g = Q.u(t, 7, 'sale', .3, .2); person(520, F, 580, 'stand', kind='you', to='think', u=.6 + .1 * math.sin(t * 4)); saletag(1200, 470, 760 * max(.02, g), a=g, rot=-.06 + .05 * math.sin(t * 3)) if g > 0 else None
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): hall(); fortune(520, F - 270, 270, 1, .1, 65)
