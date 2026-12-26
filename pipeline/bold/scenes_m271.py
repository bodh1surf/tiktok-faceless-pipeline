"""m271 One price - 16:9, The Real Price 21. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def shelf(t, tags=1.0, same=0.0, x0=820, n=4):      # goods on two shelves, each with a tag
    P0 = ('$3', '$7', '$2', '$9', '$4', '$6', '$1', '$8')
    if not P.glow: [frect(x0 - 110, y, 240 * n - 20, 18, 3, (.66, .48, .30), 1) for y in (520, 740)]
    for i in range(2 * n):
        x, y = x0 + 240 * (i % n), 520 + 220 * (i // n); (lambda k: (cupdown(x, y, 90, 1, (.36, .62, .82)) if k == 0 else basket(x, y, 130, 1) if k == 1 else kettle(x, y, 130, 1, t) if k == 2 else books(x, y, 130, 3)))(i % 4)
def s0(t):      # tag gun, tags fly
    mall(); g = eb(seg(t, 1.2, 1.5)); person(420, F, 590, 'stand', look='yano', to='refuse', u=.45 + .3 * math.sin(t * 8), mood=-1); pricegun(640, 470, 230, 1, .1 * math.sin(t * 9)); [saletag(960 + 270 * (i % 3), 400 + 230 * (i // 3) + 8 * math.sin(t * 5 + i), 230, '', ('3', '7', '2', '9', '4', '6')[i] if g <= .5 else '1', 1, .08 * math.sin(t * 6 + i)) for i in range(6)]; sparkles(t, 18, GOLD, .7)
def s1(t):      # truck and wife
    street(); pickup(1130, F, 760, 1, 1, (.30, .48, .66)); [crate(850 + 150 * i, F - 200, 130, 1, 0, .8, '') for i in range(2)]; basket(1000, F - 270, 0.1, .001) if False else None; person(330, F, 580, 'stand', look='yano', to='cheer', u=.4 + .3 * math.sin(t * 7), mood=1); person(570, F, 560, 'stand', look='yanowife', to='cheer', u=.45 + .3 * math.sin(t * 7 + 1), mood=1); sparkles(t, 18, GOLD, .7)
def s2(t):      # every item its own price
    mall(); g = Q.u(t, 2, 'price', .3, .1); goods(t); n = int(1 + 3.99 * seg(t, S(2), Q(2, 'price') + .2)); [saletag(790 + 290 * i, 380, 210, '', ('3', '7', '2', '9')[i], 1, .06 * math.sin(t * 5 + i)) for i in range(n)]; person(360, F, 580, 'stand', look='yano', to='point', u=.5 + .3 * math.sin(t * 9), mood=-1); sparkles(t, 18, GOLD, .7)
def goods(t):
    table(1225, F, 1130, 200); kettle(790, F - 200, 190, 1, t); basket(1080, F - 200, 190, 1); mug(1370, F - 200, 150, 1, (.36, .62, .82), t); books(1660, F - 200, 190, 3)
def s3(t):      # forever, buried in tags
    mall(); [saletag(700 + 175 * (i % 6) + 40 * (i // 6), F - 60 - 105 * (i // 6), 215, '', str(1 + i * 7 % 9), 1, .5 * math.sin(i * 2.7)) for i in range(15)]; person(330, F, 580, 'stand', look='yano', to='slump', u=.5 + .2 * math.sin(t * 5), mood=-1); clock(1650, 390, 110, t, 1, WHITE, 9); sparkles(t, 18, GOLD, .7)
def s4(t):      # 100 yen on everything
    mall(); k, a = Q.pop(t, 4, 'hundred'); goods(t); coin2(1220, 390, 160 * max(.4, k), a, 1, '100'); person(360, F, 580, 'stand', look='yano', to='cheer', u=.4 + .4 * a + .1 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def s5(t):      # fun
    mall(); [(person(x, F, 570, 'stand', look=l, face=f, to='carry', u=.75 + .15 * math.sin(t * 8 + x), mood=1)) for x, l, f in ((330, 'woman', 1), (960, 'schoolgirl', 1), (1620, 'nonna', -1))]; basket(520, 610 + 9 * math.sin(t * 8), 200, 1); basket(1150, 610 + 9 * math.sin(t * 8 + 1), 200, 1); basket(1430, 610 + 9 * math.sin(t * 8 + 2), 200, 1); g = Q.u(t, 5, 'fun', .3, .1); smiley(1290, 380, 80, 1, g) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s6(t):      # thousands of shops
    street(); k, a = Q.pop(t, 6, 'thousands'); n = 1 + int(11.9 * eo(seg(t, S(6), S(6) + 1.6))); [stall(690 + 200 * (i % 6), F - 210 * (i // 6), 180) for i in range(n)]; person(330, F, 590, 'stand', look='yano', to='cheer', u=.45 + .35 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def stall(x, y, w):
    if P.glow: return
    frect(x - w / 2, y - w * .95, w, w * .95, 4, (.94, .90, .92), 1); frect(x - w / 2, y - w * .95, w, w * .34, 4, (.88, .28, .50), 1); text('100', x, y - w * .775, w * .30, WHITE, 1); frect(x - w * .38, y - w * .52, w * .40, w * .52, 2, (.50, .34, .40), 1); frect(x + w * .10, y - w * .50, w * .30, w * .26, 2, (1, .86, .52), 1)
def s7(t):      # you with too many choices
    bedroom(bed_x=-900); g = Q.u(t, 7, 'one', .3, .1); person(470, F, 610, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); [tshirt(890 + 250 * i, 690, 260, 1 if i == 1 or g <= 0 else 1 - .75 * g, ((.86, .36, .34), (.30, .56, .84), (.92, .74, .30), (.42, .68, .46))[i]) for i in range(4)]; stage_glow(1140, 560, 190, GOLD, .8 * g); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): mall(); person(230, F, 550, 'stand', look='yano', to='cheer', u=.6, mood=1); coin2(680, F - 330, 200, 1, 1, '100'); basket(680, F, 220, 1)
