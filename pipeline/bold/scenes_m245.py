"""m245 The ten-minute haircut - 16:9, The Real Price 17. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def cut(x, t, m=0, look='man', h=560):      # customer in the chair, cape on
    barberchair(x, F, 400); 
    if not P.glow: path(P.c, [(x - 90, F - 390), (x + 40, F - 390), (x + 150, F - 130), (x - 120, F - 130)], (.92, .94, .97), 1)
    bust(x - 20, F - 450, 62, look, m)
def bust(x, y, r, look, m): person(x, y + r * 6.4, r * 7.6, 'stand', look=look, mood=m, bob=False) if False else bighead(x, y, r, 1, None, 1, (.93, .92, .89), m) ; hairtop(x, y, r)
def hairtop(x, y, r):
    if not P.glow: c = P.c; c.new_path(); c.arc(x, y, r * 1.06, math.radians(150), math.radians(322)); c.curve_to(x + r * .3, y - r * .3, x - r * .3, y - r * .25, x - r * .91, y + r * .52); c.close_path(); rgba((.30, .20, .14), 1); c.fill()
def timer(x, y, r, t, s, frac):
    if P.glow: return
    circle(x, y, r, (.16, .19, .25), 1); c = P.c; c.new_path(); c.arc(x, y, r * .86, -math.pi / 2, -math.pi / 2 + 2 * math.pi * max(.001, frac)); rgba(GOLD, 1); c.set_line_width(r * .16); c.stroke(); text(s, x, y, r * .72, WHITE, 1)
def s0(t):      # ten-minute timer running
    barbershop(); cut(760, t); u = max(0, 1 - t / 4.5); person(1080, F, 590, 'stand', look='barber', face=-1, to='carry', u=.95, mood=0); scissors(945, 390 + 8 * math.sin(t * 14), 170, 1, 3.3, .5 + .5 * math.sin(t * 14)); timer(1500, 470, 200, t, f'{int(10 * u)}:{int((600 * u) % 60):02d}', u); sparkles(t, 18, GOLD, .7)
def s1(t):      # price against price
    barbershop(); g = Q.u(t, 1, 'three', .3, .1); saletag(620, 470, 440, '', '1,000', 1, .04 * math.sin(t * 4)); saletag(1240, 470, 440, '', '3,000', g, .04 * math.sin(t * 4 + 1)) if g > 0 else None; person(280, F, 580, 'stand', look='man', to='cheer', u=.4 + .25 * math.sin(t * 7), mood=1); person(1650, F, 580, 'stand', look='barber', face=-1, to='refuse' if g > 0 else 'stand', u=.45 + .2 * math.sin(t * 6), mood=0); sparkles(t, 18, GOLD, .7)
def s2(t):      # three things crossed out
    barbershop(); a_, b_, c_ = (Q.u(t, 2, w, .22, .05) for w in ('shampoo', 'shave', 'talk')); shampoo(600, 480, 300); razor(1000, 480, 260); bubble('HI!', 1440, 420, 330, 210, 1, tail=1); [cross(x, 480, 150, k, RED, 1, 34) for x, k in ((600, a_), (1000, b_), (1440, c_)) if k > 0]; person(270, F, 580, 'stand', look='barber', to='refuse', u=.45 + .3 * math.sin(t * 8), mood=0); person(1720, F, 570, 'stand', look='man', face=-1, to='slump', u=.1 + .1 * math.sin(t * 5), mood=0); sparkles(t, 18, GOLD, .7)
def shampoo(x, y, h):
    if P.glow: return
    with on_(x, y, 0, h) as c: frectc(c, -.22, -.24, .44, .74, .07, (.36, .66, .86), 1); frectc(c, -.10, -.38, .20, .16, .02, (.94, .95, .97), 1); path(c, [(0, -.42), (0, -.50), (-.22, -.50)], (.94, .95, .97), 1, .06); shape_e(0, .12, .14, .14, (.94, .96, .98), 1); [shape_e(dx, dy, r, r, (.94, .97, 1), .9) for dx, dy, r in ((.34, -.2, .06), (.42, -.02, .04), (-.34, -.1, .05))]
def razor(x, y, h):
    if P.glow: return
    with on_(x, y, .25, h) as c: path(c, [(0, .5), (0, -.22)], (.84, .30, .28), 1, .13); frectc(c, -.26, -.42, .52, .20, .03, (.84, .88, .93), 1); frectc(c, -.22, -.38, .44, .05, 0, (.36, .40, .48), 1)
def s3(t):      # loose hair everywhere
    barbershop(); person(560, F, 600, 'stand', look='man', to='refuse', u=.45 + .3 * math.sin(t * 9), mood=-1); [path(P.c, [(560 + 190 * math.sin(i * 1.7), F - 540 + (t * 200 + i * 61) % 500), (560 + 190 * math.sin(i * 1.7) + 16, F - 515 + (t * 200 + i * 61) % 500)], (.50, .34, .22), 1, 9) for i in range(16)] if not P.glow else None; g = Q.u(t, 3, 'wash', .25, .1); sink(1270, F, 420, 1, 0); cross(1270, 560, 170, g, RED, 1, 34) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s4(t):      # vacuum
    barbershop(); cut(760, t, 1); g = Q.u(t, 4, 'sucks', .3, .2); airwasher(745, lerp(230, 290, g), 210, 1, t * 1.6); person(1200, F, 590, 'stand', look='barber', face=-1, to='carry', u=.9 + .06 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def s5(t):      # left alone, headphones
    barbershop(); g = Q.u(t, 5, 'alone', .3, .15); _, _, hd = person(960, F, 610, 'stand', look='man', to='think', u=.15 + .12 * math.sin(t * 4), mood=1); headphones(hd[0], hd[1] + 6, 170); stage_glow(960, 470, 300, GOLD, .5); [bubble(s, x, y, 250, 140, 1 - .75 * g, tail=q) for s, x, y, q in (('HI!', 420, 370, 1), ('SO...', 1500, 370, -1), ('BUSY?', 1530, 590, -1))]; [note9(960 + s_ * 210, 480 + 20 * math.sin(t * 6 + s_), 80) for s_ in (-1, 1)]; sparkles(t, 18, GOLD, .7)
def note9(x, y, w):
    if P.glow: return
    circle(x - w * .2, y + w * .4, w * .24, GOLD, 1); ln(x, y + w * .4, x, y - w * .5, GOLD, 1, 11); ln(x, y - w * .5, x + w * .4, y - w * .3, GOLD, 1, 16)
def s6(t):      # hundreds of shops
    street(); k, a = Q.pop(t, 6, 'hundred'); n = int(8 * eo(Q.u(t, 6, 'more', 1.2, .2))) ; [kiosk(500 + 240 * i, F, 210) for i in range(min(6, 1 + n))]; text('400+', 1100, 390, 260 * max(.4, k), GOLD, a, outline=18); person(260, F, 580, 'stand', look='barber', to='cheer', u=.45 + .3 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def kiosk(x, y, w):
    if P.glow: return
    frect(x - w / 2, y - w * 1.1, w, w * 1.1, 4, (.88, .90, .93), 1); frect(x - w / 2, y - w * 1.1, w, w * .28, 4, (.18, .36, .62), 1); frect(x - w * .38, y - w * .74, w * .76, w * .50, 2, (.40, .56, .70), 1); scissors(x - w * .1, y - w * .50, w * .5, 1, 0, .8)
def s7(t):      # you in the chair, quiet barber
    barbershop(); g = Q.u(t, 7, 'talk', .3, .1); person(600, F, 600, 'stand', kind='you', to='think', u=.45 + .2 * math.sin(t * 4)); person(1150, F, 600, 'stand', look='barber', face=-1, to='carry', u=.8 + .1 * math.sin(t * 8), mood=0); scissors(1010, 440, 170, 1, 3.3, .5 + .5 * math.sin(t * 14)); bubble('...', 1500, 370, 330, 200, max(.4, g), tail=-1); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): barbershop(); barberchair(420, F, 400); path(P.c, [(330, F - 390), (460, F - 390), (570, F - 130), (300, F - 130)], (.92, .94, .97), 1) if not P.glow else None; bust(400, F - 450, 62, 'man', 0); person(790, F, 560, 'stand', look='barber', face=-1, to='carry', u=.95); scissors(650, F - 380, 200, 1, 3.3, .9)
