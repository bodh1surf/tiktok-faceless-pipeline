"""m289 The rented web address - 16:9, The Real Price 22. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def s0(t):      # the letters on the beach, for rent
    beach(1, .95); dottv(1080, F, 720, 1, t, 1 + .03 * math.sin(t * 5)); st(420, t, 'tuvaluan', 580, 1, 'point'); sign(1570, 580, 330, 'FOR RENT', 1, rot=.04 * math.sin(t * 3)); sparkles(t, 26, GOLD, .8)
def s1(t):      # small country, lucky letters
    beach(1, .95); table(1330, F, 460, 90); g = Q.u(t, 1, 'dot', .3, .1); [st(x, t, l, 570, 1, 'cheer') for x, l in ((230, 'tuvaluan'), (480, 'tuvaluan2'))]; monitor(1330, F - 90, 440, 1, '.TV' if g > 0 else 'TUVALU', '', (.72, .58, 1), t); sparkles(t, 26, GOLD, .8)
def s2(t):      # streamers
    livingroom(); g = Q.u(t, 2, 'twitch', .3, .1); streamer(1180, F, 760, 1, t); st(420, t, 'fan', 590, 1, 'cheer'); headphones(0, 0, 1, .001); sparkles(t, 26, GOLD, .8)
def s3(t):      # signing
    beach(1, .95); lease(960, 540, 440, 1, t, '.TV', 'LEASE', .02 * math.sin(t * 3), seg(t, S(3), Q(3, 'companies'))); st(380, t, 'tuvaluan', 580, 1, 'point'); st(1540, t, 'boss', 580, -1, 'point'); sparkles(t, 26, GOLD, .8)
def s4(t):      # ten million
    beach(1, .95); k, a = Q.pop(t, 4, 'ten'); big('$10 MILLION', 1130, 400, 900, 230, k, a); text('A YEAR', 1130, 600, 120, WHITE, Q.u(t, 4, 'year', .2, .1), outline=12); st(330, t, 'tuvaluan2', 590, 1, 'cheer'); n = int(6 * seg(t, Q(4, 'ten'), S(5))); [bill(760 + 190 * (i % 5), F + 30 - 30 * (i // 5), 170, .001) for i in range(n)]; sparkles(t, 26, GOLD, .8)
def s5(t):      # what it bought
    beach(1, .95); a_, b_, c_ = (Q.u(t, 5, w, .3, .15) for w in ('roads', 'electricity', 'united')); road(t, a_); car2(700, F, 380, (.30, .52, .78), a_) if a_ > 0 else None; (ln(1110, F, 1110, 480, (.34, .30, .28), b_, 20), lightbulb(1110, 420, 78, b_, t, 1)) if b_ > 0 else None; sign(1530, 480, 330, 'UN FEE', c_, rot=.04 * math.sin(t * 3)) if c_ > 0 else None; st(250, t, 'tuvaluan', 570, 1, 'point'); sparkles(t, 26, GOLD, .8)
def road(t, a):
    if a <= 0 or P.glow: return
    frect(-40, F - 4, W + 80, 70, 0, (.18, .19, .22), a); [frect(60 + 210 * i, F + 26, 110, 10, 0, GOLD, a) for i in range(10)]
def s6(t):      # what about yours
    beach(1, .95); g = Q.u(t, 6, 'name', .3, .1); person(420, F, 610, 'stand', kind='you', to='think', u=.5 + .25 * math.sin(t * 4)); dottv(1200, F, 700, 1, t) if g <= 0 else sign(1200, 560, 640 * max(.5, g), 'YOU.TV', 1, rot=.03 * math.sin(t * 4)); sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): beach(1, 1.0); dottv(610, F, 640, 1, 0); person(170, F, 520, 'stand', look='tuvaluan', to='point', u=.7, mood=1)
