"""m247 The price of a chair - 16:9, The Real Price 18. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def stool(x, y=None): chair(x, y or F, 1)
def s0(t):      # sitting = two bills
    coffeebar(); g = eb(seg(t, .9, 1.25)); table(1010, F, 420, 230); espresso(1010, F - 230, 190, 1, t); person(640, F, 580, 'sit', look='woman', mood=-1 if g > .5 else 1, to='cheer', u=.25 * g + .12 * math.sin(t * 7)); chair(620, F) if False else None; saletag(1490, 470, 420, '€1', '€2', max(.01, g), .05 * math.sin(t * 5)); sparkles(t, 18, GOLD, .7)
def s1(t):      # standing, one euro
    coffeebar(); k, a = Q.pop(t, 1, 'one'); counter(960, F, 760); espresso(860, F - 256, 200, 1, t); person(400, F, 600, 'stand', look='man', to='carry', u=.7 + .15 * math.sin(t * 6), mood=1); person(1530, F, 600, 'stand', look='barista', face=-1, to='carry', u=.4 + .15 * math.sin(t * 5), mood=1); euro(1160, 390, 130 * max(.4, k), a, math.cos(t * 2) if False else 1); sparkles(t, 18, GOLD, .7)
def s2(t):      # to the table, twice
    coffeebar(); u = eio(Q.u(t, 2, 'table', .5, .3)); g = Q.u(t, 2, 'twice', .3, .1); table(1120, F, 420, 230); espresso(lerp(560, 1120, u), lerp(470, F - 230, u), 190, 1, t); person(lerp(420, 760, u), F, 600, 'walk' if 0 < u < 1 else 'stand', look='man', to='carry', u=.6 + .1 * math.sin(t * 6), mood=0); [euro(1480 + 190 * i, 420, 105, (1 if i == 0 else g)) for i in range(2)]; sparkles(t, 18, GOLD, .7)
def s3(t):      # same cup, same cup
    coffeebar(); counter(960, F, 1000); [espresso(x, F - 256, 280, 1, t + x) for x in (700, 1220)]; equal(960, 440, 110); person(250, F, 590, 'stand', look='barista', to='refuse', u=.45 + .3 * math.sin(t * 7), mood=0); person(1690, F, 580, 'stand', look='man', face=-1, to='think', u=.4 + .2 * math.sin(t * 5), mood=0); sparkles(t, 18, GOLD, .7)
def equal(x, y, w): [frect(x - w / 2, y + dy, w, w * .24, 6, GOLD, 1) for dy in (-w * .34, w * .10)] if not P.glow else None
def s4(t):      # the chair and the waiter
    coffeebar(); a_ = Q.u(t, 4, 'chair', .3, .1); b_ = Q.u(t, 4, 'waiter', .3, .1); bigchair(620, F, 420); saletag(880, 370, 260, '', '€', a_, .05 * math.sin(t * 5)) if a_ > 0 else None; person(1290, F, 610, 'stand', look='waitress', face=-1, to='carry', u=.85 + .08 * math.sin(t * 6), mood=1); tray(1130, 545 + 8 * math.sin(t * 6), t); saletag(1610, 370, 260, '', '€', b_, .05 * math.sin(t * 5 + 1)) if b_ > 0 else None; sparkles(t, 18, GOLD, .7)
def bigchair(x, y, h):
    if P.glow: return
    with on_(x, y, 0, h) as c: [path(c, [(dx, -.44), (dx * 1.12, 0)], (.52, .32, .18), 1, .055) for dx in (-.24, .24)]; path(c, [(-.24, -.44), (-.28, -1.0)], (.60, .38, .22), 1, .06); [path(c, [(-.27, yy), (-.04, yy + .02)], (.60, .38, .22), 1, .05) for yy in ()]; frectc(c, -.30, -.50, .60, .09, .03, (.82, .30, .28), 1); frectc(c, -.33, -1.02, .10, .50, .04, (.60, .38, .22), 1)
def tray(x, y, t): 
    if not P.glow: shape_e(x, y + 6, 130, 17, (.76, .80, .86), 1)
    espresso(x, y, 120, 1, t)
def s5(t):      # locals at the bar
    coffeebar(); counter(960, F, 900); [(person(x, F, 590, 'stand', look=l, face=f, to='carry', u=.75 + .22 * math.sin(t * 6 + i), mood=1), espresso(xc, F - 256, 130, 1, t + i)) for i, (x, l, f, xc) in enumerate(((270, 'man', 1, 640), (1660, 'nonna', -1, 1270)))]; person(960, F - 20, 1, 'stand') if False else None; espresso(960, F - 256, 130, 1, t); sipper(960, t); sparkles(t, 18, GOLD, .7)
def sipper(x, t): bubble('CIAO!', x, 340 + 8 * math.sin(t * 5), 330, 150, 1, tail=-1)
def s6(t):      # sip sip gone
    coffeebar(); g = Q.u(t, 6, 'gone', .5, .15); counter(860, F, 620); [espresso(720 + 220 * i, F - 256, 170, 1, t, i > 1) for i in range(2)]; person(lerp(1330, 1660, eio(g)), F, 600, 'walk' if g > 0 else 'stand', look='nonna', face=1 if g > 0 else -1, to='carry' if g <= 0 else None, u=.8 + .2 * math.sin(t * 9), mood=1); person(320, F, 600, 'stand', look='barista', to='cheer', u=.4 + .3 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def s7(t):      # you, chair or bar
    coffeebar(); g = Q.u(t, 7, 'euro', .3, .1); bigchair(480, F, 380); person(900, F, 610, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); counter(1500, F, 520); espresso(1400, F - 256, 180, 1, t); euro(1640, 400, 120 * max(.4, g), g); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): coffeebar(); counter(760, F, 420); espresso(720, F - 256, 230, 1, 0); person(290, F, 560, 'stand', look='man', to='carry', u=.7, mood=1)
