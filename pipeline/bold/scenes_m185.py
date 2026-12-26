"""m185 The fairy photos - 16:9, It Really Happened 25. True: sources in script.json facts."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S

def s0(t):      # girls, fairies, and a famous man
    glade(); person(420, F, 560, 'stand', look='elsie', to='point', u=.45 + .15 * math.sin(t * 5), mood=1); person(640, F, 430, 'stand', look='frances', to='cheer', u=.4 + .15 * math.sin(t * 6), mood=1); [fairy(890 + 190 * i, F - 40 - 60 * abs(math.sin(t * 2.4 + i)), 230, 1, t + i, col=((.96, .80, .90), (.80, .88, .98))[i % 2]) for i in range(2)]; person(1540, F, 600, 'stand', look='doyle', face=-1, to='cheer', u=.4 + .2 * math.sin(t * 7), mood=1)
def s1(t):      # sixteen and nine
    glade(); a_, b = Q.pop(t, 1, 'sixteen'), Q.pop(t, 1, 'nine'); f = Q.u(t, 1, 'fairies', .4, .1); person(480, F, 540, 'stand', look='elsie', mood=1, to='point', u=.4 * f + .1 * math.sin(t * 5)); person(880, F, 420, 'stand', look='frances', mood=1, to='point', u=.4 * f + .1 * math.sin(t * 6)); text('16', 690, 420, 210 * max(.01, a_[0]), GOLD, a_[1], outline=16); text('9', 1080, 480, 210 * max(.01, b[0]), GOLD, b[1], outline=16); [fairy(1330 + 190 * i, F - 60 - 50 * math.sin(t * 2 + i), 220, f, t + i) for i in range(2)]
def s2(t):      # the camera
    glade(); g = Q.u(t, 2, 'photos', .3, .1); fl = max(0, 1 - 3 * abs(t - Q(2, 'photos') + .3)); person(380, F, 540, 'stand', look='elsie', to='point', u=.4 + .15 * math.sin(t * 5), mood=1); oldcamera(720, F, 260, 1, fl); person(1080, F, 420, 'stand', look='frances', face=-1, to='cheer', u=.35 + .15 * math.sin(t * 7), mood=1); fairyphoto(1500, 480, 420 * max(.02, g), g, .05 * math.sin(t * 3), t)
def s3(t):      # paper on hatpins
    glade(); p_ = Q.u(t, 3, 'paper', .3, .1); h_ = Q.u(t, 3, 'hatpins', .3, .1); [fairy(700 + 330 * i, F - 90, 330, 1, t * .3 + i, h_ > 0, rot=.35 * math.sin(t * 3 + i) * p_, col=((.96, .80, .90), (.80, .88, .98), (.98, .90, .70))[i]) for i in range(3)]; person(330, F, 540, 'stand', look='elsie', to='point', u=.4 + .2 * math.sin(t * 6), mood=1); person(1640, F, 420, 'stand', look='frances', face=-1, to='cheer', u=.4 + .2 * math.sin(t * 7), mood=1)
def s4(t):      # Conan Doyle believed it
    livingroom(night=1); b = Q.u(t, 4, 'believed', .3, .1); m = Q.u(t, 4, 'magazine', .3, .1); person(520, F, 610, 'stand', look='doyle', to='cheer' if b > 0 else 'think', u=.45 + .2 * math.sin(t * 7), mood=1); fairyphoto(1130, 470, 460, 1 - m, .04 * math.sin(t * 3), t) if m < 1 else None; mag(1180, 480, 400 * max(.02, m), t) if m > 0 else None
def mag(x, y, w, t):
    if P.glow: return
    with on_(x, y, .04 * math.sin(t * 3)): frect(-w * .42, -w * .60, w * .84, w * 1.20, 6, (.90, .85, .72), 1); frect(-w * .42, -w * .60, w * .84, w * .25, 6, (.62, .18, .20), 1); text('FAIRIES!', 0, -w * .47, fit('FAIRIES!', w * .74, w * .24), WHITE, 1); fairyphoto(0, w * .12, w * .66, 1, 0, t)
def s5(t):      # too embarrassed
    livingroom(); g = Q.u(t, 5, 'embarrassed', .3, .1); person(620, F, 570, 'stand', look='elsie', to='slump', u=.3 + .25 * math.sin(t * 5), mood=-1); person(930, F, 460, 'stand', look='frances', face=-1, to='slump', u=.3 + .25 * math.sin(t * 5 + 1), mood=-1); newspaper(1430, 480, 400, 1, 'FAIRIES!', .05 * math.sin(t * 3)); sparkles(t, 18, GOLD, .7)
def s6(t):      # sixty years
    livingroom(); u = eio(seg(t, S(6) + .1, Q(6, 'years') + .1)); old = u > .5; person(430, F, 560, 'stand', look='gran' if old else 'elsie', to='refuse', u=.4 + .2 * math.sin(t * 5), mood=0); person(720, F, 540 if old else 440, 'stand', look='granny' if old else 'frances', face=-1, to='refuse', u=.4 + .2 * math.sin(t * 5 + 1), mood=0); cal_stack(1330, 520, 300, 6, 1, 'YEARS', f'{int(lerp(44, 60, u))}')
def s7(t):      # the last one was real
    glade(); g = Q.u(t, 7, 'real', .3, .15); person(480, F, 560, 'stand', look='granny', to='cheer' if g > 0 else 'point', u=.5 + .2 * math.sin(t * 6), mood=1); fairyphoto(1010, 480, 440, 1, .03 * math.sin(t * 3), t); stage_glow(1500, 480, 260, GOLD, .8 * g); fairy(1500, 620 - 50 * math.sin(t * 2.2), 300, max(.001, g), t)
SCENES = [s0, s1, s2, s3, s4, s5, s6, s7]
def cover(F, T): glade(); person(200, F, 520, 'stand', look='elsie', to='point', u=.5, mood=1); person(390, F, 400, 'stand', look='frances', to='cheer', u=.4, mood=1); fairy(640, F - 40, 300, 1, 1); fairy(860, F - 110, 250, 1, 2, col=(.80, .88, .98))
