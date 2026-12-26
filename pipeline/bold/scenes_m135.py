"""m135 Princess Caraboo - 16:9, It Really Happened 15. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def paper(x, y, w, h, u, rot, draw):
    """a sheet that slides up from below, u 0-1; draw() works around (0, 0)."""
    c = P.c; c.save(); c.translate(x, y + 520 * (1 - u)); c.rotate(rot); frect(-w / 2, -h / 2, w, h, 8, (.96, .94, .88), 1); draw(); c.restore()
INK2 = (.14, .15, .20)
GLY = ('triangle', 'moon', 'wave', 'eye', 'star')
def glyph(k, x, y, r, a, col=GOLD):
    if a <= .01 or P.glow: return
    if k == 0: poly([(x, y - r), (x + r, y + r), (x - r, y + r)], col, a, 14)
    elif k == 1: P.c.new_path(); P.c.arc(x, y, r, .6, 5.6); rgba(col, a); P.c.set_line_width(14); P.c.stroke(); circle(x + r * .3, y, r * .16, col, a)
    elif k == 2: [ln(x - r + r * .5 * i, y + (r * .5 if i % 2 else -r * .5), x - r + r * .5 * (i + 1), y + (-r * .5 if i % 2 else r * .5), col, a, 14) for i in range(4)]
    elif k == 3: oval(x, y, r, r * .55, col, a); circle(x, y, r * .34, (.12, .10, .14), a)
    else: [ln(x, y, x + r * math.cos(q * 1.2566 - 1.57), y + r * math.sin(q * 1.2566 - 1.57), col, a, 14) for q in range(5)]
def words(x0, x1, y, t, n=5, a=1.0): [glyph(i % 5, lerp(x0, x1, (t * .28 + i / n) % 1), y - 90 * math.sin(math.pi * ((t * .28 + i / n) % 1)) + 14 * math.sin(t * 4 + i), 52, a * min(1, 7 * ((t * .28 + i / n) % 1) * (1 - (t * .28 + i / n) % 1))) for i in range(n)]
def s0(t):      # words nobody has seen, from frame one
    oldtown(); person(460, F, 580, 'stand', look='princess', to='talk', u=.7 + .25 * math.sin(t * 7), mood=1); words(640, 1480, 440, t + 1.2, 5); person(1640, F, 560, 'stand', look='dealer', face=-1, to='think', u=.7, mood=0)
def s1(t):      # the village stares
    oldtown(); k = Q.u(t, 1, 'words', .3, .1); u = seg(t, S(1), S(1) + 1.4); person(lerp(180, 620, u), F, 580, 'walk' if u < 1 else 'stand', look='princess', to=None if u < 1 else 'talk', u=.6 + .3 * math.sin(t * 7), mood=1); words(780, 1230, 420, t, 3, k); [person(x, F, h, 'stand', look=l, face=-1, to='think', u=.4 + .3 * k, mood=0) for x, h, l in ((1300, 520, 'gran'), (1500, 560, 'dealer'), (1720, 540, 'mom'))]
def s2(t):      # the sailor explains
    sea(dark=.6); p_ = Q.u(t, 2, 'pirates', .3, .5); sailboat(1450, F - 10 + 12 * math.sin(t * 1.8), 640 * max(.3, p_), p_, .05 * math.sin(t * 1.5), t, col=(.16, .14, .17)); seafront(dark=.6); frect(-40, F - 20, 1000, H, 10, (.34, .24, .17), 1); [ln(-40, F + 40 + 62 * i, 960, F + 40 + 62 * i, (.22, .15, .11), 1, 6) for i in range(5)]; person(330, F - 20, 540, 'stand', look='princess', mood=1); person(680, F - 20, 540, 'stand', look='driver', to='talk', u=.6 + .3 * math.sin(t * 7), mood=1); skull(1395, 330 + 12 * math.sin(t * 1.8), 74, p_)
def skull(x, y, r, a):
    if a <= .01: return
    circle(x, y, r, (.12, .12, .14), a); circle(x, y - r * .1, r * .52, WHITE, a); frect(x - r * .28, y + r * .20, r * .56, r * .34, 8, WHITE, a); [circle(x + q * r * .20, y - r * .1, r * .13, (.1, .1, .12), a) for q in (-1, 1)]
def s3(t):      # sword and arrow
    livingroom(); b = Q.u(t, 3, 'shot', .25, .1); f = Q.u(t, 3, 'fenced', .25, .1); p = person(560, F, 580, 'stand', look='princess', to='point' if f > 0 else 'cheer', u=.85 + (.12 * math.sin(t * 9) if b <= 0 else 0) if f > 0 else .2, mood=1); fl_ = seg(t, Q(3, 'arrow') - .1, Q(3, 'arrow') + .25)
    if p and f > 0 and b <= 0: hx, hy = p[0]; q = .25 * math.sin(t * 9); ln(hx, hy, hx + 330 * math.cos(q), hy - 330 * math.sin(q) - 40, (.86, .88, .92), 1, 12); circle(hx, hy, 24, GOLD, 1)
    if p and b > 0: bow(p[0][0] + 20, p[0][1], 420, 1, .9 * (1 - fl_)); arrow(lerp(p[0][0] + 100, 1330, fl_), 470, lerp(p[0][0] + 330, 1500, fl_), 470, 1, (.92, .84, .60), 1, 12, 34) if fl_ > 0 else None
    [circle(1530, 470, r, c, max(b, 0)) for r, c in ((150, RED), (105, WHITE), (60, RED), (22, GOLD))] if b > 0 else [person(x, F, 540, 'stand', look=l, face=-1, to='cheer', u=.3 + .2 * math.sin(t * 6 + x), mood=1) for x, l in ((1300, 'boss'), (1560, 'gran'))]
def s4(t):      # the picture gives her away
    diner(name='INN') if False else oldtown(); r = Q.u(t, 4, 'landlady', .25, .2); u = eo(seg(t, S(4), S(4) + .4)); person(420, F, 580, 'stand', look='waitress', to='point' if r > 0 else 'think', u=.75, mood=0)
    def m():
        text('PRINCESS!', 0, -215, 120, INK2, 1); ln(-250, -140, 250, -140, INK2, 1, 6); c = P.c; frect(-150, -115, 300, 330, 6, (.70, .72, .74), 1); c.save(); c.rectangle(-150, -115, 300, 330); c.clip(); person(0, 520, 720, 'stand', look='princess', mood=1, bob=False); c.restore()
    paper(1090, 480, 600, 580, u, .02 * math.sin(t * 2), m); bubble('MARY?!', 1590, 380, 400, 170, max(.001, r), tail=1) if False else None; k, a = Q.pop(t, 4, 'recognized'); text('MARY?!', 1620, 330, 170 * k, GOLD, a, outline=13)
def s5(t):      # the turban comes off
    oldtown(); o = t >= Q(5, 'mary') - .05; al = Q.u(t, 5, 'all', .2, .1); person(560, F, 580, 'stand', look='mom' if o else 'princess', to='refuse', u=.4 + .2 * al + .1 * math.sin(t * 5), mood=1); stage_glow(560, 440, 320, GOLD, .6 * (1 - seg(t, Q(5, 'mary'), Q(5, 'mary') + .7)) * o); k, a = Q.pop(t, 5, 'shoemaker'); shoes(1250, 420, 330 * max(.01, k), (.46, .28, .18), a * (1 - al)); [glyph(i, 980 + 170 * i, 420 + 260 * eio(seg(t, Q(5, 'all') + .1, Q(5, 'all') + .9)), 58, al * (1 - .5 * seg(t, Q(5, 'all') + .5, Q(5, 'all') + 1))) for i in range(5)]
def s6(t):      # leeches
    hospital(); k, a = Q.pop(t, 6, 'leeches'); person(420, F, 580, 'stand', look='mom', to='carry', u=.7 + .1 * math.sin(t * 4), mood=1); person(1600, F, 560, 'stand', look='nurse', face=-1, to='refuse' if a > 0 else 'stand', u=.6 + .2 * math.sin(t * 9), mood=-1 if a > 0 else 1); leechjar(1020, F - 30, 380 * max(.6, k if a > 0 else .6), 1, t, 'LEECHES' if a > 0 else '?')
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): oldtown(); person(340, F, 540, 'stand', look='princess', to='talk', u=.8, mood=1); [glyph(i, 590 + 150 * i, F - 330 - 50 * (i % 2), 50, 1) for i in range(3)]
