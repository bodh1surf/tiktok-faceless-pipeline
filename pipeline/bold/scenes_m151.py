"""m151 The Iron Nun - 16:9, Started Late 7. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def group(x, y, w, s, a=1.0, hot=False): frect(x - w / 2, y - w * .19, w, w * .38, 14, (.26, .20, .06) if hot else (.12, .16, .24), a); text(s, x, y, w * .27, GOLD if hot else (.84, .88, .94), a)
def s0(t):      # the last board ends before her
    street(); g = Q.u(t, 0, 'nun', .25, .1); [group(330, 290 + 135 * i, 420, s, 1) for i, s in enumerate(('65-69', '70-74', '75-79'))]; group(330, 695, 420, '?', 1, True); stage_glow(960, 470, 330, GOLD, .6); person(960, F, 600, 'stand', look='nunrun', to='point', u=.75 + .1 * math.sin(t * 5), mood=1, face=-1); bicycle(1500, F, 560, 1, t * .3)
def s1(t):      # a priest and a pair of running shoes
    park(); p_ = Q.u(t, 1, 'priest', .3, .1); person(lerp(420, 900, eio(seg(t, S(1), S(1) + 3.2))), F, 580, 'run', look='nun', mood=1); person(1330, F, 600, 'stand', look='priest', a=max(.001, p_), face=-1, to='cheer', u=.35 + .15 * math.sin(t * 6), mood=1); heart(1680, 400, 170 * max(.01, Q.u(t, 1, 'soul', .3, .1)), Q.u(t, 1, 'soul', .3, .1))
def s2(t):      # swim, bike, run
    b, m = Q(2, 'hundred') - .15, Q(2, 'full') - .25
    if t < b: pool(); swimmer(lerp(500, 1200, seg(t, S(2), b)), F + 20, 520, 'swim', t)
    elif t < m: trail(u=.25 * (t - b)); bicycle(700, F, 660, 1, t, lambda x, y: person(x - 6, F - 150, 540, 'sit', look='nunrun', to='carry', u=.72, mood=0)); k, a = Q.pop(t, 2, 'twelve'); text('112', 1430, 330, 300 * max(.01, k), GOLD, a, outline=17); text('MILES', 1430, 540, 150, WHITE, a, outline=11)
    else: street(); person(480 + 110 * (t - m), F, 580, 'run', look='nunrun', mood=0); [cone(x, F, 110) for x in (260, 1720)]; k, a = Q.pop(t, 2, 'marathon'); text('26 MILES', 1400, 400, 200 * max(.01, k), GOLD, a, outline=15)
def s3(t):      # seventeen hours
    street(); k, a = Q.pop(t, 3, 'seventeen'); clock(1060, 470, 270, t, 1, WHITE, 6); text('17 H', 1580, 460, 260 * max(.01, k), RED, a, outline=16); person(420, F, 580, 'stand', look='nunrun', to='think', u=.6, mood=0)
def s4(t):      # a new board, just for her
    beach(); g = Q.u(t, 4, 'opened', .35, .1); e = Q.u(t, 4, 'eighty', .3, .1); n = Q.u(t, 4, 'group', .3, .1); person(520, F, 590, 'stand', look='nunrun', to='cheer' if g > 0 else None, u=.5 + .2 * math.sin(t * 7), mood=1); text('82', 860, 380, 260, GOLD, e * (1 - n), outline=16)
    if n > 0: group(1230, 400, 560, '80+' if g > 0 else 'NONE', 1, g > 0); [ln(1230 + q * 200, 505, 1230 + q * 200, F, (.44, .34, .24), 1, 16) for q in (-1, 1)]
    person(1700, F, 560, 'stand', look='boss', face=-1, to='point' if g > 0 else 'think', u=.7, mood=1 if g > 0 else 0)
def s5(t):      # 28 minutes to spare
    street(); u = eio(seg(t, S(5), Q(5, 'minutes') + .2)); finish(1060, F, 640, 560, top='16:32'); person(lerp(420, 1060, u), F, 400, 'run' if u < .98 else 'cheer', look='nunrun', u=.5, mood=1); [person(x, F, 500, 'cheer', look=l, face=-1, mood=1) for x, l in ((1560, 'priest'), (1760, 'friend'))]; k, a = Q.pop(t, 5, 'twenty'); text('28 MIN', 350, 300, 190 * max(.01, k), ACC, a, outline=14); sparkles(t, 18, GOLD, .7) if u > .9 else None
def s6(t):      # the Iron Nun
    hall(seats=False); stage_glow(760, 470, 380, GOLD, .8); person(760, F, 620, 'stand', look='nunrun', to='cheer', u=.55 + .2 * math.sin(t * 6), mood=1); bicycle(1420, F, 660, 1, t * .4); medal(330, 500, 220 * max(.05, Q.u(t, 6, 'iron', .3, .1)), Q.u(t, 6, 'iron', .3, .1), '1')
def s7(t):      # no coach, no watch
    trail(u=.12 * (t - S(7))); person(560, F, 590, 'run', look='nunrun', mood=1); g, w = Q.u(t, 7, 'coach', .3, .1), Q.u(t, 7, 'watch', .3, .1); person(1060, F, 560, 'stand', look='engineer', face=-1, a=max(.001, eo(seg(t, S(7), S(7) + .3))), mood=0); cross(1060, 500, 190, g, RED, 1, 36) if g > 0 else None; watch(1620, 470, 250 * max(.02, eo(seg(t, S(7) + .3, S(7) + .6))), 1, '6:15'); cross(1620, 470, 180, w, RED, 1, 36) if w > 0 else None
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): street(); stage_glow(280, F - 280, 300, GOLD, .5); bicycle(700, F, 540, 1, 1); person(280, F, 560, 'stand', look='nunrun', to='cheer', u=.5, mood=1)
