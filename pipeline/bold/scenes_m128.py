"""m128 One handwritten note doubled survey replies - 9:16, What People Really Do 22."""
from bkit import *
from people import *
from props import *
TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); init = Q.init; S = Q.S
YEL = (.98, .90, .35)

def survey(x, y, w, a=1.0, note=0, rot=0.0):
    """page of questions; note 0 none, 1 handwritten line, 2 sticky note"""
    h = w * 1.3
    with at(x, y, 1):
        frect(x - w / 2, y - h / 2, w, h, 6, (.95, .94, .90), a)
        for i in range(7): ln(x - w * .38, y - h * .38 + i * h * .08, x + w * .38, y - h * .38 + i * h * .08, (.70, .70, .72), a, max(3, w * .014))
    if note == 1:
        shape([('M', x - w * .30, y + h * .36), ('C', x - w * .20, y + h * .30, x - w * .10, y + h * .42, x, y + h * .35), ('C', x + w * .10, y + h * .30, x + w * .18, y + h * .40, x + w * .28, y + h * .34)], None, a, (.15, .25, .65), max(5, w * .018), False)
    if note == 2:
        frect(x + w * .05, y + h * .06, w * .42, w * .42, 4, YEL, a); shape([('M', x + w * .10, y + h * .17), ('C', x + w * .18, y + h * .12, x + w * .26, y + h * .22, x + w * .42, y + h * .15)], None, a, (.30, .25, .05), max(4, w * .012), False)
def bar(x, y, w, h, frac, col, a=1.0, s=''):
    frect(x, y - h, w, h, 10, (.16, .17, .22), a); frect(x, y - h * frac, w, h * frac, 10, col, a)
    if s: text(s, x + w / 2, y - h * frac - 60, 90, col, a, outline=8)
def s0(t):
    office(); k, a = pop(t, .3); person(230, F, 520, 'stand', 'you', to='point', u=.8); survey(760, 880, 320 * k, a, 2)
    with at(CX, 640, k): text('x2', CX, 640, 230, GOLD, a, outline=15)
def s1(t):
    office(); k, a = Q.pop(t, 1, 'professor'); person(230, F, 520, 'stand', look='boss', to='carry', u=.7); [survey(560 + i * 120, 900 - i * 30, 260 * k, a, i % 3, .05 * i) for i in range(3)]
def s2(t):
    street(); k, a = Q.pop(t, 2, 'random'); u = eo(seg(t, S(2), S(2) + .4)); person(230, F, 520, 'stand', 'you', to='point', u=.7); mailbox(780, F - 10, 300 * u, 1)
    for i in range(5): oval(520 + i * 120, 740 + 15 * math.sin(t * 2 + i), 56 * u, 38 * u, (.95, .94, .90), 1)
def s3(t):
    office(); k, a = Q.pop(t, 3, 'thirty'); person(230, F, 520, 'stand', 'you', to='point', u=.7); survey(500, 720, 240, 1, 0); bar(740, 1280, 150, 560, .36 * eo(seg(t, S(3) + .3, S(3) + 1.5)), (.86, .90, .98), 1, '36%')
def s4(t):
    office(); k, a = Q.pop(t, 4, 'forty'); person(230, F, 520, 'stand', 'you', to='point', u=.7); survey(500, 720, 240, 1, 1); bar(740, 1280, 150, 560, .48 * eo(seg(t, S(4) + .3, S(4) + 1.5)), (.35, .60, .90), 1, '48%')
def s5(t):
    office(); k, a = Q.pop(t, 5, 'sticky'); person(230, F, 520, 'stand', 'you', to='point', u=.7); survey(500, 720, 240, 1, 2); bar(740, 1280, 150, 560, .76 * eo(seg(t, S(5) + .3, S(5) + 1.5)), GOLD, 1, '75%+')
def s6(t):
    office(); k, a = Q.pop(t, 6, 'square'); stage_glow(CX, 840, 520, GOLD, .4 * a); person(230, F - 90, 480, 'stand', 'you', to='point', u=.7)
    survey(700, 820, 300, 1, 0); frect(700 - 150 * k + 30, 780, 300 * k, 300 * k, 6, YEL, a)
def s7(t):
    office(); k, a = Q.pop(t, 7, 'person'); stage_glow(CX, 840, 520, GOLD, .5 * a); person(230, F - 90, 480, 'stand', 'you', to='carry', u=.7)
    frect(600, F - 330, 320, 220, 14, (.45, .47, .52), 1); frect(640, F - 360, 240, 40, 6, (.90, .90, .92), 1); text('PRINTER', 760, F - 220, 60, WHITE, 1, outline=0)
    cross(760, F - 220, 230 * eo(seg(t, S(7) + .3, S(7) + 1.0)), 1, RED, 1, 22); pencil(820, 800, 360 * k, a, -.6)
def cover(F, T):
    office(); stage_glow(CX, F - 500, 520, GOLD, .4); survey(CX + 60, F - 360, 340, 1, 2); person(170, F, 560, 'stand', 'you', to='point', u=.8)
def _w(f):
    def g(t):
        P.c.save(); P.c.translate(26 * math.sin(t * 2.1), 12 * math.sin(t * 1.6)); P.c.scale(1 + .02 * math.sin(t * 1.3), 1 + .02 * math.sin(t * 1.3)); f(t); P.c.restore()
        sparkles(t, 10, WHITE, .35)
    return g
SCENES = [_w(f) for f in (s0, s1, s2, s3, s4, s5, s6, s7)]
