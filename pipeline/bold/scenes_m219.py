"""m219 The pea shooter - 16:9, It Really Happened 32. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def shoot(x, t, h=590, tx=None, ty=440, per=1.0):      # Mary blowing peas up at a window
    r = math.atan2(ty - (F - h * .80), tx - x - 70) if tx else -.35; person(x, F, h, 'stand', look='marysmith', to='carry', u=.95 + .05 * math.sin(t * 9), mood=0); peatube(x + 52, F - h * .84, 330, 1, r)
    if tx: q = (t / per) % 1; x0, y0 = x + 52 + 330 * math.cos(r), F - h * .84 + 330 * math.sin(r); pea(lerp(x0, tx, min(1, q * 1.6)), lerp(y0, ty, min(1, q * 1.6)), 17, 1 if q < .64 else 0); [ln(tx + 26 * math.cos(k), ty + 26 * math.sin(k), tx + 60 * math.cos(k), ty + 60 * math.sin(k), WHITE, max(0, 1 - abs(q - .72) * 7), 7) for k in (0.4, 1.5, 2.6, 3.7, 4.8, 5.9)] if q > .58 else None
def s0(t): terrace(1, 4 if t > 1.0 else None); shoot(560, t, 590, 1440, 440, .9); sparkles(t, 18, GOLD, .7)
def s1(t):      # clocks a luxury
    terrace(1); g = Q.u(t, 1, 'luxury', .3, .1); person(420, F, 580, 'stand', look='worker', to='slump' if g > 0 else 'point', u=.4 + .25 * math.sin(t * 6), mood=-1); alarmclock(1010, 520, 170, 1, t, 1); saletag(1520, 480, 400, '', '$$$', g, .05 * math.sin(t * 4)); sparkles(t, 18, GOLD, .7)
def s2(t):      # pay Mary
    terrace(1, 2); g = Q.u(t, 2, 'paid', .3, .1); q = eio(g); person(460, F, 580, 'stand', look='worker', to='carry', u=.7 + .1 * math.sin(t * 6), mood=1); person(1380, F, 580, 'stand', look='marysmith', face=-1, to='carry', u=.6 + .15 * math.sin(t * 6), mood=1); [circle(lerp(640, 1210, max(0, min(1, q * 1.4 - .1 * i))), 520 - 130 * math.sin(math.pi * max(0, min(1, q * 1.4 - .1 * i))), 34, GOLD, 1) if not P.glow else None for i in range(4)]; zz = Q.u(t, 2, 'wake', .3, .1); text('Z Z Z', 850, 300, 130, WHITE, 1 - zz, outline=10) if zz < 1 else None; sparkles(t, 18, GOLD, .7)
def s3(t):      # three in the morning
    terrace(1); k, a = Q.pop(t, 3, 'three'); person(620, F, 590, 'stand', look='marysmith', to='carry', u=.7 + .12 * math.sin(t * 6), mood=0); peatube(560, 640, 420, 1, -.42 + .04 * math.sin(t * 5)); peabowl(1030, F, 260, Q.u(t, 3, 'peas', .3, .2)); clock(1480, 480, 170, 3, 1, WHITE, 1) if a > 0 else circle(1480, 420, 90, (.94, .92, .80), 1) if not P.glow else None; sparkles(t, 18, GOLD, .7)
def s4(t):      # hits the glass
    g = Q.u(t, 4, 'window', .25, .15); bedroom(bed_x=-900); bigwin(1160, 480, 560, t, g); u = min(1, (t - S(4)) * 1.1 % 1 * 1.5); pea(lerp(1560, 1160, u), lerp(700, 480, u), 30); person(420, F, 580, 'stand', look='bedman', to='cheer', u=.45 + .35 * abs(math.sin(t * 9)), mood=-1); sparkles(t, 18, GOLD, .7)
def bigwin(x, y, w, t, g):
    if P.glow: return
    frect(x - w / 2, y - w * .44, w, w * .88, 6, (.74, .68, .58), 1); frect(x - w * .46, y - w * .40, w * .92, w * .80, 2, (.14, .20, .38), 1); circle(x + w * .28, y - w * .22, 40, (.96, .94, .82), 1); ln(x, y - w * .4, x, y + w * .4, (.74, .68, .58), 1, 16); ln(x - w * .46, y, x + w * .46, y, (.74, .68, .58), 1, 16); q = (t * 1.1) % 1; [ln(x + (40 + 60 * q) * math.cos(k), y + (40 + 60 * q) * math.sin(k), x + (80 + 110 * q) * math.cos(k), y + (80 + 110 * q) * math.sin(k), WHITE, (1 - q) * g, 10) for k in (.3, 1.35, 2.4, 3.4, 4.5, 5.5)]
def s5(t):      # the rival
    terrace(1, 4 if Q.u(t, 5, 'rod', .2, 0) > 0 else None); person(620, F, 590, 'stand', look='grandad', to='carry', u=.85 + .1 * math.sin(t * 8), mood=1); rod(690, 520, 700, -170, 440 + 24 * math.sin(t * 9), 1, t, 0); person(1760, F, 570, 'stand', look='marysmith', face=-1, to='refuse', u=.45 + .25 * math.sin(t * 6), mood=-1); sparkles(t, 18, GOLD, .7)
def s6(t):      # into the seventies
    street(); k, a = Q.pop(t, 6, 'seventies'); car2(1330, F, 560, (.86, .56, .22)); shoot(430, t, 580, 900, 330, 1.1) if a <= 0 else person(430, F, 580, 'stand', look='marysmith', to='cheer', u=.45 + .3 * math.sin(t * 7), mood=1); text("1970s", 1000, 400, 300 * max(.4, k), GOLD, a, outline=18); sparkles(t, 18, GOLD, .7)
def s7(t):      # you
    bedroom(bed_x=-900); g = Q.u(t, 7, 'you', .3, .1); person(430, F, 600, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); [alarmclock(860 + 300 * i, 540, 105, seg(t, S(7) + .35 * i, S(7) + .35 * i + .15), t + i, 1) for i in range(3)]; text('?', 1740, 470, 330 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): terrace(1, 2); person(270, F, 560, 'stand', look='marysmith', to='carry', u=.95); peatube(322, F - 470, 330, 1, .06); pea(740, F - 344, 20)
