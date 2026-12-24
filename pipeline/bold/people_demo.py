"""Picture sheet of every pose and place: cd pipeline/bold && python3 people_demo.py [out.png]"""
import sys; out = sys.argv[1] if len(sys.argv) > 1 else 'people_demo.png'; sys.argv = sys.argv[:1]
from bkit import *; from people import *; import people
N = 6; names = list(people.POSES); S = cairo.ImageSurface(cairo.FORMAT_RGB24, W * 2, H * 4); C = cairo.Context(S)
def cell(i, f):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); P.c = cairo.Context(s); P.t = 1.3; P.c.set_source_rgb(.03, .035, .04); P.c.paint(); f(); C.set_source_surface(s, (i % 2) * W, (i // 2) * H); C.paint()
def poses(ns):
    for k, n in enumerate(ns): person(170 + k * 265, FLOOR, 400, n, 'you' if k % 3 == 0 else 'white'); text(n.upper(), 170 + k * 265, FLOOR + 70, 48)
def bed(): x, y = bedroom(); lie(x, y, 520)
def sh(): d = shop('CORNER SHOP'); person(330, FLOOR, 420, 'point', 'you'); person(d, FLOOR, 330, 'stand', 'grey')
def cl_(): classroom('WHY?'); [(desk(x, w=300), person(x - 150, FLOOR, 360, 'sit', k)) for x, k in ((500, 'you'), (1000, 'grey'), (1500, 'grey'))]
def of(): office(); chair(800); desk(1080, laptop=True, w=420); person(800, FLOOR, 470, 'sit', 'you')
def st(): street(); person(500, FLOOR, 430, 'run', 'you'); person(1100, FLOOR, 400, 'phone', 'grey'); person(1500, FLOOR, 400, 'slump', 'white', face=-1)
def ki(): kitchen(); person(CX, FLOOR + 40, 460, 'carry', 'you')
for i, f in enumerate((lambda: poses(names[:7]), lambda: poses(names[7:]), bed, sh, cl_, of, st, ki)): cell(i, f)
S.write_to_png(out); print('wrote', out)
