"""m97 A fine doubled the late parents - 9:16 (test T2), What People Really Do 7. A clock and a counter to watch."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

PAR = ('mom', 'man', 'woman', 'dad', 'friend', 'boss', 'waitress', 'worker')
def crowd(n, t, t0, y=None, h=250, hot=8):
    """late parents in rows of eight; the ones after the first `hot` are the extra ones."""
    for i in range(16):
        q = seg(t, t0 + .07 * i, t0 + .07 * i + .2)
        if i >= n or q <= 0: continue
        x = 100 + (i % 8) * 126; yy = (F if y is None else y) - (0 if i < 8 else h * 1.1); person(x, yy - 24 * math.sin(q * math.pi) - 7 * abs(math.sin(t * 6 + i)), h, 'stand', look=PAR[(i * 3) % 8], to='cheer' if i >= hot else None, u=.4, a=min(1, q * 3))
def late(x, y, r, t, m=0.0):
    """wall clock at ten past four, second hand running."""
    circle(x, y, r, (.95, .94, .89), 1); circle(x, y, r, RED, 1, r * .09); [ln(x + math.sin(i * math.pi / 6) * r * .80, y - math.cos(i * math.pi / 6) * r * .80, x + math.sin(i * math.pi / 6) * r * .90, y - math.cos(i * math.pi / 6) * r * .90, INK, 1, 7) for i in range(12)]
    mi = 10 + m; ho = 4 + mi / 60
    for q, l, w in ((ho / 12, .48, 16), (mi / 60, .72, 11)): ln(x, y, x + math.sin(q * math.tau) * r * l, y - math.cos(q * math.tau) * r * l, INK, 1, w)
    q = int(t * 2) / 30 * .5 + t * .1; ln(x, y, x + math.sin(q * math.tau) * r * .8, y - math.cos(q * math.tau) * r * .8, RED, 1, 5); circle(x, y, 13, RED, 1)
def s0(t):
    dx = daycare(dx=790); late(250, 760, 165, t); x = lerp(130, 470, seg(t, 0, 1.6)); person(x, F, 540, 'run', look='mom'); person(790, F, 360, 'stand', look='kid', face=-1, to='think', u=.5, mood=-1); k, a = pop(t, .15); text('x2', 490, 760, 230 * k, GOLD, a, outline=15)
def s1(t):      # ten of them
    street(); k = 0
    for i in range(10):
        q, a = pop(t, S(1) + .09 * i); x = 135 + (i % 5) * 202; y = F - (0 if i > 4 else 330)
        with at(x, y, q): frect(x - 82, y - 230, 164, 230, 6, (.34, .28, .21), a); poly([(x - 98, y - 228), (x + 98, y - 228), (x, y - 305)], ((.85, .34, .30), (.93, .72, .30), (.30, .62, .50), (.32, .52, .78), (.62, .44, .70))[i % 5], a, 0, ((.85, .34, .30), (.93, .72, .30), (.30, .62, .50), (.32, .52, .78), (.62, .44, .70))[i % 5]); frect(x - 32, y - 128, 64, 128, 5, (.98, .86, .54), a)
    u = Q.u(t, 1, 'parents', 1.4, .2)
    if u > 0: person(lerp(80, 900, u), F + 60, 330, 'run', look='man')
def s2(t):      # the fine goes up
    daycare(dx=790, name=''); f = Q.u(t, 2, 'fine', .35, .1); late(260, 770, 170, t, 6 * seg(t, S(2), S(3))); person(330, F, 540, 'stand', look='boss', to='point', u=.9); sign(760, 760, 470 * (.6 + .4 * f), 'FINE: 10', f, rot=.05 * math.sin(t * 3), sub='AFTER 4:10') if f > 0 else None
def s3(t):      # eight a week
    daycare(dx=2000, name=''); crowd(8, t, S(3) + .1); n = min(8, max(1, int((t - S(3) - .1) / .07))); text(str(n), 540, 760, 400, WHITE, 1, outline=16); text('LATE A WEEK', 540, 1010, 125, GOLD, 1, outline=10)
def s4(t):      # sixteen
    daycare(dx=2000, name=''); c = Q(4, 'sixteen') - .25; crowd(8 if t < c else 16, t, S(4) - 3 if t < c else c - .56); u = eo(seg(t, c, c + .6)); n = 8 + int(8 * u); text(str(n), 540, 740 - 20 * u, 370 + 40 * u, RED if t > c else WHITE, 1, outline=16)
    if t < c: text('LATE A WEEK', 540, 1010, 125, GOLD, 1, outline=10)
def s5(t):      # sign comes down, they stay late
    daycare(dx=790, name=''); r = Q.u(t, 5, 'removed', .8, .2); sign(790, lerp(740, 1240, r * r), 420, 'FINE: 10', 1 - seg(r, .9, 1), rot=.9 * r, sub='AFTER 4:10'); late(255, 770, 165, t, 14 * seg(t, S(5), S(6))); person(250, F, 520, 'stand', look='boss', to='refuse', u=.6 * r); b = Q.u(t, 5, "didn't", .4, .2)
    if b > 0: [person(lerp(1200, 520 + 160 * i, eo(seg(t, Q(5, "didn't") - .2 + .15 * i, Q(5, "didn't") + .6 + .15 * i))), F + 40, 440, 'walk', look=l, face=-1, mood=1) for i, l in enumerate(('mom', 'man', 'woman'))]
def s6(t):      # guilt has a price now
    daycare(dx=2000, name=''); person(210, F, 580, 'stand', look='mom', to='carry', u=.9, mood=1); person(880, F, 580, 'stand', look='boss', face=-1, to='carry', u=.7); q = eio(seg(t, Q(6, 'buy') - .5, Q(6, 'buy') + .5)); [coin(lerp(390, 690, cl(q * 1.4 - .15 * i)), F - 330 - 170 * math.sin(cl(q * 1.4 - .15 * i) * math.pi), 48, 1) for i in range(3)]
    b = 1 + .05 * math.sin(t * 6); heart(540, 750, 190 * b, 1, RED); k, a = Q.pop(t, 6, 'price'); boxed('10', 700, 880, 210 * k, 130 * k, 110, INK, a, 20, edge=GOLD, fill=GOLD)
def s7(t):      # you tear the tag off
    livingroom(night=.8, window=False); u = Q.u(t, 7, 'price', .4, .1); person(270, F, 620, 'stand', 'you', to='refuse', u=.9 * u); k, a = pop(t, S(7)); stage_glow(690, 880, 380, GOLD, .5); sign(700, 860, 560 * k, 'RULE', a, ink=INK, rot=.03 * math.sin(t * 3)); cx = lerp(870, 940, u); cy = lerp(1010, 1330, u * u)
    boxed('$', cx, cy, 170, 130, 110, INK, 1 - .4 * u, 20, edge=GOLD, fill=GOLD); cross(cx, cy, 80, seg(u, .3, 1), RED, u, 26) if u > .3 else None
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): daycare(dx=800); late(330, F - 330, 130, 0); person(330, F, 330, 'run', look='mom')
