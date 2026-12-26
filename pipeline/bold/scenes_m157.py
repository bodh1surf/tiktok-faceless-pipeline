"""m157 The 21 mile commute - 16:9, It Really Happened 17. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def night(t, x=700, look='james', h=580): person(x, F, h, 'walk', look=look, mood=0)
def moon(x=1560, y=260): circle(x, y, 60, (.94, .93, .84), 1); circle(x + 24, y - 14, 50, (.05, .06, .09), 1)
def s0(t):      # 21 miles, on foot
    street(); u = eo(seg(t, 0, .6)); text('21', 1290, 340, 300, GOLD, .35 + .65 * u, outline=20); text('MILES', 1290, 590, 150, WHITE, .35 + .65 * u, outline=12); person(420 + 130 * t, F, 600, 'walk', look='james', mood=0); car2(1900 - 420 * t, F + 120, 330, face=-1, roll=-t * 5)
def s1(t):      # the car dies, the bus stops short
    street(); b = Q.u(t, 1, 'bus', .5, .3); d = Q.u(t, 1, 'died', .3, .1); car2(560 + (5 * math.sin(t * 40) if d < 1 else 0), F + 20, 600, (.44, .48, .52)); [puff(790 + 40 * math.sin(t + i), 470 - 200 * q, 50 + 70 * q, (.62, .64, .68), (.3 + .4 * d) * (1 - q)) for i, q in ((i, (t * .6 + i / 6) % 1) for i in range(6))] if not P.glow else None; bus(lerp(2300, 1440, b), F + 20, 620, 1, 0, -t * 3 * (1 - b), -1, '', (.30, .56, .76)) if b > 0 else None; person(1010 if b <= 0 else 1000, F, 560, 'stand', look='james', face=-1 if b <= 0 else 1, to='refuse' if d > 0 and b <= 0 else None, u=.4, mood=-1)
def s2(t):      # eight in the morning to two in the afternoon
    street(); u = seg(t, Q(2, 'eight'), Q(2, 'two')); h_ = 8 + 6 * u; dial(1290, 440, 240, h_); person(560, F, 590, 'walk', look='james', mood=0)
def dial(x, y, r, h):
    if P.glow: return
    circle(x, y, r * 1.06, (.60, .62, .68), 1); circle(x, y, r, (.95, .94, .90), 1); [ln(x + r * .82 * math.sin(i * math.tau / 12), y - r * .82 * math.cos(i * math.tau / 12), x + r * .93 * math.sin(i * math.tau / 12), y - r * .93 * math.cos(i * math.tau / 12), (.16, .16, .20), 1, 11) for i in range(12)]
    for L, v, w in ((.50, h / 12, 20), (.74, h % 1, 12)): ln(x, y, x + r * L * math.sin(v * math.tau), y - r * L * math.cos(v * math.tau), (.16, .16, .20), 1, w)
    circle(x, y, r * .07, RED, 1)
def s3(t):      # ten at night to four in the morning
    street(); moon(1660, 270); u = seg(t, Q(3, 'ten'), Q(3, 'four')); dial(1230, 470, 230, 10 + 6 * u); person(520, F, 590, 'walk', look='james', mood=-1)
def s4(t):      # ten years, never a day off
    street(); n = int(lerp(3, 10, seg(t, S(4) + .1, Q(4, 'ten') + .15))); g = Q.u(t, 4, 'never', .3, .1); person(520, F, 590, 'walk', look='james', mood=0); cal_stack(1020, 540, 290, 5, 1, 'YEARS', str(n)); text('0 MISSED', 1530, 480, 150 * max(.01, g), ACC, g, outline=13)
def s5(t):      # the standard
    factory(); stage_glow(1130, 480, 330, GOLD, .7 * Q.u(t, 5, 'standard', .3, .1)); person(1130, F, 590, 'stand', look='james', mood=1); person(680, F, 590, 'stand', look='boss', to='point', u=.8 + .1 * math.sin(t * 5), mood=1); medal(1420, 420, 210 * max(.01, Q.u(t, 5, 'standard', .3, .1)), Q.u(t, 5, 'standard', .3, .1), '1')
def s6(t):      # the fundraiser
    bedroom(bed_x=-900); g = eio(seg(t, Q(6, 'strangers'), Q(6, 'dollars') + .1)); person(420, F, 560, 'stand', look='student', to='carry', u=.6 + .1 * math.sin(t * 9), mood=1); desk(600, F, 400, laptop=True); [note(lerp(1800, 960, q), 640 + 50 * math.sin(i * 2 + t), 150, min(1, 5 * q * (1 - q)) * (g > 0), .4 * math.sin(t * 3 + i), '20') for i, q in ((i, (t * .7 + i / 9) % 1) for i in range(9))]
    text(f'${int(lerp(210, 300, g))},000', 1330, 440, 250, GOLD, seg(t, Q(6, 'strangers') - .1, Q(6, 'strangers') + .1), outline=16)
def s7(t):      # the new car
    lot(store=False); k = eo(seg(t, S(7) + .1, S(7) + .8)); stage_glow(1230, 600, 380, GOLD, .5); car2(lerp(2300, 1270, k), F + 20, 760, (.82, .24, .24), 1, -1, -6 * (1 - k)); person(640, F, 590, 'stand', look='james', to='cheer', u=.55 + .25 * math.sin(t * 7), mood=1); person(290, F, 580, 'stand', look='boss', to='carry', u=.8, mood=1); key(465, 400, 150, 1, .2 * math.sin(t * 5)); sparkles(t, 18, GOLD, .7)
def s8(t):      # Monday
    bedroom(); lie(820, F - 125, 560, 'you'); m = Q.u(t, 8, 'monday', .3, .1); cal_page(1560, 520, 330 * max(.05, m), m, .04 * math.sin(t * 14) * m, 'MONDAY', '7 AM') if m > 0 else dial(1560, 480, 170, 7 + .1 * t)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
def cover(F, T): street(); person(330, F, 560, 'walk', look='james', mood=0); signpost(760, F, 380, '21 MILES')
