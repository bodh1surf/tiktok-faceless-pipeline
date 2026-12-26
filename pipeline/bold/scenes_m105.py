"""m105 The janitor graduated from the school he cleaned - 16:9, Started Late 5. True: Gac Filipaj."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # the cap lands on the man with the mop
    campus(dx=1330); g = Q.u(t, 0, 'graduated', .3); w = math.sin(t * 5); person(620, F, 590, 'stand', look='grad' if g > .5 else 'cleaner', to='carry', u=.7 + .1 * w, mood=1 if g > 0 else None); mop(800 + 30 * w, F, 440, 1, -.12 + .05 * w); stage_glow(620, F - 300, 380, GOLD, .7 * g); u = .8 + .2 * eb(seg(t, 0, .4)); diploma(1330, 480, 560 * u, 1, .02 * math.sin(t * 3), 'DIPLOMA', 'COLUMBIA')
def s1(t):      # off the plane with one suitcase, then the mop
    j = Q.u(t, 1, 'job', .4, .2)
    if j <= 0: airport(); x = lerp(300, 760, eo(seg(t, S(1), S(1) + 2.0))); person(x, F, 590, 'walk', look='man'); suitcase(x - 150, F, 180, 1, rot=-.15); k, a = Q.pop(t, 1, 'english', .3); bubble('HELLO', 1300, 380, 420 * max(.01, k), 190 * max(.01, k), a, tail=1); cross(1300, 380, 90 * k, 1, RED, a, 26)
    else: campus(dx=1400); w = math.sin(t * 6); person(640, F, 590, 'stand', look='cleaner', to='carry', u=.7 + .12 * w); mop(830 + 50 * w, F, 440, 1, -.12 + .08 * w); bucket(1040, F, 190, j); text('COLUMBIA', 1400, 330, 150, CREAM, j, outline=11)
def s2(t):      # the perk: any class, free
    f = Q.u(t, 2, 'free', .3); classroom('ANY CLASS'); w = math.sin(t * 5); person(400, F, 590, 'stand', look='cleaner', to='point' if f > 0 else 'carry', u=.8, mood=1 if f > 0 else None); mop(600 + 12 * w, F, 430, 1, .08 + .03 * w); [(tome(860 + 360 * i, F, 270, Q.u(t, 2, 'staff', .3, .1 + .15 * -i), n, c)) for i, (n, c) in enumerate((('GREEK', (.52, .24, .24)), ('LATIN', (.22, .42, .36))))]
    with at(1620, 440, max(.01, f) * (1 + .04 * math.sin(t * 6)), -.08): text('FREE', 1620, 440, 230, GOLD, f, outline=16)
def s3(t):      # seven years, then twelve
    tw = Q.u(t, 3, 'degree', .3, .1); classroom('ENGLISH' if tw <= 0 else 'LATIN'); w = math.sin(t * 9); person(540, F, 590, 'sit', look='cleaner', to='write', u=.6 + .3 * w); chair(540); desk(720, F, 400); notebook(740, F - 175, 200); n = int(7 * eo(seg(t, S(3), Q(3, 'seven') + .2))) if tw <= 0 else int(12 * eo(seg(t, Q(3, 'degree'), Q(3, 'twelve') + .2))); text(str(max(1, n)), 1400, 480, 330, GOLD, 1, outline=17); text('YEARS', 1400, 690, 140, WHITE, 1, outline=11)
def s4(t):      # half past ten: mop down, books open
    h = Q.u(t, 4, 'home', .3, .3); w = math.sin(t * 7)
    if h <= 0: hallway(); person(520, F, 590, 'walk', look='cleaner', to='carry', u=.75); mop(720 + 40 * w, F, 440, 1, -.12 + .07 * w); circle(1360, 470, 235, (.10, .11, .13), 1); clock(1360, 470, 235, 9.6 + .9 * eo(seg(t, S(4), Q(4, 'thirty'))), 1, GOLD, 7); text('10:30', 1360, 760, 130, WHITE, Q.u(t, 4, 'ten', .3), outline=11)
    else: bareroom(.35); chair(700); person(700, F, 580, 'sit', look='cleaner', to='write', u=.6 + .3 * w); desk(910, F, 480); books(1080, F - 152, 170, 3); notebook(890, F - 175, 200); stage_glow(930, F - 260, 360, GOLD, .5); cal_page(1400, 440, 300, 1, .03 * math.sin(t * 3), 'NIGHT', str(1 + int(40 * (t - Q(4, 'home')) % 99)))
def s5(t):      # fifty-two, with honors
    campus(dx=1500); w = abs(math.sin(t * 5)); g = Q.u(t, 5, 'honors', .3); [person(x, F, 480, 'stand', look=l, to='cheer', u=.4 + .4 * abs(math.sin(t * 5 + i)), mood=1, face=1 if x < 800 else -1) for i, (x, l) in enumerate(((180, 'student'), (400, 'student2'), (1770, 'girl')))]; stage_glow(820, F - 320, 460, GOLD, .7); person(780, F, 610, 'stand', look='grad', to='cheer', u=.35 + .2 * w, mood=1); diploma(1290, 430, 590 * (.7 + .3 * g), 1, .03 * math.sin(t * 3)); text('52', 1290, 745, 190, GOLD, Q.u(t, 5, 'fifty', .3), outline=14)
def s6(t):      # still mopping, one degree up
    hallway(); w = math.sin(t * 6); x = 480 + 60 * w; f = Q.u(t, 6, 'free', .3); person(x, F, 600, 'stand', look='grad', to='carry', u=.75, mood=1); mop(x + 190, F, 440, 1, -.12 + .08 * w); bucket(900, F, 180); stage_glow(1330, F - 250, 420, GOLD, .6); n = Q.u(t, 6, 'next', .4, .2); tome(1230, F, 330 * max(.05, n), n, 'NEXT|DEGREE', (.24, .32, .56))
    with at(1630, 420, max(.01, f) * (1 + .04 * math.sin(t * 6)), -.08): text('FREE', 1630, 420, 220, GOLD, f, outline=15)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): campus(dx=2500); stage_glow(420, F - 260, 360, GOLD, .6); person(420, F, 560, 'stand', look='grad', to='carry', u=.7, mood=1); mop(610, F, 420, 1, -.1)
