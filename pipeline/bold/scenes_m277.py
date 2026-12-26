"""m277 Tap a song - 16:9, What People Really Do 32. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def tapper(x, t, look=None, kind='white', h=600, m=1, face=1):
    q = abs(math.sin(t * 8)); k = dict(kind='you') if kind == 'you' else dict(look=look, mood=m); h1, h2, hd = person(x, F, h, 'stand', face=face, to='point', u=.62 + .16 * q, **k); return h1, hd
def tb(x, w=460): table(x, F, w, 250)
def s0(t):      # you tapping the table, listener lost
    livingroom(); tb(820); h1, hd = tapper(440, t, kind='you'); knocks(690, F - 262, 120, 1, t); person(1330, F, 590, 'stand', look='man', face=-1, to='refuse', u=.45 + .3 * math.sin(t * 6), mood=-1); g = Q.u(t, 0, 'nobody', .3, .1); text('?', 1620, 380, 280 * max(.4, g), GOLD, g, outline=16) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s1(t):      # Stanford: tap out songs
    campus(); tb(900); tapper(520, t, 'student'); knocks(780, F - 262, 120, 1, t); [musicnote(1180 + 170 * i, 440 + 40 * math.sin(t * 4 + i), 120) for i in range(3)]; person(1660, F, 570, 'stand', look='chemist', face=-1, to='carry', u=.6 + .2 * math.sin(t * 7), mood=0); sparkles(t, 18, GOLD, .7)
def s2(t):      # listener with knocks only
    livingroom(); tb(760); tapper(380, t, 'student'); knocks(630, F - 262, 120, 1, t); person(1200, F, 590, 'stand', look='woman', face=-1, to='think', u=.5 + .25 * math.sin(t * 5), mood=-1); g = Q.u(t, 2, 'taps', .3, .1); bubble('TAP TAP', 1560, 360, 400, 170, max(.4, g), tail=-1) if g > 0 else None; sparkles(t, 18, GOLD, .7)
def s3(t):      # sure of half
    livingroom(); k, a = Q.pop(t, 3, 'half'); person(420, F, 600, 'stand', look='student', to='cheer', u=.45 + .35 * math.sin(t * 8), mood=1); text('50%', 1180, 470, 420 * max(.4, k), GOLD, a, outline=22); sparkles(t, 18, GOLD, .7)
def s4(t):      # three
    livingroom(); k, a = Q.pop(t, 4, 'three'); person(420, F, 600, 'stand', look='student', to='slump' if a > 0 else 'think', u=.45 + .25 * math.sin(t * 5), mood=-1); text('3%', 1180, 460, 460 * max(.4, k), RED, a, outline=22); sparkles(t, 18, GOLD, .7)
def s5(t):      # inside two heads
    livingroom(); a_ = Q.u(t, 5, 'hear', .3, .1); b_ = Q.u(t, 5, 'knocking', .3, .1); bighead(540, 520, 190, 1, None, 1, (.93, .92, .89), 1); [musicnote(520 + 90 * math.cos(t * 2 + i * 2.1), 470 + 50 * math.sin(t * 2 + i * 2.1), 84, 1, (.86, .30, .40)) for i in range(3)]; bighead(1370, 520, 190, 1, None, -1, (.93, .92, .89), -1); bubble('KNOCK', 1040 - 0, 400, 330, 160, max(.4, b_), tail=1) if b_ > 0 else None; person(960, F, 1, 'stand') if False else None; sparkles(t, 18, GOLD, .7)
def s6(t):      # explaining something
    classroom(''); g = Q.u(t, 6, 'explain', .3, .1); person(420, F, 600, 'stand', look='chemist', to='point', u=.55 + .3 * math.sin(t * 8), mood=1); scribble(960, 420, t); [person(x, F, 560, 'stand', look=l, face=-1, to='think', u=.5 + .25 * math.sin(t * 5 + x), mood=-1) for x, l in ((1450, 'friend'), (1700, 'woman'))]; sparkles(t, 18, GOLD, .7)
def scribble(x, y, t):
    if P.glow: return
    path(P.c, [(x - 260, y + 60), (x - 200, y - 90, x - 150, y + 110, x - 90, y - 40), (x - 30, y - 120, x + 20, y + 120, x + 80, y), (x + 130, y - 100, x + 180, y + 90, x + 250, y - 60)], WHITE, 1, 13); [circle(x - 180 + 170 * i, y + 90 - 170 * (i % 2), 16, GOLD, 1) for i in range(3)]
def s7(t):      # you tapping
    livingroom(); g = Q.u(t, 7, 'tapping', .3, .1); tb(860); tapper(480, t, kind='you'); knocks(730, F - 262, 130, 1, t); person(1360, F, 590, 'stand', look='man', face=-1, to='think', u=.5 + .2 * math.sin(t * 5), mood=-1); musicnote(300, 330, 120, 1); sparkles(t, 18, GOLD, .7)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): livingroom(); table(560, F, 360, 250); person(240, F, 550, 'stand', kind='you', to='point', u=.7); knocks(470, F - 262, 110, 1, .1); person(860, F, 540, 'stand', look='man', face=-1, to='think', u=.6, mood=-1)
