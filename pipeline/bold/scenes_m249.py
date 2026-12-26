"""m249 Bottles by the bin - 16:9, The Real Price 19. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # a bottle placed beside the bin like money
    street(); streetbin(960, F, 470); [bottle(1140 + 110 * i, F, 300, 1, 0, plastic=(i != 1)) for i in range(3)]; u = eo(seg(t, .2, .9)); person(560, F, 600, 'stand', look='woman', to='carry', u=.7 + .12 * math.sin(t * 6), mood=1); bottle(745, lerp(500, 540, u), 210, 1, .08 * math.sin(t * 5)); [circle(1140 + 110 * i, 420 + 10 * math.sin(t * 5 + i), 38, GOLD, 1) if not P.glow else None for i in range(3)]; person(1650, F, 580, 'walk', look='poor', face=-1, mood=1) if t > 1.2 else person(1650, F, 580, 'stand', look='poor', face=-1, mood=0); sparkles(t, 18, GOLD, .7)
def s1(t):      # 25 cents
    livingroom(); k, a = Q.pop(t, 1, 'twenty-five'); bottle(760, F, 520, 1, .02 * math.sin(t * 5)); cent(1220, 480, 190 * max(.4, k), a); person(360, F, 590, 'stand', look='man', to='point', u=.5 + .25 * math.sin(t * 6), mood=1); sparkles(t, 18, GOLD, .7)
def cent(x, y, r, a):
    if a <= .01 or P.glow: return
    circle(x, y, r, (.78, .56, .18), a); circle(x, y, r * .87, (.96, .76, .32), a); text('25c', x, y, r * .82, (.46, .30, .08), a)
def s2(t):      # the machine pays you
    shop('SHOP') if False else mall(); g = Q.u(t, 2, 'pays', .3, .1); u = eio(seg(t, Q(2, 'back'), Q(2, 'machine'))); bottlemachine(1180, F, 560, 1, t, g); bottle(lerp(760, 1180, u), lerp(620, 500, u), 200 * (1 - .75 * u), 1 - .9 * (u > .97), 1.4 * u); person(520, F, 600, 'stand', look='woman', to='carry' if g <= 0 else 'cheer', u=.8 + .12 * math.sin(t * 7) if g <= 0 else .45 + .3 * math.sin(t * 8), mood=1); cent(1590, 480, 130 * max(.4, g), g) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s3(t):      # the bin stays empty, bottle refused
    park(); g = Q.u(t, 3, 'nobody', .3, .1); streetbin(1180, F, 480); bottle(880, 560 + 16 * math.sin(t * 6), 230, 1, .5 + .1 * math.sin(t * 6)); person(620, F, 600, 'stand', look='friend', to='refuse', u=.5 + .3 * math.sin(t * 7), mood=0); cross(1180, 560, 170, g, RED, 1, 34) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s4(t):      # 96 of a hundred
    mall(); k, a = Q.pop(t, 4, 'ninety-six'); n = int(20 * eo(seg(t, S(4), Q(4, 'percent')))); [bottle(840 + 74 * (i % 10), F - 190 * (i // 10), 176, 1 if i < max(1, n) else .001, 0, plastic=i % 3 != 1) for i in range(20)]; text('96%', 1170, 300 if False else 330, 220 * max(.4, k), GOLD, a, outline=18); person(420, F, 600, 'stand', look='worker', to='cheer', u=.4 + .3 * math.sin(t * 7), mood=1); sparkles(t, 18, GOLD, .7)
def s5(t):      # set it beside
    street(); g = eio(Q.u(t, 5, 'beside', .4, .3)); streetbin(1220, F, 480); bottle(lerp(760, 980, g), lerp(560, F, g), 270, 1, .1 * (1 - g)); person(540, F, 600, 'stand', look='man', to='carry' if g < .5 else 'point', u=.75 + .12 * math.sin(t * 7), mood=1); stage_glow(980, F - 130, 200, GOLD, .6 * g); sparkles(t, 18, GOLD, .7)
def s6(t):      # someone picks it up
    street(); u = eo(Q.u(t, 6, 'needs', .5, .3)); streetbin(1240, F, 480); person(820, F, 600, 'stand', look='poor', to='carry', u=.35 + .5 * u + .08 * math.sin(t * 7), mood=1); bottle(1005, lerp(F, 610, u), 220, 1, 0); bottle(1430, F, 270, 1, 0, plastic=False); totebag(520, F - 130, 260, 1, t); cent(1620, 420, 110, u) if u > 0 else None; sparkles(t, 18, GOLD, .7)
def s7(t):      # you with a box of stuff
    livingroom(); g = Q.u(t, 7, 'could', .3, .1); person(560, F, 610, 'stand', kind='you', to='think', u=.45 + .2 * math.sin(t * 4)); tshirt(960, 480, 230, 1); books(1290, F, 260, 4); mug(1290, F - 130 if False else 560, 130, 1, t=t) if False else None; bottle(1560, F, 330); text('?', 1690, 380, 260 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): street(); streetbin(470, F, 470); [bottle(660 + 120 * i, F, 320, 1, 0, plastic=(i != 1)) for i in range(3)]; person(200, F, 560, 'stand', look='woman', to='point', u=.6, mood=1)
