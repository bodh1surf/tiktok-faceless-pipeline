"""m87 Talk to the stranger - 16:9, What People Really Do 2."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

B = F - 10    # feet on the carriage floor
def rider(x, look=None, kind='white', face=1, **k): return person(x, B, 560, 'sit', kind, look=look, face=face, **k)
def phones(x, y, r=52): P.quiet += 1; c = P.c; c.new_path(); c.arc(x, y, r, 3.3, 6.1); rgba((.85, .22, .22)); c.set_line_width(12); (None if P.glow else c.stroke()); P.quiet -= 1; circle(x, y + 8, 17, (.85, .22, .22), 1)
def s0(t):      # everyone stares at a phone; then you say hi
    train(1, t); g = Q.u(t, 0, 'nine', .4, .2); u = .5 + .5 * math.sin(t * 6); rider(430, None, 'you', to='write' if g <= 0 else 'talk', u=.8 if g <= 0 else .4 + .5 * u); rider(960, 'woman', face=-1, to='write' if g <= 0 else 'talk', u=.8 if g <= 0 else .9 - .5 * u, mood=1 if g > 0 else None)
    if g <= 0:
        rider(1430, 'boss', to='write', u=.8)
        for x in (560, 830, 1560): frect(x - 26, B - 262, 52, 92, 9, (.80, .90, .95), 1)
        k, a = pop(t, .1); bubble('...', 695, 310, 220 * k, 125 * k, a)
    else: bubble('HI!', 695, 310, 230 * g, 130 * g, g); k, a = Q.pop(t, 0, 'nine'); text('9', 1500, 430, 400 * k, GOLD, a, outline=18); text('STUDIES', 1500, 680, 130, WHITE, a, outline=12)
def s1(t):      # she asks: how will the ride feel?
    street(); person(430, F, 580, 'stand', look='mom', to='carry', u=.8); papers(600, F - 320, 100); person(1430, F, 580, 'stand', look='man', face=-1, to='think', u=Q.u(t, 1, 'guess', .4)); k, a = Q.pop(t, 1, 'guess')
    bubble('HOW WILL IT FEEL?', 930, 330, 600 * k, 150 * k, a)
    v = Q.u(t, 1, 'train', .5, .3)
    if v > 0: frect(770, F - 300, 320, 285, 44, (.24, .42, .58), v); frect(805, F - 262, 250, 115, 14, (.75, .88, .95), v); [circle(x, F - 80, 22, GOLD, v) for x in (830, 1030)]; ln(740, F - 6, 1120, F - 6, GREY, v, 12)
def s2(t):      # one sits quietly, one has to talk
    train(1, t); b = Q.u(t, 2, 'talk', .4, .3); rider(330, 'student', to='slump', u=.5); rider(720, 'boss', face=-1, to='slump', u=.4); k, a = Q.pop(t, 2, 'quietly'); bubble('...', 525, 320, 210 * k, 125 * k, a)
    if b > 0: ln(960, TOP - 10, 960, F, WHITE, b, 8); w = .5 + .5 * math.sin(t * 8); rider(1210, 'friend', a=b, to='talk', u=w, mood=1); rider(1640, 'woman', face=-1, a=b, to='talk', u=1 - w, mood=1); k, a = Q.pop(t, 2, 'stranger'); bubble('SO...', 1420, 320, 280 * k, 125 * k, a)
def pairs(t, m1, m2):
    """left: two people talking; right: one sitting in silence; the faces above show how the ride feels."""
    train(1, t); w = .5 + .5 * math.sin(t * 7); ln(1010, TOP - 10, 1010, F, WHITE, 1, 8); rider(300, 'friend', to='talk', u=w, mood=m1); rider(730, 'woman', face=-1, to='talk', u=1 - w, mood=m1); rider(1400, 'man', to='write' if m2 > 0 else 'slump', u=.8, mood=m2)
def s3(t):      # the guess: talking feels bad, quiet feels good
    pairs(t, -1, 1); k, a = pop(t, S(3) + .2); smiley(515, 350, 88 * k, -1, a); k, a = pop(t, S(3) + .6); smiley(1690, 470, 130 * k, 1, a); u = Q.u(t, 3, 'worse', .3)
    if u > 0: arrow_(515, 470, 600, u, RED)
def arrow_(x, y0, y1, a, col): ln(x, y0, x, y1 - 30 * (1 if y1 > y0 else -1), col, a, 20); s = 1 if y1 > y0 else -1; poly([(x - 48, y1 - 44 * s), (x + 48, y1 - 44 * s), (x, y1 + 24 * s)], col, a, 0, col)
def s4(t):      # the faces swap
    f = Q.u(t, 4, 'wrong', .7, .1); m = 2 * f - 1; pairs(t, 1 if f > .5 else -1, -1 if f > .5 else 1); stage_glow(515, 480, 420, ACC, .45 * f); smiley(515, 350, 88 + 10 * math.sin(t * 5) * f, m); smiley(1690, 470, 130, -.7 * m); u = Q.u(t, 4, 'better', .3)
    if u > 0: arrow_(515, 600, 490, u, ACC)
def s5(t):      # he hesitates, she is glad
    train(1, t); d = Q.u(t, 5, "they", .4, .1) if t > Q(5, 'hear') else 0; rider(560, 'man', to='think' if not d else 'talk', u=.7 if not d else .6 + .4 * math.sin(t * 7)); rider(1230, 'woman', face=-1, to='talk' if d else 'sit', u=d * (.5 + .4 * math.sin(t * 6)), mood=1 if d else None)
    k, a = pop(t, S(5) + .2); bubble('BUSY?', 780, 310, 330 * k, 140 * k, a * (1 - d)); bubble('NICE TO MEET YOU!', 895, 310, 500, 140, d, tail=1)
def s6(t):      # the quiet seat, then you say hi
    train(1, t); g = Q.u(t, 6, 'lonelier', .4, .5); rider(480, None, 'you', to='slump' if g <= 0 else 'talk', u=.8 if g <= 0 else g); rider(1330, 'gran', face=-1, mood=1 if g > 0 else None, to='talk', u=.6 * g)
    if g <= 0: frect(612, F - 262 + 3 * math.sin(t * 6), 52, 92, 9, (.80, .90, .95), 1); bubble('...', 730, 290, 210, 125, eo(seg(t, S(6) + .2, S(6) + .5)))
    if g > 0: bubble('HI!', 760, 300, 260 * g, 145 * g, g)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): train(1, 1.0); person(330, F - 10, 500, 'sit', 'you', to='talk', u=.9); person(800, F - 10, 500, 'sit', look='woman', face=-1, to='talk', u=.5, mood=1); bubble('HI!', 560, F - 440, 230, 130, 1)
