"""m269 The nine-thousand-year lease - 16:9, The Real Price 20. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def ag(x, t, h=590, face=1, to='carry', m=1, u=None): return person(x, F, h, 'stand', look='guinness', face=face, to=to, u=.55 + .2 * math.sin(t * 6) if u is None else u, mood=m)
def s0(t):      # signs the lease
    livingroom(); g = eb(seg(t, .7, 1.05)); lease(1080, 480, 660, 1, t, '9,000 YEARS', 'LEASE', 0, seg(t, 0, 1.5)); ag(420, t, 600, 1, 'point', 1, .6 + .25 * math.sin(t * 9)); sparkles(t, 18, GOLD, .7)
def s1(t):      # wants to make beer
    oldtown(); g = eo(Q.u(t, 1, 'beer', .5, .2)); ag(420, t, 590, 1, 'cheer', 1, .4 + .25 * math.sin(t * 7)); barrel(1450, F, 300, 1); pint(980, F, 470, 1, max(.12, g), t); sparkles(t, 18, GOLD, .7)
def s2(t):      # boarded-up brewery
    street(); brewery(1130, F, 560, 1, True, 'FOR RENT', t); ag(400, t, 590, 1, 'think', 0); [web(1430, 560, t)] if False else None; sparkles(t, 18, GOLD, .7)
def s3(t):      # 45 a year
    livingroom(); k, a = Q.pop(t, 3, 'forty-five'); m = Q.u(t, 3, 'month', .25, .05); y = Q.u(t, 3, 'year', .3, .1); ag(330, t, 590, 1, 'point', 1); text('£45', 820, 460, 330 * max(.4, k), GOLD, a, outline=20); cal_stack(1410, 580, 330, 5, 1, 'YEAR' if y > 0 else 'MONTH', '1'); cross(1410, 580, 180, m, RED, 1, 34) if m > 0 and y <= 0 else None; sparkles(t, 18, GOLD, .7)
def s4(t):      # nine thousand calendars
    livingroom(); k, a = Q.pop(t, 4, 'nine'); n = int(9 * eo(seg(t, S(4), S(5)))); ag(330, t, 590, 1, 'cheer', 1, .4 + .3 * math.sin(t * 7)); text('9,000', 1180, 420, fit('9,000', 900, 310) * max(.4, k), GOLD, a, outline=22); text('YEARS', 1180, 670, 150, WHITE, a, outline=12); sparkles(t, 18, GOLD, .7)
def s5(t):      # before the wheel
    farm(); g = Q.u(t, 5, 'wheel', .4, .2); ln(180, F - 20, 1760, F - 20, WHITE, .001, 1); cartwheel(1250, F - 150, 190, 1, t * 1.2); person(850, F, 570, 'stand', look='villager', to='push' if True else None, u=.7 + .2 * math.sin(t * 6), mood=1); ag(300, t, 580, 1, 'think', 0); lease(560, 430, 250, .001, t); text('?', 1640, 440, 280 * max(.4, g), GOLD, g, outline=16) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s6(t):      # believed in his beer
    street(); brewery(1230, F, 560, 1, False, 'GUINNESS' if False else 'BREWERY', t); ag(400, t, 600, 1, 'cheer', 1, .5 + .3 * math.sin(t * 7)); pint(680, F, 330 + 16 * math.sin(t * 5), 1, 1, t); sparkles(t, 18, GOLD, .7)
def s7(t):      # your lease
    livingroom(); g = Q.u(t, 7, 'your', .3, .1); lease(1180, 480, 600, 1, t, '12 MONTHS', 'LEASE'); person(480, F, 610, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); key(1700, 640, 170, 1, .3 * math.sin(t * 6)) ; sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): livingroom(); lease(660, F - 330, 520, 1, 0); person(230, F, 550, 'stand', look='guinness', to='point', u=.7, mood=1); pint(860, F, 230, 1, 1, 0)
