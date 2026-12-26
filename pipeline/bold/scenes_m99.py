"""m99 Grandpa fished forty years and caught nothing - 16:9, People You Know 8."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

GP = 700
def grandpa(t, **k):
    """sitting on a crate at the end of the dock with his rod."""
    frect(GP - 95, F - 118, 170, 118, 8, (.42, .30, .20), 1); ln(GP - 95, F - 60, GP + 75, F - 60, (.30, .21, .14), 1, 6); k = dict(dict(to='carry', u=.55, mood=1), **k); person(GP, F, 580, 'sit', look='grandad', **k); return rod(GP + 150, F - 262, 520, -210, F + 60, t=t)
def s0(t):
    lake(day=.6); x, y = grandpa(t); ring(x, y, 60, t, .1, 1.0, WHITE); k, a = pop(t, .15); bucket(330, F, 210)
    with at(1600, 420, k): text('40', 1610, 400, 260, GOLD, a, outline=14); text('YEARS', 1610, 575, 125, WHITE, a, outline=10)
def s1(t):      # night turns to dawn; the boy comes and sits
    d = eo(seg(t, S(1), S(1) + 1.6)); lake(day=.15 + .55 * d, mist=1); grandpa(t); u = eo(seg(t, S(1) + .3, S(1) + 1.6)); person(lerp(60, 400, u), F, 420, 'walk' if u < .97 else 'stand', look='kid', to=None if u < .97 else 'cheer', u=.45 + .3 * math.sin(t * 7), mood=1)
def s2(t):      # empty bucket, he laughs
    lake(day=.7, dock=.98); w = abs(math.sin(t * 8)); u = Q.u(t, 2, 'teased', .3); stage_glow(1000, F - 190, 360, GOLD, .3); bucket(1000 - 6 * w * u, F + 4, 430, 1, rot=.03 * w * u); person(360, F, 470, 'stand', look='kid', to='point' if u < .5 else 'cheer', u=.8 if u < .5 else .35 + .3 * w, mood=1); person(1620, F, 580, 'stand', look='grandad', face=-1, mood=1, to='refuse', u=.5 * u); bubble('HA HA!', 610, 300, 320, 130, u)
def s3(t):      # the hook comes up bare
    lake(day=.7); u = eo(seg(t, S(3) + .2, S(3) + 1.6)); y = lerp(F + 40, 300, u); s = .16 * math.sin(t * 3); person(420, F, 500, 'stand', look='kid', to='carry', u=.8, mood=-1 if t > Q(3, 'bare') else None); ln(1180, 250, 1180, y, (.90, .92, .95), 1, 6); stage_glow(1130, y + 190, 330, GOLD, .5 * u); hook(1180, y, 400, 1, s); rod(545, F - 290, 635, -240, 260, t=0)
def s4(t):      # the tin has never been opened
    lake(day=.7, dock=.98); k, a = pop(t, S(4)); baittin(960, F, 520 * k, a); person(330, F, 500, 'stand', look='kid', to='think', u=.8); o = Q.u(t, 4, 'forty', .4, .1); person(1590, F, 580, 'stand', look='grandad', face=-1, mood=1)
    if o > 0: text('0 TIMES', 960, 340, 200 * o, RED, o, outline=13)
def s5(t):      # never came for the fish
    lake(day=.8); grandpa(t); person(330, F, 440, 'stand', look='kid', mood=None); k, a = Q.pop(t, 5, 'never'); bubble('NOT FOR THE FISH', 1080, 330, 640 * k, 150 * k, a)
def s6(t):      # one hour, nobody finds him
    lake(day=.8, mist=1); grandpa(t, to='think', u=.5 + .1 * math.sin(t * 2)); circle(1650, 500, 180, (.10, .10, .13), .9); clock(1650, 500, 180, t * .8, 1, GOLD, .5); k, a = pop(t, S(6) + .2); text('1 HOUR', 330, 420, 170 * k, GOLD, a, outline=11)
def s7(t):      # silence: the bare hook in a gold ripple
    lake(day=1, mist=1); u = seg(t, S(7), S(8)); stage_glow(1290, F - 60, 420, GOLD, .7); ln(1290, 240, 1290, F - 330, (.90, .92, .95), 1, 6); hook(1290, F - 330, 300, 1, .10 * math.sin(t * 2.4), GOLD); [oval(1250, F + 40, 90 + 330 * q, 12 + 34 * q, None, 1 - q, GOLD, 7) for q in ((t * .5 + i / 3) % 1 for i in range(3))]; person(430, F, 580, 'stand', look='grandad', mood=1)
def s8(t):      # the phone stays behind; he sits down next to him
    lake(day=.9); c = Q(8, 'sat') - .2; u = eo(seg(t, S(8) + .3, c)); grandpa(t)
    phone_call(190, F, 90, 1, '', 0, True); x = lerp(200, 440, u)
    if u < .97: person(x, F, 440, 'walk', look='kid')
    else: frect(385, F - 92, 120, 92, 8, (.42, .30, .20), 1); person(445, F, 440, 'sit', look='kid', mood=1)
    stage_glow(1500, F - 200, 460, GOLD, .4 * seg(t, c, c + 1))
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
def cover(F, T): lake(day=.8, dock=.72); frect(300, F - 105, 150, 105, 8, (.42, .30, .20), 1); person(370, F, 520, 'sit', look='grandad', to='carry', u=.55, mood=1); rod(505, F - 235, 380, -170, F + 60); bucket(130, F, 170)
