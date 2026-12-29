"""m293 The rabbit story - 16:9, Started Late 17. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def s0(t):      # desk job, rabbit on the desk
    office(); desk(1080, F, 640); papers(860, F - 152, 200); rabbit(1180, F - 150, 330, 1, t, -1); st(470, t, 'adams', 600, 1, 'cheer'); sparkles(t, 26, GOLD, .8)
def s1(t):      # the ministry
    office(); desk(1040, F, 640); g = seg(t, S(1), S(2)); [folder(860 + 180 * (i % 3), F - 230 - 60 * (i // 3), 170, 1, '') for i in range(1 + int(5 * g))]; sign(1560, 440, 420, 'HOUSING', 1); st(420, t, 'adams', 600, 1, 'think', -1); sparkles(t, 26, GOLD, .8)
def s2(t):      # story in the car
    trail(1, t * .12) if False else farm(); x = 830 + 40 * math.sin(t * .9); cabrio(x, F, 1000, (dict(look='juliet', to='cheer', u=.4 + .3 * math.sin(t * 6), mood=1), dict(look='adams', to='talk', u=.5 + .3 * math.sin(t * 7), mood=1)), 1, 1, t * 5, (.30, .50, .66), person, t); g = eb(Q.u(t, 2, 'story', .3, .1)); rabbit(1620, F, 330 * max(.6, g), 1, t, -1, hop=1); sparkles(t, 26, GOLD, .8)
def s3(t):      # a new one please
    livingroom(); g = Q.u(t, 3, 'completely', .3, .1); st(1180, t, 'juliet', 460, -1, 'cheer'); st(1440, t, 'rosamond', 400, -1, 'cheer'); person(520, F, 590, 'stand', look='adams', to='think', u=.4 + .25 * math.sin(t * 5), mood=1); bubble('A NEW ONE!', 1370, 330 + 4 * math.sin(t * 4), 480, 130, max(.02, g), tail=-1) if False else (boxed('A NEW ONE!', 1330, 290, 480, 120, 90, INK, g, 24, edge=WHITE, fill=WHITE) if g > 0 else None); sparkles(t, 26, GOLD, .8)
def s4(t):      # seven no's
    office(); g = seg(t, Q(4, 'seven') - .1, Q(4, 'down')); n = int(7.99 * g); st(330, t, 'adams', 590, 1, 'refuse', -1); [note7(740 + 270 * (i % 4) + 135 * (i // 4), 420 + 215 * (i // 4), t, i) for i in range(n)]; typewriter(1100, F, 380, 1, t) if n == 0 else None; sparkles(t, 26, GOLD, .8)
def note7(x, y, t, i):
    if P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(.06 * math.sin(i * 2 + t * 2)); frect(-105, -88, 210, 176, 6, (.95, .94, .90), 1); text('NO', 0, 0, 124, RED, 1); c.restore()
def s5(t):      # on sale
    livingroom(window=False); g = eb(Q.u(t, 5, 'down', .35, .15)); stage_glow(1110, 520, 300, GOLD, .5); tome(1080, F, 330 * max(.6, g), 1, 'WATERSHIP|DOWN', (.24, .42, .30)); rabbit(1450, F, 340, 1, t, -1); st(450, t, 'adams', 600, 1, 'cheer'); sparkles(t, 26, GOLD, .8)
def s6(t):      # millions
    street(); k, a = Q.pop(t, 6, 'millions'); [(person(x, F, 560, 'stand', look=l, face=f, to='carry', u=.6 + .15 * math.sin(t * 6 + x), mood=1), book(x + f * 170, 590 + 8 * math.sin(t * 5 + x), .9)) for x, l, f in ((230, 'woman', 1), (1650, 'student', -1))]; big('MILLIONS', 940, 380, 820, 230, k, a); [tome(720 + 220 * i, F, 170, 1, '', ((.24, .42, .30), (.60, .28, .24), (.24, .36, .56))[i]) for i in range(3)]; sparkles(t, 26, GOLD, .8)
def s7(t):      # your turn
    bedroom(bed_x=1300); person(470, F, 610, 'stand', kind='you', to='talk', u=.5 + .3 * math.sin(t * 6)); rabbit(830, F, 330, 1, t, 1, hop=.6); sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): office(); desk(620, F, 560); rabbit(660, F - 150, 420, 1, 0, -1); person(200, F, 540, 'stand', look='adams', to='point', u=.7, mood=1)
