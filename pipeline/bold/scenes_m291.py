"""m291 A hundred trillion dollars - 16:9, The Real Price 23. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def st(x, t, look, h=570, face=1, to='point', m=1, u=None, base=F): return person(x, base, h, 'stand', look=look, face=face, to=to, u=.45 + .3 * math.sin(t * 7 + x) if u is None else u, mood=m)
def big(s, x, y, w, sz, k, a, col=GOLD): text(s, x, y, fit(s, w, sz) * max(.4, k), col, a, outline=18) if a > 0 else None
def s0(t):      # giant note, one loaf
    shop('MARKET'); zimnote(1070, 440, 860, 1, .02 * math.sin(t * 3)); loaf(1070, F, 210); st(330, t, 'harare', 590, 1, 'refuse', -1); sparkles(t, 26, GOLD, .8)
def s1(t):      # doubling
    shop('MARKET'); n = min(6, int(7 * seg(t, S(1), S(2)))); loaf(1000, F, 330); k = 1 + .12 * (1 - (7 * seg(t, S(1), S(2))) % 1); sign(1430, 520, 500 * k, 'Z$' + str(2 ** n), 1, rot=.03 * math.sin(t * 5)); st(380, t, 'harare2', 590, 1, 'refuse', -1); sparkles(t, 26, GOLD, .8)
def s2(t):      # printing
    factory(); press(860, F, 500, 1, t); g = seg(t, S(2), S(3)); [zimnote(1500 + 10 * i, F - 40 - 62 * i, 440, 1, .04 * (i % 2), s) for i, s in enumerate(('1 MILLION', '1 BILLION', '10 TRILLION')[:1 + int(2.99 * g)])]; st(370, t, 'harare3', 590, 1, 'push', 0, .5 + .3 * math.sin(t * 8)); sparkles(t, 26, GOLD, .8)
def s3(t):      # all the zeros
    queue_bank(); g = eo(seg(t, S(3), Q(3, 'trillion'))); s = '100,000,000,000,000'; n = 3 + int(16 * g); zimnote(1080, 560, 700, 1, .02 * math.sin(t * 3)); text(s[:n], 1080, 330, fit(s, 1240, 150), GOLD, 1, outline=16); st(330, t, 'harare', 580, 1, 'point', 0); sparkles(t, 26, GOLD, .8)
def s4(t):      # worth thirty
    queue_bank(); k, a = Q.pop(t, 4, 'thirty'); zimnote(860, 470, 560, 1, -.03 + .02 * math.sin(t * 3)); text('=', 1230, 470, 200, WHITE, a, outline=14); big('US$30', 1530, 470, 420, 230, k, a); st(350, t, 'harare2', 580, 1, 'think', -1); sparkles(t, 26, GOLD, .8)
def s5(t):      # the queue
    queue_bank(); [person(1240 - 235 * i + 8 * math.sin(t * 3 + i), F, 560 - 10 * (i % 2), 'stand', look=l, to='think' if i % 2 else 'refuse', u=.3 + .2 * math.sin(t * 5 + i * 2), mood=-1) for i, l in enumerate(('harare', 'harare2', 'harare3', 'planthand', 'ernestine'))]; g = eb(Q.u(t, 5, 'bread', .3, .1)); loaf(1640, 640, 230 * max(.02, g)) if g > 0 else None; sparkles(t, 26, GOLD, .8)
def s6(t):      # your own bill
    kitchen(); g = Q.u(t, 6, 'bad', .3, .1); groceries(1010, F, 420); receipt(1440, 520, 320, 1, '$64', .04 * math.sin(t * 3)); person(480, F, 610, 'stand', kind='you', to='cheer', u=.35 + .3 * math.sin(t * 6)); sparkles(t, 26, GOLD, .8)
SCENES = [s0, s1, s2, s3, s4, s5, s6]
def cover(F, T): shop('MARKET'); zimnote(560, F - 330, 720, 1, -.03); loaf(760, F, 230); person(190, F, 380, 'stand', look='harare', to='refuse', u=.6, mood=-1)
