"""m183 The backwards order - 16:9, It Really Happened 24. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # one key, one very red screen
    office(); n = int(lerp(210, 338, eo(seg(t, .1, 1.6)))); desk(560, F, 420); person(330, F, 590, 'stand', look='boss', to='cheer', u=.45 + .3 * math.sin(t * 9), mood=-1); monitor(1270, F, 760, 1, f'-${n}M', '', RED, t, True); keyb(570, F - 158, t)
def keyb(x, y, t):
    if P.glow: return
    frect(x - 120, y - 34, 240, 36, 6, (.80, .83, .88), 1); [frect(x - 110 + 32 * i, y - 28 + 13 * r, 26, 9, 3, RED if (i, r) == (4, 0) and t % .6 < .4 else (.40, .44, .52), 1) for i in range(7) for r in range(2)]
def s1(t):      # one share
    office(); k, a = Q.pop(t, 1, 'one'); y_ = Q.u(t, 1, 'six', .3, .1); person(380, F, 590, 'stand', look='boss', to='point', u=.6 + .2 * math.sin(t * 5), mood=1); share(1130, 440, 560 * max(.02, k), a, .02 * math.sin(t * 4)); text('¥610,000', 1130, 690, 160 * max(.01, y_), GOLD, y_, outline=13)
def s2(t):      # backwards
    office(); g = eio(Q.u(t, 2, 'backwards', .7, .2)); person(300, F, 590, 'stand', look='boss', to='cheer' if g > .5 else 'carry', u=.5 + .2 * math.sin(t * 9), mood=-1 if g > .5 else 0); r_ = math.pi * g; cx, cy = 1140, 500
    [(frect(cx + s * 330 * math.cos(r_) - 270, cy + s * 130 * math.sin(r_) - 100 , 540, 200, 14, (.14, .18, .26), 1), text(w, cx + s * 330 * math.cos(r_), cy + s * 130 * math.sin(r_), 150, c, 1, outline=12)) for s, w, c in ((-1, '1', WHITE), (1, '610,000', GOLD))] if g < 1 else [(frect(cx + s * 330 - 270, cy - 100, 540, 200, 14, (.14, .18, .26), 1), text(w, cx + s * 330, cy, 150, c, 1, outline=12)) for s, w, c in ((-1, '610,000', RED), (1, '1', RED))]
    text('SHARES', cx - 330, 660, 110, WHITE, 1, outline=9); text('YEN EACH', cx + 330, 660, 110, WHITE, 1, outline=9)
def s3(t):      # 41 times the company
    street(); k, a = Q.pop(t, 3, 'forty-one'); building(560, F, 230, 4, 1); r_ = random.Random(2); u = eo(seg(t, S(3), Q(3, 'forty-one') + .3)); [share(1180 + r_.uniform(-190, 190), F - 20 - 11 * i, 200, 1, r_.uniform(-.2, .2), s='') for i in range(int(34 * u))]; text('x41', 1580, 360, 260 * max(.01, k), GOLD, a, outline=17); person(290, F, 540, 'stand', look='boss', to='slump', u=.4 + .2 * math.sin(t * 5), mood=-1)
def s4(t):      # cancel does not work
    office(); c_ = Q.u(t, 4, 'cancel', .2, .1); n = Q.u(t, 4, "didn't", .3, .1); monitor(1280, F, 760, 1, 'ERROR' if n > 0 else 'CANCEL?', '', RED if n > 0 else WHITE, t, True); hit = abs(math.sin(t * 9)) if c_ > 0 else 0; person(400, F, 590, 'stand', look='boss', to='point', u=.45 + .25 * hit, mood=-1); desk(660, F, 330); button(680, F - 152, 190, 1, hit)
def s5(t):      # ten minutes
    office(); u = seg(t, S(5), S(6)); clock(1330, 540, 210, t, 1, WHITE, 6); person(380, F, 590, 'stand', look='boss', to='cheer', u=.5 + .3 * math.sin(t * 9), mood=-1); [note(lerp(640, 1000, (i * .37) % 1) + 60 * math.sin(t * 2 + i), lerp(230, 760, (t * .8 + i / 9) % 1), 150, math.sin(math.pi * ((t * .8 + i / 9) % 1)), .5 * math.sin(t * 3 + i), '') for i in range(9)]
def s6(t):      # a quarter back
    hall(seats=False); g = Q.u(t, 6, 'quarter', .3, .1); gavel(560, 480, 330, 1, abs(math.sin(t * 5)) * (1 - g)); person(270, F, 590, 'stand', look='major', to='point', u=.5 + .2 * math.sin(t * 5), mood=0); pie(1200, 520, 210, g); person(1650, F, 580, 'stand', look='boss', face=-1, to='cheer' if g > 0 else 'think', u=.4 + .2 * math.sin(t * 6), mood=0)
def pie(x, y, r, g):
    if P.glow: return
    c = P.c; circle(x, y, r, (.26, .30, .40), 1); c.new_path(); c.move_to(x + 26 * g, y - 26 * g); c.arc(x + 26 * g, y - 26 * g, r, -math.pi / 2, -math.pi / 2 + math.pi / 2 * max(.01, g)); c.close_path(); rgba(GOLD, 1); c.fill(); text('26%', x + r * .48 + 26 * g, y - r * .42 - 26 * g, 92 * max(.01, g), INK, g)
def s7(t):      # your worst typo
    bedroom(bed_x=-900); g = Q.u(t, 7, 'typo', .3, .1); person(480, F, 600, 'stand', kind='you', to='phone', u=.8 + .05 * math.sin(t * 6)); chat(1200, F, 420, ((-1, 'THANKS', 1), (1, 'LOVE YOU!', max(.01, Q.u(t, 7, 'your', .2, .2)))), 1, 'BOSS'); ring(1200, 520, 260, t, Q(7, 'typo'), .8, RED)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): office(); monitor(560, F, 780, 1, '¥1', '', RED, 1, True); person(140, F, 520, 'stand', look='boss', to='cheer', u=.6, mood=-1)
