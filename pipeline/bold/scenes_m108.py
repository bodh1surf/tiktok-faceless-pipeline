"""m108 She started painting at seventy-eight - 16:9, new kit."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
WOOD = (.55, .38, .22); CANV = (.93, .90, .82)

def brush(x, y, L, a=1.0, rot=-0.6, tip=(.85, .25, .20)):
    """paint brush from handle end (x,y) going up-right by rot (radians from the x axis, negative = up)."""
    ex, ey = x + L * math.cos(rot), y + L * math.sin(rot); mx, my = x + L * .7 * math.cos(rot), y + L * .7 * math.sin(rot)
    ln(x, y, mx, my, WOOD, a, max(6, L * .05)); ln(mx, my, ex - L * .02 * math.cos(rot), ey - L * .02 * math.sin(rot), (.80, .78, .74), a, max(7, L * .06)); ln(ex - L * .12 * math.cos(rot), ey - L * .12 * math.sin(rot), ex, ey, tip, a, max(9, L * .08))
def needle(x, y, L, a=1.0, rot=-0.5):
    ex, ey = x + L * math.cos(rot), y + L * math.sin(rot); ln(x, y, ex, ey, (.86, .87, .90), a, 5); circle(x, y, 7, (.86, .87, .90), a)
def hoop(x, y, r, a=1.0, prog=1.0):
    circle(x, y, r, CANV, a); 
    for i in range(int(7 * prog)): c = (.85, .30, .35) if i % 2 else (.35, .65, .45); ln(x - r * .5 + i * r * .15, y + r * .3, x - r * .4 + i * r * .15, y - r * .3, c, a, 6)
    ring_ = ln; circle(x, y, r + 14, (.60, .42, .26), a * 0) ; P.c.new_path(); P.c.arc(x, y, r + 8, 0, 6.2832); rgba((.60, .42, .26), a); P.c.set_line_width(16); P.c.stroke()
def canvas(x, y, w, h, a=1.0, strokes=0, rot=0.0, seed=0):
    with at(x, y, 1): pass
    frect(x - w / 2 - 8, y - h / 2 - 8, w + 16, h + 16, 4, (.50, .34, .20), a); frect(x - w / 2, y - h / 2, w, h, 2, CANV, a)
    cols = ((.30, .55, .80), (.35, .65, .35), (.85, .45, .25), (.85, .80, .35), (.95, .95, .98))
    for i in range(strokes):
        u = (i * .37 + seed * .13) % 1; v = (i * .61 + seed * .29) % 1
        if i % 3 == 0: ln(x - w / 2 + u * w * .9 + w * .05, y + h * .15, x - w / 2 + u * w * .9 + w * .05, y - h * .1 - v * h * .3, cols[i % 5], a, max(5, w * .04))
        elif i % 3 == 1: circle(x - w / 2 + u * w * .8 + w * .1, y - h * .2 - v * h * .1, max(5, w * .05), cols[i % 5], a)
        else: ln(x - w / 2 + w * .1, y + h * .3, x + w / 2 - w * .1, y + h * .3 - v * h * .05, cols[i % 5], a, max(5, w * .03))
def fpaint(x, y, w, a=1.0, k=1.0, seed=0):
    h = w * .8; frect(x - w / 2 - 8, y - h / 2 - 8, w + 16, h + 16, 4, (.50, .34, .20), a); P.c.save(); P.c.rectangle(x - w / 2, y - h / 2, w, h); P.c.clip(); frect(x - w / 2, y - h / 2, w, h, 2, (.62, .78, .92) if seed % 2 == 0 else (.95, .78, .55), a)
    oval(x - w * .1, y + h * .32, w * .7, h * .30, (.38, .60, .30), a); oval(x + w * .3, y + h * .36, w * .5, h * .28, (.30, .52, .26), a)
    frect(x - w * .28, y + h * .02, w * .26, h * .24, 1, (.72, .22, .18), a); poly([(x - w * .30, y + h * .02), (x - w * .15, y - h * .12), (x - w * .0, y + h * .02)], (.45, .16, .14), a, 0, (.45, .16, .14))
    ln(x + w * .3, y + h * .30, x + w * .3, y + h * .05, (.40, .28, .16), a, max(4, w * .03)); circle(x + w * .3, y, w * .11, (.25, .50, .25), a); circle(x - w * .3, y - h * .3, w * .07, (.98, .88, .35), a); P.c.restore()
def pain(x, y, s, t, a=1.0):
    for i in range(6):
        ang = i * 1.047 + .3; r0 = s * .5 + 6 * math.sin(t * 9 + i); ln(x + math.cos(ang) * r0, y + math.sin(ang) * r0, x + math.cos(ang) * (r0 + s * .5), y + math.sin(ang) * (r0 + s * .5), RED, a, 9)
def s0(t):
    kitchen(); k, a = Q.pop(t, 0, 'painting'); person(560, F, 560, 'stand', look='gran', to='carry', u=.8); brush(640, F - 330, 300, 1, -1.0)
    with at(1450, 480, k): text('78', 1450, 480, 420, GOLD, a, outline=20)
    ring(1450, 470, 250, t, 1.2, .7, GOLD)
def s1(t):
    farm(); k, a = Q.pop(t, 1, 'embroidered'); person(520, F, 520, 'sit', look='gran', to='carry', u=.8); chair(520, F, 1, -1)
    hoop(900, F - 250, 120 * k, a, seg(t, S(1) + .3, S(1) + 2.6)); needle(1000, F - 250, 150, a, -.7 + .12 * math.sin(t * 4))
    with at(1450, 420, k): text('YEARS', 1450, 420, 140, WHITE, a, outline=11)
def s2(t):
    livingroom(); k, a = Q.pop(t, 2, 'arthritis'); person(480, F, 540, 'stand', look='gran', to='carry', u=.7)
    needle(1050, F - 380, 340 * k, 1, -.5); circle(1050, F - 380, 46 * k, (.88, .78, .66), 1)
    pain(1050, F - 380, 100 * k, t, a); text('OW', 1500, 520, 220, RED, a, outline=14)
def s3(t):
    kitchen(); k, a = Q.pop(t, 3, 'painting'); person(430, F, 540, 'stand', look='gran', to='point', u=.7)
    u = eo(seg(t, S(3) + .3, S(3) + 1.5)); needle(1000, F - 300, 220 * (1 - u), 1 - u, -.5); brush(1000, F - 280, 300 * u, u, -.7)
    cake(1500, F - 240, 280, 1, t); cross(1500, F - 340, 220, eo(seg(t, S(3) + 2.4, S(3) + 3.2)), RED, 1, 24)
def s4(t):
    park(); k, a = Q.pop(t, 4, 'brush'); person(420, F, 520, 'stand', look='gran', to='point', u=.8)
    brush(780, F - 140, 620 * k, 1, -1.0); ln(1300, F, 1380, F - 380, WOOD, 1, 14); ln(1620, F, 1540, F - 380, WOOD, 1, 14); fpaint(1460, F - 450, 380, seg(t, S(4) + 1.0, S(4) + 2.4), 1, 0)
def s5(t):
    hall(a=1.0, seats=False); k, a = Q.pop(t, 5, 'solo')
    for i in range(2): fpaint(1380 + i * 330, 480, 280, 1, 1, i)
    with at(900, 490, k):
        for j, w in enumerate(('WHAT A', 'FARM WIFE', 'PAINTED')): text(w, 900, 400 + j * 100, 90, GOLD if j == 2 else WHITE, a, outline=8)
    person(420, F, 540, 'stand', look='gran', to='carry', u=.8)
def s6(t):
    hall(a=1.0, seats=False); k, a = Q.pop(t, 6, 'canvases'); n = 1 + int(7 * seg(t, S(6) + .3, S(6) + 3.8))
    for i in range(n): r, c = divmod(i, 4); fpaint(380 + c * 380, 430 + r * 270, 270, 1, 1, i)
def s7(t):
    farm(); k, a = Q.pop(t, 7, 'needle'); u = eo(seg(t, S(7) + 1.6, S(7) + 2.8)); stage_glow(1050, F - 380, 520, GOLD, .5 * u)
    person(500, F, 540, 'stand', look='gran', to='point', u=.8); needle(1000, F - 300, 300 * (1 - u), 1 - u, -.6); brush(1000, F - 280, 340 * u, u, -.8)
def cover(F, T):
    kitchen(); stage_glow(540, F - 400, 420, GOLD, .4); canvas(540, F - 520, 520, 640, 1, 12); person(300, F, 640, 'stand', look='gran', to='point', u=.8); brush(420, F - 400, 280, 1, -1.0)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
