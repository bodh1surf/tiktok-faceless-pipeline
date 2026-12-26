"""m205 Sixty days in bed - 16:9, It Really Happened 30. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def pat(m=1, awake=True):      # a patient lying on the bed, head to the left
    def f(x, y, h):
        lie(x, y, h, 'white', 1, False); hx, hy, q = x - .36 * h, y - .11 * h, .105 * h
        if P.glow: return
        path(P.c, [(hx - q * .98, hy + q * .2), (hx - q * 1.2, hy - q * .9, hx + q * .2, hy - q * 1.3, hx + q * .55, hy - q * .86), (hx - q * .1, hy - q * .6, hx - q * .6, hy - q * .3, hx - q * .98, hy + q * .2)], (.36, .25, .17), 1); sq = .12 if P.t % 2.7 < .12 or not awake else 1; [shape_e(hx + dx * q, hy - q * .12, q * .08, q * .10 * sq, (.1, .1, .12), 1) for dx in (.05, .52)]; path(P.c, [(hx + q * .08, hy + q * (.34 if m > 0 else .46)), (hx + q * .2, hy + q * (.52 if m > 0 else .3), hx + q * .4, hy + q * (.52 if m > 0 else .3), hx + q * .5, hy + q * (.34 if m > 0 else .46))], (.1, .1, .12), 1, q * .08)
    return f
def s0(t):      # paid to lie down
    hospital(); n = int(lerp(9000, 16500, eo(seg(t, .1, 1.5)))); tiltbed(590, F, 780, 1, .04, pat(1), t); text(f'€{n:,}', 1420, 400, 205, GOLD, 1, outline=16); [note(1290 + 130 * i, 640 + 14 * math.sin(t * 5 + i), 170, 1, .2 * math.sin(t * 3 + i), '') for i in range(4)]; sparkles(t, 18, GOLD, .7)
def s1(t):      # no shower
    hospital(); k, a = Q.pop(t, 1, 'sixty'); g = Q.u(t, 1, 'shower', .3, .1); tiltbed(560, F, 780, 1, .06, pat(-1 if g > 0 else 1), t); cal_stack(1200, 480, 300 * max(.02, k), 5, a, 'DAYS', '60') if g <= 0 else (shower(1330, t), cross(1330, 520, 210, g, RED, 1, 40)); person(1700, F, 560, 'stand', look='nurse', face=-1, to='refuse', u=.45 + .25 * math.sin(t * 6), mood=0)
def shower(x, t):
    if P.glow: return
    path(P.c, [(x + 130, F), (x + 130, 300), (x + 130, 250, x, 250, x, 320)], (.74, .80, .88), 1, 16); path(P.c, [(x - 74, 372), (x - 40, 320), (x + 40, 320), (x + 74, 372)], (.80, .86, .92), 1); [ln(x - 60 + 24 * i, 390 + 340 * ((t * 1.6 + i * .37 + j / 3) % 1), x - 60 + 24 * i, 430 + 340 * ((t * 1.6 + i * .37 + j / 3) % 1), (.50, .78, .96), .8, 7) for i in range(6) for j in range(3)]
def s2(t):      # tilted
    hospital(); u = eio(Q.u(t, 2, 'tilted', .6, .1)); tiltbed(800, F, 1000, 1, .16 * u, pat(-1 if u > .5 else 1), t); g = Q.u(t, 2, 'lower', .3, .1); arrow(1440, 330, 1440, 330 + 260, max(.05, g), GOLD, 1 if g > 0 else 0, 20, 54); person(1720, F, 560, 'stand', look='nurse', face=-1, to='point', u=.5 + .2 * math.sin(t * 6), mood=1)
def s3(t):      # one shoulder down
    hospital(); g = Q.u(t, 3, 'always', .3, .1); tiltbed(760, F, 980, 1, .08, pat(0), t); k = .5 + .5 * math.sin(t * 6); circle(600, 440, 74 + 10 * k, GOLD, 1, 12) if not P.glow else None; person(1560, F, 580, 'stand', look='nurse', face=-1, to='point' if g <= 0 else 'refuse', u=.5 + .25 * math.sin(t * 6), mood=-1 if g > 0 else 0); sparkles(t, 18, GOLD, .7)
def s4(t):      # eating sideways
    hospital(); g = Q.u(t, 4, 'side', .3, .1); tiltbed(980, F, 940, 1, .08, pat(1), t); q = abs(math.sin(t * 3)); [slicep(360 + 150 * q, 400 + 30 * q)]; person(250, F, 570, 'stand', look='nurse', to='carry', u=.75 + .1 * q, mood=1)
def slicep(x, y): sandwich(x, y, 190, 1, .3 * math.sin(P.t * 3))
def s5(t):      # like space
    g = Q.u(t, 5, 'space', .4, .3)
    if g <= 0: hospital(); tiltbed(760, F, 960, 1, .08, pat(1), t); bubble('SPACE?', 1430, 330, 440, 170, 1, tail=-1); person(1690, F, 560, 'stand', look='nurse', face=-1, to='think', u=.5 + .2 * math.sin(t * 5), mood=1)
    else: space(); tiltbed(960, F - 60 + 26 * math.sin(t * 2), 900, 1, .10 + .10 * math.sin(t * 1.4), pat(1), t); [circle(x + 30 * math.sin(t + x), y, r, c, 1) for x, y, r, c in ((1660, 360, 90, (.44, .62, .84)), (1690, 336, 26, (.66, .80, .92)))] if not P.glow else None
def s6(t):      # the centrifuge
    lab(); spinner(1080, F, 1050, 1, t); person(320, F, 590, 'stand', look='nurse', to='cheer', u=.4 + .2 * math.sin(t * 6), mood=1)
def s7(t):      # you
    bedroom(bed_x=-900); g = Q.u(t, 7, 'do', .3, .1); tiltbed(1080, F, 820, 1, .10, pat(1), t); person(380, F, 600, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); text('?', 1720, 420, 330 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): hospital(); tiltbed(500, F, 880, 1, .10, pat(1), 1)
