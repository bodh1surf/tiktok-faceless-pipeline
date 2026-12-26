"""m227 Wrong way - 16:9, It Really Happened 36. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def cor(x, t, to='point', m=0, h=590, face=1): person(x, F, h, 'stand', look='corrigan', to=to, u=.45 + .25 * math.sin(t * 6), mood=m, face=face)
def pl(x, y, w, t, f=1): oldplane(x, y + 10 * math.sin(t * 3), w, 1, t, f, .03 * math.sin(t * 2) * f)
def s0(t):      # past the wrong sign
    sea(); pl(lerp(420, 1080, seg(t, -.2, 2.6)), 440, 760, t); signpost(1600, F, 330, 'IRELAND'); sparkles(t, 18, GOLD, .7)
def s1(t):      # may I
    office(); g = Q.u(t, 1, 'ocean', .3, .2); cor(380, t, 'talk', 1); atl(1010, 480, 700, t, g); person(1660, F, 580, 'stand', look='boss', face=-1, to='think', u=.5 + .2 * math.sin(t * 5), mood=0); sparkles(t, 18, GOLD, .7)
def atl(x, y, w, t, g=1, way=1):
    """map: America on the left, Ireland on the right, dotted route."""
    if P.glow: return
    with on_(x, y, .01 * math.sin(t * 3)) as c:
        frect(-w / 2, -w * .32, w, w * .64, 8, (.24, .46, .66), 1); path(c, [(-w * .49, -w * .31), (-w * .20, -w * .31), (-w * .12, -w * .16), (-w * .24, -w * .02), (-w * .27, w * .14), (-w * .22, w * .31), (-w * .49, w * .31)], (.88, .80, .58), 1); path(c, [(w * .30, -w * .20), (w * .38, -w * .24), (w * .40, -w * .12), (w * .32, -w * .06), (w * .27, -w * .12)], (.42, .68, .40), 1); circle(-w * .23, -w * .03, 13, RED, 1); circle(w * .33, -w * .14, 13, RED, 1)
        if way > 0: [circle(lerp(-w * .23, w * .33, i / 11), lerp(-w * .03, -w * .14, i / 11) - w * .10 * math.sin(math.pi * i / 11), 8, WHITE, 1) for i in range(12) if i / 11 <= g]
        else: [circle(lerp(-w * .23, -w * .47, i / 6), lerp(-w * .03, w * .06, i / 6), 9, WHITE, 1) for i in range(7) if i / 6 <= g]
def s2(t):      # no
    airport(plane=False); g = Q.u(t, 2, 'no', .25, .1); w = Q.u(t, 2, 'safe', .3, .1); oldplane(1040, 580, 800, 1, 0, 1, .04 * math.sin(t * 9) * (1 if w > 0 else .3)); person(330, F, 580, 'stand', look='officer', to='refuse', u=.45 + .3 * math.sin(t * 7), mood=-1); stamp('NO', 1000, 310, 340, g); cor(1680, t, 'slump', -1, 580, -1); [(puff(1330 + 40 * i, 470 - 50 * i - 20 * math.sin(t * 3), 40 + 10 * i, (.40, .42, .46), .7 * w)) for i in range(3)] if w > 0 else None; sparkles(t, 18, GOLD, .7)
def s3(t):      # California then
    office(); g = Q.u(t, 3, 'california', .4, .2); cor(380, t, 'cheer', 1); atl(1080, 480, 860, t, g, -1); person(1720, F, 570, 'stand', look='boss', face=-1, to='cheer', u=.4 + .2 * math.sin(t * 6), mood=1); sparkles(t, 18, GOLD, .7)
def s4(t):      # wrong way
    sky(alt=.5); g = Q.u(t, 4, 'wrong', .3, .1); pl(lerp(520, 1000, seg(t, S(4), S(5))), 470, 780, t); [signpost(300, F, 330, 'WEST', 1, -1), arrow(1190, 680, 1540, 680, g, RED, 1, 28, 74)] if g > 0 else signpost(300, F, 330, 'WEST', 1, -1); person(1720, F, 520, 'stand', look='worker', face=-1, to='cheer', u=.5 + .3 * math.sin(t * 9), mood=-1); sparkles(t, 18, GOLD, .7)
def s5(t):      # Ireland
    farm(); k, a = Q.pop(t, 5, 'twenty-eight'); g = Q.u(t, 5, 'ireland', .3, .15); oldplane(1080, lerp(420, 598, eo(seg(t, S(5), Q(5, 'landed') + .2))), 640, 1, t); text('28 HRS', 480, 320, 190, GOLD, a * (1 - g), outline=14); signpost(1640, F, 340, 'IRELAND', g) if g > 0 else None; cor(460, t, 'cheer', 1) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s6(t):      # compass
    farm(); cor(430, t, 'refuse', 1); compass(1060, 490, 235, 1, t, 1); person(1640, F, 580, 'stand', look='police', face=-1, to='think', u=.5 + .2 * math.sin(t * 5), mood=-1); sparkles(t, 18, GOLD, .7)
def s7(t):      # parade
    street(); car2(1000, F, 760, (.80, .28, .26)); person(960, F - 215, 420, 'stand', look='corrigan', to='cheer', u=.6 + .3 * math.sin(t * 8), mood=1); [person(x, F, 540, 'stand', look=l, face=f, to='cheer', u=.5 + .35 * math.sin(t * 8 + x), mood=1) for x, l, f in ((230, 'woman', 1), (430, 'student', 1), (1560, 'dad', -1), (1750, 'girl', -1))]; confetti_(t)
def confetti_(t):
    if P.glow: return
    r = random.Random(9); [frect(r.uniform(60, 1860) + 30 * math.sin(t * 3 + i), 300 + (r.random() * 480 + t * 220) % 480, 16, 24, 2, (GOLD, RED, ACC, (.40, .66, .94), WHITE)[i % 5], .9) for i in range(46)]
def s8(t):      # never admitted
    hall(seats=False); g = Q.u(t, 8, 'thing', .3, .15); stage_glow(700, 480, 340, GOLD, .6); cor(700, t, 'refuse', 1, 600); compass(1220, 480, 190, 1, t, 1); smiley(1610, 480, 110 * max(.05, eb(g)), 1, g); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
def cover(F, T): sea(); oldplane(490, F - 330, 780, 1, 1); signpost(860, F, 280, 'IRELAND')
