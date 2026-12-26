"""m267 The hill that was a pyramid - 16:9, It Really Happened 45. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # hill, then x-ray
    mexico(); hidden(1080, F, 1180, 1, eo(seg(t, .9, 1.9)), t, True); person(300, F, 570, 'stand', look='hiker', to='point', u=.5 + .25 * math.sin(t * 6), mood=1); sparkles(t, 18, GOLD, .7)
def s1(t):      # Spanish build a church
    mexico(); g = eb(Q.u(t, 1, 'church', .4, .2)); hidden(1080, F, 1180, 1, 0, t, False); church(1080, F - 1180 * .40 + 4 - 60 * (1 - g), 190, g) if g > 0 else None; [person(x, F, 570, 'stand', look='spaniard', to='point', u=.5 + .3 * math.sin(t * 7 + x), mood=1) for x in (210, 420)]; sparkles(t, 18, GOLD, .7)
def s2(t):      # no idea
    mexico(); hidden(1080, F, 1180, 1, .55 + .45 * math.sin(t * 5), t, True); person(330, F, 600, 'stand', look='spaniard', to='refuse', u=.45 + .3 * math.sin(t * 7), mood=1); sparkles(t, 18, GOLD, .7)
def s3(t):      # Cholula next to Giza
    mexico(); g = Q.u(t, 3, 'more', .3, .1); hidden(1170, F, 1080, 1, 1, t, False); giza(480, F, 560); person(1720, F, 520, 'stand', look='hiker', face=-1, to='cheer', u=.45 + .3 * math.sin(t * 8), mood=1) if False else person(880, F, 480, 'stand', look='hiker', to='point', u=.4 + .4 * g + .1 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def s4(t):      # tunnels
    k, a = Q.pop(t, 4, 'five'); mexico(); hidden(1100, F, 1200, 1, 1, t, True, eo(seg(t, S(4), S(5)))); person(330, F, 570, 'stand', look='miner', to='carry', u=.6 + .25 * math.sin(t * 9), mood=1); boxed('5 MILES', 1100, 600, 460 * max(.5, k), 150, 110, GOLD, a, 26, edge=INK, fill=INK) if a > 0 else None; sparkles(t, 18, GOLD, .7)
def s5(t):      # pyramid on pyramid on pyramid
    mexico(); u = seg(t, S(5), Q(5, 'one')); [step3(1060, F, 1080 - 340 * i, i, 1 if i == 2 else 1, eo(max(0, min(1, u * 3 - (2 - i))))) for i in range(3)]; person(300, F, 580, 'stand', look='miner', to='cheer', u=.4 + .3 * math.sin(t * 8), mood=1); sparkles(t, 18, GOLD, .7)
def step3(x, y, w, i, a, g):
    if P.glow or g <= 0: return
    h = w * .40; col = ((.84, .66, .42), (.70, .50, .33), (.94, .80, .50))[i]; n = 4; lift = 40 * (1 - g); [frect(x - w / 2 * (1 - j / n * .72), y - h * (j + 1) / n - lift, w * (1 - j / n * .72), h / n - 5, 0, col, g) for j in range(n)]
def s6(t):      # church is still there
    mexico(); hidden(1080, F, 1180, 1, .85, t, False); g = Q.u(t, 6, 'church', .3, .2); stage_glow(1080, F - 540, 220, GOLD, .7); church(1080, F - 468, 190); bellr(1080, 230, t) if False else None; [person(x, F, 560, 'stand', look=l, to='cheer', u=.4 + .3 * math.sin(t * 7 + x), mood=1) for x, l in ((210, 'woman'), (430, 'hiker'))]; sparkles(t, 18, GOLD, .7)
def s7(t):      # you on a little hill
    park(); g = Q.u(t, 7, 'knowing', .3, .1); mound(960, t, g); person(960, F - 130, 470, 'stand', kind='you', to='think', u=.5 + .2 * math.sin(t * 4)); text('?', 1430, 480, 300 * max(.4, g), GOLD, g, outline=18); sparkles(t, 18, GOLD, .7)
def mound(x, t, g):
    if P.glow: return
    path(P.c, [(x - 560, F), (x - 320, F - 40, x - 260, F - 134, x, F - 134), (x + 260, F - 134, x + 320, F - 40, x + 560, F)], (.26, .48, .28), 1); path(P.c, [(x - 640, H + 20), (x - 640, F), (x + 640, F), (x + 640, H + 20)], (.30, .22, .16), 1); [frect(x - 300 + 60 * j, F + 170 - 42 * j, 600 - 120 * j, 40, 0, (.84, .66, .42), .25 + .75 * g) for j in range(4)]
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): mexico(); hidden(590, F, 900, 1, 1, 0, True); person(140, F, 470, 'stand', look='spaniard', to='think', u=.6, mood=0)
