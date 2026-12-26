"""m223 The missing word - 16:9, It Really Happened 34. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # one word falls out of the book
    office(); u = seg(t, .55, 1.3); bible(1130, 480, 860, 1, ('THOU SHALT', 'NOT'), 1 if u > 0 else -1); person(380, F, 600, 'stand', look='printer', to='slump' if u > .5 else 'point', u=.45 + .25 * math.sin(t * 7), mood=-1 if u > .5 else 1); text('NOT', 1130 + 211 + 60 * u, lerp(585, 720, u * u), 110, RED, 1 if u > 0 else 0, outline=8) if u > 0 else None; sparkles(t, 18, GOLD, .7)
def s1(t):      # the king's printer
    hall(seats=False); g = Q.u(t, 1, "king's", .3, .1); press(1150, F, 520, 1, t); person(620, F, 590, 'stand', look='printer', to='push', u=.35 + .25 * math.sin(t * 3), mood=1); crown_(1150, 235 + 6 * math.sin(t * 4), 170 * max(.05, eb(g)), g); person(1650, F, 580, 'stand', look='kingsguard', face=-1, mood=0); sparkles(t, 18, GOLD, .7)
def crown_(x, y, w, a):
    if P.glow or a <= .02: return
    path(P.c, [(x - w / 2, y + w * .3), (x - w / 2, y - w * .2), (x - w * .22, y + w * .05), (x, y - w * .34), (x + w * .22, y + w * .05), (x + w / 2, y - w * .2), (x + w / 2, y + w * .3)], GOLD, a); [circle(x + dx * w, y - dy * w, w * .06, RED, a) for dx, dy in ((-.5, .22), (0, .37), (.5, .22))]
def s2(t):      # as it should be
    office(); n = 1 if t < Q(2, 'thou') else 2 if t < Q(2, 'commit') else 3; L = ('THOU SHALT NOT', 'COMMIT', 'ADULTERY'); page(1100, 480, 900, [L[i] if i < n else '' for i in range(3)], t); person(330, F, 590, 'stand', look='priest', to='point', u=.5 + .2 * math.sin(t * 6), mood=0); sparkles(t, 18, GOLD, .7)
def page(x, y, w, L, t, gap=False):
    if P.glow: return
    with on_(x, y, .012 * math.sin(t * 2)): frect(-w / 2, -w * .30, w, w * .60, 8, (.93, .88, .74), 1); frect(-w * .47, -w * .27, w * .94, w * .54, 4, (.97, .93, .80), 1); [text(s, 0, -w * .17 + w * .17 * i, w * .13, INK, 1) for i, s in enumerate(L) if s]
def s3(t):      # NOT lost under the press
    office(); g = Q.u(t, 3, 'not', .3, .15); u = seg(t, Q(3, 'not'), Q(3, 'not') + .5); page(1100, 480, 900, ['THOU SHALT', 'COMMIT', 'ADULTERY'], t); person(330, F, 590, 'stand', look='printer', to='think' if g <= 0 else 'cheer', u=.45 + .3 * math.sin(t * 8), mood=-1); stamp('NOT', 1600, lerp(330, 640, u * u), 300, 1, .25 * math.sin(t * 5)); sparkles(t, 18, GOLD, .7)
def s4(t):      # go ahead
    hall(seats=False); g = Q.u(t, 4, 'ahead', .3, .1); bible(960, 500, 700, 1, ('GO', 'AHEAD') if g > 0 else ('THOU', 'SHALT')); [person(x, F, 580, 'stand', look=l, face=f, to='cheer' if g > 0 else 'think', u=.45 + .3 * math.sin(t * 8 + x), mood=(1 if x != 1650 else -1) if g > 0 else 0) for x, l, f in ((270, 'man', 1), (480, 'woman', 1), (1450, 'dealer', -1), (1650, 'nun', -1))]; sparkles(t, 18, GOLD, .7)
def s5(t):      # fined, and the pages go in the bin
    street(); g = Q.u(t, 5, 'destroyed', .3, .4); person(370, F, 590, 'stand', look='printer', to='slump', u=.45 + .2 * math.sin(t * 5), mood=-1); stamp('FINED', 860, 390, 420, Q.u(t, 5, 'fined', .25, .1))
    for i in range(9): q = (t * .55 + i / 9) % 1; scrap(1400 + 120 * math.sin(i * 2.4) * (1 - q * .5), lerp(250, F - 250, q), 92, i + t * 1.5, g * min(1, q * 6))
    papbin(1400, F, 360); person(1720, F, 580, 'stand', look='kingsguard', face=-1, to='push', u=.3 + .2 * math.sin(t * 6), mood=0); sparkles(t, 18, GOLD, .7)
def scrap(x, y, w, r, a):
    if P.glow or a <= .02: return
    with on_(x, y, r): path(P.c, [(-w * .5, -w * .36), (w * .46, -w * .40), (w * .30, -w * .08), (w * .50, w * .22), (-w * .10, w * .40), (-w * .24, w * .16), (-w * .52, w * .30)], (.95, .91, .78), a); [ln(-w * .34, -w * .20 + w * .16 * i, w * (.24 - .1 * i), -w * .20 + w * .16 * i, (.50, .45, .38), a, 6) for i in range(3)]
def papbin(x, y, w):
    if P.glow: return
    [scrap(x + dx * w, y - w * .72, w * .30, r, 1) for dx, r in ((-.28, .4), (-.04, 2.1), (.22, 1.2))]; path(P.c, [(x - w * .5, y - w * .68), (x + w * .5, y - w * .68), (x + w * .38, y), (x - w * .38, y)], (.36, .42, .50), 1); [ln(x + w * .1 * k * 1.15, y - w * .60, x + w * .1 * k * .9, y - w * .06, (.26, .31, .38), 1, 9) for k in (-3, -1, 1, 3)]; frect(x - w * .54, y - w * .73, w * 1.08, w * .09, 8, (.46, .53, .62), 1)
def s6(t):      # a few got away
    hall(seats=False); g = Q.u(t, 6, 'away', .3, .3); pedestal(960, F, 340, 130); glassbox(960, F - 130, 330); closedbible(960, F - 270, 200, 1, .05 * math.sin(t * 4), ''); stage_glow(960, 480, 330, GOLD, .6); person(430, F, 580, 'stand', look='student', to='cheer', u=.45 + .25 * math.sin(t * 7), mood=1); person(1500, F, 580, 'stand', look='nun', face=-1, to='refuse', u=.45 + .25 * math.sin(t * 6), mood=-1); sparkles(t, 18, GOLD, .7)
def s7(t):      # you
    bedroom(bed_x=-900); g = Q.u(t, 7, 'out', .3, .15); person(430, F, 600, 'stand', kind='you', to='phone', u=.85 + .05 * math.sin(t * 5)); bubble("I'M ___ MAD", 1080, 400, 640, 200, 1, tail=-1); text('?', 1620, 450, 360 * max(.4, g), GOLD, g, outline=20); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): hall(seats=False); bible(500, F - 260, 760, 1, ('THOU', 'SHALT'))
