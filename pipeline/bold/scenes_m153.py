"""m153 The vanilla boy - 16:9, The Real Price 5. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # the botanists and the boy
    d = Q.u(t, 0, 'twelve', .25, .1); plantation(xs=(140, 1790)); [person(x, F, 560, 'stand', look=l, face=1, to='think', u=.6 + .08 * math.sin(t * 5 + x), mood=-1) for x, l in ((400, 'engineer'), (640, 'planter'))]; stage_glow(1130, 540, 280, GOLD, .7 * max(.35, d)); orchid(1440, 400, 230, 1, .8 * d, .06 * math.sin(t * 3)); person(1130, F, 430, 'stand', look='edmond', to='point', u=.5 + .5 * d, mood=1)
def s1(t):      # twenty-two years, no pod
    plantation(xs=(960,), flowers=1); n = int(lerp(14, 22, seg(t, S(1) + .2, Q(1, 'years') + .1))); person(420 + 60 * math.sin(t * 1.5), F, 580, 'walk', look='planter', to='think', u=.6 + .08 * math.sin(t * 4), mood=-1); text(str(n), 1430, 340, 330, GOLD, 1, outline=18); text('YEARS', 1430, 550 + 6 * math.sin(t * 6), 160, WHITE, 1, outline=12); cross(960, 560, 150, Q.u(t, 1, 'single', .3, .1), RED, 1, 30) if t > Q(1, 'single') - .1 else None
def s2(t):      # the bees are an ocean away
    sea(land=0); g = Q.u(t, 2, 'mexico', .3, .1); [shape_e(x, F + 20, w, 110, (.24, .34, .20), 1) for x, w in ((330, 330), (1520, 330))]; signpost(330, F - 60, 340, 'MEXICO', max(.001, g)); [bee(300 + 190 * math.sin(t * 1.4 + i * 2), 330 + 60 * math.cos(t * 1.9 + i * 1.7) + 40 * i, 140, 1, t + i, 1 if math.cos(t * 1.4 + i * 2) > 0 else -1) for i in range(3)]; vine(1420, F - 70, 380, 1, t); person(1650, F - 60, 420, 'stand', look='edmond', face=-1, to='think', u=.6, mood=-1)
    arrow(720, 420, 1200, 420, .3 + .6 * abs(math.sin(t * 2)), WHITE, .7, 16, 46); cross(960, 420, 110, g, RED, g, 28) if g > 0 else None
def s3(t):      # stick, flap, thumb
    plantation(xs=(150, 1800)); l = Q.u(t, 3, 'lifted', .7, .1); p_ = Q.u(t, 3, 'pressed', .4, .1); u = eo(seg(t, Q(3, 'lifted') - .6, Q(3, 'lifted') - .1)); person(480, F, 460, 'stand', look='edmond', to='point' if u > 0 else 'think', u=.9 * u if u > 0 else .4 + .3 * math.sin(t * 6), mood=0); orchid(1180, 460, lerp(170, 280, u), 1, l, .07 * math.sin(t * 4))
    if u > 0: ln(870, 700, lerp(1000, 1165, l), lerp(640, 480, l), (.62, .42, .24), u, 20); ln(870, 700, lerp(1000, 1165, l), lerp(640, 480, l), (.80, .58, .36), u, 8)
    if p_ > 0: thumb(lerp(1700, 1270, p_), 585, 1.0); ring(1180, 560, 120, t, Q(3, 'pressed') + .25, .6, GOLD)
def thumb(x, y, a): c = P.c; c.save(); c.translate(x, y); c.rotate(.18); frect(0, -62, 520, 124, 62, (.52, .35, .25), a); frect(12, -34, 70, 60, 28, (.78, .60, .50), a); ln(150, -40, 150, 40, (.42, .27, .19), a, 7); c.restore()
def s4(t):      # two pods
    plantation(xs=()); k, a = Q.pop(t, 4, 'two'); stage_glow(1200, 500, 330, GOLD, .7 * a); vine(960, F, 420, 1, t, 1); pods(1200, 330, 370 * max(.01, k), 2, a, rot=.06 * math.sin(t * 4)); person(620, F, 440, 'stand', look='edmond', to='cheer', u=.6 + .25 * math.sin(t * 8), mood=1); person(1600, F, 580, 'stand', look='planter', face=-1, to='refuse', u=.45 + .1 * math.sin(t * 6), mood=1)
def s5(t):      # teaching the island
    plantation(xs=(180, 900, 1760), flowers=1); person(620, F, 440, 'stand', look='edmond', to='point', u=.8 + .1 * math.sin(t * 5), mood=1); [person(x, F, 560, 'stand', look='planthand', face=-1, to='think' if i % 2 else 'point', u=.6 + .1 * math.sin(t * 4 + i), mood=1) for i, x in enumerate((1180, 1420, 1630))]; person(360, F, 560, 'stand', look='planthand', to='think', u=.6, mood=1)
def s6(t):      # none to two hundred tons
    sea(land=0); u = eio(seg(t, Q(6, 'vanilla'), Q(6, 'tons') + .1)); steam(1420, F + 10, t); [crate(260 + 200 * (i % 3), F - 70 - 132 * (i // 3), 190, 1 if u * 6.01 > i else 0, 0, .66, '') for i in range(6)]; person(900, F, 520, 'stand', look='planthand', to='carry', u=.6 + .1 * math.sin(t * 5), mood=1); text(f'{int(200 * u)} TONS', 1390, 290, 210, GOLD, 1, outline=15)
def steam(x, y, t):
    if P.glow: return
    y += 7 * math.sin(t * 2); poly([(x - 330, y - 130), (x + 340, y - 130), (x + 270, y), (x - 270, y)], (.52, .22, .20), 1, 0, (.52, .22, .20)); frect(x - 180, y - 220, 330, 92, 6, (.90, .88, .80), 1); frect(x - 50, y - 330, 66, 112, 4, (.16, .16, .20), 1); [puff(x - 20 - 90 * q, y - 340 - 70 * q, 40 + 50 * q, (.8, .8, .82), .5 * (1 - q)) for q in ((t * .5 + i / 5) % 1 for i in range(5))]
def s7(t):      # nobody answered
    plantation(xs=(1780,)); g = Q.u(t, 7, 'nobody', .3, .1); u = seg(t, S(7), Q(7, 'nobody') - .1); px = lerp(330, 840, u); person(px, F, 580, 'walk' if u < 1 else 'stand', look='planthand', to='refuse' if g > 0 else 'carry', u=.5 + .15 * math.sin(t * 6) if g > 0 else .7, mood=-1 if g > 0 else 1); mailbox(1200, F, 380, 1, 1); letter(px + 220, 470, 230, 1 - g, -.06 + .05 * math.sin(t * 6), 'PLEASE'); text('?', 1560, 380 + 14 * math.sin(t * 5), 300 * max(.01, g), GOLD, g, outline=16)
def s8(t):      # still by hand
    plantation(xs=(470, 930, 1390, 1850)); [person(x, F, 550, 'stand', look=l, to='point', u=.72 + .16 * math.sin(t * 5 + i * 1.6), mood=1) for i, (x, l) in enumerate(((250, 'planthand'), (710, 'villager'), (1170, 'woman'), (1630, 'planthand')))]
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
def cover(F, T): plantation(xs=(120,)); stage_glow(420, F - 220, 260, GOLD, .5); person(420, F, 440, 'stand', look='edmond', to='point', u=.95, mood=1); orchid(760, F - 330, 190, 1, .7)
