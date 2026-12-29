"""Objects you can name at a glance. In a scenes file: from props import *   (after bkit and people)
Every one takes (x, y, w): x = middle, y = the ground or shelf it stands on, w = width in pixels; a = opacity. See them all: python3 people_demo.py /tmp/demo.png
Draw a new object here, not inside a scenes file, and add it to people_demo.py. If a stranger can't name it with the captions off, redraw it.
shoe, shoes, wallet, van, car2, groceries, plates, sink, tin, receipt, photo, table, meal, tv, sofa, remote, cal_page, cal_stack, key, pencil, mug, tshirt, note, gift, phone_call, building, train,
tome (book cover), books (stack), notebook (open, writes itself), mailbox, stove, pan, dish, chicken, eggs, cupdown, tipjar, trunk, signpost, papers, medal, ladder, plant, laptop2, newspaper, guitar, ball, dog"""
import contextlib
from bkit import *

class _u:
    """draw in units of w, origin at (x, y)."""
    def __init__(s, x, y, w, rot=0.0): s.a = (x, y, w, rot)
    def __enter__(s): c = P.c; c.save(); c.translate(s.a[0], s.a[1]); c.rotate(s.a[3]); c.scale(s.a[2], s.a[2])
    def __exit__(s, *e): P.c.restore()
def shape(cmds, fill, a=1.0, line=None, lw=.0, close=True):
    """cmds: [('M', x, y), ('L', x, y), ('C', x1, y1, x2, y2, x, y), ...]"""
    if a <= .01 or P.glow: return
    c = P.c; c.new_path(); xs = []; ys = []
    for k, *v in cmds:
        (c.move_to if k == 'M' else c.line_to if k == 'L' else c.curve_to)(*v); xs += v[0::2]; ys += v[1::2]
    if close: c.close_path()
    if fill: lit(fill, min(ys), max(ys), a, .15); c.fill_preserve(); logbox('shape', min(xs), min(ys), max(xs), max(ys), a)
    if line: rgba(line, a); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.new_path()
def oval(x, y, rx, ry, col, a=1.0, line=None, lw=.0):
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore()
    if col: lit(col, y - ry, y + ry, a, .10); c.fill_preserve(); logbox('oval', x - rx, y - ry, x + rx, y + ry, a)
    if line: rgba(line, a); c.set_line_width(lw); c.stroke()
    c.new_path()
INK = (.10, .10, .12); CREAM = (.94, .91, .80); BROWN = (.45, .29, .17); TAN = (.76, .57, .35)
def shade(col, k): return tuple(min(1, v * k) for v in col)

def shoe(x, y, w, col=RED, a=1.0, face=1, rot=0.0):
    """a trainer seen from the side, toe towards face."""
    shadow(x, y, w, a)
    with _u(x, y, w, rot):
        P.c.scale(face, 1)
        shape([('M', -.46, -.10), ('L', -.47, -.44), ('C', -.47, -.52, -.40, -.52, -.36, -.47), ('C', -.30, -.41, -.20, -.41, -.13, -.50), ('L', -.02, -.52), ('C', .04, -.40, .12, -.33, .24, -.30), ('C', .40, -.27, .48, -.20, .48, -.10)], col, a)
        shape([('M', .28, -.10), ('C', .28, -.20, .33, -.27, .38, -.265), ('C', .45, -.24, .48, -.18, .48, -.10)], (.96, .96, .94), a)            # toe cap
        shape([('M', -.46, -.10), ('L', -.465, -.32), ('C', -.38, -.30, -.33, -.20, -.32, -.10)], shade(col, .66), a)                            # heel
        shape([('M', -.49, -.12), ('L', .49, -.12), ('C', .53, -.06, .51, 0, .46, 0), ('L', -.44, 0), ('C', -.50, 0, -.51, -.06, -.49, -.12)], (.97, .97, .95), a)
        shape([('M', -.48, -.055), ('L', .50, -.055)], None, a, (.72, .72, .72), .014, False)
        for i in range(4): u = i / 3; shape([('M', lerp(-.05, .17, u), lerp(-.47, -.335, u)), ('L', lerp(-.13, .07, u), lerp(-.38, -.25, u))], None, a, (.98, .98, .96), .026, False)
        shape([('M', -.06, -.50), ('C', -.10, -.64, -.24, -.60, -.10, -.50), ('C', .02, -.64, .12, -.58, -.06, -.50)], None, a, (.98, .98, .96), .018, False)   # bow
def shoes(x, y, w, col=RED, a=1.0, face=1):
    shoe(x + face * w * .16, y - w * .05, w * .72, shade(col, .75), a, face); shoe(x - face * w * .10, y, w * .76, col, a, face)
def wallet(x, y, w, a=1.0, cash=0, pic=False, col=BROWN):
    """folded leather wallet standing on y. cash = notes showing, pic = a photo in the window."""
    shadow(x, y, w, a)
    with _u(x, y, w):
        for i in range(cash): shape([('M', -.40 + .05 * i, -.40), ('L', -.40 + .05 * i, -.78 + .05 * i), ('L', .34 + .04 * i, -.78 + .05 * i), ('L', .34 + .04 * i, -.40)], shade(ACC, .62 + .12 * i), a, INK, .010); oval(-.02 + .045 * i, -.70 + .05 * i, .05, .035, shade(ACC, .35), a)
        shape([('M', -.5, -.03), ('L', -.5, -.62), ('C', -.5, -.66, -.47, -.67, -.44, -.67), ('L', .44, -.67), ('C', .48, -.67, .5, -.65, .5, -.62), ('L', .5, -.03), ('C', .5, 0, .48, 0, .46, 0), ('L', -.46, 0), ('C', -.49, 0, -.5, -.01, -.5, -.03)], col, a, shade(col, 1.5), .012)
        c = P.c
        if not P.glow and a > .01: c.set_dash([.03, .02]); shape([('M', -.45, -.05), ('L', -.45, -.62), ('L', .45, -.62), ('L', .45, -.05), ('L', -.45, -.05)], None, a, shade(col, 1.9), .009, False); c.set_dash([])
        if pic: shape([('M', -.20, -.54), ('L', .20, -.54), ('L', .20, -.12), ('L', -.20, -.12)], CREAM, a, (1, 1, 1), .02); oval(0, -.38, .075, .085, (.45, .30, .22), a); shape([('M', -.13, -.12), ('C', -.13, -.30, .13, -.30, .13, -.12)], (.55, .42, .62), a)
        else: shape([('M', .28, -.42), ('L', .54, -.42), ('L', .54, -.24), ('L', .28, -.24)], shade(col, 1.25), a, shade(col, 1.6), .010); oval(.35, -.33, .025, .025, GOLD, a)
def _wheel(x, y, r, a, t=0.0):
    oval(x, y, r, r, (.13, .13, .15), a, (.55, .55, .58), r * .10); oval(x, y, r * .48, r * .48, (.70, .71, .74), a)
    for k in range(3): q = t + k * 2.094; shape([('M', x, y), ('L', x + math.cos(q) * r * .44, y + math.sin(q) * r * .44)], None, a, INK, r * .10, False)
def van(x, y, w, a=1.0, face=1, col=(.93, .92, .88), roll=0.0, sign='MOVING'):
    """removal van, front towards face."""
    shadow(x, y, w, a)
    with _u(x, y, w):
        P.c.scale(face, 1)
        shape([('M', -.5, -.09), ('L', -.5, -.54), ('L', .19, -.54), ('L', .19, -.09)], col, a, INK, .008)
        shape([('M', .20, -.09), ('L', .20, -.40), ('L', .35, -.40), ('C', .38, -.40, .40, -.36, .42, -.27), ('L', .48, -.23), ('C', .50, -.22, .50, -.20, .50, -.18), ('L', .50, -.09)], (.88, .32, .24), a, INK, .008)
        shape([('M', .25, -.36), ('L', .34, -.36), ('C', .36, -.35, .375, -.31, .385, -.26), ('L', .25, -.26)], (.62, .80, .88), a, INK, .006)
        shape([('M', -.5, -.11), ('L', .5, -.11), ('L', .5, -.07), ('L', -.5, -.07)], (.26, .27, .30), a); oval(.485, -.15, .018, .022, GOLD, a)
        for wx in (-.32, .34): _wheel(wx, -.075, .075, a, roll)
    if sign: text(sign, x - face * w * .155, y - w * .33, fit(sign, w * .56, w * .13), (.80, .28, .20), a)
def car2(x, y, w, col=(.30, .52, .78), a=1.0, face=1, roll=0.0):
    shadow(x, y, w, a)
    with _u(x, y, w):
        P.c.scale(face, 1)
        shape([('M', -.5, -.09), ('L', -.49, -.22), ('C', -.48, -.26, -.42, -.27, -.36, -.28), ('C', -.28, -.38, -.22, -.42, -.12, -.42), ('L', .08, -.42), ('C', .17, -.42, .23, -.34, .30, -.27), ('C', .40, -.26, .48, -.23, .49, -.17), ('L', .5, -.09)], col, a, INK, .006)
        shape([('M', -.28, -.28), ('C', -.23, -.35, -.19, -.38, -.12, -.38), ('L', -.05, -.38), ('L', -.05, -.28)], (.72, .86, .92), a); shape([('M', -.02, -.38), ('L', .07, -.38), ('C', .13, -.38, .17, -.33, .22, -.28), ('L', -.02, -.28)], (.72, .86, .92), a)
        shape([('M', -.5, -.11), ('L', .5, -.11), ('L', .5, -.07), ('L', -.5, -.07)], shade(col, .55), a); oval(.475, -.19, .02, .022, GOLD, a); oval(-.485, -.20, .012, .024, RED, a)
        for wx in (-.29, .29): _wheel(wx, -.08, .082, a, roll)
def groceries(x, y, w, a=1.0):
    """paper bag with a baguette and a milk carton sticking out."""
    shadow(x, y, w, a)
    with _u(x, y, w):
        shape([('M', -.30, -.95), ('C', -.30, -1.62, -.08, -1.70, -.06, -1.52), ('L', -.02, -.95)], (.86, .62, .30), a, (.60, .40, .18), .02)
        for i in range(3): shape([('M', -.25 + .02 * i, -1.12 - .16 * i), ('L', -.10 + .01 * i, -1.20 - .16 * i)], None, a, (.98, .84, .58), .03, False)
        shape([('M', .06, -.95), ('L', .06, -1.32), ('L', .13, -1.46), ('L', .31, -1.46), ('L', .38, -1.32), ('L', .38, -.95)], (.95, .96, .98), a, (.35, .55, .80), .02); shape([('M', .06, -1.24), ('L', .38, -1.24), ('L', .38, -1.08), ('L', .06, -1.08)], (.30, .55, .85), a)
        shape([('M', -.46, 0), ('L', -.50, -1.02), ('L', -.38, -.96), ('L', -.25, -1.03), ('L', -.12, -.96), ('L', 0, -1.03), ('L', .12, -.96), ('L', .25, -1.03), ('L', .38, -.96), ('L', .50, -1.02), ('L', .46, 0)], (.74, .55, .34), a, (.52, .37, .21), .02)
        shape([('M', .30, 0), ('L', .36, -.93), ('L', .50, -1.02), ('L', .46, 0)], (.62, .45, .27), a)
def plates(x, y, w, n=4, a=1.0):
    shadow(x, y, w, a)
    for i in range(n): oval(x, y - w * (.06 + .085 * i), w * .5, w * .085, (.95, .95, .93), a, (.62, .66, .72), w * .012)
    oval(x, y - w * (.06 + .085 * (n - 1)), w * .30, w * .045, (.84, .86, .88), a)
def sink(x, y, w, a=1.0, t=0.0):
    """a full sink set in a worktop at height y: tap, water, bubbles and a plate."""
    with _u(x, y, w):
        shape([('M', .0, -.02), ('L', .0, -.42), ('C', .0, -.60, .24, -.60, .24, -.42), ('L', .24, -.36)], None, a, (.74, .77, .80), .055, False)
        shape([('M', .24, -.34), ('L', .24, .0)], None, a, (.55, .78, .92), .03, False)
        oval(-.26, -.10, .19, .19, (.95, .95, .93), a, (.62, .66, .72), .014); oval(-.26, -.10, .11, .11, (.86, .88, .90), a)
        shape([('M', -.5, 0), ('L', .5, 0), ('L', .44, .26), ('L', -.44, .26)], (.62, .66, .70), a, (.82, .84, .87), .016)
        for i in range(9): r = random.Random(i); oval(-.40 + .10 * i, -.005 - .02 * r.random() - .015 * math.sin(t * 2 + i), .045 + .03 * r.random(), .045 + .03 * r.random(), (.93, .97, 1.0), a * .95)
def tin(x, y, w, a=1.0, openp=0.0, inside='receipt'):
    """round cookie tin; openp lifts the lid."""
    shadow(x, y, w, a)
    with _u(x, y, w):
        if openp > .15 and inside == 'receipt':
            q = eo(openp); shape([('M', -.12, -.30), ('L', -.16, -.42 - .22 * q), ('L', .12, -.46 - .22 * q), ('L', .15, -.30)], CREAM, a, INK, .008)
            for i in range(3): shape([('M', -.09, -.38 - .07 * i * q), ('L', .07 - .02 * i, -.395 - .07 * i * q)], None, a, (.35, .32, .25), .012, False)
        shape([('M', -.48, -.36), ('L', -.48, -.06), ('C', -.40, .03, .40, .03, .48, -.06), ('L', .48, -.36)], (.16, .30, .55), a, (.80, .70, .38), .014)
        shape([('M', -.48, -.27), ('C', -.40, -.19, .40, -.19, .48, -.27)], None, a, (.92, .76, .32), .022, False); shape([('M', -.48, -.10), ('C', -.40, -.02, .40, -.02, .48, -.10)], None, a, (.92, .76, .32), .022, False)
        for cx in (-.27, 0, .27):
            oval(cx, -.125, .075, .060, (.82, .60, .34), a)
            for k in range(4): oval(cx - .035 + .024 * k, -.14 + .022 * (k % 2) * 1.4, .010, .010, (.35, .20, .10), a)
        if openp < .15: oval(0, -.36, .50, .085, (.20, .37, .66), a, (.80, .70, .38), .014)
        else: oval(0, -.36, .48, .075, None, a, (.80, .70, .38), .014)
    if openp >= .15:
        with _u(x + w * .30 * openp, y - w * (.36 + .34 * openp), w, .45 * openp): oval(0, 0, .50, .085, (.20, .37, .66), a, (.80, .70, .38), .014)
def bill(x, y, w, a=1.0, total='$38', rot=0.0):
    """short restaurant bill standing on y, 1.25 w tall: the total is readable on a phone from w = 180."""
    with _u(x, y, w, rot):
        shape([('M', -.5, -1.25), ('L', .5, -1.25), ('L', .5, -.05)] + [('L', .5 - .1 * (i + 1), 0 if i % 2 == 0 else -.06) for i in range(9)] + [('L', -.5, -.05)], CREAM, a, (.70, .66, .55), .015)
        for i, l in enumerate((.70, .48)): shape([('M', -.36, -1.05 + .17 * i), ('L', -.36 + l, -1.05 + .17 * i)], None, a, (.36, .33, .27), .05, False)
    with at(x, y, 1, rot): text(total, x, y - w * .42, fit(total, w * .84, w * .52), (.16, .13, .08), a)
@place
def receipt(x, y, w, a=1.0, total='$9.95', rot=0.0):
    """long till receipt, top-middle at (x, y - 1.9 w): stands on y."""
    shadow(x, y, w * 1.1, a * (rot == 0))
    with _u(x, y, w, rot):
        z = [('M', -.5, -1.9), ('L', .5, -1.9), ('L', .5, -.05)] + [('L', .5 - .1 * (i + 1), 0 if i % 2 == 0 else -.06) for i in range(9)] + [('L', -.5, -.05)]
        shape(z, CREAM, a, (.70, .66, .55), .012)
        for i, (l, r) in enumerate(((.42, .16), (.30, .14), (.36, .18), (.26, .12))): yy = -1.42 + .17 * i; shape([('M', -.40, yy), ('L', -.40 + l, yy)], None, a, (.36, .33, .27), .035, False); shape([('M', .40 - r, yy), ('L', .40, yy)], None, a, (.36, .33, .27), .035, False)
        shape([('M', -.40, -.72), ('L', .40, -.72)], None, a, (.36, .33, .27), .015, False)
        for i in range(17): shape([('M', -.34 + .042 * i, -.24), ('L', -.34 + .042 * i, -.12)], None, a, (.2, .18, .14), .010 + .012 * ((i * 7) % 3 == 0), False)
    with at(x, y, 1, rot): text('RECEIPT', x, y - w * 1.68, w * .20, (.24, .21, .15), a); text(total, x, y - w * .47, fit(total, w * .8, w * .34), (.16, .13, .08), a)
def photo(x, y, w, a=1.0, who='mom', rot=0.0, person=None):
    """framed photo standing on y; person = the person() function to draw someone in it."""
    with at(x, y, 1, rot):
        box(x, y - w * .6, w, w * 1.2, (.72, .54, .28), a, w * .07, (.62, .72, .74), 6)
        if person and not P.glow and a > .01: c = P.c; c.save(); rrect(x - w * .46, y - w * 1.16, w * .92, w * 1.12, 4); c.clip(); m = P.log; P.log = None; person(x, y + w * 1.15, w * 2.1, 'stand', 'white', a, look=who, bob=False); P.log = m; c.restore()
def table(x, y, w, h=150, a=1.0):
    """wooden table standing on y; its top is at y - h."""
    for q in (-.42, .42): ln(x + w * q, y - h + 20, x + w * q, y - 6, (.42, .28, .17), a, 18)
    frect(x - w / 2, y - h, w, 28, 8, (.64, .45, .27), a); return y - h
def meal(x, y, w, a=1.0):
    """burger and fries on a plate."""
    shadow(x, y, w, a)
    with _u(x, y, w):
        oval(0, -.04, .5, .06, (.93, .93, .91), a, (.6, .64, .7), .012)
        for i in range(5): shape([('M', .18 + .045 * i, -.06), ('L', .16 + .06 * i, -.30 - .03 * (i % 2))], None, a, (.96, .78, .28), .035, False)
        shape([('M', -.40, -.07), ('L', .10, -.07), ('L', .10, -.13), ('L', -.40, -.13)], (.84, .56, .26), a); shape([('M', -.42, -.13), ('L', .12, -.13), ('L', .12, -.19), ('L', -.42, -.19)], (.36, .20, .12), a); shape([('M', -.44, -.19), ('L', .14, -.19), ('L', .08, -.23), ('L', -.38, -.23)], ACC, a)
        shape([('M', -.41, -.22), ('C', -.40, -.46, .10, -.46, .11, -.22)], (.88, .60, .28), a)
        for i in range(4): oval(-.28 + .09 * i, -.33 - .025 * (i in (1, 2)), .014, .010, CREAM, a)
def tv(x, y, w, a=1.0, flick=0.0, stand=True):
    """flat TV on a low unit standing on y; the screen middle is at y - .62 w."""
    if stand: shadow(x, y, w, a); frect(x - w * .42, y - w * .20, w * .84, w * .20, 8, (.40, .28, .18), a); frect(x - w * .40, y - w * .17, w * .39, w * .14, 5, (.30, .20, .13), a); frect(x + w * .01, y - w * .17, w * .39, w * .14, 5, (.30, .20, .13), a)
    ln(x, y - w * .30, x, y - w * .21, GREY, a, 18); ln(x - w * .14, y - w * .21, x + w * .14, y - w * .21, GREY, a, 14)
    box(x, y - w * .60, w, w * .58, (.62, .63, .66), a, 10, (.05 + .10 * flick, .12 + .16 * flick, .22 + .26 * flick), 12)
    if flick > .05:      # something is on: a cartoon sunset with hills
        c = P.c; c.save(); c.new_path(); c.rectangle(x - w * .488, y - w * .878, w * .976, w * .556); c.clip(); sy = y - w * .50; f = a * (.7 + .3 * flick)
        frect(x - w * .5, y - w * .89, w, w * .58, 0, (.16, .24, .46), f); circle(x + w * .37, sy - w * .24, w * .085, (.98, .70, .30), f)
        for hx, hr, hc in ((-.32, .30, (.16, .36, .34)), (.10, .26, (.12, .30, .30)), (.42, .32, (.10, .25, .27))): circle(x + w * hx, sy + w * (.10 + hr * .72), w * hr, hc, f)
        c.restore()
    return y - w * .60
def sofa(x, y, w, a=1.0, col=(.62, .27, .29)):
    """sofa standing on y; sit people with their feet at y (seat height about .27 w)."""
    d = shade(col, .72); shadow(x, y, w * 1.15, a)
    for q in (-.44, .44): ln(x + w * q, y - 30, x + w * q, y - 6, (.35, .24, .15), a, 18)
    frect(x - w * .44, y - w * .46, w * .88, w * .34, 30, d, a)
    for q in (-.21, .21): frect(x + w * q - w * .20, y - w * .245, w * .40, w * .13, 18, shade(col, 1.12), a)
    frect(x - w * .44, y - w * .13, w * .88, w * .09, 10, col, a)
    for q in (-.5, .40): frect(x + w * q, y - w * .32, w * .10, w * .29, 24, col, a)
def remote(x, y, w, a=1.0, rot=0.0):
    with at(x, y, 1, rot):
        box(x, y - w * 1.5, w, w * 3, (.45, .46, .50), a, 6, (.14, .15, .18), w * .25); circle(x, y - w * 2.65, w * .14, RED, a); circle(x, y - w * 1.95, w * .30, (.34, .36, .41), a); circle(x, y - w * 1.95, w * .12, (.14, .15, .18), a)
        for i in range(9): circle(x - w * .26 + w * .26 * (i % 3), y - w * 1.35 + w * .30 * (i // 3), w * .085, (.75, .76, .80), a)
def cal_page(x, y, w, a=1.0, rot=0.0, top='WEEK', big=''):
    """one calendar page centred on (x, y)."""
    with at(x, y, 1, rot):
        box(x, y, w, w * .86, (.75, .75, .73), a, max(3, w * .025), (.96, .96, .93), w * .05); frect(x - w * .5, y - w * .43, w, w * .24, w * .05, RED, a)
        if w > 235: text(top, x, y - w * .31, fit(top, w * .88, w * .23), WHITE, a)
        if big: text(big, x, y + w * .13, fit(big, w * .8, w * .50), INK, a)
def cal_stack(x, y, w, n, a=1.0, top='WEEK', big=''):
    """n pages piled up from y; top one shows the text."""
    for i in range(n): j = 5 * math.sin(i * 1.9); frect(x - w / 2 + j, y - 13 * (i + 1), w, 11, 3, (.96, .96, .93) if i % 2 else (.80, .80, .78), a)
    cal_page(x, y - 13 * n - w * .43, w, a, 0, top, big); return y - 13 * n - w * .86
def key(x, y, w, a=1.0, rot=0.0, col=GOLD):
    with _u(x, y, w, rot): oval(-.33, 0, .13, .13, None, a, col, .06); shape([('M', -.20, 0), ('L', .46, 0)], None, a, col, .06, False); shape([('M', .30, 0), ('L', .30, .13)], None, a, col, .05, False); shape([('M', .43, 0), ('L', .43, .16)], None, a, col, .05, False)
def pencil(x, y, w, a=1.0, rot=0.0):
    with _u(x, y, w, rot): shape([('M', -.36, -.05), ('L', .34, -.05), ('L', .34, .05), ('L', -.36, .05)], GOLD, a); shape([('M', -.36, .0), ('L', .34, .0)], None, a, (.80, .55, .10), .012, False); shape([('M', .34, -.05), ('L', .5, 0), ('L', .34, .05)], (.92, .76, .55), a); shape([('M', .455, -.015), ('L', .5, 0), ('L', .455, .015)], INK, a); shape([('M', -.42, -.05), ('L', -.36, -.05), ('L', -.36, .05), ('L', -.42, .05)], (.72, .74, .78), a); shape([('M', -.5, -.045), ('L', -.42, -.05), ('L', -.42, .05), ('L', -.5, .045)], (.92, .48, .52), a)
def mug(x, y, w, a=1.0, col=(.86, .38, .36), t=0.0):
    shadow(x, y, w, a)
    with _u(x, y, w):
        oval(.36, -.42, .20, .24, None, a, col, .09); shape([('M', -.38, -.85), ('L', .34, -.85), ('L', .32, -.08), ('C', .32, 0, .26, 0, .22, 0), ('L', -.26, 0), ('C', -.32, 0, -.36, 0, -.36, -.08)], col, a); oval(-.02, -.85, .36, .07, (.25, .15, .09), a, shade(col, 1.2), .03)
        for i in range(2): s = .05 * math.sin(t * 2 + i * 2); shape([('M', -.14 + .24 * i, -1.0), ('C', -.24 + .24 * i + s, -1.12, -.04 + .24 * i - s, -1.22, -.14 + .24 * i, -1.36)], None, a * .6, WHITE, .035, False)
def tshirt(x, y, w, a=1.0, col=(.90, .62, .22), print_=''):
    """T-shirt hanging, hem at y."""
    with _u(x, y, w): shape([('M', -.28, 0), ('L', -.28, -.62), ('L', -.42, -.50), ('L', -.54, -.68), ('L', -.24, -.95), ('L', -.12, -.95), ('C', -.08, -.84, .08, -.84, .12, -.95), ('L', .24, -.95), ('L', .54, -.68), ('L', .42, -.50), ('L', .28, -.62), ('L', .28, 0)], col, a, shade(col, .6), .014)
    if print_: text(print_, x, y - w * .42, fit(print_, w * .44, w * .30), WHITE, a, outline=w * .02)
def note(x, y, w, a=1.0, rot=0.0, amount='20'):
    """one banknote centred on (x, y)."""
    with at(x, y, 1, rot): box(x, y, w, w * .46, (.62, .86, .68), a, w * .02, (.18, .46, .30), 6); circle(x, y, w * .16, (.62, .86, .68), a); text(amount, x, y, w * .20, (.12, .34, .21), a); [text(amount, x + s * w * .38, y - s * w * .12, w * .10, (.85, .96, .88), a) for s in (-1, 1)]
def gift(x, y, w, a=1.0, col=(.86, .32, .30)):
    shadow(x, y, w, a); frect(x - w * .45, y - w * .62, w * .90, w * .62, 6, col, a); frect(x - w * .5, y - w * .80, w, w * .22, 6, shade(col, 1.15), a); frect(x - w * .07, y - w * .80, w * .14, w * .80, 0, GOLD, a)
    with _u(x, y - w * .80, w): shape([('M', 0, 0), ('C', -.42, -.02, -.32, -.38, 0, 0), ('C', .32, -.38, .42, -.02, 0, 0)], None, a, GOLD, .06)
def phone_call(x, y, w, a=1.0, name='MOM', t=0.0, on=False):
    """phone standing on y, ringing (green + red buttons) or in a call."""
    h = w * 1.95; j = 0 if on else 5 * math.sin(t * 38) * (math.sin(t * 4) > 0)
    box(x + j, y - h / 2, w, h, (.72, .73, .76), a, 9, (.07, .10, .14), w * .13); circle(x + j, y - h * .66, w * .21, (.40, .46, .56), a); circle(x + j, y - h * .69, w * .075, WHITE, a); 
    with _u(x + j, y - h * .66, w): shape([('M', -.12, .12), ('C', -.12, .0, .12, .0, .12, .12)], WHITE, a)
    text(name, x + j, y - h * .43, fit(name, w * .8, w * .22), WHITE, a)
    if on: circle(x + j, y - h * .16, w * .14, RED, a)
    else: circle(x + j - w * .24, y - h * .16, w * .13, RED, a); circle(x + j + w * .24, y - h * .16, w * .13 * (1 + .12 * math.sin(t * 8)), ACC, a)
def building(x, y, w, floors=6, a=1.0, col=(.20, .27, .38), name=''):
    h = floors * w * .20 + w * .30; frect(x - w / 2, y - h, w, h, 4, col, a)
    P.quiet += 1
    for f in range(floors):
        for c in range(4): r = random.Random(f * 9 + c).random(); frect(x - w * .42 + c * w * .22, y - h + w * .09 + f * w * .20, w * .16, w * .12, 3, (.98, .82, .45) if r > .45 else shade(col, 1.5), a)
    P.quiet -= 1
    frect(x - w * .10, y - w * .20, w * .20, w * .20, 2, (.10, .12, .16), a)
    if name: text(name, x, y - h - 48, fit(name, w * 1.5, 92), GOLD, a, outline=9)
@place
def train(a=1.0, t=0.0):
    """inside a train carriage: windows with the city going past, a bench and hanging straps."""
    frect(-40, TOP - 40, W + 80, FLOOR - TOP + 40, 0, (.13, .15, .18), a); n = 4 if not VERT else 2
    for i in range(n):
        cx = W * (i + .5) / n; box(cx, TOP + 130, W / n - 70, 230, EDGE_, a, 8, (.05, .07, .12), 20)
        for k in range(4): q = (k * .27 - t * .5 + i * .13) % 1; frect(cx - W / n / 2 + 45 + q * (W / n - 130), TOP + 90 + 30 * (k % 2), 40, 140 - 30 * (k % 2), 0, (.12, .15, .22), a)
    ln(-40, TOP - 10, W + 40, TOP - 10, (.62, .64, .68), a, 12); frect(-40, FLOOR - 120, W + 80, 34, 10, (.24, .42, .58), a); frect(-40, FLOOR - 250, W + 80, 110, 14, (.20, .35, .49), a); frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.08, .09, .10), a)
    return FLOOR
EDGE_ = (.36, .40, .46)
def bubble(s, x, y, w, h=150, a=1.0, col=WHITE, ink=INK, tail=-1):
    """speech bubble centred on (x, y); tail -1 points down-left, 1 down-right."""
    poly([(x + tail * w * .22, y + h * .40), (x + tail * w * .42, y + h * .95), (x + tail * w * .05, y + h * .45)], col, a, 0, col); boxed(s, x, y, w, h, h * .62, ink, a, 26, edge=col, fill=col, r=h * .3, lw=4)
def torn(x, y, w, u, draw, h=600):
    """whatever draw() paints, ripped down the middle: u 0 whole, 1 apart. (x, y) = middle of its base."""
    if P.glow: return
    c = P.c; z = [(x + (14 if i % 2 else -14), y - h + h * i / 14) for i in range(15)]
    for s in (-1, 1):
        c.save(); c.translate(x, y); c.translate(s * w * .55 * u, 60 * u * u); c.rotate(s * .22 * u); c.translate(-x, -y); c.new_path(); c.move_to(x + s * w, y - h); [c.line_to(*q) for q in z]; c.line_to(x + s * w, y); c.close_path(); c.clip(); draw(); c.restore()
class Cue:
    """word times for a scenes file: Q = Cue(); init = Q.init; then Q.S(i) = start of line i, Q(i, 'word') = when it is said, Q.pop(t, i, 'word') = (scale, alpha)."""
    def init(s, cfg, words, timing, starts): s.w, s.st = words, starts
    def S(s, i): return s.st[i]
    def __call__(s, i, key, nth=0):
        h = [w['s'] for w in s.w[i] if w['w'].lower().strip('.,!?:;').startswith(key)]
        if len(h) <= nth: raise ValueError(f'line {i} never says "{key}"')
        return h[nth]
    def u(s, t, i, key, d=.5, lead=.1): return eo(seg(t, s(i, key) - lead, s(i, key) - lead + d))
    def pop(s, t, i, key, lead=.1): return pop(t, s(i, key) - lead)

# ---- second set, 26 Dec 2026 ----
def tome(x, y, w, a=1.0, title='', col=(.22, .42, .36), art=None, thick=.16):
    """closed book standing on y, front cover towards us, 1.35 w tall. art: 'cabin', 'pot', 'heart' or None."""
    h = w * 1.35; shadow(x, y, w * 1.15, a); frect(x - w * .5 + w * thick, y - h * .985, w, h * .97, 6, (.93, .90, .80), a)
    for i in range(3): ln(x + w * (.52 + thick * .30 * i), y - h * .97, x + w * (.52 + thick * .30 * i), y - h * .03, (.76, .72, .62), a, 3)
    frect(x - w * .5, y - h, w, h, 10, col, a); frect(x - w * .5, y - h, w * .09, h, 6, shade(col, .65), a)
    if title: k = title.split('|'); [text(q, x + w * .04, y - h * (.86 - .185 * i), fit(q, w * .80, w * .27), CREAM, a) for i, q in enumerate(k)]
    with _u(x + w * .04, y - h * .12, w):
        if art == 'cabin':
            shape([('M', -.27, 0), ('L', -.27, -.26), ('L', .27, -.26), ('L', .27, 0)], (.55, .36, .20), a); [shape([('M', -.27, -.065 * i), ('L', .27, -.065 * i)], None, a, (.38, .24, .13), .012, False) for i in range(1, 4)]
            shape([('M', -.34, -.25), ('L', 0, -.48), ('L', .34, -.25)], (.74, .30, .24), a); shape([('M', -.05, 0), ('L', -.05, -.17), ('L', .07, -.17), ('L', .07, 0)], (.22, .14, .09), a); shape([('M', .14, -.10), ('L', .14, -.19), ('L', .22, -.19), ('L', .22, -.10)], GOLD, a)
            for xx in (-.38, .40): shape([('M', xx - .09, 0), ('L', xx, -.40), ('L', xx + .09, 0)], (.13, .28, .20), a)
        elif art == 'pot':
            shape([('M', -.27, -.30), ('L', .27, -.30), ('L', .24, -.02), ('L', -.24, -.02)], (.82, .84, .87), a); shape([('M', -.33, -.24), ('L', .33, -.24)], None, a, (.55, .57, .62), .04, False); oval(0, -.31, .28, .05, (.60, .62, .67), a)
            for i in range(3): shape([('M', -.14 + .14 * i, -.38), ('C', -.22 + .14 * i, -.46, -.06 + .14 * i, -.52, -.14 + .14 * i, -.60)], None, a, CREAM, .03, False)
        elif art == 'heart': shape([('M', 0, -.02), ('C', -.42, -.26, -.22, -.52, 0, -.34), ('C', .22, -.52, .42, -.26, 0, -.02)], (.86, .30, .30), a)
def books(x, y, w, n=4, a=1.0):
    """n books lying in a pile."""
    shadow(x, y, w, a); C = ((.74, .30, .26), (.24, .46, .56), (.88, .66, .26), (.30, .50, .34), (.48, .36, .60)); h = w * .17
    for i in range(n): j = w * .05 * math.sin(i * 2.4); yy = y - h * (i + 1); frect(x - w * .5 + j, yy, w, h - 3, 8, C[i % 5], a); frect(x - w * .5 + j + w * .90, yy + h * .13, w * .12, h * .66, 3, CREAM, a); frect(x - w * .38 + j, yy + h * .25, w * .05, h * .45, 2, CREAM, a * .8); frect(x - w * .28 + j, yy + h * .40, w * .5, h * .14, 2, CREAM, a * .5)
    return y - h * n
def notebook(x, y, w, a=1.0, u=1.0, rot=0.0):
    """open notebook centred on (x, y); u 0-1 = how much has been written."""
    with _u(x, y, w, rot):
        for s in (-1, 1): shape([('M', 0, -.30), ('C', s * .15, -.36, s * .35, -.35, s * .5, -.31), ('L', s * .5, .29), ('C', s * .35, .25, s * .15, .24, 0, .30)], CREAM, a, (.62, .56, .44), .010)
        n = 12
        for i in range(n):
            q = cl(u * n - i); s = -1 if i < 6 else 1; yy = -.22 + .078 * (i % 6)
            if q > 0: x0 = -.43 if s < 0 else .07; shape([('M', x0, yy)] + [('L', x0 + .36 * q * k / 9, yy + .012 * (-1) ** k) for k in range(1, 10)], None, a, (.20, .26, .44), .014, False)
def mailbox(x, y, w, a=1.0, openp=1.0):
    """country mailbox on a post; w = box length."""
    ln(x, y - w * .95, x, y, (.40, .29, .19), a, w * .10); shadow(x, y, w * .5, a)
    with _u(x, y - w * .92, w):
        shape([('M', -.5, 0), ('L', -.5, -.26), ('C', -.5, -.52, -.14, -.52, -.14, -.26), ('L', -.14, 0)], (.08, .08, .10), a, (.66, .70, .76), .02)
        shape([('M', -.14, 0), ('L', -.14, -.26), ('C', -.14, -.40, -.22, -.455, -.32, -.455), ('L', .32, -.455), ('C', .46, -.455, .5, -.36, .5, -.26), ('L', .5, 0)], (.56, .61, .68), a)
        shape([('M', .20, -.20), ('L', .20, -.66), ('L', .36, -.66), ('L', .36, -.54), ('L', .24, -.54)], RED, a)
        if openp > 0: shape([('M', -.5, 0), ('L', -.14, 0), ('L', -.20, .20 * openp), ('L', -.58, .20 * openp)], (.46, .50, .56), a)
def stove(x, y, w, a=1.0, fire=1.0, t=0.0):
    """cooker standing on y, .95 w tall; returns the hob y."""
    h = w * .95; shadow(x, y, w, a); frect(x - w * .5, y - h, w, h, 10, (.82, .83, .85), a); frect(x - w * .5, y - h, w, h * .17, 8, (.55, .57, .61), a); [circle(x + w * q, y - h * .915, w * .038, (.18, .18, .20), a) for q in (-.34, -.18, .18, .34)]
    box(x, y - h * .42, w * .74, h * .46, (.42, .44, .48), a, 8, (.12, .09, .08), 12); lampy = (.95, .50, .18); frect(x - w * .28, y - h * .30, w * .56, h * .07, 6, lampy, a * .55 * fire); ln(x - w * .33, y - h * .73, x + w * .33, y - h * .73, (.42, .44, .48), a, 12)
    for i in range(5): q = .5 + .5 * math.sin(t * 13 + i * 2); poly([(x - w * .16 + w * .08 * i - 11, y - h), (x - w * .16 + w * .08 * i, y - h - (20 + 18 * q) * fire), (x - w * .16 + w * .08 * i + 11, y - h)], BLUE, a * fire, 0, (.35, .62, .98))
    return y - h - 18
def pan(x, y, w, a=1.0, burn=0.0, t=0.0, food=True, rot=0.0, rise=.95, drift=0.0):
    """frying pan resting on y, handle to the right; burn 0-1 = black food and thick smoke."""
    with _u(x, y, w, rot):
        shape([('M', .42, -.13), ('L', .98, -.24)], None, a, (.20, .20, .23), .07, False)
        if food: shape([('M', -.30, -.16), ('C', -.24, -.34, .24, -.36, .32, -.16)], tuple(lerp(p, q, burn) for p, q in zip((.90, .62, .24), (.11, .09, .08))), a)
        shape([('M', -.5, -.19), ('L', .5, -.19), ('C', .47, -.02, .38, 0, .32, 0), ('L', -.32, 0), ('C', -.38, 0, -.47, -.02, -.5, -.19)], (.27, .28, .32), a)
    if burn > .05:
        for i in range(9): q = (t * .55 + i / 9) % 1; circle(x + w * (.24 * math.sin(i * 2.1) + .10 * math.sin(t * 2 + i) + drift * q), y - w * (.30 + rise * q), w * (.10 + .17 * q), (.42, .42, .45), a * burn * .62 * math.sin(q * math.pi))
def chicken(x, y, w, a=1.0, t=0.0):
    """golden roast on a platter."""
    shadow(x, y, w * 1.1, a); oval(x, y - w * .06, w * .60, w * .10, (.93, .93, .90), a)
    with _u(x, y - w * .08, w):
        shape([('M', -.42, 0), ('C', -.50, -.36, -.20, -.52, .06, -.46), ('C', .34, -.42, .48, -.22, .40, 0)], (.86, .53, .20), a); shape([('M', .10, -.02), ('C', .06, -.28, .34, -.30, .40, -.16), ('L', .60, -.26), ('C', .68, -.30, .70, -.20, .62, -.18), ('L', .44, -.04)], (.78, .44, .15), a, (.60, .32, .10), .012)
        for xx in (-.46, -.36, .46): oval(xx, -.02, .09, .05, (.30, .56, .28), a)
        for i in range(3): s = .04 * math.sin(t * 2 + i); shape([('M', -.20 + .17 * i, -.56), ('C', -.28 + .17 * i + s, -.66, -.12 + .17 * i - s, -.74, -.20 + .17 * i, -.84)], None, a * .7, WHITE, .025, False)
def eggs(x, y, w, a=1.0, t=0.0):
    """breakfast plate seen from the front-top: two fried eggs and a slice of toast."""
    shadow(x, y, w * 1.05, a); oval(x, y - w * .13, w * .5, w * .15, (.96, .96, .94), a, (.72, .74, .78), 5); oval(x, y - w * .145, w * .38, w * .105, (.88, .89, .90), a)
    with _u(x, y - w * .14, w):
        for ex in (-.20, .03): shape([('M', ex - .14, 0), ('C', ex - .16, -.10, ex - .02, -.12, ex + .04, -.09), ('C', ex + .18, -.09, ex + .15, .05, ex + .02, .06), ('C', ex - .08, .08, ex - .14, .06, ex - .14, 0)], (1, 1, .98), a); oval(ex, -.035, .058, .045, (.98, .72, .16), a)
        shape([('M', .13, .04), ('L', .13, -.21), ('C', .10, -.31, .20, -.33, .245, -.30), ('C', .29, -.33, .40, -.31, .37, -.21), ('L', .37, .04)], (.80, .55, .28), a, (.52, .32, .14), .018); shape([('M', .17, .0), ('L', .17, -.21), ('L', .33, -.21), ('L', .33, .0)], (.95, .80, .52), a)
        for i in range(2): s = .04 * math.sin(t * 2.2 + i * 2); shape([('M', -.18 + .2 * i, -.20), ('C', -.26 + .2 * i + s, -.30, -.10 + .2 * i - s, -.38, -.18 + .2 * i, -.48)], None, a * .7, WHITE, .022, False)
def cupdown(x, y, w, a=1.0, col=(.95, .95, .93)):
    """clean cup turned upside down on its saucer."""
    shadow(x, y, w * 1.2, a); oval(x, y - w * .06, w * .70, w * .10, (.86, .87, .89), a, (.64, .66, .70), 4)
    with _u(x, y - w * .10, w): oval(.46, -.36, .15, .19, None, a, col, .07); shape([('M', -.44, 0), ('L', .44, 0), ('C', .42, -.40, .32, -.66, .20, -.70), ('L', -.20, -.70), ('C', -.32, -.66, -.42, -.40, -.44, 0)], col, a, (.70, .72, .76), .012); shape([('M', -.20, -.70), ('L', .20, -.70), ('L', .18, -.76), ('L', -.18, -.76)], shade(col, .86), a)
def tipjar(x, y, w, a=1.0, fill=1.0, label='TIPS'):
    """glass jar of coins and notes, 1.35 w tall."""
    h = w * 1.3; shadow(x, y, w, a); n = int(26 * fill)
    for i in range(int(3 * fill + .4)): note(x + w * (-.18 + .18 * i), y - h * (.98 + .05 * (i % 2)), w * .62, a, -1.2 + .5 * i)
    frect(x - w * .5, y - h, w, h, w * .14, (.62, .76, .82), a * .28)
    for i in range(n): circle(x - w * .36 + (i % 6) * w * .145, y - w * .10 - (i // 6) * w * .17, w * .088, GOLD, a); circle(x - w * .36 + (i % 6) * w * .145, y - w * .10 - (i // 6) * w * .17, w * .055, (.80, .58, .12), a)
    P.quiet += 1; rrect(x - w * .5, y - h, w, h, w * .14); rgba((.85, .93, .97), a); P.c.set_line_width(7); P.c.stroke(); P.quiet -= 1
    frect(x - w * .40, y - h * .66, w * .80, w * .36, 6, CREAM, a); text(label, x, y - h * .66 + w * .18, fit(label, w * .7, w * .28), INK, a)
def trunk(x, y, w, a=1.0, openp=0.0):
    """old travel chest standing on y; opens and glows."""
    h = w * .46; shadow(x, y, w, a)
    if openp > 0: stage_glow(x, y - h, w * .8, GOLD, .6 * openp * a); poly([(x - w * .5, y - h), (x + w * .5, y - h), (x + w * .46, y - h - w * .34 * openp), (x - w * .46, y - h - w * .34 * openp)], (.30, .19, .11), a, 8, (.42, .27, .15))
    else: frect(x - w * .5, y - h * 1.42, w, h * .5, w * .08, (.50, .32, .18), a)
    frect(x - w * .5, y - h, w, h, 8, (.50, .32, .18), a); [frect(x + w * q - w * .035, y - h, w * .07, h, 2, (.78, .60, .28), a) for q in (-.34, .34)]; frect(x - w * .06, y - h - 4, w * .12, w * .13, 4, GOLD, a)
def signpost(x, y, w, s, a=1.0, face=1, col=(.52, .36, .22)):
    """wooden arrow sign on a post."""
    ln(x, y - w * .95, x, y, shade(col, .7), a, w * .07); shadow(x, y, w * .4, a); yy = y - w * .80; hh = w * .17
    poly([(x - face * w * .5, yy - hh), (x + face * w * .40, yy - hh), (x + face * w * .58, yy), (x + face * w * .40, yy + hh), (x - face * w * .5, yy + hh)], shade(col, .6), a, 6, col); text(s, x, yy, fit(s, w * .82, w * .24), CREAM, a)
def papers(x, y, w, a=1.0, rot=0.0):
    """a few pages of notes, held or lying, centred on (x, y)."""
    for i in (2, 1, 0):
        with at(x, y, 1, rot + .10 * i): frect(x - w * .5, y - w * .65, w, w * 1.3, 4, shade(CREAM, 1 - .10 * i), a); [ln(x - w * .36, y - w * (.44 - .19 * k), x + w * (.36 - .15 * (k % 2)), y - w * (.44 - .19 * k), (.42, .42, .48), a * (i == 0), w * .05) for k in range(5)]
def medal(x, y, w, a=1.0, s='1'):
    poly([(x - w * .34, y - w * 1.25), (x - w * .06, y - w * 1.25), (x + w * .10, y - w * .45), (x - w * .10, y - w * .45)], RED, a, 0, (.80, .24, .24)); poly([(x + w * .34, y - w * 1.25), (x + w * .06, y - w * 1.25), (x - w * .10, y - w * .45), (x + w * .10, y - w * .45)], RED, a, 0, (.64, .16, .18)); circle(x, y - w * .10, w * .44, (.80, .58, .12), a); circle(x, y - w * .10, w * .36, GOLD, a); text(s, x, y - w * .10, w * .44, (.50, .32, .04), a)
def plant(x, y, w, a=1.0, u=1.0):
    """pot plant that grows with u."""
    shadow(x, y, w * .7, a); g = (.24, .60, .34); h = w * 1.3 * u
    if u > .05: ln(x, y - w * .45, x, y - w * .45 - h, g, a, w * .06)
    for i in range(int(6 * u)): s = 1 if i % 2 else -1; q = y - w * .55 - h * (i + 1) / 7; shape_leaf(x, q, w * .42, s, a, g)
    poly([(x - w * .32, y - w * .46), (x + w * .32, y - w * .46), (x + w * .24, y), (x - w * .24, y)], (.70, .36, .22), a, 0, (.76, .42, .26)); frect(x - w * .36, y - w * .54, w * .72, w * .13, 4, (.84, .48, .30), a)
def shape_leaf(x, y, w, s, a, col):
    with _u(x, y, w): shape([('M', 0, .10), ('C', s * .35, -.35, s * .8, -.32, s * 1.0, -.22), ('C', s * .8, .16, s * .35, .20, 0, .10)], col, a)
def newspaper(x, y, w, a=1.0, head='NEWS', rot=0.0):
    """front page centred on (x, y)."""
    with at(x, y, 1, rot):
        h = w * 1.2; frect(x - w * .5, y - h * .5, w, h, 3, (.90, .88, .80), a); text(head, x, y - h * .38, fit(head, w * .86, w * .22), INK, a); ln(x - w * .43, y - h * .27, x + w * .43, y - h * .27, INK, a, 4); frect(x - w * .43, y - h * .22, w * .42, h * .30, 2, (.46, .47, .48), a)
        for i in range(6): ln(x + w * .05, y - h * (.20 - .055 * i), x + w * .43, y - h * (.20 - .055 * i), (.50, .49, .46), a, w * .022)
        for i in range(5): ln(x - w * .43, y + h * (.16 + .06 * i), x + w * .43, y + h * (.16 + .06 * i), (.50, .49, .46), a, w * .022)
def dog(x, y, w, a=1.0, t=0.0, face=1, col=(.72, .49, .27)):
    """a sitting-standing dog, w long, tail wagging."""
    shadow(x, y, w * .9, a)
    with _u(x, y, w):
        P.c.scale(face, 1); s = .10 * math.sin(t * 14)
        for lx in (-.30, -.20, .16, .26): shape([('M', lx, -.30), ('L', lx, -.02)], None, a, shade(col, .8 if lx in (-.20, .26) else 1), .085, False)
        shape([('M', -.36, -.42), ('C', -.48, -.52, -.52 + s, -.62, -.48 + s, -.72)], None, a, col, .06, False); shape([('M', -.38, -.26), ('C', -.42, -.52, -.20, -.54, .22, -.52), ('C', .40, -.50, .36, -.24, .22, -.24)], col, a)
        shape([('M', .20, -.46), ('C', .16, -.76, .36, -.86, .46, -.76), ('L', .62, -.64), ('C', .66, -.56, .60, -.52, .50, -.54), ('L', .38, -.42)], col, a); shape([('M', .26, -.78), ('C', .14, -.80, .12, -.60, .20, -.54), ('C', .28, -.56, .32, -.68, .30, -.76)], shade(col, .62), a); oval(.62, -.62, .035, .028, INK, a); oval(.44, -.69, .022, .026, INK, a)

# ---- third set, 26 Dec 2026 ----
def bolt(x, y, w, a=1.0, col=GOLD):
    """lightning bolt centred on (x, y), w tall."""
    poly([(x + w * .10, y - w * .5), (x - w * .28, y + w * .08), (x - w * .03, y + w * .08), (x - w * .12, y + w * .5), (x + w * .28, y - w * .12), (x + w * .03, y - w * .12)], INK, a, 6, col)
def button(x, y, w, a=1.0, press=0.0):
    """big red push button in a steel base standing on y; press 0-1. Returns the top of the cap."""
    shadow(x, y, w * 1.1, a); frect(x - w * .5, y - w * .24, w, w * .24, w * .06, (.62, .64, .68), a); oval(x, y - w * .24, w * .42, w * .08, (.44, .46, .50), a)
    k = w * (.26 - .16 * press); frect(x - w * .32, y - w * .22 - k, w * .64, k, 4, (.68, .12, .11), a); oval(x, y - w * .22 - k, w * .32, w * .10, (.93, .24, .21), a, (.70, .12, .11), 3); return y - w * .30 - k
def grade(x, y, w, a=1.0, s='C', rot=0.0, frame=False, line=''):
    """marked exam paper centred on (x, y), 1.25 w tall; frame=True hangs it in a gold frame; line = red handwriting at the top."""
    h = w * 1.25
    with at(x, y, 1, rot):
        if frame: box(x, y, w * 1.22, h * 1.18, (.86, .64, .24), a, w * .07, (.20, .16, .12), 6)
        frect(x - w * .5, y - h * .5, w, h, 5, CREAM, a)
        P.quiet += 1; [ln(x - w * .38, y - h * .20 + h * .115 * i, x + w * (.38 - .13 * (i % 3)), y - h * .20 + h * .115 * i, (.66, .64, .58), a, max(3, w * .014)) for i in range(6)]; P.quiet -= 1
        if line: text(line, x, y - h * .36, fit(line, w * .86, w * .16), RED, a)
        k = w * .34; ring_ = (x, y + h * .08); circle(*ring_, k, RED, a, max(6, w * .03)); text(s, x, y + h * .08, w * .52, RED, a)
def cone(x, y, w, a=1.0, rot=0.0):
    """traffic cone standing on y, 1.3 w tall."""
    shadow(x, y, w, a * (rot == 0))
    with _u(x, y, w, rot):
        shape([('M', -.5, 0), ('L', .5, 0), ('L', .5, -.10), ('L', -.5, -.10)], (.80, .36, .10), a); shape([('M', -.33, -.10), ('L', .33, -.10), ('L', .07, -1.3), ('L', -.07, -1.3)], (.96, .47, .14), a)
        for lo, hi in ((.38, .58), (.80, .96)): q = lambda v: .33 - .26 * (v - .10) / 1.2; shape([('M', -q(lo), -lo), ('L', q(lo), -lo), ('L', q(hi), -hi), ('L', -q(hi), -hi)], (.96, .96, .94), a)
def riders(x, y, w, looks, looks_of, a=1.0, face=1, bounce=0.0):
    """heads in the windows of car2(x, y, w): looks = (back seat, front seat), looks_of = people.LOOKS, None = empty, 'you' = cyan."""
    for dx, l in zip((-.115, .065), looks):
        if not l: continue
        px, py, r = x + face * dx * w, y - w * .315 + bounce, w * .043
        circle(px, py, r, (.57, .94, .97) if l == 'you' else (.95, .95, .92), a)
        if l != 'you': P.c.save(); P.c.rectangle(px - r * 1.3, py - r * 1.3, r * 2.6, r * 1.0); P.c.clip(); circle(px, py, r * 1.08, looks_of[l][2], a); P.c.restore(); [circle(px + face * r * q, py + r * .05, max(2, r * .11), INK, a) for q in (.25, .70)]
def licence(x, y, w, a=1.0, rot=0.0):
    """driving licence card centred on (x, y), .62 w tall."""
    h = w * .62
    with at(x, y, 1, rot):
        box(x, y, w, h, (.40, .62, .80), a, 7, (.86, .93, .96), w * .05); frect(x - w * .5, y - h * .5, w, h * .28, w * .04, (.22, .46, .70), a); text('LICENSE', x, y - h * .36, h * .24, WHITE, a); frect(x - w * .42, y - h * .14, w * .30, h * .54, 4, (.62, .76, .84), a)
        circle(x - w * .27, y + h * .06, h * .13, (.95, .95, .92), a); frect(x - w * .36, y + h * .20, w * .18, h * .20, 6, (.90, .62, .22), a); [ln(x - w * .04, y - h * .02 + h * .15 * i, x + w * (.40 - .1 * i), y - h * .02 + h * .15 * i, (.35, .42, .50), a, max(4, h * .04)) for i in range(3)]
def smiley(x, y, r, m=1.0, a=1.0):
    """round face centred on (x, y): m 1 happy, 0 flat, -1 sad (goes from gold to blue-grey)."""
    u = (m + 1) / 2; circle(x, y, r, tuple(lerp(p, q, u) for p, q in zip((.46, .56, .72), GOLD)), a)
    for s in (-1, 1): oval(x + s * r * .34, y - r * .20, r * .10, r * .15, INK, a)
    with _u(x, y + r * .36, r): shape([('M', -.44, -.16 * m), ('C', -.22, .22 * m, .22, .22 * m, .44, -.16 * m)], None, a, INK, .11, False)
def postcard(x, y, w, a=1.0, rot=0.0, s='HELLO!'):
    """picture postcard centred on (x, y): sun, hills and sea, .68 w tall."""
    h = w * .68
    with at(x, y, 1, rot):
        frect(x - w * .5, y - h * .5, w, h, 5, (.97, .96, .92), a); frect(x - w * .46, y - h * .45, w * .92, h * .90, 3, (.42, .72, .86), a); P.quiet += 1
        circle(x + w * .24, y - h * .16, h * .15, (.99, .84, .36), a); poly([(x - w * .46, y + h * .12), (x - w * .20, y - h * .22), (x + w * .06, y + h * .12)], (.36, .60, .40), a, 0, (.36, .60, .40)); poly([(x - w * .16, y + h * .12), (x + w * .10, y - h * .08), (x + w * .34, y + h * .12)], (.28, .50, .34), a, 0, (.28, .50, .34)); frect(x - w * .46, y + h * .10, w * .92, h * .35, 3, (.16, .42, .66), a); P.quiet -= 1
        text(s, x, y + h * .28, fit(s, w * .8, h * .30), WHITE, a)
def wheel3(x, y, r, a=1.0, rot=0.0):
    """steering wheel: thick rim, three spokes, hub."""
    circle(x, y, r, (.52, .55, .62), a, r * .20)
    for k in (0.0, math.pi, math.pi / 2): q = k + rot; ln(x, y, x + math.cos(q) * r * .92, y + math.sin(q) * r * .92, (.52, .55, .62), a, r * .18)
    circle(x, y, r * .30, (.30, .32, .38), a); circle(x, y, r * .13, GOLD, a)
def cabrio(x, y, w, people=(), a=1.0, face=1, roll=0.0, col=(.80, .28, .26), person=None, t=0.0, turn=0.0):
    """open-top car standing on y, so you can see who is in it. people = [dict(look=..., to=..., u=..., mood=...), ...] back seat first; person = the person() function."""
    shadow(x, y, w, a); h = w * .56
    for d in (-.19, .05)[2 - len(people):] if people else (): frect(x + face * d * w - w * .085, y - w * .36, w * .10, w * .20, w * .03, (.26, .20, .18), a)
    for d, p in zip((-.19, .05)[2 - len(people):], people): person(x + face * d * w, y - w * .085, h, 'sit', face=face, a=a, **p)
    if people: wheel3(x + face * .205 * w, y - w * .285, w * .055, a, turn)
    with _u(x, y, w):
        P.c.scale(face, 1); shape([('M', .265, -.25), ('L', .215, -.44)], None, a, (.80, .84, .88), .016, False); shape([('M', .265, -.25), ('L', .22, -.43), ('L', .25, -.43), ('L', .31, -.25)], (.62, .80, .90), a * .45)
        shape([('M', -.5, -.09), ('L', -.49, -.22), ('C', -.48, -.26, -.42, -.27, -.34, -.27), ('C', -.30, -.23, -.26, -.22, -.20, -.22), ('L', .16, -.22), ('C', .20, -.24, .22, -.26, .27, -.26), ('C', .40, -.255, .48, -.23, .49, -.17), ('L', .5, -.09)], col, a, INK, .006)
        shape([('M', -.5, -.11), ('L', .5, -.11), ('L', .5, -.07), ('L', -.5, -.07)], shade(col, .55), a); shape([('M', -.03, -.215), ('L', -.03, -.11)], None, a, shade(col, .55), .007, False); oval(-.09, -.18, .028, .008, (.85, .86, .88), a); oval(.475, -.19, .02, .022, GOLD, a); oval(-.485, -.20, .012, .024, RED, a)
        for wx in (-.29, .29): _wheel(wx, -.08, .082, a, roll)
def rod(x, y, dx, dy, line, a=1.0, t=0.0, bend=0.0):
    """fishing rod from a hand at (x, y) to a tip dx, dy away, with a line hanging down to y = line. Returns the end of the line."""
    tx, ty = x + dx, y + dy + 16 * math.sin(t * 2.2); shape([('M', x - dx * .12, y - dy * .12), ('C', x + dx * .4, y + dy * .5, x + dx * .8, ty - 14 + 30 * bend, tx, ty)], None, a, (.60, .42, .24), 13, False); circle(x + dx * .06, y + dy * .06 + 14, 17, (.62, .64, .70), a)
    ex = tx + 22 * math.sin(t * 1.8); shape([('M', tx, ty), ('C', tx + 6, lerp(ty, line, .4), ex, lerp(ty, line, .7), ex, line)], None, a, (.90, .92, .95), 4, False); return ex, line
def hook(x, y, w, a=1.0, rot=0.0, col=(.80, .84, .90)):
    """fish hook, eye at (x, y), w tall."""
    with _u(x, y, w, rot):
        oval(0, .05, .05, .05, None, a, col, .035); shape([('M', 0, .10), ('L', 0, .66), ('C', 0, 1.02, -.42, 1.02, -.42, .68), ('L', -.42, .54)], None, a, col, .07, False); shape([('M', -.50, .62), ('L', -.42, .46), ('L', -.30, .64)], col, a, col, .03)
def bucket(x, y, w, a=1.0, col=(.56, .64, .70), rot=0.0):
    """metal bucket standing on y, open top so you can see it is empty."""
    shadow(x, y, w * .8, a * (rot == 0))
    with _u(x, y, w, rot):
        shape([('M', -.46, -.80), ('C', -.44, -1.36, .44, -1.36, .46, -.80)], None, a, (.72, .74, .78), .035, False); shape([('M', -.5, -.80), ('L', .5, -.80), ('L', .36, 0), ('L', -.36, 0)], col, a); oval(0, -.80, .5, .13, (.15, .18, .21), a, shade(col, 1.25), .035); shape([('M', -.455, -.52), ('L', .455, -.52)], None, a, shade(col, .75), .04, False)
def baittin(x, y, w, a=1.0):
    """shut, rusty bait tin with a worm on the label."""
    shadow(x, y, w, a); frect(x - w * .5, y - w * .48, w, w * .48, w * .05, (.58, .36, .22), a); frect(x - w * .54, y - w * .60, w * 1.08, w * .15, w * .04, (.46, .28, .18), a); frect(x - w * .36, y - w * .40, w * .72, w * .32, w * .03, (.86, .78, .58), a); text('BAIT', x, y - w * .24, w * .26, (.36, .20, .12), a)
def sign(x, y, w, s, a=1.0, col=(.93, .90, .80), ink=RED, rot=0.0, sub=''):
    """notice hung from a nail, centred on (x, y)."""
    h = w * (.62 if sub else .42)
    with at(x, y - h * .5, 1, rot):
        ln(x, y - h * .5 - w * .16, x - w * .32, y - h * .5, (.6, .6, .6), a, 6); ln(x, y - h * .5 - w * .16, x + w * .32, y - h * .5, (.6, .6, .6), a, 6); circle(x, y - h * .5 - w * .16, 9, GREY, a); box(x, y, w, h, (.50, .36, .24), a, w * .025, col, w * .03)
        text(s, x, y - (h * .18 if sub else 0), fit(s, w * .84, h * (.46 if sub else .70)), ink, a); text(sub, x, y + h * .25, fit(sub, w * .84, h * .32), INK, a) if sub else None
def heart(x, y, w, a=1.0, col=(.90, .28, .30)):
    """solid heart centred on (x, y), w = half width."""
    shape([('M', x, y + w * .85), ('C', x - w * 1.35, y - w * .05, x - w * .85, y - w * 1.05, x, y - w * .42), ('C', x + w * .85, y - w * 1.05, x + w * 1.35, y - w * .05, x, y + w * .85)], col, a)

# ---- fourth set, 26 Dec 2026: school, bus, plane ----
def sandwich(x, y, w, a=1.0, rot=0.0):
    """triple-decker sandwich standing on y, .78 w tall (1.0 with the stick)."""
    shadow(x, y, w, a * (rot == 0))
    with _u(x, y, w, rot):
        B, C = (.86, .64, .36), (.96, .86, .64)
        shape([('M', -.5, 0), ('L', .5, 0), ('L', .5, -.15), ('L', -.5, -.15)], C, a, B, .022); shape([('M', -.53, -.15), ('L', .53, -.15), ('L', .50, -.22), ('L', -.50, -.22)], (.90, .52, .50), a)
        shape([('M', -.54, -.22), ('L', .54, -.22), ('L', .30, -.28), ('L', .14, -.22), ('L', -.06, -.29), ('L', -.54, -.28)], (.98, .78, .24), a); shape([('M', -.50, -.27), ('L', .50, -.27), ('L', .50, -.34), ('L', -.50, -.34)], (.86, .26, .22), a)
        shape([('M', -.56, -.34)] + [('C', -.56 + .14 * i + .03, -.44, -.56 + .14 * i + .11, -.44, -.56 + .14 * (i + 1), -.34) for i in range(8)] + [('L', .56, -.31), ('L', -.56, -.31)], (.38, .68, .30), a)
        shape([('M', -.52, -.38), ('L', .52, -.38), ('L', .52, -.47), ('L', -.52, -.47)], C, a, B, .022); shape([('M', -.54, -.47), ('L', .54, -.47), ('L', .34, -.54), ('L', .10, -.48), ('L', -.16, -.55), ('L', -.54, -.53)], (.98, .78, .24), a); shape([('M', -.50, -.53), ('L', .50, -.53), ('L', .50, -.59), ('L', -.50, -.59)], (.90, .52, .50), a)
        shape([('M', -.50, -.60), ('L', .50, -.60), ('C', .56, -.60, .56, -.78, .47, -.78), ('L', -.47, -.78), ('C', -.56, -.78, -.56, -.60, -.50, -.60)], C, a, B, .030)
        shape([('M', 0, -.78), ('L', 0, -1.0)], None, a, (.84, .70, .46), .018, False); oval(0, -.92, .055, .050, (.44, .58, .22), a); oval(.03, -.92, .018, .018, (.86, .26, .22), a)
def lunchbox(x, y, w, a=1.0, openp=1.0, col=(.80, .42, .58)):
    """tin lunchbox standing on y; openp lifts the lid to show it is empty."""
    h = w * .52; shadow(x, y, w, a)
    if openp > 0: frect(x - w * .5, y - h - h * .92 * openp, w, h * .92 * openp, w * .05, shade(col, .75), a); frect(x - w * .44, y - h - h * .84 * openp, w * .88, h * .76 * openp, w * .04, shade(col, .5), a); oval(x, y - h, w * .47, h * .10, (.10, .09, .10), a)
    frect(x - w * .5, y - h, w, h, w * .06, col, a); frect(x - w * .06, y - h * .92, w * .12, h * .20, 4, (.84, .86, .90), a)
    if openp <= 0: shape([('M', x - w * .16, y - h), ('C', x - w * .16, y - h - w * .16, x + w * .16, y - h - w * .16, x + w * .16, y - h)], None, a, (.84, .86, .90), w * .045, False)
def chips(x, y, w, a=1.0, rot=0.0):
    """bag of chips standing on y."""
    with _u(x, y, w, rot): shape([('M', -.42, 0), ('L', .42, 0), ('C', .50, -.4, .50, -.9, .42, -1.3), ('L', -.42, -1.3), ('C', -.50, -.9, -.50, -.4, -.42, 0)], (.93, .70, .20), a); shape([('M', -.42, -1.18), ('L', .42, -1.18)], None, a, (.72, .50, .10), .03, False); oval(0, -.62, .33, .26, (.86, .28, .22), a)
    with _u(x, y, w, rot): shape([('M', -.20, -.60), ('C', -.12, -.78, .12, -.72, .21, -.62), ('C', .12, -.50, -.10, -.46, -.20, -.60)], (.99, .88, .50), a, (.86, .62, .20), .02)
def cookie(x, y, w, a=1.0):
    circle(x, y - w * .5, w * .5, (.80, .56, .30), a); [circle(x + w * dx, y - w * .5 + w * dy, w * .07, (.30, .17, .10), a) for dx, dy in ((-.22, -.18), (.12, -.26), (.26, .06), (-.06, .04), (-.26, .20), (.10, .28))]
def bus(x, y, w, a=1.0, openp=1.0, roll=0.0, face=1, sign='SCHOOL', col=(.95, .72, .18), lit_=True):
    """yellow school bus standing on y, front towards face, door open near the front. Returns the door middle x."""
    h = w * .40; shadow(x, y, w, a); f = face; frect(x - w * .5, y - h, w * .90 + (0 if f > 0 else 0), h * .86, w * .03, col, a) if f > 0 else frect(x - w * .40, y - h, w * .90, h * .86, w * .03, col, a)
    nx = x + f * w * .45; frect(min(nx - f * w * .08, nx + f * w * .06), y - h * .56, w * .14, h * .42, w * .02, shade(col, .92), a); circle(x + f * w * .50, y - h * .32, w * .014, (.99, .95, .75), a)
    for i in range(5): wx = x - f * w * (.42 - .135 * i); frect(wx - w * .052, y - h * .87, w * .104, h * .28, 6, (.98, .88, .58) if lit_ else (.30, .42, .52), a)
    for q in (.44, .22): frect(x - w * .48 if f > 0 else x - w * .38, y - h * q, w * .86, h * .035, 0, (.14, .13, .12), a)
    dx = x + f * w * .30; frect(dx - w * .055, y - h * .88, w * .11, h * .78, 4, (.10, .10, .12), a)
    if openp < 1: frect(dx - w * .055, y - h * .88, w * .11 * (1 - openp), h * .78, 4, (.62, .76, .84), a)
    else: frect(dx - w * .075, y - h * .88, w * .02, h * .78, 2, (.62, .76, .84), a); frect(dx - w * .06, y - h * .12, w * .12, h * .05, 2, (.55, .57, .60), a)
    text(sign, x - f * w * .02, y - h * .33 + 2, h * .20, (.14, .13, .12), a)
    for q in (-.28, .40): _wheel(x + f * w * q, y - w * .055, w * .055, a, roll)
    return dx
def jet(x, y, w, a=1.0, openp=1.0):
    """front part of an airliner with its door open, nose to the right, belly at y. Returns (door middle x, door sill y)."""
    h = w * .40; frect(x - w * .75, y - h, w * 1.02, h, 0, (.60, .67, .76), a); shape([('M', x + w * .24, y - h), ('C', x + w * .42, y - h, x + w * .52, y - h * .52, x + w * .52, y - h * .40), ('C', x + w * .52, y - h * .12, x + w * .36, y, x + w * .24, y)], (.60, .67, .76), a)
    frect(x - w * .75, y - h * .30, w * 1.20, h * .10, 0, (.20, .36, .62), a); shape([('M', x + w * .30, y - h * .86), ('L', x + w * .385, y - h * .82), ('L', x + w * .43, y - h * .62), ('L', x + w * .30, y - h * .62)], (.16, .24, .36), a)
    for i in range(6): oval(x - w * .60 + w * .09 * i, y - h * .60, w * .020, h * .075, (.20, .30, .44), a)
    dx = x + w * .12; frect(dx - w * .075, y - h * .90, w * .15, h * .72, 14, (.99, .86, .54) if openp > 0 else (.80, .83, .87), a); P.quiet += 1; rrect(dx - w * .075, y - h * .90, w * .15, h * .72, 14); rgba((.55, .60, .68), a); P.c.set_line_width(7); None if P.glow else P.c.stroke(); P.quiet -= 1; return dx, y - h * .18
def suitcase(x, y, w, a=1.0, col=(.70, .32, .28), rot=0.0):
    with _u(x, y, w, rot): shape([('M', -.14, -.78), ('L', -.14, -1.10), ('L', .14, -1.10), ('L', .14, -.78)], None, a, (.70, .72, .76), .045, False); shape([('M', -.40, -.06), ('L', .40, -.06), ('L', .40, -.80), ('L', -.40, -.80)], col, a, shade(col, .7), .03); [shape([('M', q, -.10), ('L', q, -.76)], None, a, shade(col, .75), .03, False) for q in (-.2, .2)]; [oval(q, -.03, .05, .05, (.12, .12, .14), a) for q in (-.28, .28)]
def lockers(n, x0, y, w, h, a=1.0, openp=0.0, inside=None, col=(.34, .50, .62)):
    """n lockers side by side from x0, standing on y. openp = one number, or a list with one per locker. inside(i, x, y, w) draws what is in an open one (y = its shelf)."""
    O = openp if isinstance(openp, (list, tuple)) else [openp] * n; P.quiet += 1
    for i in range(n): x = x0 + w * i; frect(x + 3, y - h, w - 6, h, 4, col if O[i] < .05 else (.09, .11, .13), a); ln(x + 8, y - h * .60, x + w - 8, y - h * .60, shade(col, .55), a * (O[i] >= .05), 5)
    P.quiet -= 1
    for i in range(n):
        x = x0 + w * i; o = O[i]
        if o >= .05 and inside: inside(i, x + w * .5, y - h * .60, w)
        dw = (w - 6) * (1 - .80 * o); P.quiet += 1; frect(x + 3, y - h, dw, h, 4, shade(col, 1 + .18 * (o < .05) - .25 * o), a); [ln(x + 3 + dw * .28, y - h * (.90 - .035 * k), x + 3 + dw * .72, y - h * (.90 - .035 * k), shade(col, .6), a, 4) for k in range(3)]; circle(x + 3 + dw * .84, y - h * .48, max(4, w * .045), (.84, .86, .88), a); P.quiet -= 1
def mop(x, y, h, a=1.0, rot=0.0):
    with _u(x, y, h, rot): shape([('M', 0, -.10), ('L', 0, -1.0)], None, a, (.72, .54, .32), .030, False); shape([('M', -.05, -.14), ('L', .05, -.14), ('L', .13, 0), ('L', -.13, 0)], (.90, .90, .86), a); [shape([('M', q * .4, -.12), ('L', q, 0)], None, a, (.70, .70, .68), .010, False) for q in (-.08, -.03, .03, .08)]
def wrench(x, y, w, a=1.0, rot=0.0):
    with _u(x, y, w, rot): shape([('M', -.30, 0), ('L', .30, 0)], None, a, (.72, .75, .80), .11, False); oval(-.38, 0, .13, .13, None, a, (.72, .75, .80), .08); shape([('M', .28, -.05), ('L', .42, -.17), ('M', .28, .05), ('L', .42, .17)], None, a, (.72, .75, .80), .09, False)
def apple(x, y, w, a=1.0):
    circle(x - w * .17, y - w * .42, w * .33, (.86, .22, .20), a); circle(x + w * .17, y - w * .42, w * .33, (.86, .22, .20), a); ln(x, y - w * .66, x + w * .06, y - w * .94, (.40, .26, .14), a, w * .07); oval(x + w * .20, y - w * .86, w * .14, w * .07, (.36, .66, .30), a)
def letter(x, y, w, a=1.0, rot=0.0, s='THANK YOU', name=''):
    """handwritten note centred on (x, y), .72 w tall."""
    h = w * .72
    with at(x, y, 1, rot): frect(x - w * .5, y - h * .5, w, h, 4, (.99, .95, .78), a); heart(x, y, w * .20, a) if not s else text(s, x, y - (h * .18 if name else 0), fit(s, w * .84, h * .34), INK, a); text(name, x, y + h * .22, fit(name, w * .84, h * .40), RED, a) if name else None
def cake(x, y, w, a=1.0, t=0.0, candles=3):
    """birthday cake standing on y, .85 w tall with lit candles."""
    if a <= .01 or w < 8: return
    shadow(x, y, w, a)
    with _u(x, y, w):
        oval(0, -.03, .54, .045, (.86, .88, .92), a); shape([('M', -.44, -.05), ('L', .44, -.05), ('L', .44, -.44), ('L', -.44, -.44)], (.72, .44, .28), a); shape([('M', -.44, -.20), ('L', .44, -.20), ('L', .44, -.27), ('L', -.44, -.27)], (.98, .90, .84), a)
        shape([('M', -.46, -.36)] + [('C', -.46 + .115 * i, -.26 - .05 * (i % 2), -.46 + .115 * (i + 1), -.26 - .05 * (i % 2), -.46 + .115 * (i + 1), -.38) for i in range(8)] + [('L', .46, -.50), ('L', -.46, -.50)], (.96, .62, .72), a)
        for i in range(candles):
            cx = (i - (candles - 1) / 2) * .22; shape([('M', cx - .025, -.50), ('L', cx + .025, -.50), ('L', cx + .025, -.68), ('L', cx - .025, -.68)], (.40, .72, .90), a); k = .015 * math.sin(t * 13 + i * 2)
            shape([('M', cx, -.86), ('C', cx + .07 + k, -.76, cx + .035, -.69, cx, -.69), ('C', cx - .035, -.69, cx - .07 + k, -.76, cx, -.86)], (1.0, .78, .26), a)
def chat(x, y, w, msgs=(), a=1.0, name='MIA', gone=0.0):
    """big phone standing on y (1.35 w tall) in a chat with name; msgs = (side -1 theirs / 1 ours, text, 0-1). gone 0-1 crosses the name out."""
    h = w * 1.35; box(x, y - h / 2, w, h, (.72, .73, .76), a, 10, (.07, .09, .13), w * .09); frect(x - w * .46, y - h * .965, w * .92, h * .20, w * .05, (.16, .20, .28), a); circle(x - w * .32, y - h * .865, w * .075, (.86, .48, .52), a); text(name, x + w * .06, y - h * .865, fit(name, w * .55, w * .19), WHITE, a)
    if gone > 0: cross(x + w * .06, y - h * .865, w * .10 * gone, 1, RED, a, 16)
    yy = y - h * .72
    for side, s, u in msgs:
        if u > 0: bw = w * .84; frect(x - w * .43 + (w * .02 if side > 0 else 0), yy, bw, h * .22, w * .06, (.20, .62, .46) if side > 0 else (.88, .89, .92), a * u); text(s, x, yy + h * .11, fit(s, bw * .90, w * .20), WHITE if side > 0 else INK, a * u)
        yy += h * .27
def diploma(x, y, w, a=1.0, rot=0.0, s='DIPLOMA', sub='WITH HONORS'):
    """framed diploma centred on (x, y), .72 w tall, gold seal."""
    h = w * .72
    with at(x, y, 1, rot): box(x, y, w, h, (.62, .44, .22), a, max(6, w * .035), (.97, .94, .84), 6); text(s, x, y - h * .20, fit(s, w * .80, h * .30), INK, a); text(sub, x, y + h * .10, fit(sub, w * .80, h * .22), (.62, .20, .20), a) if sub else None; circle(x, y + h * .34, w * .055, GOLD, a)
def telegram(x, y, w, a=1.0, rot=0.0, lines=('SEND', '$50')):
    """yellow telegram form centred on (x, y), .80 w tall."""
    h = w * .80
    with at(x, y, 1, rot): frect(x - w * .5, y - h * .5, w, h, 4, (.96, .84, .50), a); frect(x - w * .5, y - h * .5, w, h * .20, 4, (.22, .24, .28), a); text('TELEGRAM', x, y - h * .40, fit('TELEGRAM', w * .8, h * .16), (.96, .84, .50), a); [text(q, x, y - h * .10 + h * .34 * i, fit(q, w * .84, h * .34), INK if i == 0 else RED, a) for i, q in enumerate(lines)]

def inhand(p, w=42, a=1.0):
    """a phone in the raised hand: inhand(person(..., to='phone'))."""
    if not p or a <= .02: return
    x, y = p[0]; frect(x - w * .5, y - w * 1.25, w, w * 1.8, 7, (.80, .82, .86), a); frect(x - w * .38, y - w * 1.13, w * .76, w * 1.5, 4, (.22, .52, .66), a)
def watch(x, y, w, a=1.0, s='10:58', col=(.13, .14, .17)):
    """cheap digital wrist watch centred on (x, y), strap up and down, 1.5 w tall."""
    frect(x - w * .28, y - w * .75, w * .56, w * 1.5, w * .06, shade(col, 1.5), a); [frect(x - w * .05, y + q * w, w * .10, w * .035, 3, (.05, .05, .06), a) for q in (.50, .60, -.55, -.65)]
    box(x, y, w, w * .84, (.34, .36, .42), a, w * .03, col, w * .12); frect(x - w * .38, y - w * .20, w * .76, w * .42, w * .03, (.66, .74, .62), a); text(s, x, y + w * .02, fit(s, w * .70, w * .34), (.08, .11, .09), a)
def cheque(x, y, w, a=1.0, amount='$73M', rot=0.0):
    """bank cheque centred on (x, y), .46 w tall."""
    h = w * .46
    with at(x, y, 1, rot): box(x, y, w, h, (.34, .56, .50), a, 7, (.86, .95, .90), 8); [ln(x - w * .43, y - h * .26 + h * .22 * i, x - w * .43 + w * (.34 - .06 * i), y - h * .26 + h * .22 * i, (.44, .62, .56), a, 5) for i in range(3)]; text(amount, x + w * .13, y - h * .02, fit(amount, w * .62, h * .62), (.10, .34, .26), a)
def flame(x, y, w, a=1.0, t=0.0):
    """fire standing on y, 1.3 w tall, flickers."""
    if a <= .01 or w < 6: return
    k = .06 * math.sin(t * 17); q = .05 * math.sin(t * 11 + 1)
    with _u(x, y, w):
        shape([('M', -.42, 0), ('C', -.62, -.45, -.18 + k, -.55, -.26 + k, -.98), ('C', -.05, -.80, -.02, -.70, .02 + q, -1.32), ('C', .30, -.95, .22, -.72, .36 + q, -.78), ('C', .62, -.40, .50, -.10, .40, 0)], (.95, .42, .16), a)
        shape([('M', -.24, 0), ('C', -.36, -.30, -.06 + k, -.44, -.02 + q, -.80), ('C', .20, -.50, .34, -.26, .24, 0)], (1.0, .80, .28), a)
def bear(x, y, w, a=1.0, t=0.0, face=-1):
    """brown bear on all fours standing on y, w long, .62 w tall; jaw and legs move."""
    shadow(x, y, w, a); B = (.42, .28, .18); D = shade(B, .72); k = .03 * math.sin(t * 6)
    with _u(x, y, w):
        if face < 0: P.c.scale(-1, 1)
        for lx, d, q in ((-.32, D, k), (.20, D, -k), (-.22, B, -k), (.30, B, k)): shape([('M', lx - .07, -.28), ('L', lx + .07, -.28), ('L', lx + .06 + q, -.01), ('L', lx - .08 + q, -.01)], d, a, d, .02)
        shape([('M', -.44, -.24), ('C', -.52, -.52, -.20, -.60, .06, -.56), ('C', .34, -.56, .44, -.40, .38, -.20), ('C', .10, -.14, -.26, -.14, -.44, -.24)], B, a); oval(.44, -.48, .15, .135, B, a); oval(.36, -.61, .045, .045, B, a); oval(.48, -.62, .045, .045, B, a)
        oval(.57, -.43, .085, .062, (.70, .54, .38), a); oval(.64, -.45, .022, .018, (.10, .08, .08), a); oval(.49, -.51, .014, .016, (.08, .06, .06), a); shape([('M', .52, -.375), ('L', .64, -.385), ('L', .60, -.335 + k)], (.60, .16, .16), a)
def fish(x, y, w, a=1.0, rot=0.0, t=0.0):
    """trout centred on (x, y), w long, the tail flicks."""
    k = .05 * math.sin(t * 14)
    with _u(x, y, w, rot):
        shape([('M', -.30, 0), ('L', -.52, -.15 + k), ('L', -.46, 0), ('L', -.52, .15 + k)], (.44, .58, .60), a); shape([('M', -.34, 0), ('C', -.10, -.24, .30, -.20, .50, 0), ('C', .30, .18, -.10, .20, -.34, 0)], (.56, .70, .70), a); shape([('M', -.28, .02), ('C', -.05, .14, .25, .14, .46, .02)], (.94, .72, .62), a)
        oval(.36, -.04, .025, .025, (.08, .08, .10), a); [oval(-.14 + .11 * i, -.06, .014, .014, (.24, .34, .36), a) for i in range(4)]; shape([('M', 0, -.15), ('L', .10, -.24), ('L', .18, -.14)], (.40, .54, .56), a)
def lookout(x, y, h, a=1.0):
    """wooden fire lookout tower standing on y. Returns the cabin floor y."""
    w = h * .42; W1 = (.46, .33, .21); top = y - h * .62
    for q in (-1, 1): ln(x + q * w * .55, y, x + q * w * .34, top, W1, a, h * .035)
    for i in range(3): ya = lerp(y, top, i / 3); yb = lerp(y, top, (i + 1) / 3); qa = lerp(.55, .34, i / 3); qb = lerp(.55, .34, (i + 1) / 3); ln(x - w * qa, ya, x + w * qb, yb, shade(W1, .75), a, h * .018); ln(x + w * qa, ya, x - w * qb, yb, shade(W1, .75), a, h * .018)
    frect(x - w * .62, top, w * 1.24, h * .04, 3, W1, a); frect(x - w * .44, top - h * .24, w * .88, h * .24, 4, shade(W1, .85), a); [frect(x - w * .38 + i * w * .27, top - h * .20, w * .21, h * .12, 3, (.98, .84, .50), a) for i in range(3)]; poly([(x - w * .62, top - h * .24), (x, top - h * .38), (x + w * .62, top - h * .24)], (.30, .20, .14), a, 0, (.30, .20, .14)); return top
def jerry(x, y, w, a=1.0, s='WATER'):
    """water can standing on y, 1.2 w tall."""
    h = w * 1.2; shadow(x, y, w, a); frect(x - w * .5, y - h * .86, w, h * .86, w * .10, (.24, .50, .80), a); box(x - w * .10, y - h * .93, w * .44, h * .15, (.18, .40, .66), a, w * .06, (.07, .08, .10), 8); frect(x + w * .24, y - h * .98, w * .20, h * .14, 4, (.92, .92, .90), a); text(s, x, y - h * .42, fit(s, w * .86, w * .34), WHITE, a)
def watergun(x, y, w, a=1.0, t=0.0, squirt=0.0, face=1, rot=0.0):
    """big pump water gun centred on (x, y), w long; squirt 0-1 shoots a jet out of the front."""
    if a <= .01 or w < 8: return
    with _u(x, y, w, rot):
        if face < 0: P.c.scale(-1, 1)
        if squirt > 0:
            for i in range(9): q = i / 9; oval(.56 + q * 1.1 * squirt, -.075 + .30 * q * q * squirt + .01 * math.sin(t * 30 + i), .050 - .012 * q, .026 + .02 * q, (.56, .82, .98), a * (1 - .35 * q))
        shape([('M', -.50, -.02), ('L', -.36, -.13), ('L', .30, -.13), ('L', .30, .02), ('L', -.30, .05), ('L', -.46, .12)], (.98, .80, .16), a); shape([('M', -.20, .02), ('L', -.05, .02), ('L', -.09, .30), ('L', -.23, .30)], (.20, .66, .40), a); shape([('M', .30, -.11), ('L', .50, -.11), ('L', .50, -.04), ('L', .30, -.04)], (.90, .30, .24), a)
        shape([('M', -.22, -.13), ('C', -.24, -.36, .20, -.36, .18, -.13)], (.30, .74, .92), a, (.92, .96, .98), .014); shape([('M', .02, .04), ('L', .30, .04), ('L', .28, .14), ('L', .04, .14)], (.20, .66, .40), a); shape([('M', -.05, .06), ('C', -.03, .14, .02, .14, .02, .06)], None, a, (.98, .80, .16), .03, False)
def probe(x, y, w, a=1.0, rot=0.0):
    """spacecraft with a big dish and arms, centred on (x, y)."""
    with _u(x, y, w, rot):
        shape([('M', -.50, .20), ('L', .52, .02)], None, a, (.62, .66, .74), .022, False); shape([('M', .10, .10), ('L', .44, .40)], None, a, (.62, .66, .74), .022, False); shape([('M', -.14, -.02), ('L', .16, -.02), ('L', .20, .26), ('L', -.18, .26)], (.86, .68, .30), a, (.60, .46, .18), .014)
        shape([('M', -.34, -.36), ('C', -.24, -.04, .24, -.04, .34, -.36)], (.90, .92, .95), a, (.60, .64, .72), .016); shape([('M', 0, -.12), ('L', 0, -.42)], None, a, (.62, .66, .74), .020, False); oval(0, -.44, .035, .035, (.92, .34, .28), a); oval(.45, .41, .055, .055, (.44, .48, .56), a); oval(.53, .02, .045, .045, (.44, .48, .56), a)
def jupiter(x, y, r, a=1.0, t=0.0):
    """striped planet with the red spot."""
    c = P.c
    if P.glow: return
    c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); frect(x - r, y - r, 2 * r, 2 * r, 0, (.86, .70, .52), a)
    for q, h, col in ((-.80, .16, (.70, .50, .36)), (-.48, .20, (.62, .40, .28)), (-.12, .13, (.94, .84, .70)), (.14, .22, (.66, .43, .30)), (.52, .15, (.76, .58, .42)), (.80, .2, (.60, .42, .32))): frect(x - r, y + q * r, 2 * r, h * r, 0, col, a)
    oval(x + r * (.30 + .10 * math.sin(t * .8)), y + r * .27, r * .22, r * .12, (.80, .32, .22), a); c.restore()
def gavel(x, y, w, a=1.0, hit=0.0):
    """judge's hammer over its block standing on y; hit 0 raised, 1 down."""
    frect(x - w * .30, y - w * .13, w * .60, w * .13, 6, (.40, .25, .14), a)
    with at(x + w * .45, y - w * .20, 1, .75 * (1 - hit)): ln(x + w * .55, y - w * .26, x - w * .02, y - w * .26, (.56, .36, .20), a, w * .07); frect(x - w * .17, y - w * .46, w * .28, w * .33, 8, (.48, .30, .17), a); [frect(x - w * .20, y - w * q, w * .34, w * .05, 4, GOLD, a) for q in (.46, .18)]
def rocket(x, y, h, a=1.0, fire=0.0, t=0.0):
    """stubby white rocket with a round capsule, standing on y (nozzle bottom)."""
    if fire > 0: flame_down(x, y - h * .02, h * .16, a * fire, t)
    with _u(x, y, h):
        for q in (-1, 1): shape([('M', q * .10, -.16), ('L', q * .20, .0), ('L', q * .10, -.02)], (.30, .36, .48), a)
        shape([('M', -.11, 0), ('L', -.11, -.72), ('L', .11, -.72), ('L', .11, 0)], (.92, .93, .95), a); shape([('M', -.11, -.72), ('C', -.11, -1.02, .11, -1.02, .11, -.72)], (.80, .84, .90), a); shape([('M', -.12, -.70), ('L', .12, -.70), ('L', .12, -.74), ('L', -.12, -.74)], (.24, .44, .78), a); oval(0, -.82, .045, .055, (.20, .34, .54), a, (.60, .64, .72), .012); shape([('M', -.11, -.14), ('L', .11, -.14), ('L', .11, -.20), ('L', -.11, -.20)], (.24, .44, .78), a)
def flame_down(x, y, w, a, t):
    k = .10 * math.sin(t * 19)
    with _u(x, y, w): shape([('M', -.5, 0), ('C', -.6, .9, -.1 + k, 1.4, k, 2.3 + k), ('C', .1 + k, 1.4, .6, .9, .5, 0)], (.98, .54, .18), a); shape([('M', -.28, 0), ('C', -.3, .6, 0, .9, k * .5, 1.5), ('C', 0, .9, .3, .6, .28, 0)], (1.0, .88, .50), a)
def tank(x, y, w, h, a=1.0, t=0.0):
    """glass water tank standing on y; draw the person between tank() and tankfront()."""
    frect(x - w / 2, y - h, w, h, 10, (.07, .16, .25), a)
def tankfront(x, y, w, h, a=1.0, t=0.0):
    if not P.glow: frect(x - w / 2, y - h * .86, w, h * .86, 8, (.26, .56, .76), a * .38)
    for i in range(6): xx = x - w / 2 + w * (i + .5) / 6; ln(xx - w * .06, y - h * .86 + 5 * math.sin(t * 3 + i), xx + w * .06, y - h * .86 + 5 * math.sin(t * 3 + i + 1), (.80, .92, .98), a * .8, 6)
    for i in range(7): q = (t * .35 + i * .37) % 1; circle(x - w * .4 + w * .8 * ((i * .61) % 1), y - h * .8 * q - 10, 5 + i % 3 * 2, (.80, .92, .98), a * .6)
    for q in (-1, 1): ln(x + q * w / 2, y, x + q * w / 2, y - h, (.60, .68, .76), a, 12)
    ln(x - w / 2, y, x + w / 2, y, (.60, .68, .76), a, 14)
def stamp(s, x, y, w, k=1.0, rot=-.14, col=RED):
    """rubber stamp hitting the paper: k from Q.pop / Q.u."""
    if k <= .02: return
    z = 1 + .8 * (1 - min(1, k)); h = w * .30
    with at(x, y, z, rot): box(x, y, w, h, col, min(1, k), 12, None, 10); text(s, x, y, fit(s, w * .88, h * .78), col, min(1, k))
def folder(x, y, w, a=1.0, s='', col=(.86, .70, .42)):
    """paper folder centred on (x, y), .72 w tall."""
    h = w * .72; frect(x - w * .5, y - h * .60, w * .36, h * .2, 10, shade(col, .86), a); frect(x - w * .5, y - h * .5, w, h, 10, col, a); text(s, x, y - h * .26, fit(s, w * .84, h * .26), INK, a) if s else None

def pickup(x, y, w, a=1.0, face=1, col=(.24, .44, .34), roll=0.0):
    """park pickup truck standing on y, driver's window lit, front towards face."""
    shadow(x, y, w, a)
    with _u(x, y, w):
        P.c.scale(face, 1); shape([('M', -.50, -.10), ('L', -.50, -.27), ('L', .02, -.27), ('L', .02, -.10)], col, a, shade(col, .6), .008); shape([('M', .0, -.10), ('L', .0, -.44), ('C', .0, -.47, .03, -.48, .06, -.48), ('L', .20, -.48), ('C', .25, -.48, .28, -.40, .31, -.29), ('L', .46, -.26), ('C', .50, -.25, .50, -.22, .50, -.18), ('L', .50, -.10)], col, a, shade(col, .6), .008)
        shape([('M', .05, -.29), ('L', .05, -.43), ('L', .19, -.43), ('C', .22, -.42, .24, -.36, .26, -.29)], (.70, .86, .92), a, shade(col, .6), .008); shape([('M', -.50, -.17), ('L', .50, -.17), ('L', .50, -.14), ('L', -.50, -.14)], CREAM, a); shape([('M', -.52, -.10), ('L', .52, -.10), ('L', .52, -.06), ('L', -.52, -.06)], (.26, .27, .30), a); oval(.48, -.21, .020, .026, GOLD, a)
        for wx in (-.30, .33): _wheel(wx, -.075, .078, a, roll)
def towel(x, y, w, a=1.0):
    """wet towel draped over a head whose middle is (x, y)."""
    with _u(x, y, w): shape([('M', -.52, .55), ('C', -.60, -.10, -.50, -.62, 0, -.62), ('C', .50, -.62, .60, -.10, .52, .10), ('L', .30, .04), ('C', .20, -.16, -.10, -.18, -.18, .0), ('L', -.22, .55)], (.92, .94, .97), a, (.68, .74, .82), .03); shape([('M', -.52, .40), ('L', -.23, .40)], None, a, (.44, .64, .84), .06, False)

# ---- third set, 26 Dec 2026 (m119-m127) ----
def eiffel(x, y, h, a=1.0, lights=0.0):
    """the Eiffel Tower standing on y, h tall; lights 0-1 = sparkles."""
    if a <= .01 or P.glow: return
    c = P.c; col = (.62, .46, .32); dk = (.42, .30, .22); half = lambda u: h * (.018 + .20 * (1 - u) ** 2.6 + .035 * (1 - u))      # u 0 ground, 1 top
    c.new_path(); c.move_to(x - half(0), y); [c.line_to(x - half(i / 30), y - h * .93 * i / 30) for i in range(1, 31)]; [c.line_to(x + half(i / 30), y - h * .93 * i / 30) for i in range(30, -1, -1)]
    q = half(0) - h * .085; c.line_to(x + q, y); c.curve_to(x + q * .9, y - h * .20, x - q * .9, y - h * .20, x - q, y); c.close_path(); rgba(col, a); c.fill_preserve(); c.save(); c.clip()
    for i in range(24): u = i / 24; v = (i + 1) / 24; ln(x - half(u), y - h * .93 * u, x + half(v), y - h * .93 * v, dk, a, h * .007); ln(x + half(u), y - h * .93 * u, x - half(v), y - h * .93 * v, dk, a, h * .007)
    c.restore()
    for u, k in ((.205, .035), (.40, .024), (.92, .014)): w = half(u / .93) + h * k; frect(x - w, y - h * u - h * .012, 2 * w, h * .030, 3, col, a); frect(x - w, y - h * u + h * .010, 2 * w, h * .008, 0, dk, a)
    ln(x, y - h * .92, x, y - h, col, a, h * .010)
    if lights > 0:
        for i in range(40): r = random.Random(i); u = r.random() * .95; circle(x + half(u) * r.uniform(-1, 1), y - h * .93 * u, h * .006, (1, .94, .66), a * lights * max(0, math.sin(P.t * 7 + i * 2.1)))
def crate(x, y, w, a=1.0, rot=0.0, h=.66, s='THIS WAY UP', cut=0.0, inside=None):
    """wooden shipping crate standing on y (turns round its middle). cut 0-1 = front opens to show inside(cx, cy, w)."""
    if a <= .01 or P.glow: return
    H_ = w * h; c = P.c; shadow(x, y, w, a); c.save(); c.translate(x, y - H_ / 2); c.rotate(rot); wd, dk, lt = (.70, .52, .33), (.46, .32, .19), (.80, .62, .41)
    frect(-w / 2, -H_ / 2, w, H_, 8, (.16, .11, .08), a)
    if cut < 1:
        n = 6
        for i in range(n): frect(-w / 2 + 4, -H_ / 2 + i * H_ / n + 3, w - 8, H_ / n - 6, 4, wd if i % 2 else lt, a * (1 - cut)); 
    if cut > 0 and inside: c.save(); c.rectangle(-w / 2 + 8, -H_ / 2 + 8, w - 16, H_ - 16); c.clip(); inside(0, 0, w); c.restore()
    for q in (-1, 1): frect(q * (w / 2 - w * .035) - w * .035, -H_ / 2, w * .07, H_, 4, dk, a); frect(-w / 2, q * (H_ / 2 - w * .03) - w * .03, w, w * .06, 4, dk, a); [circle(q * (w / 2 - w * .035), v * (H_ / 2 - w * .03), w * .010, (.75, .76, .78), a) for v in (-1, 1)]
    if s and cut < .5: text(s, 0, H_ * .16, fit(s, w * .74, w * .13), (.20, .12, .08), a * (1 - cut) , outline=0); [arrow(q * w * .20, H_ * .02, q * w * .20, -H_ * .30, 1, (.20, .12, .08), a * (1 - cut), w * .020, w * .06) for q in (-1, 1)]
    c.restore()
def skis(x, y, w, a=1.0, rot=0.0, col=(.30, .62, .90)):
    """a pair of skis, centre x, y = under the boots, tips to the right."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot)
    for dy, k in ((-w * .022, .7), (0, 1.0)): c.new_path(); c.move_to(-w * .5, dy); c.line_to(w * .40, dy); c.curve_to(w * .46, dy, w * .49, dy - w * .02, w * .51, dy - w * .06); rgba(shade(col, k), a); c.set_line_width(w * .026); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    c.restore()
def skijumper(person, x, y, h, a=1.0, rot=0.0, look='skier', air=False, mood=1, face=1):
    """skier crouched on a ramp (air False) or flying (air True), turned by rot about the skis."""
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); skis(0, 0, h * 1.25, a); person(0, 0, h, 'fly' if air else 'tuck', look=look, a=a, mood=mood); c.restore()
def javelin(x, y, w, a=1.0, rot=-.35):
    """a javelin, centre x, y, point to the right."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); ln(-w / 2, 0, w * .40, 0, (.90, .80, .36), a, w * .022); ln(-w * .06, 0, w * .10, 0, (.70, .24, .24), a, w * .034); poly([(w * .39, -w * .017), (w * .5, 0), (w * .39, w * .017)], (.84, .86, .90), a, 0, (.84, .86, .90)); c.restore()
def scoreboard(x, y, w, rows, a=1.0, hi=-1, title=''):
    """dark results board, centre x, y. rows = [(place, name, value), ...]; hi = the row that glows."""
    if a <= .01: return
    h = w * (.16 * len(rows) + .08 + (.15 if title else 0)); y0 = y - h / 2; frect(x - w / 2 - 10, y0 - 10, w + 20, h + 20, 18, (.42, .46, .54), a); frect(x - w / 2, y0, w, h, 12, (.06, .08, .12), a); yy = y0 + w * .04
    if title: text(title, x, yy + w * .065, fit(title, w * .8, w * .10), (.70, .76, .86), a); yy += w * .15
    for i, (p, n, v) in enumerate(rows):
        on = i == hi; col = GOLD if on else (.80, .84, .90); frect(x - w * .47, yy + 4, w * .94, w * .145, 8, (.26, .20, .06) if on else (.11, .14, .20), a); text(str(p), x - w * .39, yy + w * .078, w * .105, col, a); text(n, x - w * .29, yy + w * .078, fit(n, w * .44, w * .105), col, a, 'l'); text(str(v), x + w * .33, yy + w * .078, fit(str(v), w * .24, w * .105), col, a); yy += w * .16

# ---- fourth set, 26 Dec 2026 (m129-m137) ----
def sailboat(x, y, w, a=1.0, rot=0.0, t=0.0, crew=None, col=(.80, .26, .24)):
    """two-masted sailing boat, x, y = waterline middle. crew(cx, cy, h) draws someone on deck."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); b = .03 * math.sin(t * 2.2)
    for mx, mh in ((.08, 1.05), (-.24, .74)): ln(mx * w, -w * .08, mx * w, -w * mh, (.50, .36, .24), a, w * .018)
    def sail(p, k): c.new_path(); c.move_to(*[v * w for v in p[0]]); c.curve_to(*[v * w for q in p[1:4] for v in q]); [c.line_to(*[v * w for v in q]) for q in p[4:]]; c.close_path(); rgba(tuple(v * k for v in (.96, .95, .90)), a); c.fill()
    sail(((.06, -1.02), (-.02 - b, -.72), (-.14 - b, -.40), (-.20, -.22), (.06, -.22)), 1.0); sail(((.11, -.98), (.26 + b, -.66), (.38 + b, -.38), (.47, -.17), (.11, -.24)), .90); sail(((-.26, -.70), (-.33 - b, -.50), (-.40 - b, -.34), (-.45, -.22), (-.26, -.22)), .94)
    if crew: crew(-.10 * w, -w * .09, w * .30)
    c.new_path(); c.move_to(-.50 * w, -.13 * w); c.line_to(.54 * w, -.15 * w); c.curve_to(.44 * w, .02 * w, .34 * w, .10 * w, .20 * w, .11 * w); c.line_to(-.34 * w, .11 * w); c.curve_to(-.44 * w, .09 * w, -.48 * w, 0, -.50 * w, -.13 * w); c.close_path(); rgba(col, a); c.fill(); ln(-.49 * w, -.105 * w, .50 * w, -.122 * w, (.96, .94, .88), a, w * .018); [circle(q * w, -.045 * w, w * .020, (.96, .86, .58), a) for q in (-.24, -.12, .0, .12)]; c.restore()
def barrel(x, y, w, a=1.0, rot=0.0, s='', cut=0.0, inside=None):
    """oak barrel, centre x, y, w wide, 1.35 w tall. cut 1 = the front is open: inside(cx, cy, w)."""
    if a <= .01 or P.glow: return
    h = w * 1.35; c = P.c; c.save(); c.translate(x, y); c.rotate(rot)
    def body(): c.new_path(); c.move_to(-w * .40, -h / 2); c.curve_to(-w * .54, -h * .2, -w * .54, h * .2, -w * .40, h / 2); c.line_to(w * .40, h / 2); c.curve_to(w * .54, h * .2, w * .54, -h * .2, w * .40, -h / 2); c.close_path()
    body(); rgba((.62, .42, .25), a); c.fill_preserve(); c.save(); c.clip(); [ln(q * w, -h / 2, q * 1.15 * w, 0, (.44, .29, .17), a, 5) or ln(q * 1.15 * w, 0, q * w, h / 2, (.44, .29, .17), a, 5) for q in (-.30, -.15, 0, .15, .30)]; frect(-w * .6, -h * .5, w * .22, h, 0, (0, 0, 0), a * .16)
    for q in (-.40, -.20, .20, .40): frect(-w * .6, h * q - h * .025, w * 1.2, h * .05, 0, (.34, .36, .42), a)
    c.restore()
    if cut > 0:
        rrect(-w * .37, -h * .38, w * .74, h * .76, w * .10); rgba((.15, .10, .08), a * cut); c.fill()
        if inside: rrect(-w * .37, -h * .38, w * .74, h * .76, w * .10); c.save(); c.clip(); inside(0, 0, w); c.restore()
    if s: text(s, 0, 0, fit(s, w * .78, w * .24), CREAM, a, outline=8)
    c.restore()
def cat(x, y, w, a=1.0, t=0.0, face=1, col=(.36, .34, .38)):
    """a sitting cat, base at y, w wide."""
    if a <= .01 or P.glow: return
    shadow(x, y, w, a); c = P.c; dk = shade(col, .75)
    with _u(x, y, w):
        P.c.scale(face, 1); k = .10 * math.sin(t * 3); shape([('M', -.20, -.06), ('C', -.60, -.02, -.66 , -.40 + k, -.44 + k, -.52)], None, a, col, .09, False)
        shape([('M', -.28, 0), ('C', -.34, -.42, -.10, -.66, .10, -.66), ('C', .30, -.60, .26, -.20, .28, 0)], col, a); shape([('M', .04, 0), ('L', .06, -.30)], None, a, dk, .03, False); shape([('M', .18, 0), ('L', .18, -.30)], None, a, dk, .03, False)
        for q in (-1, 1): shape([('M', .14 + q * .20, -.80), ('L', .14 + q * .20, -1.12), ('L', .14 + q * .02, -.96)], col, a)
        oval(.14, -.78, .235, .205, col, a); [oval(.06 + q * .20, -.80, .042, .052 if t % 2.7 > .12 else .008, (.70, .86, .36), a) for q in (0, 1)]; [oval(.065 + q * .20, -.80, .014, .042 if t % 2.7 > .12 else .005, (.05, .05, .06), a) for q in (0, 1)]; oval(.17, -.715, .022, .015, (.86, .50, .52), a); [shape([('M', .17 + q * .07, -.70), ('L', .17 + q * .34, -.72 + d)], None, a, (.86, .86, .86), .008, False) for q in (-1, 1) for d in (-.03, .04)]
def bow(x, y, h, a=1.0, pull=0.0, face=1):
    """bow with an arrow, grip at x, y; pull 0-1."""
    if a <= .01 or P.glow: return
    c = P.c; b = h * (.16 + .10 * pull); c.new_path(); c.move_to(x - face * b, y - h / 2); c.curve_to(x + face * h * .10, y - h * .3, x + face * h * .10, y + h * .3, x - face * b, y + h / 2); rgba((.62, .40, .22), a); c.set_line_width(h * .035); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    n = x - face * (b + h * .30 * pull); ln(x - face * b, y - h / 2, n, y, (.88, .88, .84), a, 4); ln(n, y, x - face * b, y + h / 2, (.88, .88, .84), a, 4); arrow(n, y, n + face * h * .72, y, 1, (.92, .84, .60), a, 9, 28)
def leechjar(x, y, w, a=1.0, t=0.0, s='LEECHES'):
    """glass jar of leeches standing on y."""
    if a <= .01 or P.glow: return
    h = w * 1.25; shadow(x, y, w, a); frect(x - w / 2, y - h, w, h, w * .12, (.50, .66, .66), a * .55); frect(x - w * .46, y - h * .80, w * .92, h * .77, w * .10, (.34, .56, .54), a * .8); frect(x - w * .42, y - h * 1.10, w * .84, h * .14, 8, (.78, .70, .54), a); c = P.c
    for i in range(6): r = random.Random(i + 4); cx = x + r.uniform(-.30, .30) * w; cy = y - h * r.uniform(.12, .72); q = t * 2.4 + i * 2; c.new_path(); c.move_to(cx - w * .10, cy + 12 * math.sin(q)); c.curve_to(cx - w * .03, cy - 26 * math.sin(q), cx + w * .03, cy + 26 * math.sin(q), cx + w * .10, cy - 12 * math.sin(q)); rgba((.10, .09, .08), a); c.set_line_width(w * .060); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    frect(x - w * .44, y - h * .56, w * .88, h * .24, 6, CREAM, a); text(s, x, y - h * .44, fit(s, w * .78, w * .24), (.16, .14, .14), a); frect(x - w * .40, y - h * .90, w * .06, h * .78, 6, (1, 1, 1), a * .30)
def steamer(x, y, w, a=1.0, t=0.0, roll=0.0):
    """old steam engine on rails with a coach behind it (left), nose to the right, wheels on y; roll turns the wheels."""
    if a <= .01 or P.glow: return
    for i in range(9): q = (t * .5 + i / 9) % 1; circle(x + w * (.33 - .34 * q), y - w * (.40 + .16 * q), w * (.022 + .055 * q), (.80, .82, .86), a * .55 * (1 - q))
    ln(-60, y + 4, W + 60, y + 4, (.42, .44, .50), a, 9)
    with _u(x, y, w):
        G, R_, K = (.18, .34, .30), (.66, .24, .20), (.13, .14, .17)
        frect(-1.05, -.33, .84, .26, .02, (.46, .22, .18), a); frect(-1.07, -.355, .88, .035, .01, K, a); [frect(-1.0 + .155 * i, -.28, .11, .10, .01, (.98, .84, .52), a) for i in range(5)]; frect(-1.05, -.13, .84, .018, 0, GOLD, a)
        frect(-.20, -.38, .22, .31, .012, G, a); frect(-.23, -.40, .28, .032, .01, K, a); frect(-.155, -.33, .13, .11, .008, (.98, .84, .52), a); frect(.0, -.27, .40, .17, .05, G, a); [frect(.07 + .11 * i, -.272, .016, .174, 0, GOLD, a) for i in range(3)]; frect(.375, -.28, .035, .19, .012, K, a)
        shape([('M', .305, -.26), ('L', .295, -.37), ('L', .272, -.42), ('L', .388, -.42), ('L', .365, -.37), ('L', .355, -.26)], K, a); oval(.13, -.285, .04, .04, GOLD, a); oval(.415, -.225, .022, .028, (1, .92, .62), a); shape([('M', .38, -.09), ('L', .51, -.005), ('L', .36, -.005)], R_, a); frect(-.20, -.10, .60, .035, 0, R_, a)
        for cx, r in ((-.95, .045), (-.83, .045), (-.42, .045), (-.30, .045), (-.12, .068), (.05, .068), (.21, .05), (.32, .05)): oval(cx, -r, r, r, K, a); oval(cx, -r, r * .72, r * .72, R_, a); [ln(cx, -r, cx + r * .7 * math.cos(roll + k * 1.257), -r + r * .7 * math.sin(roll + k * 1.257), K, a, .010) for k in range(5)]

# ---- fifth set, 26 Dec 2026 (m139-m147) ----
WHITEWINE, REDWINE = (.95, .88, .52), (.62, .10, .20)
def mixcol(p, q, u): return tuple(lerp(a, b, cl(u)) for a, b in zip(p, q))
def wineglass(x, y, h, a=1.0, col=WHITEWINE, fill=.6, t=0.0, tilt=0.0, dye=0.0):
    """wine glass standing on y, h tall; fill 0-1; dye 0-1 = red clouds sinking in."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(tilt); w = h * .23; top, bot = -h, -h * .44
    def bowl(): c.new_path(); c.move_to(-w * .78, top); c.curve_to(-w * 1.25, -h * .72, -w * 1.0, bot, 0, bot); c.curve_to(w * 1.0, bot, w * 1.25, -h * .72, w * .78, top); c.close_path()
    ln(0, bot, 0, -h * .03, (.80, .86, .92), a, h * .022); oval(0, -h * .018, w * .80, h * .020, (.80, .86, .92), a); bowl(); rgba((.80, .88, .96), a * .20); c.fill(); c.save(); bowl(); c.clip(); lv = lerp(bot, top, fill)
    c.new_path(); c.move_to(-w * 1.5, 10); [c.line_to(-w * 1.5 + 3 * w * i / 20, lv + h * .010 * math.sin(i * .7 + t * 4)) for i in range(21)]; c.line_to(w * 1.5, 10); c.close_path(); rgba(col, a); c.fill()
    if 0 < dye < 1: [oval(w * .5 * math.sin(i * 2.1), lv + (bot - lv) * min(1, dye * 1.4) * (i + 1) / 6, w * (.18 + .5 * dye), h * (.03 + .06 * dye), REDWINE, a * .5) for i in range(6)]
    c.restore(); bowl(); rgba((.88, .93, .98), a * .9); c.set_line_width(h * .013); c.stroke(); c.new_path(); c.move_to(-w * .72, -h * .90); c.curve_to(-w * .98, -h * .74, -w * .88, -h * .60, -w * .62, -h * .53); rgba((1, 1, 1), a * .55); c.set_line_width(h * .018); c.stroke(); c.restore()
def lemon(x, y, w, a=1.0, rot=-.3):
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); shape_e(0, 0, w * .42, w * .31, (.97, .84, .24), a); shape_e(w * .42, 0, w * .09, w * .08, (.93, .78, .20), a); shape_e(-w * .42, 0, w * .07, w * .06, (.93, .78, .20), a); shape_e(-w * .10, -w * .12, w * .14, w * .06, (1, .95, .62), a * .8); c.restore()
def shape_e(x, y, rx, ry, col, a=1.0): c = P.c; c.save(); c.translate(x, y); c.scale(max(rx, .01), max(ry, .01)); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); rgba(col, a); c.fill()
def honey(x, y, w, a=1.0):
    """honey jar with a dipper, centre x, y."""
    if a <= .01 or P.glow: return
    frect(x - w * .36, y - w * .30, w * .72, w * .76, w * .12, (.93, .62, .14), a); frect(x - w * .39, y - w * .42, w * .78, w * .18, w * .05, (.96, .92, .80), a); frect(x - w * .28, y - w * .02, w * .56, w * .28, 6, (.98, .94, .82), a); poly([(x + w * .13 * math.cos(q * 1.0472), y + w * .12 + w * .13 * math.sin(q * 1.0472)) for q in range(6)], (.93, .62, .14), a, 3, (.70, .42, .08)); ln(x + w * .12, y - w * .42, x + w * .34, y - w * .80, (.62, .42, .24), a, w * .05)
def cherries(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    c = P.c
    for q in (-1, 1): c.new_path(); c.move_to(x + q * w * .22, y + w * .10); c.curve_to(x + q * w * .16, y - w * .20, x + w * .02, y - w * .38, x + w * .06, y - w * .50); rgba((.34, .50, .22), a); c.set_line_width(w * .035); c.stroke(); shape_e(x + q * w * .22, y + w * .22, w * .20, w * .19, (.80, .10, .18), a); shape_e(x + q * w * .22 - w * .07, y + w * .15, w * .05, w * .04, (1, .72, .74), a * .9)
    shape_e(x + w * .22, y - w * .46, w * .16, w * .06, (.36, .60, .28), a)
def raspberry(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    for r, (n, yy) in enumerate(((3, -.12), (4, .02), (3, .16), (2, .29), (1, .40))): [shape_e(x + (i - (n - 1) / 2) * w * .19, y + yy * w, w * .115, w * .11, (.86 - .05 * ((i + r) % 2), .20, .38), a) for i in range(n)]
    [shape_e(x + q * w * .13, y - w * .25, w * .11, w * .05, (.36, .60, .28), a) for q in (-1, 0, 1)]
def fortune(x, y, r, a=1.0, rot=0.0, stop=None, marks=(10, 65)):
    """wheel of fortune, centre x, y, pointer on top. rot turns it; stop = the number under the pointer when it stands still."""
    if a <= .01 or P.glow: return
    c = P.c; N = 8; cols = ((.86, .30, .30), (.94, .74, .28), (.30, .58, .72), (.40, .66, .46)); nums = [stop if i == 0 and stop is not None else (10, 65, 35, 80, 20, 50, 95, 40)[i] for i in range(N)]
    circle(x, y, r * 1.07, (.36, .24, .16), a); [circle(x + r * 1.03 * math.cos(i * .5236 + P.t * .0), y + r * 1.03 * math.sin(i * .5236), r * .026, (1, .92, .60) if (i + int(P.t * 5)) % 2 else (.76, .56, .26), a) for i in range(12)]
    for i in range(N):
        p = rot - math.pi / 2 + (i - .5) * math.tau / N; c.new_path(); c.move_to(x, y); c.arc(x, y, r * .97, p, p + math.tau / N); c.close_path(); rgba(cols[i % 4], a); c.fill_preserve(); rgba((.98, .95, .88), a); c.set_line_width(r * .012); c.stroke()
        
        if r > 160: c.save(); c.translate(x, y); c.rotate(p + math.pi / N + math.pi / 2); text(str(nums[i]), 0, -r * .70, r * .36, WHITE, a, outline=r * .036); c.restore()
    circle(x, y, r * .15, (.96, .92, .84), a); circle(x, y, r * .07, (.36, .24, .16), a); poly([(x - r * .11, y - r * 1.20), (x + r * .11, y - r * 1.20), (x, y - r * .93)], RED, a, 6, RED)
def bighead(x, y, r, a=1.0, inside=None, face=1, col=(.93, .92, .89), mood=0, eyes=1.0):
    """a giant head seen from the side with a window in the skull: inside(cx, cy, r) draws what is in there."""
    if a <= .01 or P.glow: return
    c = P.c; frect(x - r * .34, y + r * .72, r * .68, r * .8, r * .16, tuple(v * .80 for v in col), a); circle(x, y, r, col, a); c.new_path(); c.move_to(x + face * r * .93, y + r * .16); c.curve_to(x + face * r * 1.20, y + r * .22, x + face * r * 1.20, y + r * .42, x + face * r * .88, y + r * .44); c.close_path(); rgba(tuple(v * .90 for v in col), a); c.fill()
    for q in (.42, .74): shape_e(x + face * r * q, y + r * .18, r * .062, r * .085 * (.12 if P.t % 3.1 < .12 else 1) * eyes, (.12, .11, .13), a)
    c.new_path(); c.set_line_width(r * .05); c.set_line_cap(cairo.LINE_CAP_ROUND); rgba((.12, .11, .13), a); yy = y + r * .62; c.move_to(x + face * r * .42, yy); c.curve_to(x + face * r * .50, yy + r * .12 * mood, x + face * r * .62, yy + r * .12 * mood, x + face * r * .70, yy); c.stroke()
    if inside: circle(x - face * r * .14, y - r * .32, r * .56, (.13, .14, .19), a); inside(x - face * r * .14, y - r * .32, r * .50)
def cane(x, y, h, a=1.0, rot=0.0):
    """walking stick, its foot at x, y."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.move_to(0, 0); c.line_to(0, -h * .84); c.curve_to(0, -h * 1.04, h * .22, -h * 1.04, h * .22, -h * .84); rgba((.56, .34, .18), a); c.set_line_width(h * .055); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); frect(-h * .035, -h * .05, h * .07, h * .06, 4, (.14, .13, .14), a); c.restore()
def bagbottle(x, y, h, a=1.0, rot=0.0):
    """a bottle in a brown paper bag, base at x, y."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); frect(-h * .055, -h, h * .11, h * .36, 6, (.24, .44, .30), a); frect(-h * .07, -h * 1.01, h * .14, h * .06, 4, (.86, .72, .34), a); w = h * .19; c.new_path(); c.move_to(-w, 0); c.line_to(-w * 1.05, -h * .66); [c.line_to(-w * 1.05 + 2.1 * w * i / 6, -h * (.66 + (.05 if i % 2 else 0))) for i in range(1, 7)]; c.line_to(w, 0); c.close_path(); rgba((.70, .54, .36), a); c.fill(); [ln(-w * .5 + w * .5 * i, -h * .55, -w * .4 + w * .45 * i, -h * .1, (.56, .42, .27), a, h * .012) for i in range(3)]; c.restore()
def puff(x, y, r, col=(.78, .80, .82), a=1.0):
    """soft round cloud, no hard edge."""
    c = P.c; g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(.5, *col, a * .6); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def smoke(x, y, t, k=1.0, dx=-520, dy=160, n=26, s=1.0):
    """smoke pouring from x, y and spreading by dx, dy; k 0-1 = how much."""
    if k <= .01 or P.glow: return
    for i in range(n): r = random.Random(i); q = (t * .16 + r.random()) % 1; puff(x + dx * q + 70 * math.sin(t + i) * q, y + dy * q * r.uniform(-.6, 1.2) + 16 * math.sin(t * 2 + i), s * (50 + 200 * q), (.78, .80, .82), k * .42 * math.sin(math.pi * min(1, q * 1.15 + .12)))
def haze(t, k):
    """the whole room full of smoke, k 0-1."""
    if k <= .01 or P.glow: return
    for i in range(20): r = random.Random(i + 50); puff((r.random() * (W + 500) + t * (20 + 30 * r.random())) % (W + 500) - 250, lerp(TOP + 40, FLOOR - 40, r.random()) + 20 * math.sin(t + i), 260 + 160 * r.random(), (.74, .77, .78), k * .30)
def kettle(x, y, w, a=1.0, t=0.0):
    """whistling kettle standing on y."""
    if a <= .01 or P.glow: return
    c = P.c; [circle(x + w * (.62 + .25 * q), y - w * (.62 + .7 * q), w * (.05 + .13 * q), (.92, .94, .96), a * .7 * (1 - q)) for q in ((t * .8 + i / 6) % 1 for i in range(6))]; poly([(x + w * .30, y - w * .20), (x + w * .60, y - w * .56), (x + w * .68, y - w * .50), (x + w * .42, y - w * .06)], (.72, .26, .24), a, 0, (.72, .26, .24)); c.new_path(); c.move_to(x - w * .42, y); c.curve_to(x - w * .50, y - w * .62, x + w * .50, y - w * .62, x + w * .42, y); c.close_path(); rgba((.84, .32, .28), a); c.fill(); c.new_path(); c.arc(x, y - w * .42, w * .30, math.pi * 1.1, math.pi * 1.9); rgba((.16, .15, .17), a); c.set_line_width(w * .06); c.stroke(); circle(x, y - w * .50, w * .05, (.16, .15, .17), a); frect(x - w * .44, y - w * .06, w * .88, w * .07, 6, (.54, .18, .17), a)
def africa(x, y, r, a=1.0, hot=0.0):
    """a globe turned to Africa; hot 0-1 makes the continent glow gold."""
    if a <= .01 or P.glow: return
    c = P.c; circle(x, y, r, (.18, .40, .60), a); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); k = lambda p: [(x + r * u, y + r * v) for u, v in p]
    [poly(k(p), (.34, .54, .40), a, 0, (.34, .54, .40)) for p in (((-.45, -1), (.40, -1), (.34, -.80), (.10, -.72), (-.10, -.66), (-.34, -.72)), ((.52, -.80), (1.1, -.9), (1.1, -.2), (.80, -.16), (.62, -.40)), ((-1.1, -.2), (-.86, -.02), (-.80, .28), (-1.1, .5)))]
    af = ((-.42, -.52), (-.18, -.62), (.06, -.60), (.10, -.52), (.38, -.52), (.46, -.34), (.56, -.10), (.74, -.10), (.60, .14), (.44, .34), (.42, .54), (.28, .74), (.12, .80), (.02, .56), (-.02, .30), (-.08, .10), (-.26, .06), (-.48, .04), (-.62, -.16), (-.56, -.36)); cc = mixcol((.36, .60, .42), GOLD, hot); poly(k(af), cc, a, 10, cc); c.restore(); shape_e(x - r * .42, y - r * .48, r * .22, r * .13, (1, 1, 1), a * .14)
def saletag(x, y, w, old='$65', new='$45', a=1.0, rot=0.0):
    """shop price tag with the old price crossed out, centre x, y."""
    if a <= .01 or P.glow: return
    c = P.c; h = w * .62; c.save(); c.translate(x, y); c.rotate(rot); poly([(-w * .5, 0), (-w * .32, -h / 2), (w * .5, -h / 2), (w * .5, h / 2), (-w * .32, h / 2)], (.90, .26, .24), a, 14, (.90, .26, .24)); circle(-w * .36, 0, w * .035, (.10, .10, .12), a); (text(old, w * .08, -h * .29, w * .19, (1, .84, .82), a), ln(-w * .12, -h * .29, w * .28, -h * .29, WHITE, a, w * .022)) if old else None; text(new, w * .08, h * (.20 if old else .02), w * (.30 if old else (.44 if len(new) < 3 else .30)), WHITE, a); c.restore()

# ---- sixth set, 26 Dec 2026 (m149-m157) ----
def leaf(x, y, l, rot, col=(.26, .54, .28), a=1.0): c = P.c; c.save(); c.translate(x, y); c.rotate(rot); c.new_path(); c.move_to(0, 0); c.curve_to(l * .3, -l * .28, l * .8, -l * .20, l, 0); c.curve_to(l * .8, l * .20, l * .3, l * .28, 0, 0); c.restore(); rgba(col, a); c.fill()
def orchid(x, y, r, a=1.0, lift=0.0, rot=0.0):
    """vanilla flower: five pale petals round a frilly tube; lift 0-1 raises the little flap in the tube."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); [leaf(0, 0, r, -math.pi / 2 + (i - 2) * .92, (.80, .88, .58) if i % 2 else (.88, .93, .68), a) for i in range(5)]
    c.new_path(); c.move_to(-r * .20, -r * .16); c.curve_to(-r * .34, r * .30, -r * .40, r * .50, -r * .36, r * .62); [c.line_to(-r * .36 + r * .72 * i / 8, r * (.62 + (.09 if i % 2 else 0))) for i in range(1, 9)]; c.curve_to(r * .40, r * .50, r * .34, r * .30, r * .20, -r * .16); c.close_path(); rgba((.97, .88, .46), a); c.fill()
    shape_e(0, r * .18, r * .15, r * .24, (.72, .50, .16), a); c.save(); c.translate(0, r * .02); c.rotate(-1.5 * lift); frect(-r * .05, 0, r * .10, r * .24, r * .04, (1, .97, .84), a); c.restore(); circle(0, r * .36, r * .06, (.98, .96, .86), a); c.restore()
def pods(x, y, l, n=3, a=1.0, col=(.36, .60, .28), rot=0.0):
    """vanilla pods hanging from x, y."""
    if a <= .01 or P.glow: return
    c = P.c
    for i in range(n): q = (i - (n - 1) / 2) * .22 + rot; c.save(); c.translate(x, y); c.rotate(q); c.new_path(); c.move_to(0, 0); c.curve_to(l * .05, l * .3, -l * .05, l * .7, l * .04, l); rgba(tuple(v * (.85 + .15 * (i % 2)) for v in col), a); c.set_line_width(l * .085); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.restore()
def vine(x, y, h, a=1.0, t=0.0, flowers=1.0, podk=0.0):
    """vanilla vine climbing a wooden pole."""
    if a <= .01 or P.glow: return
    frect(x - h * .022, y - h, h * .044, h, 6, (.44, .31, .20), a); c = P.c; c.new_path(); c.move_to(x, y); [c.line_to(x + h * .05 * math.sin(i * .9), y - h * i / 16) for i in range(1, 16)]; rgba((.24, .46, .22), a); c.set_line_width(h * .022); c.stroke()
    for i in range(9): q = (i + .7) / 9.6; s = 1 if i % 2 else -1; leaf(x + h * .03 * s, y - h * q, h * .17, (0 if s > 0 else math.pi) + .25 * s + .05 * math.sin(t * 2 + i), (.24, .50, .26) if i % 3 else (.32, .60, .30), a)
    if flowers > 0: [orchid(x + h * .10 * (1 if i % 2 else -1), y - h * (.30 + .22 * i), h * .085 * flowers, a) for i in range(3)]
    if podk > 0: [pods(x + h * .08 * (1 if i % 2 else -1), y - h * (.86 - .24 * i), h * .22 * podk, 3, a) for i in range(3)]
def bee(x, y, w, a=1.0, t=0.0, face=1):
    if a <= .01 or P.glow: return
    c = P.c; y += w * .10 * math.sin(t * 7); [shape_e(x + q * w * .12, y - w * .34, w * .13, w * (.20 + .06 * math.sin(t * 40)), (.86, .92, .98), a * .75) for q in (-1, .6)]; shape_e(x, y, w * .40, w * .25, (.96, .76, .22), a); c.save(); c.translate(x, y); c.scale(w * .40, w * .25); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.save(); c.clip(); [frect(x + q * w - w * .05, y - w * .3, w * .10, w * .6, 0, (.16, .13, .10), a) for q in (-.20, .04)]; c.restore(); circle(x + face * w * .38, y - w * .02, w * .13, (.16, .13, .10), a); circle(x + face * w * .42, y - w * .05, w * .03, WHITE, a)
def melon(x, y, r, a=1.0, bow=False):
    """netted green melon with a T stem, resting on y."""
    if a <= .01 or P.glow: return
    c = P.c; cy = y - r; circle(x, cy, r, (.58, .72, .44), a); c.save(); c.new_path(); c.arc(x, cy, r, 0, 7); c.clip(); rgba((.86, .90, .70), a * .8); c.set_line_width(r * .035)
    for i in range(-5, 6): c.new_path(); c.move_to(x + i * r * .24 - r * .2, cy - r); c.curve_to(x + i * r * .30, cy - r * .3, x + i * r * .22, cy + r * .3, x + i * r * .28 + r * .14, cy + r); c.stroke(); c.new_path(); c.move_to(x - r, cy + i * r * .22); c.curve_to(x - r * .3, cy + i * r * .28 + r * .1, x + r * .3, cy + i * r * .20 - r * .1, x + r, cy + i * r * .25); c.stroke()
    shape_e(x - r * .38, cy - r * .42, r * .26, r * .18, (1, 1, 1), a * .28); c.restore(); ln(x, cy - r * .96, x, cy - r * 1.24, (.46, .56, .30), a, r * .09); ln(x - r * .26, cy - r * 1.24, x + r * .26, cy - r * 1.24, (.46, .56, .30), a, r * .10)
def pedestal(x, y, w, h, a=1.0, col=(.86, .84, .80)):
    if a <= .01 or P.glow: return
    frect(x - w * .44, y - h, w * .88, h, 4, tuple(v * .82 for v in col), a); frect(x - w / 2, y - h, w, h * .16, 6, col, a); frect(x - w / 2, y - h * .12, w, h * .12, 6, col, a)
def soda(x, y, h, a=1.0, t=0.0):
    """green melon soda in a glass bottle with a melon label, base on y."""
    if a <= .01 or P.glow: return
    c = P.c; w = h * .17; c.new_path(); c.move_to(x - w, y); c.line_to(x - w, y - h * .58); c.curve_to(x - w, y - h * .74, x - w * .42, y - h * .74, x - w * .42, y - h * .94); c.line_to(x + w * .42, y - h * .94); c.curve_to(x + w * .42, y - h * .74, x + w, y - h * .74, x + w, y - h * .58); c.line_to(x + w, y); c.close_path(); rgba((.36, .82, .46), a); c.fill(); frect(x - w * .52, y - h, w * 1.04, h * .075, 6, (.92, .92, .92), a); frect(x - w, y - h * .50, w * 2, h * .34, 0, (.97, .96, .90), a); melon(x, y - h * .20, w * .62, a); frect(x - w * .78, y - h * .60, w * .16, h * .50, 4, (.80, 1, .84), a * .5)
    [circle(x + w * .6 * math.sin(i * 2.3), y - h * (.04 + .54 * ((t * .5 + i / 7) % 1)), h * .010, (.90, 1, .92), a * .8) for i in range(7) if not .14 < (.04 + .54 * ((t * .5 + i / 7) % 1)) < .52]
def finish(x, y, w, h, s='', a=1.0, top='FINISH', col=(.84, .26, .26)):
    """race arch standing on y, open in the middle; s = the big digital clock under it."""
    if a <= .01 or P.glow: return
    [frect(x + q * w / 2 - 22, y - h, 44, h, 6, (.80, .82, .86), a) for q in (-1, 1)]; frect(x - w / 2 - 34, y - h - 20, w + 68, 116, 10, col, a); text(top, x, y - h + 38, 92, WHITE, a)
    if s: frect(x - w * .30, y - h + 104, w * .60, 122, 10, (.06, .07, .08), a); text(s, x, y - h + 165, 104, GOLD, a)
def bicycle(x, y, w, a=1.0, t=0.0, rider=None, col=(.88, .32, .26), face=1):
    """road bike on y, w long; rider(hx, hy) is drawn between the wheels: the saddle is at hx, hy."""
    if a <= .01: return
    r = w * .205; c = P.c; L, R, ax = (x - face * w * .29, y - r), (x + face * w * .29, y - r), (x - face * w * .03, y - r * .92); st, hb = (x - face * w * .12, y - w * .48), (x + face * w * .20, y - w * .50)
    if not P.glow:
        for q in (L, R): c.new_path(); c.arc(*q, r, 0, 7); rgba((.12, .13, .16), a); c.set_line_width(w * .030); c.stroke(); c.new_path(); c.arc(*q, r * .93, 0, 7); rgba((.76, .80, .84), a); c.set_line_width(w * .010); c.stroke(); [ln(q[0], q[1], q[0] + r * .92 * math.cos(t * 9 * face + i * 1.0472), q[1] + r * .92 * math.sin(t * 9 * face + i * 1.0472), (.76, .80, .84), a * .7, 3) for i in range(6)]
        [ln(*p, *q, col, a, w * .026) for p, q in ((L, ax), (L, st), (ax, st), (ax, (hb[0] - face * w * .02, hb[1] + w * .08)), ((x - face * w * .11, y - w * .42), (hb[0] - face * w * .02, hb[1] + w * .06)), (hb, R))]; ln(st[0] - w * .05, st[1], st[0] + w * .05, st[1], (.12, .13, .16), a, w * .030); ln(hb[0] - face * w * .02, hb[1], hb[0] + face * w * .08, hb[1] - w * .01, (.12, .13, .16), a, w * .026)
    if rider: rider(*st)
def passport(x, y, w, a=1.0, face_=None, rot=0.0):
    """open passport page: photo box (face_() draws in it, feet at 0, 0) and lines."""
    if a <= .01 or P.glow: return
    c = P.c; h = w * .70; c.save(); c.translate(x, y); c.rotate(rot); frect(-w / 2 - 12, -h / 2 - 12, w + 24, h + 24, 16, (.42, .13, .18), a); frect(-w / 2, -h / 2, w, h, 8, (.93, .91, .82), a); text('PASSPORT', w * .13, -h * .36, w * .115, (.42, .13, .18), a); frect(-w * .44, -h * .22, w * .36, h * .58, 6, (.66, .76, .82), a)
    c.save(); c.rectangle(-w * .44, -h * .22, w * .36, h * .58); c.clip(); c.translate(-w * .26, h * 1.54); face_() if face_ else None; c.restore(); [frect(0, -h * .16 + h * .13 * i, w * (.42, .34, .40, .26)[i], h * .045, 4, (.62, .60, .54), a) for i in range(4)]; c.restore()

# ---- seventh set, 26 Dec 2026 (m159-m177) ----
@contextlib.contextmanager
def on_(x, y, rot=0.0, sx=1.0, sy=None): c = P.c; c.save(); c.translate(x, y); c.rotate(rot); c.scale(sx, sx if sy is None else sy); yield c; c.restore()
def path(c, pts, col, a=1.0, w=0): c.new_path(); c.move_to(*pts[0]); [c.curve_to(*p) if len(p) == 6 else c.line_to(*p) for p in pts[1:]]; rgba(col, a); (c.set_line_width(w), c.set_line_cap(cairo.LINE_CAP_ROUND), c.set_line_join(cairo.LINE_JOIN_ROUND), c.stroke()) if w else c.fill()
def paperclip(x, y, l, a=1.0, rot=0.0, col=(.90, .22, .20)):
    """bent-wire paperclip, l long, centre x, y."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(-.30, .02), (.28, .02), (.42, .02, .42, .20, .28, .20), (-.38, .20), (-.56, .20, -.56, -.12, -.38, -.12), (.38, -.12), (.56, -.12, .56, .30, .38, .30), (-.16, .30)], col, a, .052)
def fishpen(x, y, l, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(-.5, 0), (-.36, -.05), (-.36, .05)], (.16, .16, .20), a); path(c, [(-.38, -.05), (-.1, -.20, .22, -.16, .30, -.02), (.50, -.16), (.46, 0), (.50, .16), (.30, .02), (.22, .16, -.1, .20, -.38, .05)], (.26, .66, .72), a); path(c, [(-.05, -.10), (.06, -.22), (.12, -.10)], (.96, .62, .26), a); shape_e(-.20, -.03, .022, .022, (.08, .08, .10), a); [path(c, [(.02 + .08 * i, -.07), (.05 + .08 * i, 0, .05 + .08 * i, .02, .02 + .08 * i, .08)], (.16, .48, .56), a, .014) for i in range(3)]
def doorknob(x, y, w, a=1.0):
    """hand-made doorknob with a smiling face."""
    if a <= .01 or P.glow: return
    frect(x - w * .20, y - w * .46, w * .40, w * .92, w * .10, (.62, .46, .24), a); circle(x, y, w * .34, GOLD, a); [circle(x + q * w * .11, y - w * .06, w * .035, (.30, .20, .08), a) for q in (-1, 1)]
    with on_(x, y, 0, w) as c: c.new_path(); c.arc(0, .04, .14, .3, 2.84); rgba((.30, .20, .08), a); c.set_line_width(.03); c.stroke()
def campstove(x, y, w, a=1.0, t=0.0):
    if a <= .01 or P.glow: return
    [flame(x + q * w * .24, y - w * .30, w * .15, a, t + q) for q in (-1, 1)]; frect(x - w / 2, y - w * .30, w, w * .30, 8, (.22, .46, .32), a); frect(x - w * .46, y - w * .34, w * .92, w * .05, 3, (.70, .72, .74), a); [circle(x + q * w * .24, y - w * .13, w * .055, (.90, .88, .80), a) for q in (-1, 1)]
def snowmobile(x, y, w, a=1.0, face=1):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, face * w, w) as c: path(c, [(-.46, -.03), (.30, -.03), (.46, -.03, .50, -.10, .50, -.14)], (.76, .80, .84), a, .035); frectc(c, -.44, -.20, .52, .14, .07, (.12, .13, .16), a); path(c, [(-.42, -.34), (-.02, -.32), (.10, -.42), (.24, -.40), (.44, -.20), (.38, -.12), (-.36, -.18)], (.88, .28, .24), a); path(c, [(.06, -.40), (.12, -.56), (.24, -.40)], (.72, .86, .94), a * .9); path(c, [(-.42, -.36), (-.02, -.34)], (.14, .14, .18), a, .07); path(c, [(.06, -.42), (-.02, -.50)], (.14, .14, .18), a, .03); path(c, [(.30, -.12), (.32, -.03)], (.4, .42, .46), a, .03)
def frectc(c, x, y, w, h, r, col, a=1.0): rrect(x, y, w, h, r); rgba(col, a); c.fill()
def snowglobe(x, y, r, a=1.0, t=0.0, who=None):
    """snow globe standing on y; who(cx, cy, h) draws the figure inside."""
    if a <= .01 or P.glow: return
    c = P.c; cy = y - r * 1.36; poly([(x - r * .72, y), (x + r * .72, y), (x + r * .58, y - r * .46), (x - r * .58, y - r * .46)], (.18, .15, .20), a, 6, (.18, .15, .20)); frect(x - r * .38, y - r * .32, r * .76, r * .20, 6, GOLD, a); circle(x, cy, r, (.52, .72, .88), a * .55); c.save(); c.new_path(); c.arc(x, cy, r * .97, 0, 7); c.clip(); shape_e(x, cy + r * .96, r * .95, r * .34, (.95, .97, 1), a); who(x, cy + r * .74, r * 1.35) if who else None
    for i in range(34): rr = random.Random(i); px = x + r * (rr.uniform(-1, 1) + .12 * math.sin(t * 2 + i)); py = cy - r + 2 * r * ((rr.random() + t * (.10 + .10 * rr.random())) % 1); circle(px, py, r * .028, WHITE, a)
    c.restore(); c.new_path(); c.arc(x, cy, r, 0, 7); rgba((.90, .96, 1), a * .8); c.set_line_width(r * .035); c.stroke(); c.new_path(); c.arc(x, cy, r * .82, math.pi * 1.08, math.pi * 1.42); rgba((1, 1, 1), a * .75); c.set_line_width(r * .06); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
def clapboard(x, y, w, a=1.0, s='ACTION', t=0.0):
    if a <= .01 or P.glow: return
    frect(x - w / 2, y - w * .22, w, w * .62, 10, (.16, .17, .21), a); text(s, x, y + w * .10, fit(s, w * .8, w * .24), WHITE, a)
    with on_(x - w / 2, y - w * .24, -.30 * abs(math.sin(t * 4))) as c: frect(0, -w * .14, w, w * .14, 6, (.93, .93, .92), a); [poly([(w * (.08 + .2 * i), -w * .14), (w * (.18 + .2 * i), -w * .14), (w * (.12 + .2 * i), 0), (w * (.02 + .2 * i), 0)], (.16, .17, .21), a, 0, (.16, .17, .21)) for i in range(5)]
def cottage(x, y, w, a=1.0, col=(.90, .86, .76)):
    """two-storey wooden house on y with a red roof and lit windows."""
    if a <= .01 or P.glow: return
    h = w * .72; frect(x - w * .42, y - h, w * .84, h, 0, col, a); [ln(x - w * .42, y - h * (.12 + .11 * i), x + w * .42, y - h * (.12 + .11 * i), tuple(v * .88 for v in col), a, 3) for i in range(8)]; poly([(x - w * .52, y - h), (x + w * .52, y - h), (x + w * .30, y - h * 1.42), (x - w * .30, y - h * 1.42)], (.62, .24, .22), a, 8, (.62, .24, .22)); frect(x + w * .16, y - h * 1.56, w * .09, h * .26, 2, (.50, .30, .26), a)
    for dx, dy in ((-.30, .86), (.12, .86), (.12, .42)): frect(x + w * dx, y - h * dy, w * .18, h * .26, 4, (.98, .84, .50), a); ln(x + w * (dx + .09), y - h * dy, x + w * (dx + .09), y - h * (dy - .26), WHITE, a, 5)
    frect(x - w * .28, y - h * .44, w * .17, h * .44, 4, (.30, .44, .52), a); circle(x - w * .14, y - h * .22, w * .012, GOLD, a)
def germ(x, y, r, a=1.0, t=0.0, col=(.46, .76, .36), face=True):
    """cheeky curved bacterium with wiggling tails."""
    if a <= .01 or P.glow: return
    with on_(x, y, .12 * math.sin(t * 3 + x), r) as c:
        [path(c, [(-.7, -.1 + .12 * i), (-1.0, -.3 + .2 * i + .12 * math.sin(t * 9 + i), -1.2, .2 * i + .12 * math.sin(t * 9 + i + 1), -1.5, -.15 + .2 * i + .14 * math.sin(t * 9 + i + 2))], col, a * .8, .07) for i in range(3)]; path(c, [(-.62, .10), (-.30, -.34, .30, -.34, .62, .10)], col, a, .56); path(c, [(-.5, -.02), (-.24, -.30, .2, -.32, .44, -.10)], tuple(min(1, v * 1.35) for v in col), a * .6, .12)
        if face: [shape_e(dx, -.10, .10, .13, WHITE, a) for dx in (.12, .42)]; [shape_e(dx + .03, -.08, .05, .07, (.08, .08, .10), a) for dx in (.12, .42)]; path(c, [(.14, .14), (.22, .24, .36, .24, .44, .14)], (.08, .10, .08), a, .05)
def beaker(x, y, w, a=1.0, fill=.7, col=(.72, .60, .34), t=0.0, rot=0.0):
    """glass beaker standing on y; tips over with rot."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c: rrect(-.42, -1.12 * fill, .84, 1.12 * fill, .06); rgba(col, a); c.fill(); [shape_e(.3 * math.sin(i * 2.4), -1.12 * fill * ((t * .4 + i / 6) % 1), .035, .035, (.94, .88, .66), a * .8) for i in range(6)]; path(c, [(-.52, -1.20), (-.44, -1.14), (-.44, -.05), (-.44, 0, -.40, 0, -.38, 0), (.38, 0), (.44, 0, .44, -.05, .44, -.05), (.44, -1.20)], (.86, .93, .98), a, .035); [path(c, [(.20, -.25 - .22 * i), (.42, -.25 - .22 * i)], (.86, .93, .98), a, .025) for i in range(4)]
def stomach(x, y, w, a=1.0, sick=0.0, t=0.0):
    """pink stomach with a face; sick 0-1 turns it green and sore."""
    if a <= .01 or P.glow: return
    col = mixcol((.93, .56, .56), (.62, .70, .40), sick)
    with on_(x, y, .03 * math.sin(t * 4), w) as c: path(c, [(-.10, -.62), (-.10, -.34)], col, a, .16); path(c, [(-.17, -.36), (.10, -.62, .56, -.50, .50, -.02), (.46, .40, .08, .54, -.22, .44), (-.42, .38, -.56, .40, -.60, .52), (-.74, .44), (-.66, .16, -.40, .12, -.24, .10), (-.04, .08, -.06, -.12, -.17, -.36)], col, a); [shape_e(dx, -.10, .035, .05, (.20, .08, .10), a) for dx in (.12, .32)]; path(c, [(.12, .14 + .04 * sick), (.18, .14 + .10 * (1 - 2 * sick), .28, .14 + .10 * (1 - 2 * sick), .34, .14 + .04 * sick)], (.20, .08, .10), a, .025); [shape_e(dx, dy, .07, .05, (.80, .20, .18), a * sick) for dx, dy in ((-.16, .30), (.10, .34), (.38, .20))]
def snake(x, y, l, a=1.0, col=(.52, .50, .30)):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, l) as c: path(c, [(-.5, 0), (-.36, -.16, -.26, .10, -.12, -.03), (.02, -.16, .12, .10, .26, -.02), (.34, -.08, .40, -.05, .46, -.03)], col, a, .055); shape_e(.47, -.03, .045, .034, col, a)
def _legs(c, xs, y0, y1, w, col, a, t, amp=.05): [path(c, [(x, y0), (x + amp * math.sin(t * 5 + i * 1.9), y1)], tuple(v * (.82 if i % 2 else 1) for v in col), a, w) for i, x in enumerate(xs)]
def ox(x, y, w, a=1.0, t=0.0, face=1, col=(.52, .32, .20)):
    """big brown ox, w long, standing on y."""
    if a <= .01 or P.glow: return
    shadow(x, y, w * .8, a)
    with on_(x, y, 0, face * w, w) as c: _legs(c, (-.33, -.22, .16, .27), -.26, -.03, .075, col, a, t * .4, .008); path(c, [(-.46, -.50), (-.52, -.40 + .02 * math.sin(t * 3), -.51, -.30, -.50 + .03 * math.sin(t * 3), -.24)], tuple(v * .7 for v in col), a, .022); path(c, [(-.46, -.36), (-.48, -.62, -.20, -.60, .10, -.62), (.32, -.66, .40, -.54, .38, -.36), (.36, -.20, -.44, -.18, -.46, -.36)], col, a); shape_e(-.10, -.42, .13, .09, (.90, .84, .74), a); hy = .01 * math.sin(t * 2); path(c, [(.30, -.62 + hy), (.44, -.72 + hy), (.56, -.62 + hy), (.60, -.46 + hy), (.54, -.38 + hy), (.44, -.42 + hy), (.32, -.46 + hy)], col, a, .05); path(c, [(.30, -.62 + hy), (.44, -.72 + hy), (.56, -.62 + hy), (.60, -.46 + hy), (.54, -.38 + hy), (.44, -.42 + hy), (.32, -.46 + hy)], col, a); shape_e(.585, -.42 + hy, .055, .05, (.86, .70, .58), a); shape_e(.60, -.43 + hy, .010, .012, (.2, .12, .1), a); path(c, [(.40, -.72 + hy), (.36, -.84 + hy, .46, -.88 + hy, .52, -.84 + hy)], (.93, .90, .80), a, .032); shape_e(.49, -.60 + hy, .014, .016, (.08, .06, .06), a); path(c, [(.36, -.68 + hy), (.26, -.66 + hy)], tuple(v * .8 for v in col), a, .045)
def elephant(x, y, w, a=1.0, t=0.0, face=1, col=(.52, .54, .60)):
    if a <= .01 or P.glow: return
    shadow(x, y, w * .8, a)
    with on_(x, y, 0, face * w, w) as c: _legs(c, (-.30, -.18, .10, .22), -.30, -.05, .12, col, a, t, .03); path(c, [(-.40, -.50), (-.46, -.36), (-.45, -.28)], tuple(v * .8 for v in col), a, .02); path(c, [(-.42, -.40), (-.44, -.74, -.08, -.76, .12, -.68), (.32, -.62, .32, -.30, .22, -.28), (0, -.24, -.38, -.22, -.42, -.40)], col, a); shape_e(.30, -.60, .17, .17, col, a); sw = .04 * math.sin(t * 2.4); path(c, [(.42, -.56), (.52, -.44, .48 + sw, -.24, .50 + sw, -.14), (.50 + sw, -.08, .56 + sw, -.06, .60 + sw, -.10)], col, a, .075); path(c, [(.39, -.46), (.46, -.38, .54, -.38, .58, -.42)], (.95, .93, .86), a, .030); ear = .03 * math.sin(t * 3); path(c, [(.22, -.70), (.06 - ear, -.78, .02 - ear, -.50, .14, -.44), (.24, -.42, .28, -.56, .22, -.70)], tuple(v * .84 for v in col), a); shape_e(.36, -.62, .014, .017, (.08, .08, .10), a)
def tiger(x, y, w, a=1.0, t=0.0, face=1):
    if a <= .01 or P.glow: return
    col = (.93, .56, .20); shadow(x, y, w * .8, a)
    with on_(x, y, 0, face * w, w) as c:
        path(c, [(-.38, -.34), (-.54, -.34, -.52, -.56 + .03 * math.sin(t * 3), -.62, -.52 + .05 * math.sin(t * 3))], col, a, .045); _legs(c, (-.30, -.20, .16, .26), -.22, -.035, .075, col, a, t, .05); path(c, [(-.40, -.28), (-.42, -.46, -.10, -.42, .10, -.44), (.30, -.48, .34, -.34, .32, -.26), (.24, -.14, -.36, -.14, -.40, -.28)], col, a); path(c, [(-.30, -.19), (-.05, -.14, .10, -.14, .24, -.19)], (.97, .94, .88), a, .05); [path(c, [(-.28 + .11 * i, -.42), (-.26 + .11 * i, -.36, -.27 + .11 * i, -.32, -.25 + .11 * i, -.28)], (.14, .10, .09), a, .024) for i in range(5)]
        shape_e(.40, -.46, .135, .125, col, a); [shape_e(dx, -.57, .042, .042, col, a) for dx in (.32, .47)]; shape_e(.45, -.40, .08, .055, (.97, .94, .88), a); shape_e(.485, -.425, .022, .016, (.20, .10, .10), a); [shape_e(dx, -.48, .013, .017, (.08, .07, .07), a) for dx in (.40, .48)]; [path(c, [(.30, -.50 + .05 * i), (.35, -.49 + .045 * i)], (.14, .10, .09), a, .018) for i in range(3)]; path(c, [(.41, -.585), (.42, -.54)], (.14, .10, .09), a, .018)
def boat(x, y, w, a=1.0, t=0.0, rider=None):
    """small wooden rowing boat floating at y; rider(x, y) stands in it."""
    if a <= .01 or P.glow: return
    y += 6 * math.sin(t * 2); rider(x, y - w * .02) if rider else None; poly([(x - w / 2, y - w * .13), (x + w / 2, y - w * .13), (x + w * .36, y + w * .05), (x - w * .36, y + w * .05)], (.50, .32, .20), a, 8, (.50, .32, .20)); ln(x - w / 2, y - w * .13, x + w / 2, y - w * .13, (.70, .50, .32), a, 12)
def balloon(x, y, r, col, a=1.0): shape_e(x, y, r * .86, r, col, a); shape_e(x - r * .30, y - r * .38, r * .20, r * .26, (1, 1, 1), a * .45); poly([(x - r * .10, y + r * 1.12), (x + r * .10, y + r * 1.12), (x, y + r * .94)], col, a, 0, col)
def flychair(x, y, s, a=1.0, t=0.0, rider=None, n=42, rope=0.0, popped=0):
    """lawn chair hanging from 42 balloons; x, y = the seat, s = size of the chair. rope = length left dangling."""
    if a <= .01 or P.glow: return
    rot = .04 * math.sin(t * 1.4); cols = ((.95, .95, .93), (.90, .32, .30), (.95, .78, .30), (.36, .62, .84), (.50, .74, .50))
    with on_(x, y, rot) as c:
        pts = []; [pts.append(((j - (m - 1) / 2) * s * .36 + s * .05 * math.sin(i), -s * (1.55 + .30 * i))) for i, m in enumerate((7, 9, 10, 9, 7)) for j in range(m)]
        [ln(p[0], p[1] + s * .2, (-1 if p[0] < 0 else 1) * s * .30, -s * .18, (.90, .90, .92), a * .55, 2.5) for p in pts[popped:]]; [balloon(p[0] + 5 * math.sin(t * 2 + i), p[1], s * .21, cols[i % 5], a) for i, p in enumerate(pts) if i >= popped]
        if rope: path(c, [(0, s * .30), (s * .10 * math.sin(t * 5), s * (.30 + rope * .5), -s * .10 * math.sin(t * 5), s * (.30 + rope * .8), s * .06 * math.sin(t * 5 + 1), s * (.30 + rope))], (.80, .70, .50), a, 7)
        if rider: rider(0, s * .30)
        [ln(-s * .34, q, s * .30, q, (.86, .88, .90), a, 8) for q in (0,)]; [ln(p, 0, r_, s * .30, (.86, .88, .90), a, 8) for p, r_ in ((-s * .30, s * .26), (s * .26, -s * .30))]; [ln(-s * (.32 + .03 * i), -s * .10 * i, -s * (.32 + .03 * i), -s * .10 * i - s * .06, ((.30, .62, .46), WHITE)[i % 2], a, 16) for i in range(5)]
def pylon(x, y, h, a=1.0, col=(.30, .26, .24)):
    if a <= .01 or P.glow: return
    ln(x, y, x, y - h, col, a, 20); [ln(x - 110, y - h * k, x + 110, y - h * k, col, a, 14) for k in (.94, .82)]; [circle(x + dx, y - h * k - 12, 9, (.70, .80, .84), a) for dx in (-100, 100) for k in (.94, .82)]
def popgun(x, y, w, a=1.0, rot=0.0):
    """toy-like pellet gun."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c: path(c, [(-.30, .06), (-.46, .30), (-.30, .32), (-.14, .08)], (.50, .32, .20), a); path(c, [(-.34, 0), (.50, 0)], (.34, .36, .42), a, .11); path(c, [(-.10, .06), (-.10, .18), (.04, .18), (.06, .06)], (.34, .36, .42), a, .03)
def storagebox(x, y, w, a=1.0, col=(.27, .30, .37), wob=0.0):
    """plain black storage box with a lid and a label holder."""
    if a <= .01 or P.glow: return
    with on_(x, y, wob): frect(-w / 2, -w * .62, w, w * .62, 6, col, a); frect(-w * .53, -w * .70, w * 1.06, w * .16, 6, tuple(v * 1.6 for v in col), a); frect(-w * .15, -w * .40, w * .30, w * .16, 4, (.86, .84, .78), a); frect(-w * .12, -w * .37, w * .24, w * .10, 2, (.98, .97, .93), a)
def flatpack(x, y, w, a=1.0, t=0.0, u=0.0):
    """box parts and screws lying on y; u 0-1 slides them together."""
    if a <= .01 or P.glow: return
    for i, (dx, dy, r, ww) in enumerate(((-.62, -.06, .3, .5), (.58, -.10, -.4, .5), (-.05, -.02, 0, .8), (.10, -.42, .7, .45))):
        with on_(x + w * lerp(dx, 0, u), y + w * lerp(dy, -.1 * i, u), lerp(r, 0, u)): frect(-w * ww / 2, -w * .10, w * ww, w * .10, 4, ((.46, .52, .64), (.58, .64, .76))[i % 2], a)
    [ln(x + w * (.8 + .08 * i), y - 4, x + w * (.8 + .08 * i), y - w * .07, (.78, .80, .84), a * (1 - u), 7) for i in range(3)]
def crane(x, y, w, a=1.0, bad=0.0, col=(.90, .36, .34), t=0.0):
    """folded paper crane; bad 0-1 = the beginner's crumpled version."""
    if a <= .01 or P.glow: return
    j = lambda i: bad * .10 * math.sin(i * 7.3); f = .05 * math.sin(t * 4)
    l1, d1 = tuple(min(1, v * 1.2) for v in col), tuple(v * .70 for v in col)
    with on_(x, y, bad * .25, w) as c: path(c, [(-.10, .06), (.06 + j(1), -.44 - f + j(2)), (.18, .06)], d1, a); path(c, [(-.06, .16), (-.44 + j(3), -.24 + j(4)), (-.34 + j(3), -.22 + j(4)), (.06, .06)], col, a); path(c, [(-.44 + j(3), -.24 + j(4)), (-.60 + j(3), -.10 + j(4)), (-.40 + j(3), -.17 + j(4))], l1, a); path(c, [(.06, .16), (.52 + j(5), -.26 + j(6)), (.02, .02)], col, a); path(c, [(-.24, .10), (0, .02), (.24, .10), (0, .28)], tuple(min(1, v * 1.08) for v in col), a); path(c, [(-.20, .10), (-.20 + j(7), -.52 + f + j(8)), (.16, .10)], l1, a); [path(c, [(-.14 + .1 * i, -.10 + .06 * i), (-.04 + .1 * i, -.02 + .06 * i)], d1, a * bad, .012) for i in range(3)]
def tuna(x, y, w, a=1.0, rot=0.0, t=0.0):
    """giant bluefin, w long, centre x, y, head to the right."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c:
        path(c, [(-.40, 0), (-.56, -.20), (-.48, 0), (-.56, .20)], (.16, .24, .38), a, .02); path(c, [(-.40, 0), (-.56, -.20), (-.48, 0), (-.56, .20)], (.16, .24, .38), a); path(c, [(-.44, 0), (-.20, -.20, .20, -.24, .50, .02), (.20, .24, -.20, .20, -.44, 0)], (.78, .84, .88), a); path(c, [(-.44, 0), (-.20, -.20, .20, -.24, .50, .02), (.24, -.06, -.16, -.06, -.44, 0)], (.16, .26, .42), a); path(c, [(-.02, -.15), (-.10, -.30), (.10, -.17)], (.16, .24, .38), a); path(c, [(-.06, .15), (-.14, .28), (.06, .17)], (.60, .66, .70), a); [path(c, [(-.12 - .05 * i, -.13 + .012 * i), (-.15 - .05 * i, -.17 + .012 * i), (-.17 - .05 * i, -.12 + .012 * i)], GOLD, a) for i in range(5)]; path(c, [(.18, .02), (.02, .06), (.18, .09)], (.24, .34, .48), a); shape_e(.38, -.03, .022, .026, WHITE, a); shape_e(.385, -.03, .012, .015, (.06, .06, .08), a); path(c, [(.50, .03), (.44, .05)], (.10, .12, .18), a, .010)
def sushi(x, y, w, a=1.0, col=(.86, .26, .30)):
    """one piece of tuna nigiri on a little board, resting on y."""
    if a <= .01 or P.glow: return
    frect(x - w * .62, y - w * .07, w * 1.24, w * .07, 6, (.62, .42, .26), a); [frect(x + q * w * .40 - w * .05, y, w * .10, w * .07, 2, (.50, .33, .20), a) for q in (-1, 1)]; frect(x - w * .42, y - w * .32, w * .84, w * .26, w * .12, (.97, .96, .92), a); path(P.c, [(x - w * .48, y - w * .22), (x - w * .40, y - w * .50, x + w * .36, y - w * .52, x + w * .48, y - w * .20), (x + w * .20, y - w * .34, x - w * .20, y - w * .34, x - w * .48, y - w * .22)], col, a); [ln(x + w * (-.22 + .18 * i), y - w * .41, x + w * (-.16 + .18 * i), y - w * .32, (.96, .56, .56), a, w * .02) for i in range(3)]
def watermelon(x, y, w, a=1.0, sq=1.0, rot=0.0):
    """striped watermelon resting on y; sq 1 = a cube, 0 = round."""
    if a <= .01 or P.glow: return
    c = P.c; r = lerp(w / 2, w * .10, sq); c.save(); c.translate(x, y - w / 2); c.rotate(rot); rrect(-w / 2, -w / 2, w, w, r); rgba((.36, .60, .30), a); c.fill_preserve(); c.clip()
    for i in range(5): px = (-.40 + .20 * i) * w; path(c, [(px, -w * .52), (px - w * .06, -w * .30), (px + w * .05, -w * .12), (px - w * .05, w * .08), (px + w * .06, w * .28), (px, w * .52)], (.13, .30, .15), a, w * .065)
    shape_e(-w * .26, -w * .28, w * .10, w * .06, (1, 1, 1), a * .25); c.restore(); ln(x, y - w, x + w * .06, y - w * 1.12, (.44, .54, .26), a, w * .05)
def glassbox(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    c = P.c; rrect(x - w / 2, y - w, w, w, 8); rgba((.70, .88, .98), a * .16); c.fill_preserve(); rgba((.86, .94, 1), a); c.set_line_width(w * .035); c.stroke(); [circle(x + p * w * .43, y - w / 2 + q * w * .43, w * .025, (.92, .92, .90), a) for p in (-1, 1) for q in (-1, 1)]; ln(x - w * .34, y - w * .86, x - w * .34, y - w * .36, WHITE, a * .5, w * .035)
def fridge(x, y, h, a=1.0, openp=0.0, inside=None):
    """tall fridge on y; openp 0-1 swings the door; inside(cx, shelf_y, w) fills the lit shelf."""
    if a <= .01 or P.glow: return
    w = h * .50; frect(x - w / 2, y - h, w, h, 14, (.84, .87, .90), a); frect(x - w * .43, y - h * .96, w * .86, h * .90, 8, (.98, .97, .88) if openp > .1 else (.78, .82, .86), a)
    if openp > .1: [frect(x - w * .43, y - h * k, w * .86, h * .014, 2, (.70, .78, .84), a) for k in (.30, .64)]; inside(x, y - h * .30, w * .62) if inside else None
    k = 1 - .82 * openp; poly([(x + w * .5, y - h), (x + w * .5 - w * k if openp < .5 else x + w * .5 + w * .55 * openp, y - h * (1 + .04 * openp)), (x + w * .5 - w * k if openp < .5 else x + w * .5 + w * .55 * openp, y + h * .03 * openp), (x + w * .5, y)], (.70, .74, .78), a, 6, (.88, .90, .93)); ln(x - w * .38 if openp < .5 else x + w * .5 + w * .46 * openp, y - h * .62, x - w * .38 if openp < .5 else x + w * .5 + w * .46 * openp, y - h * .40, (.50, .54, .58), a, 12)
def typewriter(x, y, w, a=1.0, t=0.0, page=.5):
    """old typewriter on y; page 0-1 = how far the sheet has come out."""
    if a <= .01 or P.glow: return
    hh = w * .62 * page; frect(x - w * .28, y - w * .46 - hh, w * .56, hh + w * .1, 4, (.96, .94, .87), a); [ln(x - w * .20, y - w * .40 - hh + w * .07 * (i + 1), x + w * (.20 if i % 3 else .10), y - w * .40 - hh + w * .07 * (i + 1), (.55, .54, .50), a, 5) for i in range(int(hh / (w * .07)))]; dx = w * .10 * math.sin(t * 5); frect(x - w * .46 + dx, y - w * .48, w * .92, w * .10, 8, (.18, .19, .23), a); poly([(x - w * .38, y - w * .38), (x + w * .38, y - w * .38), (x + w * .5, y), (x - w * .5, y)], (.22, .36, .38), a, 6, (.22, .36, .38)); [circle(x + w * (-.32 + .107 * i) * (1 + .12 * r), y - w * (.24 - .085 * r), w * .030, (.94, .92, .86) if (i * 3 + r + int(t * 9)) % 11 else GOLD, a) for r in range(3) for i in range(7)]
def candle(x, y, h, a=1.0, t=0.0, lit_=True, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot): frect(-h * .13, -h, h * .26, h, h * .05, (.95, .92, .82), a); [frect(q * h - h * .03, -h, h * .06, h * k, h * .03, (1, .98, .92), a) for q, k in ((-.09, .34), (.08, .22))]; ln(0, -h, 0, -h * 1.08, (.2, .18, .16), a, 5); flame(0, -h * 1.05, h * .26, a, t) if lit_ else None
def tackbox(x, y, w, a=1.0, tacks=True, t=0.0):
    """open cardboard box; tacks=True fills it with coloured thumbtacks."""
    if a <= .01 or P.glow: return
    if tacks: [(circle(x + w * (-.38 + .095 * i), y - w * (.40 + .045 * ((i * 5) % 3)), w * .058, ((.88, .30, .28), (.94, .76, .30), (.34, .60, .82), (.44, .70, .46))[i % 4], a)) for i in range(9)]
    frect(x - w / 2, y - w * .38, w, w * .38, 6, (.72, .54, .34), a); frect(x - w * .53, y - w * .42, w * 1.06, w * .07, 4, (.82, .64, .42), a)
def tack(x, y, r, a=1.0, col=(.88, .30, .28)):
    if a <= .01 or P.glow: return
    circle(x, y, r, col, a); circle(x - r * .3, y - r * .3, r * .28, (1, 1, 1), a * .6)
def matches(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    [(ln(x - w * .34 + w * .17 * i, y - w * .30, x - w * .34 + w * .17 * i, y - w * .62, (.86, .72, .48), a, w * .045), circle(x - w * .34 + w * .17 * i, y - w * .64, w * .045, (.84, .24, .22), a)) for i in range(5)]; frect(x - w / 2, y - w * .42, w, w * .42, 6, (.24, .42, .66), a); frect(x - w * .30, y - w * .32, w * .60, w * .22, 4, (.94, .90, .78), a); flame(x, y - w * .13, w * .10, a, 0)
def guesscard(x, y, w, s, a=1.0, rot=0.0):
    """numbered competition card with a written guess."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot): frect(-w / 2, -w * .32, w, w * .64, 10, (.95, .92, .82), a); frect(-w * .46, -w * .28, w * .92, w * .10, 4, (.62, .24, .22), a); text(s, 0, w * .08, fit(s, w * .8, w * .34), (.16, .18, .26), a)

# ---- eighth set: m179 to m197 ----
def penguin(x, y, h, a=1.0, t=0.0, face=1, col=(.16, .18, .26), sash=False, flap=0.0):
    """king penguin standing on y."""
    if a <= .01 or P.glow: return
    shadow(x, y, h * .5, a)
    with on_(x, y, .035 * math.sin(t * 4), face * h, h) as c:
        [shape_e(dx, -.02, .11, .035, (.20, .20, .24), a) for dx in (-.07, .10)]; path(c, [(-.13, -.06), (-.30, .0), (-.20, -.20)], col, a); path(c, [(-.12, -.80), (-.34, -.60, -.30, -.06, -.02, -.04), (.26, -.04, .30, -.50, .10, -.80)], col, a); path(c, [(.02, -.72), (-.10, -.50, -.06, -.08, .08, -.07), (.24, -.10, .25, -.50, .13, -.72)], (.95, .95, .92), a); path(c, [(.02, -.74), (.0, -.60, .06, -.56, .11, -.55), (.17, -.60, .16, -.70, .13, -.75)], (.98, .74, .24), a)
        w = .10 * math.sin(t * 6) * .5 + flap; path(c, [(-.10, -.64), (-.26 - .16 * flap, -.50 - .22 * flap, -.30 - .20 * w, -.34 - .2 * flap, -.24 - .20 * w, -.26 - .3 * flap), (-.16, -.32, -.08, -.44, -.04, -.56)], shade(col, 1.5), a)
        shape_e(.02, -.86, .14, .125, col, a); shape_e(-.045, -.83, .055, .075, (.98, .70, .20), a); path(c, [(.13, -.90), (.32, -.87), (.13, -.83)], (.24, .22, .26), a); path(c, [(.13, -.85), (.29, -.865), (.13, -.83)], (.96, .52, .22), a); shape_e(.075, -.89, .020, .024, WHITE, a); shape_e(.080, -.89, .011, .014, (.05, .05, .08), a)
        if sash: path(c, [(-.16, -.66), (.20, -.22)], (.84, .22, .24), a, .055); shape_e(.20, -.22, .05, .05, GOLD, a); shape_e(.20, -.22, .025, .025, (.96, .92, .70), a)
def chevrons(x, y, w, n, a=1.0, crown=False):
    """rank badge: n gold stripes on dark cloth."""
    if a <= .01 or P.glow: return
    frect(x - w / 2, y - w * .6, w, w * 1.2, w * .08, (.16, .20, .34), a)
    for i in range(n): yy = y + w * (.34 - .22 * i); path(P.c, [(x - w * .34, yy + w * .10), (x, yy - w * .10), (x + w * .34, yy + w * .10)], GOLD, a, w * .10)
    if crown: path(P.c, [(x - w * .28, y + w * .28), (x - w * .34, y - w * .26), (x - w * .14, y - w * .02), (x, y - w * .36), (x + w * .14, y - w * .02), (x + w * .34, y - w * .26), (x + w * .28, y + w * .28)], GOLD, a)
def sword(x, y, l, a=1.0, rot=0.0):
    """grip at x, y; blade points right before rot."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(.10, -.035), (.92, -.022), (1.0, 0), (.92, .022), (.10, .035)], (.86, .90, .95), a); path(c, [(.12, 0), (.90, 0)], (.60, .66, .74), a, .010); path(c, [(.10, -.12), (.10, .12)], GOLD, a, .045); path(c, [(-.10, 0), (.09, 0)], (.36, .20, .14), a, .055); shape_e(-.13, 0, .035, .035, GOLD, a)
def burr(x, y, r, a=1.0, rot=0.0, zoom=False):
    """burdock burr: brown seed ball packed with short stiff spines, each tipped with a small hook."""
    if a <= .01 or r < 2 or P.glow: return
    with on_(x, y, rot, r) as c:
        for ring_, (n, r0, r1, col) in enumerate(((34, .55, 1.0, (.46, .32, .18)), (30, .50, .90, (.62, .45, .26)), (20, .28, .62, (.74, .57, .34)), (10, .05, .32, (.82, .66, .42)))):
            if ring_ == 2: shape_e(0, 0, .60, .60, (.42, .29, .17), a)
            for i in range(n):
                g = 6.283 * (i + .37 * ring_) / n; ca, sa = math.cos(g), math.sin(g); k = r1 * (1 + .05 * math.sin(i * 5.1)); h = .085 if zoom else .06
                path(c, [(ca * r0 - sa * .035, sa * r0 + ca * .035), (ca * k, sa * k), (ca * r0 + sa * .035, sa * r0 - ca * .035)], col, a); path(c, [(ca * (k - .03), sa * (k - .03)), (ca * (k + h), sa * (k + h), ca * (k + h) - sa * h, sa * (k + h) + ca * h, ca * (k - .02) - sa * h * 1.1, sa * (k - .02) + ca * h * 1.1)], shade(col, 1.15), a, .022)
def hooks(x, y, w, a=1.0, t=0.0, gap=1.0):
    """velcro in close-up: hook strip above, loop strip below; gap 1 apart, 0 joined."""
    if a <= .01 or P.glow: return
    g = w * .16 * gap; frect(x - w / 2, y - w * .30 - g, w, w * .12, 8, (.20, .30, .48), a); frect(x - w / 2, y + w * .10 + g, w, w * .12, 8, (.62, .28, .30), a)
    for i in range(9): xx = x - w * .44 + w * .11 * i; yy = y - w * .18 - g; path(P.c, [(xx, yy), (xx, yy + w * .12), (xx, yy + w * .19, xx + w * .06, yy + w * .19, xx + w * .06, yy + w * .11)], (.50, .66, .90), a, w * .018); zz = y + w * .10 + g; path(P.c, [(xx - w * .03, zz), (xx - w * .06, zz - w * .16, xx + w * .08, zz - w * .16, xx + w * .04, zz)], (.92, .56, .54), a, w * .014)
def microscope(x, y, h, a=1.0):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, h) as c: path(c, [(-.30, 0), (-.30, -.07), (.28, -.07), (.28, 0)], (.26, .30, .38), a); path(c, [(.16, -.06), (.34, -.30, .30, -.62, .04, -.66)], (.34, .40, .50), a, .09); path(c, [(-.24, -.26), (.16, -.26)], (.20, .24, .30), a, .05); path(c, [(-.02, -.34), (-.10, -.80)], (.84, .87, .92), a, .15); path(c, [(-.11, -.82), (-.14, -.96)], (.24, .28, .36), a, .11); path(c, [(.0, -.30), (.01, -.36)], (.24, .28, .36), a, .08); shape_e(.24, -.40, .06, .06, (.70, .74, .80), a)
def monitor(x, y, w, a=1.0, s='', sub='', col=(.40, .94, .64), t=0.0, down=False):
    """trading screen on a stand, foot at y."""
    if a <= .01 or P.glow: return
    h = w * .60; frect(x - w * .06, y - w * .14, w * .12, w * .14, 0, (.22, .25, .32), a); frect(x - w * .20, y - w * .03, w * .40, w * .03, 6, (.28, .32, .40), a); yy = y - w * .12 - h; frect(x - w / 2, yy, w, h, 14, (.24, .27, .34), a); frect(x - w * .47, yy + w * .03, w * .94, h - w * .06, 8, (.03, .06, .09), a)
    n = 14; f = lambda i: (.5 - .34 * i / n if not down else .12 + .70 * (i / n) ** 2) + .07 * math.sin(i * 1.9 + t * 1.5); [ln(x - w * .43 + w * .86 * i / n, yy + h * (.12 + .76 * f(i)), x - w * .43 + w * .86 * (i + 1) / n, yy + h * (.12 + .76 * f(i + 1)), RED if down else (.30, .66, .48), a * .8, w * .012) for i in range(n)]
    if s: text(s, x, yy + h * (.42 if sub else .52), fit(s, w * .82, h * .46), col, a, outline=10)
    if sub: text(sub, x, yy + h * .78, fit(sub, w * .8, h * .26), WHITE, a, outline=8)
def share(x, y, w, a=1.0, rot=0.0, s='1 SHARE'):
    if a <= .01 or P.glow: return
    with on_(x, y, rot): frect(-w / 2, -w * .33, w, w * .66, 8, (.94, .92, .82), a); box(0, 0, w * .90, w * .54, (.30, .52, .44), a, max(4, w * .02), None, 6); (text(s, 0, -w * .03, fit(s, w * .74, w * .24), (.16, .30, .26), a) if s else frect(-w * .34, -w * .12, w * .68, w * .12, 3, (.30, .52, .44), a)); circle(w * .30, w * .16, w * .06, (.80, .26, .24), a); [ln(-w * .34, w * (.13 + .06 * i), w * .12, w * (.13 + .06 * i), (.60, .64, .56), a, 4) for i in range(2)]
def fairy(x, y, h, a=1.0, t=0.0, pin=False, rot=0.0, col=(.96, .82, .92), back=False):
    """paper fairy, feet at y; pin shows the hatpin behind it."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot + .03 * math.sin(t * 5 + x), h) as c:
        if pin: path(c, [(.02, .30), (.02, -.55)], (.86, .88, .92), a, .022); shape_e(.02, .30, .045, .045, (.86, .26, .28), a)
        fl = .08 * math.sin(t * 9 + x); [path(c, [(0, -.62), (s * (.20 + fl), -1.0, s * (.58 + fl), -.96, s * (.50 + fl), -.66), (s * .44, -.40, s * .2, -.38, 0, -.50)], (.74, .90, .96), a * .92) for s in (-1, 1)]
        path(c, [(-.07, -.30), (-.10, 0)], (.96, .84, .74), a, .06); path(c, [(.06, -.30), (.16, -.06)], (.96, .84, .74), a, .06); path(c, [(-.08, -.66), (-.24, -.22), (.0, -.27), (.24, -.22), (.08, -.66)], col, a); path(c, [(-.06, -.60), (-.28, -.70)], (.96, .84, .74), a, .05); path(c, [(.06, -.60), (.26, -.78)], (.96, .84, .74), a, .05); shape_e(0, -.80, .12, .12, (.98, .88, .78), a); path(c, [(-.12, -.80), (-.12, -.98, .12, -.98, .12, -.80), (.04, -.88, -.04, -.88, -.12, -.80)], (.82, .56, .26), a); [shape_e(dx, -.79, .014, .018, (.15, .1, .1), a) for dx in (-.04, .05)]
def oldcamera(x, y, w, a=1.0, flash=0.0):
    """wooden folding camera on a tripod, foot at y."""
    if a <= .01 or P.glow: return
    [ln(x + dx * .2, y - w * 1.25, x + dx, y, (.42, .28, .18), a, w * .06) for dx in (-w * .5, 0, w * .5)]; yy = y - w * 1.62; frect(x - w * .42, yy, w * .50, w * .54, 8, (.50, .32, .20), a); [frect(x + w * (.08 + .075 * i), yy + w * (.05 + .02 * i), w * .06, w * (.44 - .04 * i), 3, ((.16, .16, .20), (.26, .26, .32))[i % 2], a) for i in range(4)]; frect(x + w * .37, yy + w * .13, w * .12, w * .28, 4, (.50, .32, .20), a); circle(x + w * .52, yy + w * .27, w * .11, GOLD, a); circle(x + w * .53, yy + w * .27, w * .075, (.14, .20, .30), a)
    if flash > 0: circle(x + w * .6, yy + w * .2, w * 1.2 * flash, (1, .97, .84), a * .5 * flash)
def fairyphoto(x, y, w, a=1.0, rot=0.0, t=0.0, s=''):
    """sepia print of a fairy in the grass."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot):
        frect(-w / 2, -w * .40, w, w * .80, 6, (.95, .92, .84), a); frect(-w * .44, -w * .34, w * .88, w * .60, 3, (.42, .34, .24), a); [ln(-w * .42 + w * .06 * i, w * .26, -w * .42 + w * .06 * i + w * .02, w * (.26 - .10 - .04 * (i % 3)), (.62, .52, .36), a, w * .018) for i in range(15)]
        fairy(-w * .16, w * .20, w * .36, a, t, col=(.88, .80, .66)); fairy(w * .18, w * .16, w * .32, a, t + 2, col=(.80, .72, .58))
        if s: stamp(s, 0, w * .02, w * .8, 1)
def bathtoy(x, y, w, kind='duck', a=1.0, t=0.0, face=1, white=False, rot=0.0):
    """floating toy, waterline at y: duck, turtle, beaver, frog."""
    if a <= .01 or P.glow: return
    col = {'duck': (.98, .80, .20), 'turtle': (.26, .54, .86), 'beaver': (.84, .28, .24), 'frog': (.34, .72, .34)}[kind]
    if white: col = tuple(lerp(v, .94, white) for v in col)
    d = shade(col, .82); eye = lambda ex, ey: (shape_e(ex, ey, .035, .042, WHITE, a), shape_e(ex + .008, ey, .020, .026, (.06, .06, .08), a))
    with on_(x, y, rot + .10 * math.sin(t * 2.6 + x), face * w, w) as c:
        if kind == 'duck': path(c, [(-.50, -.32), (-.44, .10, .36, .16, .42, -.10), (.44, -.28, .20, -.34, .02, -.28), (-.16, -.20, -.36, -.24, -.50, -.32)], col, a); shape_e(.20, -.44, .22, .21, col, a); path(c, [(.38, -.50), (.60, -.44), (.38, -.36)], (.95, .50, .18), a); path(c, [(-.24, -.10), (-.10, .04, .10, .02, .14, -.12)], d, a, .05); eye(.26, -.50)
        elif kind == 'turtle': shape_e(-.02, -.06, .42, .10, shade(col, 1.3), a); path(c, [(-.38, -.08), (-.34, -.46, .26, -.46, .32, -.08)], col, a); [shape_e(dx, -.22, .07, .07, d, a) for dx in (-.18, .0, .17)]; shape_e(.44, -.20, .13, .12, shade(col, 1.3), a); eye(.48, -.24)
        elif kind == 'beaver': shape_e(-.46, -.04, .17, .07, shade(col, .6), a); path(c, [(-.36, -.02), (-.36, -.44, .12, -.44, .28, -.24), (.40, -.10, .30, .06, .10, .06)], col, a); shape_e(.24, -.38, .19, .17, col, a); shape_e(.12, -.54, .05, .05, d, a); shape_e(.41, -.36, .05, .04, (.16, .08, .08), a); path(c, [(.32, -.27), (.32, -.18), (.40, -.18), (.40, -.27)], WHITE, a); eye(.28, -.43)
        else: path(c, [(-.40, .04), (-.44, -.34, .34, -.40, .42, .02)], col, a); shape_e(.12, -.32, .26, .17, col, a); [shape_e(dx, -.48, .085, .085, col, a) for dx in (.0, .26)]; eye(.02, -.50); eye(.28, -.50); path(c, [(-.02, -.28), (.10, -.21, .24, -.21, .34, -.28)], shade(col, .55), a, .025)
def cargoship(x, y, w, a=1.0, t=0.0, roll=0.0, gone=0.0):
    """container ship on waterline y; gone 0-1 drops the top front container."""
    if a <= .01 or P.glow: return
    K_ = ((.80, .30, .26), (.26, .48, .70), (.90, .64, .22), (.34, .60, .44))
    with on_(x, y, roll + .025 * math.sin(t * 1.6), w) as c:
        path(c, [(-.50, -.13), (.52, -.13), (.44, .06), (-.44, .06)], (.24, .28, .40), a); path(c, [(-.46, .01), (.46, .01), (.44, .06), (-.44, .06)], (.62, .22, .20), a); path(c, [(-.46, -.13), (-.46, -.36), (-.32, -.36), (-.32, -.13)], (.90, .90, .88), a); [shape_e(-.42 + .035 * i, -.31, .012, .016, (.20, .30, .44), a) for i in range(3)]
        for r in range(2):
            for i in range(6):
                if r == 1 and i == 5: continue
                path(c, [(-.28 + .13 * i, -.13 - .085 * r), (-.28 + .13 * i, -.205 - .085 * r), (-.16 + .13 * i, -.205 - .085 * r), (-.16 + .13 * i, -.13 - .085 * r)], K_[(i + 2 * r) % 4], a)
        with on_(.43 + .30 * gone, -.255 + .40 * gone * gone, 1.6 * gone): path(c, [(-.06, -.038), (.06, -.038), (.06, .038), (-.06, .038)], K_[2], a)
def iceberg(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, w) as c: path(c, [(-.5, .04), (-.36, -.34), (-.14, -.28), (.06, -.62), (.26, -.30), (.38, -.36), (.5, .04)], (.86, .93, .97), a); path(c, [(.06, -.62), (.0, -.24), (.14, .04), (.5, .04), (.38, -.36), (.26, -.30)], (.66, .80, .90), a)
def jam(x, y, w, col=(.80, .20, .26), a=1.0):
    """jam jar standing on y with a cloth lid."""
    if a <= .01 or P.glow: return
    frect(x - w / 2, y - w * 1.10, w, w * 1.10, w * .16, (.86, .92, .94), a * .75); frect(x - w * .43, y - w * .92, w * .86, w * .86, w * .12, col, a); frect(x - w * .32, y - w * .68, w * .64, w * .38, 4, (.96, .94, .86), a); frect(x - w * .55, y - w * 1.26, w * 1.10, w * .24, w * .06, (.90, .90, .86) if int(x) % 2 else (.88, .52, .44), a); frect(x - w * .36, y - w * .88, w * .08, w * .70, 4, WHITE, a * .35)
def cctv(x, y, w, a=1.0, t=0.0, face=1):
    """hidden camera with a blinking red light."""
    if a <= .01 or P.glow: return
    with on_(x, y, .10 * math.sin(t * 1.4) * face, face * w, w) as c: path(c, [(-.40, .18), (-.40, -.18), (.24, -.18), (.24, .18)], (.80, .83, .88), a); path(c, [(-.40, .18), (-.40, .07), (.24, .07), (.24, .18)], (.60, .64, .70), a); path(c, [(.24, -.13), (.46, -.13), (.46, .13), (.24, .13)], (.18, .20, .26), a); shape_e(.46, 0, .05, .12, (.34, .56, .76), a); path(c, [(-.18, .18), (-.18, .38)], (.50, .54, .60), a, .07); shape_e(-.28, -.08, .045, .045, RED, a * (1 if t % 1 < .6 else .25))
def magenta(x, y, w, a=1.0, rot=0.0):
    """the one-cent magenta: eight-sided dark pink stamp with a little ship."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c:
        q = [(-.32, -.40), (.32, -.40), (.50, -.24), (.50, .24), (.32, .40), (-.32, .40), (-.50, .24), (-.50, -.24)]; path(c, q, (.66, .22, .36), a); path(c, [(u * .86, v * .86) for u, v in q] + [(q[0][0] * .86, q[0][1] * .86)], (.26, .06, .14), a, .014)
        path(c, [(-.22, -.06), (.22, -.06), (.15, .03), (-.15, .03)], (.24, .05, .12), a); [path(c, [(dx, -.08), (dx, -.30), (dx + .13, -.10)], (.24, .05, .12), a) for dx in (-.16, .0)]
        if w < 300: return
        c.save(); c.scale(1 / w, 1 / w); text('1c', 0, w * .19, w * .30, (.22, .04, .10), a); c.restore()
def diamondring(x, y, w, a=1.0, t=0.0, rot=0.0):
    """gold ring, stone on top, centre of the band at x, y."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c:
        c.new_path(); c.arc(0, .08, .36, 0, 7); rgba((.80, .60, .20), a); c.set_line_width(.10); c.stroke(); c.new_path(); c.arc(0, .08, .37, 3.4, 5.4); rgba((1, .90, .56), a); c.set_line_width(.035); c.stroke()
        path(c, [(-.24, -.44), (-.13, -.58), (.13, -.58), (.24, -.44), (0, -.20)], (.70, .88, .98), a); path(c, [(-.24, -.44), (-.09, -.44), (0, -.20)], (.86, .95, 1), a); path(c, [(-.09, -.44), (.09, -.44), (0, -.20)], (.56, .78, .94), a); path(c, [(-.13, -.58), (-.09, -.44), (.09, -.44), (.13, -.58)], (.95, .99, 1), a)
        k = .5 + .5 * math.sin(t * 5); [path(c, [(.20 + dx * .13 * k, -.60 + dy * .13 * k), (.20 - dx * .13 * k, -.60 - dy * .13 * k)], WHITE, a, .018) for dx, dy in ((1, 0), (0, 1))]
def billboard(x, y, w, a=1.0, s='', draw=None, col=(.93, .92, .88)):
    """roadside poster on legs, foot at y."""
    if a <= .01 or P.glow: return
    [frect(x + dx * w - 12, y - w * .30, 24, w * .30, 0, (.30, .30, .36), a) for dx in (-.32, .32)]; yy = y - w * .26 - w * .52; frect(x - w / 2 - 12, yy - 12, w + 24, w * .52 + 24, 6, (.34, .36, .44), a); frect(x - w / 2, yy, w, w * .52, 3, col, a)
    if draw: draw(x, yy + w * .26, w)
    if s: text(s, x, yy + w * .42, fit(s, w * .88, w * .15), INK, a)
def hinastand(x, y, w, u=1.0, a=1.0, t=0.0, missing=False):
    """four-level red doll stand on y; u 0-1 seats the dolls."""
    if a <= .01 or P.glow: return
    K_ = ((.30, .42, .74), (.90, .62, .30), (.44, .66, .46), (.78, .46, .70)); n = 0
    for r in range(4):
        ww = w * (1 - .16 * r); yy = y - w * .17 * r; frect(x - ww / 2, yy - w * .17, ww, w * .17, 3, ((.80, .20, .22), (.72, .16, .18))[r % 2], a); frect(x - ww / 2, yy - w * .17, ww, w * .022, 2, GOLD, a)
    for r in range(3, -1, -1):
        m = (5, 4, 3, 2)[r]; ww = w * (1 - .16 * r)
        for i in range(m):
            k = cl(u * 14 - n); n += 1; xx = x + ww * .8 * ((i + .5) / m - .5); yb = y - w * .17 * (r + 1) - (1 - k) * 60
            if k <= 0: continue
            path(P.c, [(xx - w * .052, yb), (xx - w * .020, yb - w * .085), (xx + w * .020, yb - w * .085), (xx + w * .052, yb)], K_[(i + r) % 4], a * k); circle(xx, yb - w * .105, w * .030, (.98, .92, .86), a * k); frect(xx - w * .030, yb - w * .142, w * .060, w * .026, 4, (.10, .09, .12), a * k)
def smartphone(x, y, h, a=1.0, rot=0.0, draw=None, col=(.95, .93, .88)):
    """upright phone, centre x, y; draw(w, h) paints the screen in local space."""
    if a <= .01 or P.glow: return
    w = h * .52
    with on_(x, y, rot):
        frect(-w / 2, -h / 2, w, h, h * .06, (.16, .18, .24), a); frect(-w * .44, -h * .455, w * .88, h * .91, h * .035, col, a)
        if draw: draw(w, h)
        frect(-w * .13, -h * .45, w * .26, h * .022, 6, (.10, .11, .15), a)

# ---- ninth set: m199 to m217 ----
def flask(x, y, h, a=1.0, rot=0.0, crack=0.0, film=0.0):
    """round lab flask, centre x, y; crack 0-1 draws the cracks, film 0-1 lights the dried plastic."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, h) as c:
        q = [(-.09, -.50), (-.09, -.20), (-.46, -.06, -.42, .46, 0, .46), (.42, .46, .46, -.06, .09, -.20), (.09, -.50)]; path(c, q, (.74, .88, .94), a * .62); path(c, q, (.92, .97, 1), a, .022); path(c, [(-.13, -.50), (.13, -.50)], (.92, .97, 1), a, .035); path(c, [(-.24, .02), (-.30, .16, -.24, .28, -.16, .34)], WHITE, a * .8, .03)
        if film > 0: path(c, [(-.08, -.42), (-.08, -.18), (-.40, -.04, -.37, .42, 0, .42), (.37, .42, .40, -.04, .08, -.18), (.08, -.42)], (.98, .74, .26), a * film, .035)
        for pts in ([(0, .10), (-.14, .02), (-.20, -.08), (-.32, .02)], [(0, .10), (.12, .02), (.16, -.12), (.07, -.24)], [(0, .10), (.16, .18), (.30, .14)], [(0, .10), (.05, .26), (-.03, .44)], [(0, .10), (-.16, .20), (-.30, .28)], [(.12, .02), (.32, .02)], [(-.14, .02), (-.08, -.16)], [(.05, .26), (.22, .36)]):
            n = max(2, int(len(pts) * min(1, crack * 1.2) + .99)); path(c, pts[:n], (.16, .24, .32), a, .014) if crack > 0 else None
def glasslayers(x, y, w, a=1.0, u=0.0):
    """glass, plastic, glass; u 0 apart, 1 pressed together."""
    if a <= .01 or P.glow: return
    for i, (col, al) in enumerate((((.66, .84, .92), .85), ((.98, .74, .26), .95), ((.66, .84, .92), .85))):
        yy = y + (i - 1) * lerp(w * .24, w * .085, u); path(P.c, [(x - w * .5, yy), (x - w * .30, yy - w * .12), (x + w * .5, yy - w * .12), (x + w * .30, yy)], col, a * al); path(P.c, [(x - w * .5, yy), (x + w * .30, yy), (x + w * .30, yy + w * .05), (x - w * .5, yy + w * .05)], shade(col, .82), a); path(P.c, [(x + w * .30, yy), (x + w * .5, yy - w * .12), (x + w * .5, yy - w * .07), (x + w * .30, yy + w * .05)], shade(col, .70), a)
def windscreen(x, y, w, a=1.0, t=0.0):
    """view from the driver's seat: road through the windshield, wheel, mirror; centre x, y."""
    if a <= .01 or P.glow: return
    with on_(x, y, 0, w) as c:
        q = [(-.50, .20), (-.40, -.24), (.40, -.24), (.50, .20)]; path(c, q, (.34, .52, .70), a); path(c, [(-.476, .10), (.476, .10), (.50, .20), (-.50, .20)], (.30, .38, .28), a); path(c, [(-.05, -.02), (.05, -.02), (.34, .20), (-.34, .20)], (.24, .25, .30), a)
        for i in range(4): k = ((t * .9 + i / 4) % 1) ** 2; path(c, [(0, -.02 + .22 * k), (0, min(.20, -.02 + .22 * k + .012 + .05 * k))], (.95, .92, .80), a, .006 + .016 * k)
        [path(c, [(s * (.10 + .4 * k), -.0 + .16 * k), (s * (.10 + .4 * k), -.02 - .16 * k)], (.18, .32, .22), a, .02 + .06 * k) for s in (-1, 1) for k in [((t * .5 + .5 * (s > 0) + j / 3) % 1) ** 2 * .8 for j in range(3)]]
        path(c, q + [q[0]], (.14, .15, .20), a, .035); path(c, [(-.30, .16), (-.14, -.20)], WHITE, a * .22, .05); path(c, [(-.56, .20), (.56, .20), (.60, .40), (-.60, .40)], (.16, .17, .22), a); c.new_path(); c.arc(-.20, .30, .15, 0, 7); rgba((.06, .07, .09), a); c.set_line_width(.032); c.stroke(); path(c, [(-.34, .30), (-.06, .30)], (.10, .11, .14), a, .03); path(c, [(-.08, -.19), (.08, -.19), (.07, -.13), (-.07, -.13)], (.10, .11, .15), a)
def roadmap(x, y, w, a=1.0, t=0.0, name='AGLOE', pin=0.0, rot=0.0, col=(.93, .89, .76)):
    """folded road map with roads, a river and one named town."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot):
        c = P.c; frect(-w * .5, -w * .32, w, w * .64, 4, col, a); [frect(-w * .5 + w * .25 * i, -w * .32, w * .125, w * .64, 0, shade(col, .94), a) for i in range(4)]; path(c, [(-w * .5, w * .10), (-w * .2, w * .22, 0, -w * .02, w * .5, w * .08)], (.50, .72, .84), a, w * .028); path(c, [(-w * .42, -w * .32), (-w * .2, -w * .05), (w * .06, w * .0), (w * .30, w * .32)], (.86, .40, .30), a, w * .014); path(c, [(w * .5, -w * .22), (w * .06, 0), (-w * .30, w * .32)], (.92, .66, .26), a, w * .012); [circle(dx * w, dy * w, w * .014, INK, a) for dx, dy in ((-.33, -.19), (.36, -.16), (.22, .22), (-.18, .24))]; circle(w * .06, 0, w * .022, RED, a)
        if name: text(name, w * .02, w * .19, fit(name, w * .55, w * .15), INK, a)
        if pin > 0: yy = -w * .30 * (1 - pin); path(c, [(w * .06, yy), (w * .0, yy - w * .09), (w * .0, yy - w * .17, w * .12, yy - w * .17, w * .12, yy - w * .09)], RED, a)
def pizza(x, y, r, a=1.0, t=0.0, slices=8):
    """whole pizza seen from above."""
    if a <= .01 or P.glow: return
    with on_(x, y, .15 * math.sin(t * 2), r) as c:
        for i in range(slices):
            c.new_path(); c.move_to(0, 0); c.arc(0, 0, 1, i * .785, (i + 1) * .785); c.close_path(); rgba((.80, .54, .26), a); c.fill(); c.new_path(); c.move_to(0, 0); c.arc(0, 0, .86, i * .785, (i + 1) * .785); c.close_path(); rgba((.98, .80, .36), a); c.fill()
            g = i * .785 + .39; [shape_e(rr * math.cos(g + dg), rr * math.sin(g + dg), .105, .105, (.80, .24, .18), a) for rr, dg in ((.62, -.16), (.40, .18))]; shape_e(.72 * math.cos(g + .2), .72 * math.sin(g + .2), .05, .03, (.34, .54, .24), a)
        [path(c, [(0, 0), (math.cos(i * .785), math.sin(i * .785))], (.72, .44, .20), a, .018) for i in range(slices)]
def bitcoin(x, y, r, a=1.0, t=0.0):
    if a <= .01 or P.glow: return
    circle(x, y, r, (.80, .48, .10), a); circle(x, y, r * .86, (.97, .62, .16), a); text('B', x + r * .03, y, r * 1.25, WHITE, a); [ln(x + dx * r, y + s * r * .44, x + dx * r, y + s * r * .62, WHITE, a, r * .11) for dx in (-.16, .10) for s in (-1, 1)]
def tiltbed(x, y, w, a=1.0, tilt=.10, who=None, t=0.0):
    """hospital bed on y tipped head-down to the left; who(x, y, h) lies on it."""
    if a <= .01: return
    c = P.c; c.save(); c.translate(x, y - w * .36); c.rotate(-tilt); 
    if not P.glow: frect(-w * .5, -w * .02, w, w * .05, 8, (.66, .72, .80), a); frect(-w * .49, -w * .10, w * .98, w * .09, w * .03, (.92, .95, .98), a); frect(-w * .54, -w * .20, w * .05, w * .28, 8, (.52, .60, .70), a); frect(w * .49, -w * .16, w * .05, w * .24, 8, (.52, .60, .70), a)
    if who: who(0, -w * .10, w * .80)
    if not P.glow: c.new_path(); c.move_to(-w * .16, -w * .10); c.curve_to(-w * .10, -w * .27, w * .30, -w * .22, w * .46, -w * .10); c.line_to(w * .46, -w * .04); c.line_to(-w * .16, -w * .04); c.close_path(); rgba((.36, .56, .72), a); c.fill()
    c.restore()
    if not P.glow: [ln(x + dx * w, y - w * (.33 + tilt * dx), x + dx * w, y - 14, (.50, .56, .66), a, 14) for dx in (-.40, .40)]; [circle(x + dx * w, y - 14, 16, (.24, .27, .34), a) for dx in (-.40, .40)]
def spinner(x, y, w, a=1.0, t=0.0, who=None):
    """human centrifuge seen from the side: hub and a swinging arm with a bed at each end."""
    if a <= .01 or P.glow: return
    k = math.cos(t * 5); frect(x - w * .07, y - w * .34, w * .14, w * .34, 8, (.40, .46, .56), a); shape_e(x, y, w * .20, w * .03, (.24, .28, .36), a); [shape_e(x, y - w * .36, w * .52, w * .07 + 8 * i, (.50, .80, .95), a * .05) for i in range(4)]; ln(x - w * .46 * k, y - w * .36, x + w * .46 * k, y - w * .36, (.66, .72, .82), a, w * .035); circle(x, y - w * .36, w * .06, (.86, .30, .28), a)
    for s in (-1, 1): xx = x + s * w * .44 * k; ww = w * (.10 + .10 * abs(k)); frect(xx - ww, y - w * .35, ww * 2, w * .05, 8, (.92, .95, .98), a); circle(xx + s * k * ww * .62, y - w * .385, w * .035, (.97, .96, .94), a); frect(xx - ww * .7 - s * k * ww * .2, y - w * .40, ww * 1.1, w * .05, w * .02, (.36, .56, .72), a)
def marshmallow(x, y, w, a=1.0, face=False, t=0.0):
    """soft white marshmallow standing on y."""
    if a <= .01 or P.glow: return
    frect(x - w * .5, y - w * .80, w, w * .80, w * .22, (.97, .95, .94), a); shape_e(x, y - w * .74, w * .44, w * .11, WHITE, a); frect(x + w * .30, y - w * .62, w * .13, w * .48, w * .06, (.88, .84, .86), a)
    if face: [shape_e(x + dx * w, y - w * .42, w * .045, w * .06, (.12, .1, .1), a) for dx in (-.15, .13)]; path(P.c, [(x - w * .09, y - w * .26), (x - w * .03, y - w * .19, x + w * .03, y - w * .19, x + w * .08, y - w * .26)], (.12, .1, .1), a, w * .03)
def starsticker(x, y, r, a=1.0, rot=0.0, col=GOLD):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, r) as c: pts = lambda k: [((k if i % 2 == 0 else k * .48) * math.cos(i * .628 - 1.571), (k if i % 2 == 0 else k * .48) * math.sin(i * .628 - 1.571)) for i in range(10)]; path(c, pts(1.12), WHITE, a, .16); path(c, pts(1.12), WHITE, a); path(c, pts(.92), col, a)
def cab(x, y, w, a=1.0, t=0.0, who=None, face=1):
    """black London taxi on y."""
    if a <= .01 or P.glow: return
    shadow(x, y, w * .5, a); k = (.13, .14, .19)
    with on_(x, y + 3 * math.sin(t * 9), 0, face * w, w) as c:
        path(c, [(-.48, -.10), (-.49, -.26), (-.44, -.30), (-.36, -.47), (-.30, -.51), (.08, -.51), (.16, -.46), (.24, -.31), (.42, -.28), (.49, -.22), (.49, -.10)], (.20, .22, .30), a); path(c, [(-.33, -.31), (-.29, -.45), (-.13, -.45), (-.13, -.31)], (.62, .78, .88), a); path(c, [(-.09, -.31), (-.09, -.45), (.06, -.45), (.12, -.42), (.18, -.31)], (.62, .78, .88), a); path(c, [(-.48, -.14), (.49, -.14)], (.42, .46, .56), a, .012); shape_e(.46, -.21, .025, .035, (1, .92, .62), a)
        path(c, [(-.14, -.51), (-.12, -.57), (.02, -.57), (.04, -.51)], GOLD, a)
        [(shape_e(dx, -.085, .085, .085, (.07, .07, .09), a), shape_e(dx, -.085, .045, .045, (.70, .74, .80), a)) for dx in (-.30, .32)]
    if who: who(x + face * w * .06, y - w * .30, w * .20)
def moped(x, y, w, a=1.0, t=0.0, rider=None, col=(.86, .32, .28)):
    """small moped riding right on y with a clipboard on the bars."""
    if a <= .01 or P.glow: return
    shadow(x, y, w * .5, a); y += 3 * math.sin(t * 14); [(circle(x + dx * w, y - w * .13, w * .13, (.09, .09, .12), a), circle(x + dx * w, y - w * .13, w * .07, (.70, .74, .80), a)) for dx in (-.34, .36)]
    with on_(x, y, 0, w) as c: path(c, [(-.46, -.24), (-.40, -.40), (-.06, -.40), (-.02, -.20), (.16, -.18), (.22, -.52)], col, a, .075); path(c, [(-.44, -.44), (-.08, -.44)], (.16, .14, .16), a, .06); path(c, [(.36, -.13), (.22, -.62)], (.70, .74, .80), a, .035); path(c, [(.12, -.64), (.26, -.62)], (.12, .12, .15), a, .04); path(c, [(.20, -.68), (.38, -.72), (.40, -.90), (.22, -.86)], (.95, .93, .84), a); path(c, [(.25, -.81), (.36, -.835)], (.86, .40, .30), a, .014); path(c, [(.24, -.75), (.36, -.775)], (.30, .52, .70), a, .014)
    if rider: rider(x - w * .22, y - w * .46)
def brain(x, y, w, a=1.0, grow=0.0, t=0.0):
    """side view of a brain; the small gold part at the back grows."""
    if a <= .01 or P.glow: return
    with on_(x, y, 0, w) as c:
        col = (.92, .62, .66); path(c, [(.06, .26), (.10, .44)], (.80, .50, .56), a, .11); path(c, [(-.50, .06), (-.54, -.30, -.20, -.44, .06, -.40), (.36, -.38, .54, -.16, .48, .08), (.44, .26, .24, .26, .12, .24), (-.10, .36, -.46, .30, -.50, .06)], col, a)
        for q in ([(-.38, -.08), (-.30, -.24, -.18, -.10, -.10, -.22)], [(-.06, -.34), (.02, -.20, .12, -.32, .16, -.16)], [(.24, -.30), (.20, -.14, .36, -.16, .36, -.02)], [(-.42, .12), (-.30, .02, -.24, .16, -.12, .06)], [(.02, .0), (.12, -.08, .20, .06, .32, .02)], [(-.24, .24), (-.16, .16, -.06, .24, .02, .14)]): path(c, q, (.76, .42, .50), a, .022)
        k = 1 + 1.1 * grow + .05 * math.sin(t * 6) * grow; shape_e(-.10, .10, .115 * k, .062 * k, (.70, .44, .10), a); shape_e(-.10, .10, .10 * k, .050 * k, GOLD, a)
def sodacan(x, y, h, a=1.0, crush=0.0, rot=0.0, col=(.84, .24, .24)):
    """aluminum drinks can standing on y; crush 0-1."""
    if a <= .01 or P.glow: return
    hh = h * (1 - .62 * crush); w = h * .52
    with on_(x, y, rot):
        z = w * .16 * crush; q = [(-w * .5, -hh * .06), (-w * .5 + z, -hh * .30), (-w * .5 - z, -hh * .52), (-w * .5 + z, -hh * .74), (-w * .5, -hh * .92), (w * .5, -hh * .92), (w * .5 - z, -hh * .74), (w * .5 + z, -hh * .52), (w * .5 - z, -hh * .30), (w * .5, -hh * .06)]
        path(P.c, q, col, a); shape_e(0, -hh * .06, w * .5, h * .055, shade(col, .8), a); shape_e(0, -hh * .92, w * .5, h * .06, (.80, .84, .88), a); shape_e(0, -hh * .93, w * .40, h * .04, (.62, .67, .73), a); path(P.c, [(-w * .30, -hh * .20), (-w * .30 + z * .5, -hh * .80)], WHITE, a * .4, w * .09); [path(P.c, [(-w * .5, -hh * q_), (w * .0, -hh * (q_ - .10), w * .2, -hh * (q_ + .08), w * .5, -hh * q_)], WHITE, a * .9, h * .045 * (1 - .5 * crush)) for q_ in (.50,)]
def obelisk(x, y, h, a=1.0, tip=0.0):
    """Washington Monument on y; tip 0-1 lights the metal point."""
    if a <= .01 or P.glow: return
    w = h * .13; path(P.c, [(x - w * .5, y), (x - w * .36, y - h * .90), (x + w * .36, y - h * .90), (x + w * .5, y)], (.86, .85, .82), a); path(P.c, [(x + w * .05, y), (x + w * .05, y - h * .90), (x + w * .36, y - h * .90), (x + w * .5, y)], (.70, .70, .70), a); path(P.c, [(x - w * .36, y - h * .90), (x, y - h), (x + w * .36, y - h * .90)], (.92, .91, .88), a)
    if tip > 0: circle(x, y - h * .985, h * .11 * tip, (1, .95, .7), a * .30); path(P.c, [(x - w * .15, y - h * .955), (x, y - h * 1.0), (x + w * .15, y - h * .955)], (.92, .97, 1), a); [ln(x + math.cos(g) * h * .05, y - h * .985 + math.sin(g) * h * .05, x + math.cos(g) * h * .09 * tip, y - h * .985 + math.sin(g) * h * .09 * tip, WHITE, a, 6) for g in [i * .785 for i in range(8)]]
def alutip(x, y, h, a=1.0):
    """the 100-ounce aluminum pyramid, standing on y."""
    if a <= .01 or P.glow: return
    path(P.c, [(x - h * .34, y), (x, y - h), (x + h * .06, y)], (.90, .94, .98), a); path(P.c, [(x + h * .06, y), (x, y - h), (x + h * .34, y - h * .06)], (.62, .68, .76), a); path(P.c, [(x - h * .20, y - h * .10), (x - h * .02, y - h * .80)], WHITE, a * .8, h * .02)
def barbell(x, y, w, a=1.0, rot=0.0, col=(.30, .56, .84)):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c: path(c, [(-.5, 0), (.5, 0)], (.78, .82, .88), a, .030); [(path(c, [(s * .34, -q * .5), (s * .34, q * .5)], shade(col, .85), a, .06) if q > .2 else None) for s in (-1, 1) for q in (.36,)]; [path(c, [(s * .42, -.12), (s * .42, .12)], col, a, .05) for s in (-1, 1)]
def basket(x, y, w, a=1.0):
    """picnic basket with a checked cloth, on y."""
    if a <= .01 or P.glow: return
    path(P.c, [(x - w * .40, y - w * .46), (x - w * .30, y - w * .95, x + w * .30, y - w * .95, x + w * .40, y - w * .46)], (.56, .38, .20), a, w * .05); path(P.c, [(x - w * .5, y - w * .48), (x + w * .5, y - w * .48), (x + w * .42, y), (x - w * .42, y)], (.74, .52, .28), a); [ln(x - w * .46, y - w * (.10 + .12 * i), x + w * .46, y - w * (.10 + .12 * i), (.60, .40, .20), a, 5) for i in range(3)]; [frect(x - w * .5 + w * .125 * i, y - w * .54, w * .125, w * .13, 0, ((.88, .28, .28), WHITE)[i % 2], a) for i in range(8)]
def penny(x, y, r, a=1.0, sq=1.0):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, r * max(.08, abs(sq)), r) as c: shape_e(0, 0, 1, 1, (.58, .32, .16), a); shape_e(0, 0, .88, .88, (.80, .48, .26), a); path(c, [(0, .50), (0, .20)], (.52, .28, .14), a, .06); path(c, [(0, .26), (-.50, .20, -.40, -.10, -.46, -.18), (-.24, -.14, -.22, -.16, -.20, -.30), (-.10, -.24, -.08, -.40, 0, -.56), (.08, -.40, .10, -.24, .20, -.30), (.22, -.16, .24, -.14, .46, -.18), (.40, -.10, .50, .20, 0, .26)], (.52, .28, .14), a)

# ---- tenth set, 26 Dec 2026: peas, mine, bible, hog, old plane, violin, bags, turtles ----
def peatube(x, y, l, a=1.0, rot=-.5, puff_=0.0):
    """long rubber tube, mouth end at (x, y); puff_ 0-1 = a pea on its way out."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(0, 0), (1, 0)], (.30, .24, .22), a, .075); path(c, [(0, -.012), (1, -.012)], (.56, .44, .38), a, .022); shape_e(1, 0, .016, .04, (.10, .08, .08), a)
def pea(x, y, r, a=1.0): circle(x, y, r, (.52, .74, .30), a) if not P.glow else None; circle(x - r * .3, y - r * .3, r * .28, (.80, .94, .60), a) if not P.glow else None
def peabowl(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    [pea(x + w * dx, y - w * (.40 + dy), w * .07, a) for dx, dy in ((-.3, 0), (-.18, .05), (-.06, .02), (.08, .06), (.2, .03), (.32, 0), (-.1, .12), (.05, .13))]; path(P.c, [(x - w * .48, y - w * .40), (x - w * .40, y - w * .05, x - w * .2, y, x, y), (x + w * .2, y, x + w * .40, y - w * .05, x + w * .48, y - w * .40)], (.62, .44, .30), a)
def alarmclock(x, y, r, a=1.0, t=0.0, ring_=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, .12 * ring_ * math.sin(t * 40), r) as c: [path(c, [(s * .5, .8), (s * .72, 1.08)], (.60, .44, .20), a, .13) for s in (-1, 1)]; [shape_e(s * .56, -.92, .36, .28, (.90, .72, .30), a) for s in (-1, 1)]; path(c, [(0, -1), (0, -1.24)], (.60, .44, .20), a, .1); shape_e(0, 0, 1, 1, (.86, .66, .26), a); shape_e(0, 0, .82, .82, (.97, .95, .88), a); path(c, [(0, 0), (0, -.56)], INK, a, .08); path(c, [(0, 0), (.34, .22)], INK, a, .1); shape_e(0, 0, .08, .08, RED, a)
def drill(x, y, w, a=1.0, t=0.0, noted=0.0):
    """drill coming down through the roof: x centre, y = tip. noted 0-1 = the taped note."""
    if a <= .01 or P.glow: return
    c = P.c; top = 300; frect(x - w * .16, top, w * .32, max(1, y - w * .5 - top), 0, (.56, .60, .66), a); [path(c, [(x - w * .16, yy), (x + w * .16, yy - w * .16)], (.38, .42, .48), a, 7) for yy in [top + 60 + (i * 58 + t * 120) % max(60, y - w * .6 - top - 40) for i in range(4)]]; path(c, [(x - w * .30, y - w * .52), (x + w * .30, y - w * .52), (x + w * .24, y - w * .12), (x, y), (x - w * .24, y - w * .12)], (.86, .66, .24), a); [path(c, [(x - w * .26, y - w * (.44 - .14 * i)), (x + w * .24, y - w * (.36 - .14 * i))], (.56, .40, .14), a, 6) for i in range(2)]
    if noted > 0: frect(x - w * .52, y - w * .98, w * 1.04, w * .40, 3, (.97, .95, .86), a * noted); [ln(x - w * .42, y - w * (.88 - .10 * i), x + w * (.40 - .16 * i), y - w * (.88 - .10 * i), (.74, .20, .18), a * noted, 8) for i in range(3)]; frect(x - w * .58, y - w * .84, w * .14, w * .12, 0, (.34, .54, .80), a * noted); frect(x + w * .44, y - w * .84, w * .14, w * .12, 0, (.34, .54, .80), a * noted)
def tunacan(x, y, w, a=1.0, fill=1.0):
    if a <= .01 or P.glow: return
    c = P.c; frect(x - w / 2, y - w * .36, w, w * .34, 6, (.36, .56, .76), a); shape_e(x, y - w * .03, w / 2, w * .10, (.30, .48, .66), a); shape_e(x, y - w * .36, w / 2, w * .13, (.80, .84, .88), a); shape_e(x, y - w * .35, w * .43, w * .10, (.42, .44, .48), a); shape_e(x, y - w * .35, w * .41 * fill, w * .09 * fill, (.90, .68, .58), a); path(c, [(x - w * .18, y - w * .17), (x - w * .10, y - w * .25, x + w * .04, y - w * .25, x + w * .1, y - w * .17), (x + w * .04, y - w * .09, x - w * .10, y - w * .09, x - w * .18, y - w * .17)], WHITE, a); path(c, [(x + w * .09, y - w * .17), (x + w * .2, y - w * .24), (x + w * .2, y - w * .10)], WHITE, a)
def spoon(x, y, l, a=1.0, rot=0.0, food=True):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(0, 0), (.72, 0)], (.78, .82, .88), a, .055); shape_e(.86, 0, .17, .11, (.78, .82, .88), a); shape_e(.86, -.04, .13, .08, (.90, .68, .58), a if food else 0)
def capsule(x, y, h, a=1.0, who=None):
    """rescue capsule standing on y; who(x, y, h) = the head seen in the window."""
    if a <= .01 or P.glow: return
    c = P.c; w = h * .30; ln(x, y - h, x, y - h - 700, (.50, .52, .58), a, 7); frect(x - w / 2, y - h * .92, w, h * .88, w * .3, (.92, .93, .95), a); frect(x - w / 2, y - h * .70, w, h * .11, 0, (.22, .36, .70), a); frect(x - w / 2, y - h * .30, w, h * .11, 0, (.86, .26, .24), a); path(c, [(x - w * .46, y - h * .86), (x, y - h * 1.02), (x + w * .46, y - h * .86)], (.60, .64, .70), a); frect(x - w * .34, y - h * .58, w * .68, h * .26, 10, (.16, .18, .22), a)
    if who:
        c.save(); rrect(x - w * .34, y - h * .58, w * .68, h * .26, 10); c.clip(); who(x, y + h * .24, h * .80); c.restore()
    [ln(x - w * .34 + w * .17 * i, y - h * .58, x - w * .34 + w * .17 * i, y - h * .32, (.60, .64, .70), a, 4) for i in range(5)]; [circle(x + s * w * .5, y - h * k, 13, (.20, .20, .24), a) for s in (-1, 1) for k in (.12, .82)]
def bible(x, y, w, a=1.0, lines=('THOU SHALT', 'NOT'), hide=-1, rot=0.0, col=(.40, .20, .16)):
    """open old book centred on (x, y); left page plain, right page carries big words; hide = the word that is missing (gap)."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot) as c:
        h = w * .62; frect(-w * .52, -h * .53, w * 1.04, h * 1.06, 10, col, a); frect(-w * .49, -h * .48, w * .97, h * .96, 6, (.93, .88, .74), a); path(c, [(0, -h * .48), (0, h * .48)], (.62, .54, .42), a, 8); [ln(-w * .43, -h * .36 + h * .11 * i, -w * (.07 + .05 * (i % 3 == 2)), -h * .36 + h * .11 * i, (.56, .50, .42), a * .8, 7) for i in range(7)]
        n = len(lines); [text(s, w * .245, h * (-.40 + .80 * (i + .5) / n) + w * .035, min(fit(s, w * .40, w * .12), w * .12), RED if s == 'NOT' else INK, a * (0 if i == hide else 1)) for i, s in enumerate(lines)]
def closedbible(x, y, w, a=1.0, rot=0.0, s='BIBLE'):
    if a <= .01 or P.glow: return
    with on_(x, y, rot) as c: frect(-w * .40, -w * .54, w * .84, w * 1.08, 8, (.92, .88, .76), a); frect(-w * .46, -w * .56, w * .84, w * 1.08, 10, (.40, .20, .16), a); frect(-w * .46, -w * .56, w * .10, w * 1.08, 8, (.30, .14, .12), a); path(c, [(w * .02, -w * .42), (w * .02, -w * .06)], GOLD, a, w * .05); path(c, [(-w * .10, -w * .30), (w * .14, -w * .30)], GOLD, a, w * .05); text(s, w * .02, w * .26, fit(s, w * .60, w * .2), GOLD, a)
def press(x, y, w, a=1.0, t=0.0):
    """wooden hand printing press standing on y."""
    if a <= .01 or P.glow: return
    c = P.c; u = .5 + .5 * math.sin(t * 3); wd = (.48, .32, .20); [frect(x + s * w * .42 - w * .05, y - w * 1.0, w * .10, w, 4, wd, a) for s in (-1, 1)]; frect(x - w * .52, y - w * 1.02, w * 1.04, w * .13, 5, (.56, .38, .24), a); frect(x - w * .52, y - w * .36, w * 1.04, w * .11, 5, (.56, .38, .24), a); frect(x - w * .05, y - w * .90, w * .10, w * (.22 + .12 * u), 3, (.60, .62, .66), a); path(c, [(x, y - w * .80), (x + w * .60, y - w * (.86 - .10 * u))], (.70, .50, .32), a, w * .05); circle(x + w * .60, y - w * (.86 - .10 * u), w * .05, (.70, .50, .32), a); frect(x - w * .26, y - w * (.68 - .12 * u), w * .52, w * .10, 3, (.38, .25, .16), a); frect(x - w * .30, y - w * .40, w * .60, w * .05, 2, (.95, .92, .82), a)
def hog(x, y, w, a=1.0, t=0.0, face=1):
    """big farm pig standing on y."""
    if a <= .01 or P.glow: return
    with on_(x, y, 0, w * face, w) as c:
        pk = (.92, .62, .60); dk = (.80, .48, .48); [path(c, [(xx, -.18), (xx + .02 * math.sin(t * 5 + i), 0)], (dk, pk)[i % 2], a, .085) for i, xx in enumerate((-.26, -.18, .16, .24))]; shape_e(0, -.34, .42, .24, pk, a); shape_e(.36, -.40, .18, .17, pk, a); shape_e(.52, -.37, .065, .075, dk, a); [shape_e(.53, -.37 + dy, .014, .016, INK, a) for dy in (-.025, .025)]; path(c, [(.26, -.54), (.24, -.66), (.38, -.54)], dk, a); shape_e(.42, -.45, .018, .020, INK, a); path(c, [(-.41, -.40), (-.52, -.44, -.46, -.56, -.52, -.52), (-.58, -.48, -.48, -.42, -.54, -.38)], dk, a, .025); path(c, [(.45, -.28), (.50, -.26, .53, -.28, .55, -.30)], dk, a, .016)
def shotgun(x, y, w, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c: path(c, [(-.16, .02), (-.46, .12), (-.48, .24), (-.14, .10)], (.50, .32, .20), a); path(c, [(-.18, .02), (.52, .02)], (.30, .32, .38), a, .05); path(c, [(-.02, .05), (.22, .05)], (.50, .32, .20), a, .05)
def oldplane(x, y, w, a=1.0, t=0.0, face=1, rot=0.0, who=None):
    """high-wing monoplane from the side, (x, y) = the body centre."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w * face, w) as c:
        b = (.78, .80, .84); d = (.52, .55, .62); path(c, [(.40, -.10), (.44, .06), (.10, .10), (-.50, .0), (-.50, -.06), (-.05, -.14)], b, a); path(c, [(-.42, -.03), (-.54, -.22), (-.46, -.22), (-.34, -.05)], RED, a); path(c, [(-.36, -.02), (-.54, .02)], d, a, .03); frectc(c, -.02, -.12, .17, .11, .02, (.24, .34, .46), a)
        if who: who(c)
        path(c, [(-.12, -.17), (.24, -.17)], (.86, .46, .22), a, .045); [path(c, [(xx, -.16), (xx - .03, .02)], d, a, .012) for xx in (-.02, .18)]; [path(c, [(xx, .06), (xx + .02, .18)], d, a, .018) for xx in (.18, .25)]; shape_e(.23, .20, .055, .055, (.14, .15, .19), a); shape_e(.23, .20, .022, .022, d, a); path(c, [(-.48, .0), (-.49, .07)], d, a, .014); shape_e(.44, -.02, .035, .035, d, a); shape_e(.475, -.02, .010, .17, (.90, .92, .96), a * .45); path(c, [(.475, -.02 - .16 * math.sin(t * 31)), (.475, -.02 + .16 * math.sin(t * 31))], (.42, .28, .18), a, .018)
def compass(x, y, r, a=1.0, t=0.0, wild=1.0):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, r) as c:
        shape_e(0, 0, 1, 1, (.76, .58, .26), a); shape_e(0, 0, .84, .84, (.95, .92, .82), a); [path(c, [(.70 * math.cos(k * math.pi / 4), .70 * math.sin(k * math.pi / 4)), (.80 * math.cos(k * math.pi / 4), .80 * math.sin(k * math.pi / 4))], INK, a, .04) for k in range(8)]
        q = -.7 + wild * (1.4 * math.sin(t * 3.1) + .5 * math.sin(t * 7)); u, v = math.cos(q), math.sin(q); path(c, [(u * .66, v * .66), (-v * .14, u * .14), (v * .14, -u * .14)], RED, a); path(c, [(-u * .66, -v * .66), (-v * .14, u * .14), (v * .14, -u * .14)], (.28, .32, .42), a); shape_e(0, 0, .08, .08, (.76, .58, .26), a)
    [text(s, x + dx * r, y + dy * r + r * .10, r * .26, INK, a) for s, dx, dy in (('N', 0, -.56), ('S', 0, .56), ('E', .56, 0), ('W', -.56, 0))]
def violin(x, y, l, a=1.0, rot=0.0, bow_=None):
    """violin centred on (x, y), scroll to the right; bow_ = -1..1 bow position, None = no bow."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c:
        wd = (.70, .34, .14); path(c, [(.0, 0), (.44, 0)], (.18, .12, .10), a, .045); shape_e(.47, 0, .035, .035, wd, a); [shape_e(.42, s * .035, .012, .02, (.18, .12, .10), a) for s in (-1, 1)]; shape_e(-.32, 0, .17, .17, wd, a); shape_e(-.06, 0, .13, .135, wd, a); frectc(c, -.27, -.095, .17, .19, .02, wd, a); shape_e(-.32, 0, .13, .13, (.80, .44, .19), a); shape_e(-.06, 0, .095, .10, (.80, .44, .19), a); frectc(c, -.27, -.065, .17, .13, .02, (.80, .44, .19), a); path(c, [(-.42, 0), (.42, 0)], (.92, .90, .84), a, .010); [path(c, [(-.24, s * .075), (-.15, s * .055)], (.16, .10, .08), a, .014) for s in (-1, 1)]; path(c, [(-.24, -.05), (-.24, .05)], (.90, .80, .60), a, .016)
        if bow_ is not None: path(c, [(-.19 + .03 * bow_, -.46 + .16 * bow_), (-.15 + .03 * bow_, .46 + .16 * bow_)], (.46, .26, .14), a, .018); path(c, [(-.17 + .03 * bow_, -.44 + .16 * bow_), (-.13 + .03 * bow_, .44 + .16 * bow_)], (.95, .94, .88), a, .010)
def violincase(x, y, w, a=1.0, cash=1.0, t=0.0):
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - w * .5, y - w * .10), (x - w * .44, y - w * .52), (x + w * .40, y - w * .46), (x + w * .5, y - w * .10)], (.22, .18, .22), a); path(c, [(x - w * .44, y - w * .13), (x - w * .39, y - w * .46), (x + w * .36, y - w * .41), (x + w * .44, y - w * .13)], (.56, .16, .20), a); [note(x + w * (-.26 + .17 * i), y - w * .17 - 6 * (i % 2), w * .17, a * (1 if i / 4 < cash else 0), (-.2, .16, -.08, .22)[i], '') for i in range(4)]; [circle(x + w * (-.32 + .13 * i), y - w * .13, w * .025, GOLD, a) for i in range(6)]; frect(x - w * .5, y - w * .13, w, w * .13, 8, (.27, .22, .26), a)
def plasticbag(x, y, w, a=1.0, t=0.0, rot=0.0, full=0.0, s='5p'):
    """thin supermarket bag hanging, (x, y) = bottom centre."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot + .04 * math.sin(t * 3 + x)) as c:
        w2 = w / 2; [path(c, [(sx * w2 * .72, -w * .86), (sx * w2 * .74, -w * 1.24, sx * w2 * .16, -w * 1.24, sx * w2 * .18, -w * .86)], (.90, .92, .95), a, w * .07) for sx in (-1, 1)]
        if full: [shape_e(dx * w, -w * .90, w * .11, w * .13, q, a) for dx, q in ((-.2, (.86, .30, .26)), (.02, (.94, .72, .26)), (.24, (.42, .66, .34)))]
        path(c, [(-w2, -w * .88), (w2, -w * .88), (w2 * .92, -w * .06), (w2 * .5, 0, -w2 * .5, 0, -w2 * .92, -w * .06)], (.90, .92, .95), a * .94); path(c, [(-w2 * .5, -w * .80), (-w2 * .58, -w * .14)], (.74, .78, .84), a, w * .02); path(c, [(w2 * .6, -w * .78), (w2 * .52, -w * .2)], (.74, .78, .84), a, w * .02); circle(0, -w * .44, w * .25, (.20, .52, .40), a); text(s, 0, -w * .44, w * .26, WHITE, a) if s else None
def totebag(x, y, w, a=1.0, t=0.0, rot=0.0):
    """reusable cloth bag, (x, y) = bottom centre."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot) as c: path(c, [(-w * .24, -w * .86), (-w * .24, -w * 1.36, w * .24, -w * 1.36, w * .24, -w * .86)], (.62, .46, .30), a, w * .07); [shape_e(dx * w, -w * .90, w * .12, w * .15, q, a) for dx, q in ((-.24, (.42, .66, .34)), (0, (.86, .30, .26)), (.24, (.94, .72, .26)))]; path(c, [(-w * .46, -w * .88), (w * .46, -w * .88), (w * .42, 0), (-w * .42, 0)], (.86, .76, .58), a); heart(0, -w * .44, w * .15, a, (.34, .56, .40))
def fivepence(x, y, r, a=1.0, sq=1.0):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, r * max(.08, abs(sq)), r) as c: shape_e(0, 0, 1, 1, (.50, .54, .60), a); shape_e(0, 0, .88, .88, (.82, .85, .90), a)
    text('5p', x, y + r * .04, r * .95 * max(.3, abs(sq)), (.30, .34, .42), a) if abs(sq) > .5 else None
def trashpile(x, y, w, a=1.0, k=1.0, t=0.0, h=.45, seed=2):
    """heap of plastic bottles, bags and cups standing on y; k 0-1 = how much is left."""
    if a <= .01 or P.glow or k <= .02: return
    r = random.Random(seed); c = P.c; hh = w * h * k; path(c, [(x - w * .5, y), (x - w * .34, y - hh * .7, x - w * .16, y - hh, x, y - hh), (x + w * .2, y - hh, x + w * .36, y - hh * .6, x + w * .5, y)], (.34, .38, .42), a)
    its = sorted([(r.random(), r.random(), r.uniform(-1.4, 1.4), r.randrange(5)) for _ in range(96)], key=lambda q: -q[1])
    for u, v, ro, kd in its:
        px = x + (u - .5) * w * .92; top = hh * (1 - (abs(u - .5) * 2) ** 1.8); py = y - v ** .8 * top * .97 - 8; s = w * .062
        with on_(px, py, ro, s) as q:
            if kd == 0: frectc(q, -.8, -.28, 1.2, .56, .2, (.56, .80, .92), a); frectc(q, .4, -.14, .3, .28, .05, (.56, .80, .92), a); frectc(q, .7, -.17, .16, .34, .05, (.24, .46, .82), a); frectc(q, -.4, -.28, .4, .56, 0, WHITE, a)
            elif kd == 1: path(q, [(-.6, .6), (-.7, -.4, -.3, -.7, 0, -.5), (.4, -.8, .8, -.2, .6, .6)], (.92, .93, .95), a)
            elif kd == 2: path(q, [(-.35, -.6), (.35, -.6), (.25, .6), (-.25, .6)], (.88, .32, .28), a); path(q, [(-.1, -.6), (.1, -1.1)], (.95, .84, .40), a, .1)
            elif kd == 3: path(q, [(-.6, .6), (-.7, -.4, -.3, -.7, 0, -.5), (.4, -.8, .8, -.2, .6, .6)], (.20, .24, .32), a)
            else: frectc(q, -.5, -.35, 1.0, .7, .15, (.95, .74, .26), a)
def babyturtle(x, y, w, a=1.0, t=0.0, face=1):
    """sea turtle hatchling crawling, seen from the side and above, on y."""
    if a <= .01 or P.glow: return
    with on_(x, y - w * .24, .05 * math.sin(t * 6 + x), w * face, w) as c:
        g = (.40, .46, .42); f = .10 * math.sin(t * 7 + x); path(c, [(.20, .02), (.34, .20 + f), (.24, .26 + f), (.06, .10)], g, a); path(c, [(.16, -.06), (.36, -.24 - f), (.26, -.30 - f), (.02, -.12)], g, a); path(c, [(-.26, .06), (-.42, .18 - f), (-.24, .16)], g, a); path(c, [(-.26, -.06), (-.42, -.18 + f), (-.24, -.14)], g, a); shape_e(.42, 0, .12, .10, g, a); shape_e(.46, -.03, .022, .026, INK, a); shape_e(0, 0, .34, .24, (.26, .32, .30), a); shape_e(0, -.01, .28, .185, (.42, .50, .42), a); [path(c, [(xx, -.17), (xx, .16)], (.26, .32, .30), a, .02) for xx in (-.10, .08)]; path(c, [(-.27, 0), (.27, 0)], (.26, .32, .30), a, .02)
def binbag(x, y, w, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c: path(c, [(-.06, -.86), (-.50, -.70, -.56, -.10, -.36, 0), (.36, 0), (.56, -.10, .50, -.70, .06, -.86)], (.20, .24, .32), a); path(c, [(-.06, -.86), (-.20, -1.06), (.20, -1.06), (.06, -.86)], (.20, .24, .32), a); path(c, [(-.10, -.86), (.10, -.86)], RED, a, .05); path(c, [(-.26, -.60), (-.34, -.40, -.32, -.24, -.28, -.16)], (.40, .46, .56), a, .04)

# ---- eleventh set, 26 Dec 2026: smell, sea fort, bed warmer, barber, espresso, bottles, novels, paintings ----
def toilet(x, y, h, a=1.0):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, h) as c: frectc(c, .10, -1.0, .24, .46, .04, (.86, .90, .94), a); frectc(c, .08, -1.04, .28, .07, .02, (.95, .97, .99), a); path(c, [(-.22, 0), (-.16, -.26), (.20, -.26), (.20, 0)], (.80, .85, .90), a); path(c, [(-.40, -.52), (-.38, -.28, -.18, -.18, .20, -.20), (.20, -.52)], (.93, .95, .98), a); shape_e(-.10, -.52, .32, .075, (.98, .99, 1), a); shape_e(-.10, -.52, .24, .045, (.42, .46, .26), a)
def stink(x, y, h, a=1.0, t=0.0, n=3, col=(.62, .74, .28)):
    """wavy green smell lines rising from (x, y)."""
    if a <= .01 or P.glow: return
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * h * .34; q = math.sin(t * 4 + i * 1.4) * h * .07; path(P.c, [(xx, y), (xx - h * .16 + q, y - h * .30, xx + h * .16 + q, y - h * .42, xx, y - h * .62), (xx - h * .10 - q, y - h * .78, xx + h * .06 - q, y - h * .88, xx + q, y - h)], col, a * (.75 + .25 * math.sin(t * 5 + i)), h * .055)
def seafort(x, y, w, a=1.0, t=0.0, flag=0.0):
    """two concrete towers with a deck, y = the water line; flag 0-1 raised."""
    if a <= .01 or P.glow: return
    c = P.c; [(frect(x + s * w * .32 - w * .09, y - w * .50, w * .18, w * .56, 6, (.56, .54, .52), a), frect(x + s * w * .32 - w * .09, y - w * .50, w * .06, w * .56, 6, (.66, .64, .60), a), [frect(x + s * w * .32 - w * .09, y - w * (.10 + .13 * k), w * .18, 6, 0, (.42, .38, .36), a) for k in range(3)]) for s in (-1, 1)]
    frect(x - w * .52, y - w * .60, w * 1.04, w * .11, 4, (.44, .36, .32), a); ln(x - w * .52, y - w * .66, x + w * .52, y - w * .66, (.62, .52, .44), a, 6); [ln(x - w * .52 + w * .13 * i, y - w * .66, x - w * .52 + w * .13 * i, y - w * .60, (.62, .52, .44), a, 5) for i in range(9)]; frect(x - w * .20, y - w * .79, w * .40, w * .19, 3, (.78, .74, .66), a); [frect(x - w * .15 + w * .11 * i, y - w * .74, w * .07, w * .06, 2, (1, .86, .52), a) for i in range(3)]
    ln(x + w * .30, y - w * .60, x + w * .30, y - w * 1.02, (.86, .86, .88), a, 8)
    if flag > 0: sealflag(x + w * .30, lerp(y - w * .62, y - w * 1.02, flag), w * .26, a, t)
def sealflag(x, y, w, a=1.0, t=0.0):
    """red and black flag with a white diagonal, hoisted at its left edge."""
    if a <= .01 or P.glow: return
    c = P.c; h = w * .62; q = h * .07 * math.sin(t * 5); r = h * .07 * math.sin(t * 5 + 1.6); path(c, [(x, y), (x + w * .33, y + q, x + w * .66, y - q, x + w, y + r), (x + w, y + h + r), (x + w * .66, y + h - q, x + w * .33, y + h + q, x, y + h)], (.13, .12, .15), a); path(c, [(x, y), (x + w * .33, y + q, x + w * .66, y - q, x + w, y + r), (x, y + h)], (.84, .22, .22), a); path(c, [(x + w * .03, y + h * .94), (x + w * .97, y + r + h * .06)], (.97, .97, .95), a, h * .20)
def crown(x, y, w, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c: path(c, [(-.5, .30), (-.5, -.20), (-.22, .05), (0, -.36), (.22, .05), (.5, -.20), (.5, .30)], GOLD, a); path(c, [(-.5, .24), (.5, .24)], (.80, .56, .16), a, .10); [shape_e(dx, dy, .06, .06, RED, a) for dx, dy in ((-.5, -.22), (0, -.38), (.5, -.22))]
def football(x, y, r, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, r) as c:
        shape_e(0, 0, 1, 1, (.95, .95, .96), a); path(c, [(.36 * math.cos(-1.57 + k * 1.2566), .36 * math.sin(-1.57 + k * 1.2566)) for k in range(5)], INK, a)
        for k in range(5): an = -1.57 + k * 1.2566; path(c, [(.36 * math.cos(an), .36 * math.sin(an)), (.74 * math.cos(an), .74 * math.sin(an))], INK, a, .06); path(c, [(.70 * math.cos(an - .28), .70 * math.sin(an - .28)), (.70 * math.cos(an + .28), .70 * math.sin(an + .28)), (.95 * math.cos(an + .24), .95 * math.sin(an + .24)), (.95 * math.cos(an - .24), .95 * math.sin(an - .24))], INK, a)
def bedwarmer(x, y, l, a=1.0, rot=0.0, syrup=0.0):
    """brass bed-warming pan on a long wooden handle, pan at (x, y), handle to the right."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(.20, 0), (1.0, 0)], (.48, .30, .18), a, .045); shape_e(1.0, 0, .035, .035, (.80, .58, .24), a); shape_e(0, 0, .22, .22, (.70, .48, .18), a); shape_e(0, 0, .185, .185, (.92, .70, .30), a); [shape_e(.11 * math.cos(k * .7854), .11 * math.sin(k * .7854), .017, .017, (.52, .34, .12), a * (1 - syrup)) for k in range(8)]; shape_e(0, 0, .03, .03, (.52, .34, .12), a * (1 - syrup)); shape_e(0, 0, .165, .165, (.24, .12, .07), a * syrup)
def syrupvat(x, y, w, a=1.0, t=0.0):
    if a <= .01 or P.glow: return
    c = P.c; frect(x - w / 2, y - w * .62, w, w * .62, 10, (.46, .30, .19), a); [frect(x - w * .52, y - w * k, w * 1.04, w * .06, 3, (.42, .44, .50), a) for k in (.50, .18)]; shape_e(x, y - w * .62, w / 2, w * .13, (.56, .38, .25), a); shape_e(x, y - w * .62, w * .44, w * .10, (.22, .11, .07), a); [shape_e(x + w * .26 * math.sin(t * .8 + i * 2.1), y - w * .62 + 6 * math.sin(i), w * .035, w * .014, (.50, .30, .20), a) for i in range(4)]
def coalheap(x, y, w, a=1.0, k=1.0):
    if a <= .01 or P.glow: return
    r = random.Random(6); c = P.c; path(c, [(x - w * .5, y), (x - w * .30, y - w * .22 * k, x - w * .16, y - w * .40 * k, x, y - w * .41 * k), (x + w * .16, y - w * .40 * k, x + w * .30, y - w * .22 * k, x + w * .5, y)], (.11, .11, .15), a)
    for i in range(46):
        u = r.uniform(-.5, .5); v = r.random(); top = w * .42 * k * (1 - (abs(u) * 2) ** 1.6); px, py, q = x + u * w, y - v * top - 8, r.uniform(.045, .075) * w; g = r.uniform(.10, .19); path(c, [(px + q * math.cos(j * 1.05 + i) * (1 if j % 2 else .8), py + q * .8 * math.sin(j * 1.05 + i)) for j in range(6)], (g, g, g * 1.25), a); path(c, [(px - q * .3, py - q * .4), (px + q * .3, py - q * .3)], (.42, .44, .52), a * .7, 4)
def oldship(x, y, w, a=1.0, t=0.0, face=1, load=None):
    """wooden trading ship with two square sails, y = the water line. load = 'coal' puts a black heap on deck."""
    if a <= .01 or P.glow: return
    with on_(x, y + 5 * math.sin(t * 2), .02 * math.sin(t * 1.7), w * face, w) as c:
        for mx, k in ((-.16, .86), (.16, 1.0)): path(c, [(mx, -.10), (mx, -.72 * k)], (.36, .24, .16), a, .022); path(c, [(mx - .15 * k, -.66 * k), (mx + .15 * k, -.66 * k), (mx + .19 * k, -.50 * k, mx + .19 * k, -.38 * k, mx + .16 * k, -.26 * k), (mx - .16 * k, -.26 * k), (mx - .12 * k, -.38 * k, mx - .12 * k, -.50 * k, mx - .15 * k, -.66 * k)], (.94, .90, .80), a)
        if load == 'coal': path(c, [(-.30, -.12), (-.16, -.24), (0, -.19), (.12, -.25), (.30, -.12)], (.14, .14, .18), a)
        path(c, [(-.46, -.18), (.42, -.14), (.56, -.20), (.40, .06), (-.36, .06)], (.44, .28, .18), a); path(c, [(-.44, -.10), (.46, -.08)], (.86, .68, .34), a, .018); [shape_e(-.28 + .15 * i, -.02, .020, .020, (.20, .13, .09), a) for i in range(5)]
def saltshaker(x, y, h, a=1.0, rot=0.0, pour=0.0, t=0.0):
    """glass salt shaker centred on (x, y); pour = punctuation marks falling out."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, h) as c: path(c, [(-.17, -.24), (.17, -.24), (.23, .42), (-.23, .42)], (.72, .82, .88), a * .8); path(c, [(-.18, .02), (.20, .02), (.23, .42), (-.23, .42)], (.97, .97, .96), a); path(c, [(-.20, -.24), (-.16, -.44, .16, -.44, .20, -.24)], (.66, .70, .76), a); [shape_e(dx, -.33, .018, .018, INK, a) for dx in (-.07, 0, .07)]
    if pour > 0: [text(',!?.'[i], x + h * (.42 * i - .40), y + h * .45 + ((t * 260 + i * 97) % h), h * .42, RED, a * pour * min(1, 2.2 * (1 - ((t * 260 + i * 97) % h) / h)), outline=6) for i in range(4)]
def barberchair(x, y, h, a=1.0, col=(.80, .26, .26)):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, h) as c: shape_e(0, -.02, .26, .05, (.62, .66, .72), a); frectc(c, -.05, -.30, .10, .28, .01, (.70, .74, .80), a); frectc(c, -.27, -.42, .52, .13, .04, col, a); path(c, [(-.24, -.36), (-.32, -.98), (-.18, -1.0), (-.10, -.36)], col, a); path(c, [(-.22, -.56), (.20, -.56)], (.86, .88, .92), a, .05); path(c, [(.22, -.32), (.36, -.12)], (.70, .74, .80), a, .045); path(c, [(.28, -.10), (.46, -.10)], (.70, .74, .80), a, .045)
def scissors(x, y, l, a=1.0, rot=0.0, u=.5):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c:
        for s in (-1, 1): c.save(); c.rotate(s * .30 * u); path(c, [(0, -.03 * s), (.58, 0), (0, .035 * s)], (.84, .88, .92), a); path(c, [(0, 0), (-.24, s * .08)], (.84, .88, .92), a, .05); c.new_path(); c.arc(-.33, s * .11, .10, 0, 7); rgba((.90, .34, .32), a); c.set_line_width(.05); c.stroke(); c.restore()
        shape_e(0, 0, .03, .03, (.46, .50, .56), a)
def airwasher(x, y, w, a=1.0, t=0.0):
    """hose from the ceiling ending in a wide nozzle at (x, y), sucking hair up."""
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x + w * .5, 300), (x + w * .6, y - w * 1.2, x, y - w * 1.3, x, y - w * .45)], (.40, .46, .54), a, w * .26); path(c, [(x + w * .5, 300), (x + w * .6, y - w * 1.2, x, y - w * 1.3, x, y - w * .45)], (.62, .68, .76), a, w * .08); path(c, [(x - w * .18, y - w * .5), (x + w * .18, y - w * .5), (x + w * .5, y), (x - w * .5, y)], (.90, .36, .32), a); shape_e(x, y, w * .5, w * .07, (.24, .12, .12), a)
    for i in range(9): q = (t * 1.4 + i / 9) % 1; xx = x + (i - 4) * w * .11 * (1 - q * .6); yy = y + w * .75 * (1 - q); path(c, [(xx, yy), (xx + 7 * math.sin(i), yy - 20)], (.30, .20, .14), a, 6)
def espresso(x, y, w, a=1.0, t=0.0, steam=True):
    """small white cup on a saucer standing on y."""
    if a <= .01 or P.glow: return
    c = P.c; shape_e(x, y - w * .05, w * .62, w * .10, (.88, .90, .93), a); shape_e(x, y - w * .08, w * .40, w * .055, (.74, .78, .82), a); c.new_path(); c.arc(x + w * .42, y - w * .38, w * .15, 0, 7); rgba((.95, .96, .97), a); c.set_line_width(w * .08); c.stroke(); path(c, [(x - w * .42, y - w * .62), (x - w * .38, y - w * .20, x - w * .22, y - w * .08, x, y - w * .08), (x + w * .22, y - w * .08, x + w * .38, y - w * .20, x + w * .42, y - w * .62)], (.97, .98, .98), a); shape_e(x, y - w * .62, w * .42, w * .10, (.90, .92, .94), a); shape_e(x, y - w * .61, w * .36, w * .075, (.38, .22, .13), a); shape_e(x - w * .05, y - w * .615, w * .18, w * .035, (.72, .48, .28), a)
    if steam: [path(c, [(x + dx * w, y - w * .80), (x + (dx - .10) * w + 8 * math.sin(t * 3 + dx * 9), y - w * .98, x + (dx + .10) * w, y - w * 1.08, x + dx * w + 8 * math.sin(t * 3), y - w * 1.26)], WHITE, a * .45, w * .04) for dx in (-.14, .12)]
def euro(x, y, r, a=1.0, sq=1.0):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, r * max(.08, abs(sq)), r) as c: shape_e(0, 0, 1, 1, (.84, .64, .24), a); shape_e(0, 0, .74, .74, (.86, .88, .90), a); c.new_path(); c.arc(.06, 0, .36, .75, 5.53); rgba((.36, .38, .44), a); c.set_line_width(.13); c.stroke(); [path(c, [(-.46, dy), (.08, dy)], (.36, .38, .44), a, .09) for dy in (-.09, .11)]
def counter(x, y, w, h=230, a=1.0):
    """marble-topped wooden bar standing on y."""
    if a <= .01 or P.glow: return
    frect(x - w / 2, y - h, w, h, 4, (.46, .27, .17), a); [frect(x - w / 2 + 24 + i * 150, y - h + 50, 118, h - 76, 4, (.38, .21, .13), a) for i in range(int((w - 30) // 150))]; frect(x - w / 2 - 24, y - h - 26, w + 48, 32, 6, (.88, .88, .86), a)
def bottle(x, y, h, a=1.0, rot=0.0, col=(.30, .62, .44), plastic=True):
    """drinks bottle standing on y; plastic = clear blue with a cap."""
    if a <= .01 or P.glow: return
    cc = (.56, .80, .92) if plastic else col
    with on_(x, y, rot, h) as c: path(c, [(-.15, 0), (-.16, -.56), (-.16, -.70, -.05, -.72, -.05, -.84), (-.05, -.92), (.05, -.92), (.05, -.84), (.05, -.72, .16, -.70, .16, -.56), (.15, 0)], cc, a * .92); path(c, [(-.158, -.48), (.158, -.48), (.155, -.24), (-.155, -.24)], (.96, .96, .94), a); shape_e(0, -.36, .065, .065, (.26, .60, .40), a); frectc(c, -.062, -1.0, .124, .10, .02, (.24, .46, .82) if plastic else (.80, .66, .30), a); path(c, [(-.10, -.56), (-.10, -.08)], WHITE, a * .45, .022)
def bottlemachine(x, y, h, a=1.0, t=0.0, slip=0.0):
    """bottle return machine standing on y; slip 0-1 = the paper slip coming out."""
    if a <= .01 or P.glow: return
    w = h * .56; frect(x - w / 2, y - h, w, h, 14, (.30, .50, .42), a); frect(x - w * .42, y - h * .95, w * .84, h * .13, 6, (.93, .95, .93), a); text('BOTTLES', x, y - h * .885, fit('BOTTLES', w * .81, h * .12), (.16, .36, .28), a); circle(x, y - h * .60, h * .15, (.76, .80, .82), a); circle(x, y - h * .60, h * .115, (.08, .10, .12), a); frect(x - w * .36, y - h * .36, w * .34, h * .09, 5, (.10, .16, .18), a); circle(x + w * .24, y - h * .315, h * .032, (.40, .94, .56), a * (.6 + .4 * math.sin(t * 6))); frect(x - w * .22, y - h * .20, w * .44, h * .025, 2, (.08, .10, .12), a)
    if slip > 0: frect(x - w * .19, y - h * .19, w * .38, h * .16 * slip, 0, (.98, .98, .95), a)
def streetbin(x, y, h, a=1.0):
    """public litter bin on a post, standing on y."""
    if a <= .01 or P.glow: return
    w = h * .52; frect(x - 10, y - h * .3, 20, h * .3, 0, (.30, .33, .38), a); frect(x - w / 2, y - h * .92, w, h * .74, 10, (.90, .48, .20), a); frect(x - w * .54, y - h, w * 1.08, h * .11, 8, (.74, .36, .14), a); frect(x - w * .30, y - h * .80, w * .60, h * .13, 8, (.14, .12, .12), a); text('TRASH', x, y - h * .42, fit('TRASH', w * .84, h * .20), WHITE, a)
def necklace(x, y, w, a=1.0, t=0.0):
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - w * .5, y - w * .42), (x - w * .44, y + w * .20, x + w * .44, y + w * .20, x + w * .5, y - w * .42)], (.86, .68, .30), a, w * .03); [circle(x + w * .43 * math.sin(k), y - w * .30 + w * .36 * math.cos(k), w * .055, (.97, .95, .90), a) for k in [-.95 + .19 * i for i in range(11)]]; path(c, [(x, y + w * .08), (x + w * .10, y + w * .20), (x, y + w * .36), (x - w * .10, y + w * .20)], (.30, .66, .86), a); circle(x - w * .02, y + w * .17, w * .03 * (1 + .4 * math.sin(t * 6)), WHITE, a)
def knitting(x, y, w, a=1.0, t=0.0, col=(.86, .42, .40)):
    """half-made scarf on two needles with a ball of wool, centred on (x, y)."""
    if a <= .01 or P.glow: return
    c = P.c; q = .12 * math.sin(t * 7); [path(c, [(x + s * w * .06, y - w * .18), (x + s * w * (.40 + q * s), y - w * .56)], (.86, .74, .52), a, w * .035) for s in (-1, 1)]; [circle(x + s * w * (.40 + q * s), y - w * .56, w * .035, (.62, .30, .24), a) for s in (-1, 1)]; frect(x - w * .24, y - w * .22, w * .48, w * .66, 8, col, a); [frect(x - w * .24, y - w * (.10 - .18 * i), w * .48, w * .06, 0, shade(col, .72), a) for i in range(3)]; path(c, [(x + w * .22, y + w * .40), (x + w * .34, y + w * .56, x + w * .40, y + w * .50, x + w * .46, y + w * .34)], col, a, w * .025); circle(x + w * .54, y + w * .28, w * .16, col, a); [path(c, [(x + w * (.42 + .05 * i), y + w * .18), (x + w * (.48 + .05 * i), y + w * .28, x + w * (.46 + .05 * i), y + w * .34, x + w * (.44 + .06 * i), y + w * .40)], shade(col, .72), a, w * .018) for i in range(3)]
def redcoffin(x, y, w, a=1.0, cup=0.0, t=0.0):
    """shiny red lacquer coffin lying low, on y; cup 0-1 = set as a coffee table."""
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - w * .50, y - w * .20), (x - w * .28, y - w * .27), (x + w * .50, y - w * .23), (x + w * .50, y), (x - w * .50, y)], (.70, .12, .12), a); path(c, [(x - w * .52, y - w * .235), (x - w * .28, y - w * .315), (x + w * .52, y - w * .265), (x + w * .52, y - w * .20), (x - w * .28, y - w * .25), (x - w * .52, y - w * .18)], (.90, .20, .18), a); path(c, [(x - w * .24, y - w * .28), (x + w * .40, y - w * .245)], (1, .72, .68), a * .8, w * .012); [(circle(x - w * .28 + w * .28 * i, y - w * .10, w * .028, GOLD, a), path(c, [(x - w * .32 + w * .28 * i, y - w * .10), (x - w * .28 + w * .28 * i, y - w * .05), (x - w * .24 + w * .28 * i, y - w * .10)], GOLD, a, w * .012)) for i in range(3)]
    if cup > 0: mug(x + w * .16, y - w * .245, w * .20, a * cup, (.94, .94, .92), t); books(x - w * .14, y - w * .27, w * .20, 2, a * cup)
def novel(x, y, w, a=1.0, rot=0.0, col=(.24, .46, .56), s='A NOVEL'):
    if a <= .01 or P.glow: return
    with on_(x, y, rot) as c: h = w * 1.44; frect(-w * .46, -h * .5 + 8, w * .98, h, 4, (.93, .90, .80), a); frect(-w * .5, -h * .5, w, h, 6, col, a); frect(-w * .5, -h * .5, w * .09, h, 5, shade(col, .7), a); text(s, w * .04, -h * .24, fit(s, w * .74, w * .26), WHITE, a) if s else frectc(c, -w * .28, -h * .32, w * .64, h * .12, 3, (.96, .94, .86), a); circle(w * .04, h * .12, w * .20, shade(col, 1.45), a); path(c, [(-w * .30, h * .36), (-w * .1, h * .20, w * .16, h * .22, w * .38, h * .36)], shade(col, .7), a)
def canvas(x, y, w, a=1.0, rot=0.0, u=1.0, tag=''):
    """framed folk painting of a snowy farm centred on (x, y); u 0-1 = how much is painted; tag = price tag."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot) as c:
        h = w * .74; frect(-w * .54, -h * .56, w * 1.08, h * 1.12, 4, (.62, .44, .22), a); frect(-w * .5, -h * .5, w, h, 0, (.95, .93, .86), a); c.save(); c.rectangle(-w * .5, -h * .5, w * max(.001, u), h); c.clip(); frect(-w * .5, -h * .5, w, h * .5, 0, (.52, .72, .88), a); path(c, [(-w * .5, h * .02), (-w * .3, -h * .20, -w * .05, -h * .14, w * .1, h * .0), (w * .3, -h * .22, w * .42, -h * .14, w * .5, -h * .04), (w * .5, h * .5), (-w * .5, h * .5)], (.96, .97, .98), a); path(c, [(-w * .5, h * .34), (-w * .2, h * .20, w * .1, h * .40, w * .5, h * .24), (w * .5, h * .33), (w * .1, h * .50, -w * .2, h * .30, -w * .5, h * .44)], (.62, .52, .42), a)
        frect(-w * .32, -h * .06, w * .20, h * .22, 0, (.80, .24, .20), a); path(c, [(-w * .35, -h * .05), (-w * .22, -h * .22), (-w * .09, -h * .05)], (.40, .20, .18), a); frect(-w * .25, h * .04, w * .06, h * .12, 0, (.95, .90, .80), a); frect(w * .12, h * .02, w * .13, h * .14, 0, (.94, .82, .46), a); path(c, [(w * .10, h * .03), (w * .185, -h * .10), (w * .27, h * .03)], (.46, .30, .24), a); [path(c, [(xx * w, yy * h), (xx * w + w * .035, (yy - .16) * h), (xx * w + w * .07, yy * h)], (.20, .44, .30), a) for xx, yy in ((-.46, .12), (-.02, .10), (.32, .12), (.40, .16))]; [shape_e(xx * w, yy * h, w * .012, w * .022, cc, a) for xx, yy, cc in ((-.06, .24, RED), (0, .28, (.2, .3, .7)), (.08, .24, (.2, .2, .2)), (.14, .28, (.8, .5, .2)))]; c.restore()
        if tag: frect(w * .18, h * .42, w * .44, h * .30, 5, (.98, .96, .88), a); text(tag, w * .40, h * .57, fit(tag, w * .38, h * .26), RED, a)
def paintbrush(x, y, l, a=1.0, rot=0.0, col=(.84, .26, .22)):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(0, 0), (-.62, 0)], (.80, .56, .30), a, .05); path(c, [(0, 0), (.13, 0)], (.72, .76, .82), a, .075); path(c, [(.13, -.045), (.27, -.05), (.40, 0), (.27, .05), (.13, .045)], (.36, .24, .16), a); path(c, [(.25, -.045), (.40, 0), (.25, .045)], col, a)
def hoop(x, y, r, a=1.0, t=0.0):
    """embroidery hoop with a stitched flower and a needle."""
    if a <= .01 or P.glow: return
    c = P.c; circle(x, y, r, (.80, .58, .34), a); circle(x, y, r * .90, (.97, .95, .88), a); [shape_e(x + r * .30 * math.cos(k * 1.2566), y - r * .12 + r * .30 * math.sin(k * 1.2566), r * .18, r * .18, (.86, .38, .46), a) for k in range(5)]; circle(x, y - r * .12, r * .15, GOLD, a); path(c, [(x, y + r * .14), (x - r * .06, y + r * .40, x + r * .04, y + r * .52, x, y + r * .66)], (.34, .58, .36), a, r * .07); shape_e(x + r * .20, y + r * .46, r * .17, r * .08, (.34, .58, .36), a); q = r * .10 * math.sin(t * 5); path(c, [(x + r * .56, y - r * .30 + q), (x + r * 1.22, y - r * .92 + q)], (.84, .88, .92), a, r * .045); path(c, [(x + r * .52, y - r * .26 + q), (x + r * .34, y + r * .06, x + r * .20, y - r * .06, x + r * .22, y)], (.86, .38, .46), a, r * .025)
def shopwindow(x, y, w, a=1.0, s='DRUG STORE', art=3):
    """shop window standing on y with a sign and small paintings inside; art = how many paintings are left."""
    if a <= .01 or P.glow: return
    h = w * .66; frect(x - w * .54, y - h * 1.16, w * 1.08, h * 1.16, 6, (.30, .40, .34), a); frect(x - w * .54, y - h * 1.16, w * 1.08, h * .24, 6, (.20, .28, .24), a); text(s, x, y - h * 1.04, fit(s, w * .86, h * .17), GOLD, a); frect(x - w * .48, y - h * .86, w * .96, h * .70, 2, (.98, .86, .58), a); [canvas(x - w * .31 + w * .31 * i, y - h * .50, w * .235, a) for i in range(3) if i < art]; ln(x - w * .40, y - h * .24, x - w * .10, y - h * .82, WHITE, a * .22, 26)
def coin2(x, y, r, a=1.0, sq=1.0, s='?'):
    if a <= .01 or P.glow: return
    with on_(x, y, 0, r * max(.08, abs(sq)), r) as c: shape_e(0, 0, 1, 1, (.80, .58, .18), a); shape_e(0, 0, .86, .86, (.98, .80, .34), a)
    if abs(sq) > .4: text(s, x, y, r * 1.15 * abs(sq), (.60, .40, .10), a)
def headphones(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    c = P.c; c.new_path(); c.arc(x, y, w * .42, math.pi, 0); rgba((.24, .28, .36), a); c.set_line_width(w * .10); c.stroke(); [frect(x + s * w * .42 - w * .10, y - w * .06, w * .20, w * .36, w * .07, (.90, .36, .34), a) for s in (-1, 1)]
def longnose(x, y, l, a=1.0, face=1):
    """a liar's growing nose, starting at the face (x, y)."""
    if a <= .01 or P.glow or l <= 2: return
    path(P.c, [(x, y), (x + l * face, y - l * .10)], (.93, .92, .89), a, 26); circle(x + l * face, y - l * .10, 17, (.94, .56, .50), a)
def battery(x, y, w, a=1.0, charge=1.0, rot=0.0, t=0.0, open_=False):
    """big cell lying on its side centred on (x, y); open_ shows the layers inside."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c:
        frectc(c, .47, -.10, .08, .20, .02, (.80, .84, .90), a); frectc(c, -.5, -.25, 1.0, .50, .06, (.26, .30, .38), a); frectc(c, -.45, -.20, .90, .40, .03, (.10, .13, .18), a)
        if open_: [frectc(c, -.42 + .12 * i, -.17, .10, .34, .01, ((.30, .62, .94), (.90, .92, .94), (.94, .66, .28))[i % 3], a) for i in range(7)]
        else: [frectc(c, -.42 + .215 * i, -.17, .19, .34, .02, (.30, .84, .50) if charge > .3 else (.92, .32, .28), a) for i in range(4) if charge > i / 4 + .02]

# ---- twelfth set, 26 Dec 2026: mountain road, cave, bottle temple, lagoon, hidden pyramid, lease, noodles, tapping ----
def hammer(x, y, l, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(0, 0), (0, -.80)], (.62, .42, .25), a, .09); frectc(c, -.24, -.98, .48, .22, .03, (.66, .70, .78), a); frectc(c, .12, -.98, .12, .22, .02, (.50, .54, .62), a)
def chisel(x, y, l, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, l) as c: path(c, [(-.5, -.06), (.30, -.06), (.5, 0), (.30, .06), (-.5, .06)], (.72, .76, .84), a); frectc(c, -.56, -.09, .08, .18, .02, (.52, .56, .64), a)
def rockbits(x, y, w, a=1.0, t=0.0, n=9):
    if a <= .01 or P.glow: return
    for i in range(n): q = (t * 1.6 + i / n) % 1; an = -2.7 + 2.2 * (i / n); px, py = x + w * q * math.cos(an), y + w * q * math.sin(an) + w * .9 * q * q; r = w * .055 * (1 + .5 * (i % 3)); path(P.c, [(px - r, py), (px, py - r), (px + r, py - r * .2), (px + r * .4, py + r)], (.66, .48, .38), a * (1 - q * .6))
def cavemouth(x, y, w, a=1.0, t=0.0, wind=1.0):
    """dark hole in a limestone cliff standing on y, wind lines rushing out."""
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - w * .62, y), (x - w * .54, y - w * .52), (x - w * .30, y - w * .82), (x + w * .10, y - w * .90), (x + w * .46, y - w * .70), (x + w * .62, y - w * .36), (x + w * .66, y)], (.44, .46, .50), a); [path(c, [(x + dx * w, y - dy * w), (x + dx * w + w * .07, y - dy * w + w * .13)], (.32, .34, .38), a, 8) for dx, dy in ((-.44, .40), (-.24, .72), (.12, .82), (.42, .58), (.52, .24))]
    path(c, [(x - w * .34, y), (x - w * .36, y - w * .40, x - w * .16, y - w * .62, x + w * .02, y - w * .62), (x + w * .26, y - w * .62, x + w * .38, y - w * .34, x + w * .36, y)], (.05, .06, .08), a)
    [path(c, [(x - w * (.25 + q), y - w * yy), (x - w * (.42 + q), y - w * (yy + .05), x - w * (.52 + q), y - w * (yy - .05), x - w * (.70 + q), y - w * yy)], (.86, .92, .98), a * wind * math.sin(math.pi * min(1, q * 2)), 9) for yy, q in ((k, ((t * .9 + k * 2.3) % 1) * .5) for k in (.14, .26, .38, .50))]
def jumbo(x, y, w, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c: path(c, [(-.5, -.02), (-.44, -.24), (-.36, -.24), (-.28, -.05)], (.30, .50, .82), a); path(c, [(-.5, 0), (-.40, -.07), (.30, -.08), (.40, -.08, .5, -.02, .5, .02), (.48, .07, .36, .07, .30, .07), (-.36, .06)], (.95, .96, .98), a); path(c, [(-.04, .02), (-.24, .22), (-.14, .22), (.14, .03)], (.74, .78, .86), a); [shape_e(-.30 + .065 * i, -.02, .012, .014, (.24, .40, .60), a) for i in range(10)]; path(c, [(.40, -.04), (.46, -.02), (.40, 0)], (.24, .40, .60), a); [frectc(c, dx, .12, .09, .05, .02, (.54, .58, .66), a) for dx in (-.10, .0)]
def beerbottle(x, y, h, a=1.0, rot=0.0, brown=False):
    if a <= .01 or P.glow: return
    col = (.52, .32, .16) if brown else (.20, .54, .30)
    with on_(x, y, rot, h) as c: path(c, [(-.13, 0), (-.13, -.52), (-.13, -.66, -.05, -.68, -.05, -.80), (-.05, -.96), (.05, -.96), (.05, -.80), (.05, -.68, .13, -.66, .13, -.52), (.13, 0)], col, a); frectc(c, -.13, -.44, .26, .24, 0, (.94, .92, .84), a); shape_e(0, -.32, .05, .05, (.84, .26, .24), a); frectc(c, -.065, -1.0, .13, .07, .02, GOLD, a)
def bottletemple(x, y, w, a=1.0, u=1.0, t=0.0):
    """Thai temple whose walls are rows of green and brown bottles, standing on y; u 0-1 = built so far."""
    if a <= .01 or P.glow: return
    c = P.c; h = w * .92; c.save(); c.rectangle(x - w, y - h * max(.001, u) - 4, 2 * w, h * u + 8); c.clip(); frect(x - w * .5, y - w * .10, w, w * .10, 4, (.70, .66, .58), a); frect(x - w * .40, y - w * .46, w * .80, w * .37, 0, (.12, .26, .18), a)
    cols = 16; r = w * .80 / cols / 2
    for j in range(7):
        for i in range(cols): circle(x - w * .40 + r * (2 * i + 1), y - w * .12 - r * 2.0 * j - r * .4, r * .84, ((.24, .62, .36), (.24, .62, .36), (.58, .36, .18))[(i + 2 * j) % 3], a); circle(x - w * .40 + r * (2 * i + 1) - r * .25, y - w * .12 - r * 2.0 * j - r * .7, r * .24, (.74, .94, .78), a * .8)
    frect(x - w * .10, y - w * .34, w * .20, w * .25, 6, (.10, .10, .10), a); frect(x - w * .115, y - w * .36, w * .23, w * .03, 3, GOLD, a)
    for k, (ww, yy, hh) in enumerate(((.56, .46, .18), (.42, .60, .16), (.27, .72, .16))): path(c, [(x - w * ww, y - w * (yy - .03)), (x - w * ww * .62, y - w * yy - w * .03, x - w * ww * .25, y - w * (yy + hh * .8), x, y - w * (yy + hh)), (x + w * ww * .25, y - w * (yy + hh * .8), x + w * ww * .62, y - w * yy - w * .03, x + w * ww, y - w * (yy - .03))], ((.78, .30, .20), (.86, .40, .22), (.78, .30, .20))[k], a); path(c, [(x - w * ww, y - w * (yy - .03)), (x + w * ww, y - w * (yy - .03))], GOLD, a, w * .018)
    ln(x, y - w * .86, x, y - w * .92, GOLD, a, w * .02); c.restore()
def mosaic(x, y, w, a=1.0, t=0.0):
    """wall panel with a lotus made of bottle caps."""
    if a <= .01 or P.glow: return
    frect(x - w / 2, y - w / 2, w, w, 6, (.78, .72, .60), a); n = 13; r = w / n / 2
    for j in range(n):
        for i in range(n):
            u, v = (i - 6) / 6, (j - 7) / 6; an = math.atan2(-v, u); d = math.hypot(u, v); pet = v < .25 and d < .55 + .38 * abs(math.cos(an * 3 - math.pi / 2)); col = GOLD if d < .22 else (.88, .34, .40) if pet else (.24, .54, .66) if v > .35 else (.94, .92, .86); circle(x - w / 2 + r * (2 * i + 1), y - w / 2 + r * (2 * j + 1), r * .86, col, a); circle(x - w / 2 + r * (2 * i + 1), y - w / 2 + r * (2 * j + 1), r * .5, tuple(min(1, q * 1.15) for q in col), a)
def powerplant(x, y, w, a=1.0, t=0.0, spill=0.0):
    """geothermal plant on y with steam and a pipe; spill = water pouring from the pipe to the right."""
    if a <= .01 or P.glow: return
    frect(x - w * .5, y - w * .34, w * .66, w * .34, 4, (.72, .76, .82), a); [frect(x - w * .46 + w * .15 * i, y - w * .26, w * .10, w * .10, 2, (.30, .44, .58), a) for i in range(4)]; frect(x - w * .5, y - w * .38, w * .66, w * .06, 3, (.30, .46, .66), a)
    for k in (.24, .38): path(P.c, [(x + w * (k - .055), y), (x + w * (k - .04), y - w * .56), (x + w * (k + .04), y - w * .56), (x + w * (k + .055), y)], (.86, .88, .92), a); [puff(x + w * k + 30 * math.sin(t * 1.4 + i + k * 9) + 14 * i, y - w * .60 - ((t * 60 + i * 38) % 150), w * .05 + 7 * i, (.94, .96, 1), a * .6 * (1 - ((t * 60 + i * 38) % 150) / 170)) for i in range(4)]
    path(P.c, [(x + w * .10, y - w * .12), (x + w * .62, y - w * .12)], (.54, .58, .66), a, w * .06); path(P.c, [(x + w * .10, y - w * .14), (x + w * .62, y - w * .14)], (.80, .84, .90), a, w * .014)
    if spill > 0: path(P.c, [(x + w * .62, y - w * .15), (x + w * (.62 + .16), y - w * .15, x + w * (.62 + .20), y - w * .02, x + w * .84, y + w * .10), (x + w * .70, y + w * .10), (x + w * .72, y - w * .04, x + w * .68, y - w * .09, x + w * .62, y - w * .09)], (.58, .84, .93), a * spill); [ln(x + w * (.70 + .03 * i), y - w * .06 + 8 * ((t * 9 + i) % 3), x + w * (.72 + .03 * i), y + w * .04 + 8 * ((t * 9 + i) % 3), WHITE, a * .7 * spill, 5) for i in range(3)]
def church(x, y, w, a=1.0):
    """small yellow Mexican church with a red dome, standing on y."""
    if a <= .01 or P.glow: return
    frect(x - w * .36, y - w * .46, w * .72, w * .46, 3, (.96, .78, .36), a); P.c.new_path(); P.c.arc(x + w * .08, y - w * .46, w * .22, math.pi, 0); P.c.close_path(); rgba((.82, .36, .26), a); P.c.fill(); ln(x + w * .08, y - w * .68, x + w * .08, y - w * .84, WHITE, a, max(4, w * .03)); ln(x + w * .02, y - w * .78, x + w * .14, y - w * .78, WHITE, a, max(4, w * .03)); frect(x - w * .42, y - w * .80, w * .20, w * .80, 3, (.98, .84, .48), a); path(P.c, [(x - w * .45, y - w * .80), (x - w * .32, y - w * .98), (x - w * .19, y - w * .80)], (.82, .36, .26), a); frect(x - w * .06, y - w * .26, w * .16, w * .26, 6, (.36, .22, .16), a); frect(x - w * .36, y - w * .66, w * .08, w * .12, 5, (.36, .22, .16), a)
def hidden(x, y, w, a=1.0, u=0.0, t=0.0, top=True, tunnel=0.0):
    """grassy hill with a church on top; u 0-1 fades in the stepped pyramid inside it."""
    if a <= .01 or P.glow: return
    c = P.c; h = w * .40; path(c, [(x - w * .5, y), (x - w * .36, y - h * .42, x - w * .24, y - h * .96, x - w * .06, y - h), (x + w * .06, y - h), (x + w * .24, y - h * .96, x + w * .36, y - h * .42, x + w * .5, y)], (.30, .52, .30), a); [circle(x + w * dx, y - h * dy, w * .022, (.22, .42, .24), a * (1 - u)) for dx, dy in ((-.34, .2), (-.26, .5), (-.14, .76), (-.05, .4), (.08, .7), (.18, .34), (.28, .5), (.36, .16), (-.18, .22), (.03, .15))]
    if u > 0:
        for k, (ww, hh, col) in enumerate(((.84, .88, (.84, .66, .42)), (.58, .62, (.72, .52, .34)), (.32, .36, (.58, .40, .28)))):
            n = 4; g = max(0, min(1, u * 3 - k)); [frect(x - w * ww / 2 * (1 - j / n * .72), y - h * hh * (j + 1) / n, w * ww * (1 - j / n * .72), h * hh / n + 1, 0, tuple(q * (1 - .05 * (j % 2)) for q in col), a * g) for j in range(n)]
    if tunnel > 0: path(c, [(x - w * .48, y - h * .07), (x - w * .48 + w * .62 * tunnel, y - h * .07)], (.10, .08, .08), a, h * .13); [circle(x - w * .44 + w * .10 * i, y - h * .10, 7, (1, .84, .44), a) for i in range(int(6 * tunnel))]
    church(x, y - h + 4, w * .16, a) if top else None
def giza(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    path(P.c, [(x - w / 2, y), (x, y - w * .64), (x + w / 2, y)], (.92, .76, .46), a); path(P.c, [(x + w * .12, y), (x, y - w * .64), (x + w / 2, y)], (.76, .58, .34), a); [ln(x - w / 2 * (1 - k), y - w * .64 * k, x + w * .12 * (1 - k), y - w * .64 * k, (.80, .63, .38), a, 5) for k in (.16, .32, .48, .64, .80)]
def pint(x, y, h, a=1.0, fill=1.0, t=0.0):
    """pint of black stout with a cream head, standing on y."""
    if a <= .01 or P.glow: return
    with on_(x, y, 0, h) as c: path(c, [(-.24, 0), (-.32, -1.0), (.32, -1.0), (.24, 0)], (.72, .80, .88), a * .35); f = fill; path(c, [(-.225, -.03), (-.225 - .075 * .80 * f, -.03 - .80 * f), (.225 + .075 * .80 * f, -.03 - .80 * f), (.225, -.03)], (.14, .08, .07), a); path(c, [(-.225 - .075 * .80 * f, -.03 - .80 * f), (-.225 - .075 * .97 * f, -.03 - .97 * f), (.225 + .075 * .97 * f, -.03 - .97 * f), (.225 + .075 * .80 * f, -.03 - .80 * f)], (.96, .90, .76), a); path(c, [(-.22, -.86), (-.17, -.12)], WHITE, a * .35, .03)
def lease(x, y, w, a=1.0, t=0.0, yrs='9,000 YEARS', sub='LEASE', rot=0.0, pen=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot + .012 * math.sin(t * 3)) as c: h = w * .74; frect(-w / 2, -h / 2, w, h, 5, (.95, .90, .76), a); frect(-w * .54, -h * .56, w * 1.08, h * .10, 12, (.80, .68, .46), a); frect(-w * .54, h * .46, w * 1.08, h * .10, 12, (.80, .68, .46), a); text(sub, 0, -h * .27, w * .15, (.46, .30, .18), a); text(yrs, 0, h * .02, fit(yrs, w * .86, w * .23), (.60, .16, .14), a); circle(w * .34, h * .33, w * .065, (.74, .16, .16), a); path(c, [(-w * .38, h * .34), (-w * .30, h * .22, -w * .26, h * .42, -w * .18, h * .30), (-w * .10, h * .24, -w * .06, h * .40, w * (-.38 + .52 * max(.6, pen)), h * .32)], INK, a, 7)
def brewery(x, y, w, a=1.0, dusty=True, name='BREWERY', t=0.0):
    if a <= .01 or P.glow: return
    c = P.c; frect(x - w * .5, y - w * .52, w, w * .52, 3, (.50, .28, .22), a); path(c, [(x - w * .54, y - w * .52), (x - w * .30, y - w * .74), (x + w * .30, y - w * .74), (x + w * .54, y - w * .52)], (.26, .24, .30), a); frect(x + w * .24, y - w * .98, w * .11, w * .40, 2, (.42, .23, .18), a); [frect(x - w * .43 + w * .23 * i, y - w * .27, w * .13, w * .15, 2, (.12, .12, .16) if dusty else (1, .84, .48), a) for i in (0, 1, 3)]; frect(x + w * .02, y - w * .30, w * .17, w * .30, 60, (.22, .14, .10), a); frect(x - w * .40, y - w * .47, w * .80, w * .13, 4, (.90, .84, .68), a); text(name, x, y - w * .405, fit(name, w * .72, w * .11), INK, a)
    if dusty: [ln(x - w * .47 + w * .23 * i, y - w * .29, x - w * .27 + w * .23 * i, y - w * .10, (.62, .46, .30), a, 12) for i in (0, 1, 3)]
    else: [puff(x + w * .295 + 24 * math.sin(t + i), y - w * 1.02 - ((t * 50 + i * 40) % 120), 26 + 6 * i, (.86, .86, .90), a * .6) for i in range(3)]
def cartwheel(x, y, r, a=1.0, rot=0.0):
    """heavy ancient plank wheel."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, r) as c: shape_e(0, 0, 1, 1, (.46, .31, .20), a); shape_e(0, 0, .93, .93, (.66, .46, .29), a); [path(c, [(dx, -math.sqrt(.86 - dx * dx)), (dx, math.sqrt(.86 - dx * dx))], (.46, .31, .20), a, .035) for dx in (-.32, .32)]; [path(c, [(-.66, dy), (.66, dy)], (.52, .36, .23), a, .10) for dy in (-.46, .46)]; shape_e(0, 0, .17, .17, (.24, .16, .11), a)
def pricegun(x, y, w, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c: frectc(c, -.5, -.30, .84, .30, .06, (.92, .74, .20), a); path(c, [(-.40, -.04), (-.20, -.04), (-.28, .46), (-.48, .46)], (.84, .30, .26), a); path(c, [(-.10, 0), (-.16, .20), (-.24, .22)], (.40, .44, .52), a, .06); frectc(c, .32, -.22, .20, .14, .01, WHITE, a); shape_e(-.22, -.34, .16, .16, (.96, .95, .90), a); shape_e(-.22, -.34, .06, .06, (.40, .44, .52), a)
def noodlebrick(x, y, w, a=1.0, rot=0.0, wet=0.0, t=0.0):
    """dry block of instant noodles; wet 0-1 = limp and dripping."""
    if a <= .01 or P.glow: return
    with on_(x, y, rot, w) as c:
        frectc(c, -.5, -.32, 1.0, .64, .09, (.90, .70, .32) if wet < .5 else (.86, .78, .58), a); [path(c, [(-.46, -.25 + .125 * j), (-.34, -.33 + .125 * j, -.26, -.17 + .125 * j, -.15, -.25 + .125 * j), (-.04, -.33 + .125 * j, .04, -.17 + .125 * j, .15, -.25 + .125 * j), (.26, -.33 + .125 * j, .34, -.17 + .125 * j, .46, -.25 + .125 * j)], (.99, .86, .52) if wet < .5 else (.98, .94, .80), a, .045) for j in range(5)]
        if wet > 0: [path(c, [(dx, .28), (dx + .03 * math.sin(t * 4 + dx * 9), .44, dx - .03, .52, dx + .02, .62)], (.98, .94, .80), a * wet, .045) for dx in (-.36, -.18, 0, .18, .36)]
    if wet > 0: [shape_e(x + dx * w, y + w * .66 + ((t * 170 + dx * 400) % 90), 8, 12, (.60, .82, .94), a * wet) for dx in (-.30, .02, .28)]
def ramenbowl(x, y, w, a=1.0, t=0.0):
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - w * .5, y - w * .42), (x - w * .46, y - w * .12, x - w * .24, y, x - w * .16, y), (x + w * .16, y), (x + w * .24, y, x + w * .46, y - w * .12, x + w * .5, y - w * .42)], (.84, .24, .22), a); shape_e(x, y - w * .42, w * .5, w * .10, (.94, .92, .86), a); shape_e(x, y - w * .42, w * .44, w * .08, (.90, .62, .28), a); [path(c, [(x + w * dx, y - w * .40), (x + w * (dx + .06), y - w * .48, x + w * (dx + .12), y - w * .36, x + w * (dx + .18), y - w * .43)], (.99, .88, .56), a, w * .022) for dx in (-.36, -.22, -.08, .06, .18)]; shape_e(x + w * .20, y - w * .45, w * .09, w * .055, WHITE, a); shape_e(x + w * .20, y - w * .45, w * .045, w * .03, GOLD, a)
    [path(c, [(x + dx * w, y - w * .56), (x + (dx - .08) * w + 9 * math.sin(t * 3 + dx * 9), y - w * .70, x + (dx + .08) * w, y - w * .78, x + dx * w + 9 * math.sin(t * 3), y - w * .92)], WHITE, a * .45, w * .03) for dx in (-.16, .06)]; [path(c, [(x + w * .28, y - w * (.44 + .02 * k)), (x + w * .74, y - w * (.86 + .05 * k))], (.60, .36, .20), a, w * .026) for k in (0, 1)]
def tempura(x, y, w, a=1.0, t=0.0):
    """wok of bubbling oil with prawns frying, standing on y over a flame."""
    if a <= .01 or P.glow: return
    c = P.c; [flame(x + dx * w, y, w * .16, a, t + dx) for dx in (-.16, 0, .16)]; path(c, [(x - w * .5, y - w * .46), (x - w * .40, y - w * .18, x - w * .16, y - w * .14, x, y - w * .14), (x + w * .16, y - w * .14, x + w * .40, y - w * .18, x + w * .5, y - w * .46)], (.20, .22, .27), a); path(c, [(x + w * .48, y - w * .44), (x + w * .84, y - w * .56)], (.50, .32, .20), a, w * .06); shape_e(x, y - w * .46, w * .5, w * .09, (.34, .37, .44), a); shape_e(x, y - w * .46, w * .45, w * .072, (.94, .74, .28), a); [circle(x + w * .38 * math.sin(i * 2.3), y - w * .47 + w * .04 * math.cos(i * 3.1), w * .018 * (1 + math.sin(t * 9 + i)), (1, .94, .66), a) for i in range(12)]
    for k in (-.22, .02, .24): yy = y - w * .53 + 5 * math.sin(t * 5 + k * 9); path(c, [(x + w * (k - .09), yy + w * .03), (x + w * (k - .06), yy - w * .09, x + w * (k + .06), yy - w * .09, x + w * (k + .09), yy + w * .01)], (.96, .72, .36), a, w * .075); path(c, [(x + w * (k + .09), yy), (x + w * (k + .14), yy - w * .06)], (.92, .36, .28), a, w * .035)
def shed(x, y, w, a=1.0, lit_=True):
    if a <= .01 or P.glow: return
    frect(x - w * .44, y - w * .62, w * .88, w * .62, 2, (.50, .36, .25), a); [ln(x - w * .44 + w * .11 * i, y - w * .62, x - w * .44 + w * .11 * i, y, (.40, .28, .19), a, 5) for i in range(1, 8)]; path(P.c, [(x - w * .54, y - w * .60), (x - w * .30, y - w * .84), (x + w * .54, y - w * .70), (x + w * .54, y - w * .60)], (.44, .46, .52), a); frect(x - w * .32, y - w * .46, w * .30, w * .24, 3, (1, .86, .50) if lit_ else (.18, .20, .26), a); frect(x + w * .10, y - w * .48, w * .24, w * .48, 3, (.32, .22, .15), a)
def spotlight(x, y, r, a=1.0, sx=None):
    """theatre beam from above landing at (x, y) with radius r; paint before the figure."""
    if a <= .01 or P.glow: return
    c = P.c; sx = x if sx is None else sx; c.new_path(); c.move_to(sx - 26, y - 480); c.line_to(sx + 26, y - 480); c.line_to(x + r, y); c.line_to(x - r, y); c.close_path(); rgba((1, .94, .70), a * .28); c.fill(); shape_e(x, y, r, r * .16, (1, .94, .70), a * .5); frect(sx - 46, y - 518, 92, 50, 12, (.24, .27, .34), a)
def musicnote(x, y, w, a=1.0, col=GOLD, dbl=True):
    if a <= .01 or P.glow: return
    circle(x - w * .3, y + w * .5, w * .22, col, a); ln(x - w * .10, y + w * .5, x - w * .10, y - w * .5, col, a, w * .12)
    if dbl: circle(x + w * .3, y + w * .4, w * .22, col, a); ln(x + w * .50, y + w * .4, x + w * .50, y - w * .6, col, a, w * .12); ln(x - w * .10, y - w * .5, x + w * .50, y - w * .6, col, a, w * .24)
def knocks(x, y, w, a=1.0, t=0.0, n=3):
    """small impact marks round a tapping hand at (x, y)."""
    if a <= .01 or P.glow: return
    q = (t * 2.6) % 1; [ln(x + w * (.5 + .3 * q) * math.cos(k), y + w * (.5 + .3 * q) * math.sin(k), x + w * (.8 + .5 * q) * math.cos(k), y + w * (.8 + .5 * q) * math.sin(k), WHITE, a * (1 - q), w * .10) for k in (-2.7, -2.2, -1.57, -.95, -.45)]
def facetee(x, y, w, a=1.0, col=(.95, .80, .30)):
    """T-shirt printed with a big smiling singer, centred on (x, y)."""
    if a <= .01 or P.glow: return
    tshirt(x, y, w, a, col); r = w * .19; yy = y - w * .40; circle(x, yy, r, (.95, .80, .66), a); P.c.new_path(); P.c.arc(x, yy - r * .10, r * 1.16, math.pi * .92, math.pi * 2.08); P.c.curve_to(x + r * .6, yy - r * .62, x - r * .4, yy - r * .7, x - r * 1.12, yy + r * .16); P.c.close_path(); rgba((.80, .56, .24), a); P.c.fill(); [circle(x + s_ * r * .36, yy + r * .05, r * .11, INK, a) for s_ in (-1, 1)]; path(P.c, [(x - r * .42, yy + r * .42), (x - r * .2, yy + r * .72, x + r * .2, yy + r * .72, x + r * .42, yy + r * .42)], WHITE, a); 

# ---- thirteenth set (26 Dec): far islands, tiny animals, banknotes, rabbits, walking
def volcano(x, y, w, a=1.0, t=0.0, erupt=0.0, col=(.22, .36, .28)):
    """island volcano standing on y, w wide; erupt 0..1 adds lava and ash."""
    if a <= .01 or P.glow: return
    c = P.c; h = w * .42
    if erupt > 0: [puff(x + 26 * math.sin(t * 1.4 + i * 2), y - h - 24 * i * erupt - 10, w * (.05 + .012 * i), (.34, .32, .36), .9 * erupt) for i in range(5)]
    path(c, [(x - w * .5, y), (x - w * .28, y - h * .12, x - w * .16, y - h * .62, x - w * .07, y - h), (x + w * .02, y - h * .93), (x + w * .08, y - h), (x + w * .17, y - h * .58, x + w * .30, y - h * .14, x + w * .5, y)], col, a)
    path(c, [(x - w * .13, y - h * .79), (x - w * .07, y - h), (x + w * .02, y - h * .93), (x + w * .08, y - h), (x + w * .13, y - h * .78), (x + w * .06, y - h * .70), (x + w * .01, y - h * .80), (x - w * .06, y - h * .69)], (.90, .94, .98) if erupt <= 0 else (.36, .28, .28), a)
    if erupt > 0:
        [path(c, [(x + w * d * .12, y - h * .94), (x + w * d * .4, y - h * .7, x + w * d * .5, y - h * .4, x + w * d, y - h * (1 - .86 * erupt))], (1, .46, .16), a, w * .020) for d in (-.16, .04, .20)]
        for i in range(7): q = (t * .9 + i / 7) % 1; d = (i - 3) * .06; circle(x + w * d * q * 2, y - h - w * .22 * erupt * (4 * q * (1 - q)), w * .010, (1, .70, .24), a * (1 - q))
def station(x, y, w, a=1.0, t=0.0):
    """space station: truss, modules and four pairs of solar wings, centred on (x, y)."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(-.10 + .02 * math.sin(t)); frect(-w * .5, -w * .012, w, w * .024, 2, (.74, .76, .80), a)
    for k in (-.44, -.29, .29, .44):
        for s_ in (-1, 1): frect(w * k - w * .05, w * .03 if s_ > 0 else -w * .25, w * .10, w * .22, 3, (.86, .60, .24), a); [ln(w * k - w * .05, s_ * w * (.05 + .04 * j) , w * k + w * .05, s_ * w * (.05 + .04 * j), (.58, .38, .16), a, 3) for j in range(5)]
    frect(-w * .17, -w * .055, w * .34, w * .11, w * .05, (.90, .91, .94), a); frect(-w * .05, -w * .17, w * .10, w * .34, w * .05, (.82, .84, .88), a); [circle(w * k, 0, w * .020, (1, .84, .46), a) for k in (-.10, 0, .10)]; c.restore()
def debris(x, y, w, a=1.0, t=0.0):
    """retired spacecraft burning as it falls, tail up and to the left."""
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - w * .20, y + w * .05), (x - w * .9, y - w * .5, x - w * 1.0, y - w * 1.0, x - w * 1.3, y - w * 1.4), (x - w * .5, y - w * 1.1, x + w * .02, y - w * .5, x + w * .20, y - w * .12)], (.96, .46, .16), a * .85); path(c, [(x - w * .10, y), (x - w * .5, y - w * .4, x - w * .6, y - w * .7, x - w * .8, y - w * .95), (x - w * .3, y - w * .7, x, y - w * .3, x + w * .12, y - w * .1)], (1, .84, .36), a)
    c.save(); c.translate(x, y); c.rotate(.6 + .1 * math.sin(t * 9)); frect(-w * .20, -w * .15, w * .40, w * .30, w * .05, (.80, .82, .86), a); frect(-w * .52, -w * .08, w * .28, w * .16, 3, (.28, .42, .70), a); frect(w * .24, -w * .08, w * .18, w * .16, 3, (.28, .42, .70), a); c.restore()
def nautilus(x, y, w, a=1.0, t=0.0):
    """old iron story submarine, centred on (x, y), lit windows, spinning screw."""
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - w * .5, y), (x - w * .34, y - w * .19, x + w * .30, y - w * .20, x + w * .56, y), (x + w * .30, y + w * .20, x - w * .34, y + w * .19, x - w * .5, y)], (.44, .36, .30), a); path(c, [(x - w * .12, y - w * .12), (x - w * .07, y - w * .25), (x + w * .10, y - w * .25), (x + w * .15, y - w * .12)], (.36, .29, .25), a)
    [path(c, [(x - w * .30 + w * .06 * i, y - w * .13 + abs(i - 5) * w * .006), (x - w * .27 + w * .06 * i, y - w * .19), (x - w * .24 + w * .06 * i, y - w * .13 + abs(i - 5) * w * .006)], (.36, .29, .25), a) for i in (0, 1, 2, 8, 9)]; [(circle(x - w * .20 + w * .19 * i, y, w * .055, (.70, .54, .30), a), circle(x - w * .20 + w * .19 * i, y, w * .038, (1, .86, .48), a)) for i in range(3)]
    q = w * .15 * math.cos(t * 9); ln(x - w * .52, y - q, x - w * .52, y + q, (.80, .62, .36), a, w * .035)
def tardigrade(x, y, w, a=1.0, t=0.0, tun=0.0, face=1):
    """water bear seen from the side, feet on y; tun 1 = dried into a little barrel."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.scale(face, 1); body = mixcol((.86, .70, .56), (.72, .52, .36), tun); d = shade(body, .78); L = w * (1 - .34 * tun); hh = w * (.30 - .02 * tun)
    if tun < .9:
        for i, k in enumerate((-.34, -.13, .09, .30)): s_ = math.sin(t * 5 + i * 1.7) * w * .03; ln(L * k, -w * .20, L * k + s_, -w * .045, d, a * (1 - tun), w * .13); [ln(L * k + s_ + w * .02 * j, -w * .035, L * k + s_ + w * .03 * j + w * .02, 0, (.32, .22, .16), a * (1 - tun), w * .014) for j in (-1, 0, 1)]
    for i in range(5): k = (-.38, -.20, 0, .20, .37)[i]; r = hh * (.74, .92, 1, .92, .70)[i]; shape_e(L * k, -w * .32 + 3 * math.sin(t * 4 + i) * (1 - tun), w * .17, r * .80, body if i % 2 == 0 else shade(body, .93), a)
    hx = L * .52; circle(hx, -w * .31, w * .135 * (1 - .3 * tun), body, a); circle(hx + w * .115 * (1 - .3 * tun), -w * .29, w * .055, d, a); circle(hx + w * .115 * (1 - .3 * tun), -w * .29, w * .026, (.26, .16, .12), a)
    if tun < .6: circle(hx + w * .01, -w * .36, w * .022, INK, a)
    else: ln(hx - w * .02, -w * .35, hx + w * .03, -w * .35, INK, a, w * .012)
    c.restore()
def satpod(x, y, w, a=1.0, t=0.0, rack=True):
    """round research capsule with a bus behind and a sample tray outside, centred on (x, y)."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(.03 * math.sin(t * 1.3)); frect(-w * .56, -w * .19, w * .34, w * .38, w * .03, (.52, .56, .64), a); [frect(-w * .53 + w * .1 * i, -w * .15, w * .07, w * .30, 3, (.40, .44, .52), a) for i in range(3)]; frect(-w * .24, -w * .11, w * .12, w * .22, 2, (.80, .62, .30), a); circle(w * .08, 0, w * .27, (.80, .82, .86), a); path(c, [(w * .08, -w * .27), (w * .44, -w * .22, w * .44, w * .22, w * .08, w * .27)], (.64, .67, .73), a); circle(w * .02, -w * .02, w * .075, (.20, .30, .46), a); circle(w * .02, -w * .02, w * .05, (.44, .66, .86), a)
    if rack: ln(w * .10, -w * .25, w * .10, -w * .34, (.74, .76, .80), a, w * .02); frect(-w * .08, -w * .42, w * .36, w * .09, 4, (.30, .34, .42), a); [circle(-w * .03 + w * .065 * i, -w * .375, w * .022, (.92, .74, .56), a) for i in range(5)]
    c.restore()
def sunball(x, y, r, a=1.0, t=0.0):
    if a <= .01 or P.glow: return
    [ln(x + r * 1.18 * math.cos(k * math.pi / 6 + t * .3), y + r * 1.18 * math.sin(k * math.pi / 6 + t * .3), x + r * (1.42 + .08 * math.sin(t * 5 + k)) * math.cos(k * math.pi / 6 + t * .3), y + r * (1.42 + .08 * math.sin(t * 5 + k)) * math.sin(k * math.pi / 6 + t * .3), (1, .74, .26), a, r * .12) for k in range(12)]; circle(x, y, r, (1, .80, .30), a); circle(x - r * .2, y - r * .2, r * .6, (1, .90, .52), a * .7)
def sunscreen(x, y, h, a=1.0, rot=0.0):
    """sun cream bottle standing on y."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); frect(-h * .22, -h * .78, h * .44, h * .78, h * .09, (.98, .66, .22), a); frect(-h * .13, -h, h * .26, h * .24, h * .04, (.96, .96, .94), a); circle(0, -h * .50, h * .12, (1, .92, .50), a); text('SPF', 0, -h * .18, h * .20, INK, a); c.restore()
def wombat(x, y, w, a=1.0, t=0.0, face=1, walk=0.0):
    """round brown wombat, feet on y."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.scale(face, 1); col = (.56, .42, .32); d = shade(col, .72)
    for i, k in enumerate((-.30, -.17, .16, .28)): s_ = math.sin(t * 8 + i * 1.6) * w * .05 * walk; ln(w * k, -w * .16, w * k + s_, -w * .03, d if i % 2 else shade(col, .86), a, w * .11)
    shape_e(-w * .03, -w * .31 + 2 * math.sin(t * 3), w * .43, w * .235, col, a); shape_e(-w * .10, -w * .22, w * .30, w * .11, shade(col, 1.18), a * .6); hy = -w * .37 + 5 * math.sin(t * 2.4)
    [circle(w * k, hy - w * .125, w * .050, d, a) for k in (.27, .40)]; circle(w * .37, hy, w * .165, shade(col, 1.08), a); shape_e(w * .48, hy + w * .04, w * .085, w * .070, shade(col, 1.24), a); shape_e(w * .54, hy + w * .01, w * .045, w * .034, (.16, .12, .12), a); circle(w * .39, hy - w * .045, w * .024, INK, a); circle(w * .397, hy - w * .053, w * .008, WHITE, a); path(c, [(w * .47, hy + w * .085), (w * .50, hy + w * .105, w * .53, hy + w * .10, w * .55, hy + w * .075)], INK, a, w * .012); c.restore()
def dungcube(x, y, s, a=1.0, rot=0.0):
    """one neat brown cube, its bottom edge on y."""
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y - s * .5); c.rotate(rot); q = s * .28; path(c, [(-s * .5, -s * .5), (-s * .5 + q, -s * .5 - q), (s * .5 + q, -s * .5 - q), (s * .5, -s * .5)], (.62, .46, .30), a); path(c, [(s * .5, -s * .5), (s * .5 + q, -s * .5 - q), (s * .5 + q, s * .5 - q), (s * .5, s * .5)], (.34, .24, .16), a); frect(-s * .5, -s * .5, s, s, s * .08, (.48, .35, .23), a); [circle(s * i, s * j, s * .045, (.62, .48, .32), a) for i, j in ((-.25, -.2), (.2, .05), (-.1, .28), (.28, -.3))]; c.restore()
def fallenlog(x, y, w, a=1.0):
    if a <= .01 or P.glow: return
    frect(x - w * .5, y - w * .20, w, w * .20, w * .08, (.44, .31, .21), a); [ln(x - w * .36 + w * .1 * i, y - w * (.06 + .05 * (i % 3)), x - w * .24 + w * .1 * i, y - w * (.06 + .05 * (i % 3)), (.33, .23, .15), a, 6) for i in range(7)]; shape_e(x + w * .47, y - w * .10, w * .06, w * .10, (.76, .60, .42), a); shape_e(x + w * .47, y - w * .10, w * .03, w * .055, (.60, .45, .30), a)
def gut(x, y, w, a=1.0, t=0.0, zones=1.0):
    """a stretch of intestine: soft pink tube, stiff bands in red, a cube travelling right."""
    if a <= .01 or P.glow: return
    c = P.c; h = w * .20; n = 40; top = [(x - w / 2 + w * i / n, y - h * (1 - .30 * math.exp(-((i / n - (t * .28) % 1.2 + .1) * 9) ** 2))) for i in range(n + 1)]; bot = [(px, 2 * y - py) for px, py in reversed(top)]; path(c, top + bot, (.92, .62, .60), a); path(c, top, (.74, .40, .42), a, 12); path(c, bot, (.74, .40, .42), a, 12)
    if zones > 0: [ln(x - w * .48, y + s_ * h * .52, x + w * .48, y + s_ * h * .52, (.78, .28, .30), a * zones, h * .20) for s_ in (-1, 1)]
    for i in range(4): q = (t * .10 + i / 4) % 1; px = x - w * .46 + w * .92 * q; r = h * .30; k = max(0, min(1, (q - .25) * 3)); circle(px, y, r, (.48, .35, .23), a * (1 - k)); frect(px - r, y - r, 2 * r, 2 * r, 4 + r * .6 * (1 - k), (.48, .35, .23), a * k)
def trophy(x, y, h, a=1.0, t=0.0, cube=False):
    """gold cup standing on y; cube = a wombat cube sits in it."""
    if a <= .01 or P.glow: return
    c = P.c; dungcube(x - h * .03, y - h * .86, h * .28, a, .1) if cube else None; [(c.new_path(), c.arc(x + s_ * h * .27, y - h * .70, h * .13, 0, 7), rgba((.86, .64, .22), a), c.set_line_width(h * .05), c.stroke()) for s_ in (-1, 1)]; path(c, [(x - h * .30, y - h * .92), (x + h * .30, y - h * .92), (x + h * .26, y - h * .50, x + h * .12, y - h * .42, x + h * .05, y - h * .36), (x + h * .05, y - h * .20), (x - h * .05, y - h * .20), (x - h * .05, y - h * .36), (x - h * .12, y - h * .42, x - h * .26, y - h * .50, x - h * .30, y - h * .92)], GOLD, a); frect(x - h * .20, y - h * .20, h * .40, h * .20, 6, (.32, .22, .18), a); frect(x - h * .21, y - h * .86, h * .06, h * .28, 6, (1, .93, .66), a * .7)
def dragontree(x, y, h, a=1.0, t=0.0, cut=0.0):
    """dragon's blood tree: bare forked trunk, flat umbrella crown; cut 0..1 opens a red slash that runs."""
    if a <= .01 or P.glow: return
    c = P.c; tr = (.62, .54, .48); path(c, [(x - h * .055, y), (x - h * .045, y - h * .30, x - h * .04, y - h * .40, x - h * .04, y - h * .50), (x + h * .04, y - h * .50), (x + h * .04, y - h * .40, x + h * .05, y - h * .30, x + h * .065, y)], tr, a)
    for i in range(9): k = (i - 4) / 4; path(c, [(x + k * h * .02, y - h * .46), (x + k * h * .10, y - h * .60, x + k * h * .30, y - h * .66, x + k * h * .40, y - h * .80)], shade(tr, .84 + .04 * (i % 3)), a, h * .026)
    q = math.sin(t * 2.2) * h * .016; path(c, [(x - h * .50, y - h * .74 + q), (x - h * .44, y - h * .98 + q, x + h * .44, y - h * .98 - q, x + h * .50, y - h * .74 - q), (x + h * .30, y - h * .80, x - h * .30, y - h * .80, x - h * .50, y - h * .74 + q)], (.20, .42, .26), a); [circle(x + h * .092 * i, y - h * (.80 + .085 * (1 - (i / 5) ** 2)) - q * i / 5, h * .062, ((.26, .52, .32), (.23, .46, .29))[i % 2], a) for i in range(-5, 6)]
    if cut > 0:
        path(c, [(x - h * .044, y - h * .33), (x + h * .044, y - h * .38)], (.70, .08, .10), a, h * .026)
        for i, k in enumerate((-.03, -.005, .022)): L = h * (.10 + .10 * ((i * 2) % 3)) * cut; ln(x + h * k, y - h * .35, x + h * k, y - h * .35 + L, (.84, .10, .12), a, h * .014); circle(x + h * k, y - h * .35 + L, h * .011, (.84, .10, .12), a)
def resin(x, y, w, a=1.0):
    """bowl of red resin lumps on y."""
    if a <= .01 or P.glow: return
    [circle(x + w * k, y - w * (.36 + .05 * (i % 2)), w * .12, ((.80, .12, .14), (.62, .07, .10))[i % 2], a) for i, k in enumerate((-.30, -.15, 0, .15, .30))]; [circle(x + w * k, y - w * .48, w * .10, (.88, .22, .20), a) for k in (-.12, .10)]; path(P.c, [(x - w * .5, y - w * .36), (x - w * .42, y - w * .06, x - w * .2, y, x, y), (x + w * .2, y, x + w * .42, y - w * .06, x + w * .5, y - w * .36)], (.62, .44, .28), a); ln(x - w * .5, y - w * .36, x + w * .5, y - w * .36, (.76, .56, .36), a, w * .05)
def nailpolish(x, y, h, a=1.0):
    if a <= .01 or P.glow: return
    frect(x - h * .20, y - h * .46, h * .40, h * .46, h * .08, (.86, .12, .16), a); frect(x - h * .14, y - h * .40, h * .06, h * .32, 6, (1, .62, .62), a * .7); frect(x - h * .10, y - h, h * .20, h * .56, h * .04, (.18, .18, .22), a)
def claypot(x, y, h, a=1.0):
    """clay pot with a red painted band."""
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - h * .20, y), (x - h * .60, y - h * .30, x - h * .42, y - h * .74, x - h * .18, y - h * .84), (x - h * .24, y - h), (x + h * .24, y - h), (x + h * .18, y - h * .84), (x + h * .42, y - h * .74, x + h * .60, y - h * .30, x + h * .20, y)], (.78, .54, .36), a); [path(c, [(x - h * .40 + h * .16 * i, y - h * .40), (x - h * .32 + h * .16 * i, y - h * .54), (x - h * .24 + h * .16 * i, y - h * .40)], (.78, .14, .14), a, h * .04) for i in range(5)]
def medicine(x, y, h, a=1.0):
    if a <= .01 or P.glow: return
    frect(x - h * .26, y - h * .74, h * .52, h * .74, h * .08, (.50, .28, .16), a); frect(x - h * .13, y - h, h * .26, h * .28, 5, (.88, .84, .74), a); frect(x - h * .26, y - h * .54, h * .52, h * .36, 0, (.95, .93, .86), a); frect(x - h * .045, y - h * .49, h * .09, h * .26, 0, RED, a); frect(x - h * .13, y - h * .405, h * .26, h * .09, 0, RED, a)
def dottv(x, y, w, a=1.0, t=0.0, k=1.0):
    """big glowing .TV letters on a stand like a landmark, bottom on y."""
    if a <= .01: return
    stage_glow(x, y - w * .24, w * .5, (.62, .46, 1), .4 * a)
    if P.glow: return
    [ln(x + s_ * w * .30, y, x + s_ * w * .30, y - w * .20, (.40, .30, .24), a, w * .035) for s_ in (-1, 1)]; text('.TV', x, y - w * .32, w * .52 * k, (.72, .58, 1), a, outline=18)
def streamer(x, y, w, a=1.0, t=0.0, s='LIVE'):
    """monitor on y showing a stream: a face, moving hearts, a LIVE mark."""
    if a <= .01 or P.glow: return
    frect(x - w * .06, y - w * .12, w * .12, w * .12, 0, (.26, .28, .34), a); frect(x - w * .20, y - w * .03, w * .40, w * .03, 4, (.34, .36, .44), a); box(x, y - w * .42, w, w * .60, (.24, .26, .33), a, 12, (.28, .18, .50), 16); smiley(x - w * .08, y - w * .40, w * .16, 1, a); boxed(s, x - w * .30, y - w * .64, w * .30, w * .12, w * .10, WHITE, a, 8, edge=RED, fill=RED) if False else None
    frect(x - w * .46, y - w * .69, w * .28, w * .13, 8, RED, a); text(s, x - w * .32, y - w * .625, w * .11, WHITE, a); [heart(x + w * .34 + 10 * math.sin(t * 3 + i), y - w * (.18 + .46 * ((t * .4 + i / 3) % 1)), w * .09, a * (1 - ((t * .4 + i / 3) % 1))) for i in range(3)]
def zimnote(x, y, w, a=1.0, rot=0.0, s='100 TRILLION', col=(.40, .62, .50)):
    """huge-number banknote drawn from scratch: stacked rocks, a wide number, no real design copied."""
    if a <= .01 or P.glow: return
    c = P.c; h = w * .48; c.save(); c.translate(x, y); c.rotate(rot); frect(-w / 2 - 5, -h / 2 - 5, w + 10, h + 10, 8, shade(col, .5), a); frect(-w / 2, -h / 2, w, h, 6, col, a); frect(-w * .47, -h * .44, w * .94, h * .88, 4, shade(col, 1.22), a); [shape_e(-w * .33 + dx * w, h * dy, w * rx, h * ry, (.52, .44, .36), a) for dx, dy, rx, ry in ((0, .26, .09, .10), (.02, .07, .07, .10), (-.01, -.12, .055, .09))]; text(s, w * .10, -h * .10, fit(s, w * .64, h * .36), INK, a); text('DOLLARS', w * .10, h * .24, h * .20, shade(col, .4), a) if w > 780 else [ln(w * -.10, h * k, w * .30, h * k, shade(col, .6), a, h * .03) for k in (.20, .30)]; c.restore()
def loaf(x, y, w, a=1.0):
    """loaf of bread on y."""
    if a <= .01 or P.glow: return
    c = P.c; path(c, [(x - w * .46, y), (x - w * .50, y - w * .30), (x - w * .62, y - w * .52, x - w * .10, y - w * .56, x, y - w * .52), (x + w * .10, y - w * .56, x + w * .62, y - w * .52, x + w * .50, y - w * .30), (x + w * .46, y)], (.80, .54, .28), a); [path(c, [(x + w * k - w * .06, y - w * .46), (x + w * k, y - w * .42, x + w * k + w * .03, y - w * .32, x + w * k + w * .04, y - w * .26)], (.96, .78, .50), a, w * .045) for k in (-.26, -.04, .18)]
def rabbit(x, y, h, a=1.0, t=0.0, face=1, col=(.62, .48, .36), hop=0.0):
    """rabbit sitting on y, ears up; hop makes it jump."""
    if a <= .01 or P.glow: return
    c = P.c; y -= abs(math.sin(t * 6)) * h * .22 * hop; c.save(); c.translate(x, y); c.scale(face, 1); d = shade(col, .78); e = .05 * math.sin(t * 3)
    circle(-h * .34, -h * .16, h * .085, (.95, .94, .90), a); shape_e(-h * .06, -h * .24, h * .28, h * .24, col, a); shape_e(-h * .14, -h * .15, h * .17, h * .15, shade(col, .90), a); shape_e(-h * .04, -h * .03, h * .20, h * .045, d, a); shape_e(h * .17, -h * .04, h * .09, h * .04, d, a); ln(h * .13, -h * .26, h * .16, -h * .06, col, a, h * .09)
    for k, r in ((.10, -.22 + e), (.20, .10 - e)): c.save(); c.translate(h * k, -h * .60); c.rotate(r); shape_e(0, -h * .19, h * .058, h * .21, col, a); shape_e(0, -h * .18, h * .028, h * .15, (.90, .66, .62), a); c.restore()
    shape_e(h * .19, -h * .51, h * .155, h * .13, shade(col, 1.08), a); circle(h * .335, -h * .50, h * .026, (.88, .52, .50), a); circle(h * .22, -h * .55, h * .026, INK, a); circle(h * .227, -h * .558, h * .009, WHITE, a); c.restore()
def pill(x, y, w, a=1.0, rot=0.0, col=(.90, .32, .34)):
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y); c.rotate(rot); h = w * .42; frect(-w / 2, -h / 2, w, h, h / 2, (.96, .95, .92), a); frect(-w / 2, -h / 2, w * .5, h, h / 2, col, a); frect(-w * .25, -h / 2, w * .25, h, 0, col, a); frect(-w * .36, -h * .32, w * .66, h * .16, h * .08, WHITE, a * .5); c.restore()
def pilljar(x, y, h, a=1.0, tag='$2.50', col=(.90, .56, .22)):
    """pill bottle on y with a price tag hanging in front."""
    if a <= .01 or P.glow: return
    frect(x - h * .34, y - h * .80, h * .68, h * .80, h * .08, col, a); [pill(x - h * .18 + h * .18 * (i % 3), y - h * (.10 + .10 * (i // 3)), h * .17, a, .5 * (i % 3 - 1)) for i in range(6)]; frect(x - h * .40, y - h, h * .80, h * .22, h * .05, (.95, .95, .93), a); frect(x - h * .40, y - h * .66, h * .80, h * .32, 6, WHITE, a); text(tag, x, y - h * .50, fit(tag, h * .72, h * .27), INK, a)
def wristshock(x, y, w, a=1.0, t=0.0, on=1.0):
    """little shock box with a strap wire and a dial, on y."""
    if a <= .01 or P.glow: return
    frect(x - w * .5, y - w * .56, w, w * .56, w * .05, (.26, .30, .38), a); frect(x - w * .42, y - w * .48, w * .40, w * .26, 6, (.14, .24, .20), a); path(P.c, [(x - w * .40 + w * .36 * i / 12, y - w * .35 + w * .09 * math.sin(i * 1.4 + t * 14) * on) for i in range(13)], ACC, a, w * .022); circle(x + w * .25, y - w * .30, w * .13, (.80, .82, .86), a); ln(x + w * .25, y - w * .30, x + w * .25 + w * .10 * math.cos(-2 + 1.4 * on), y - w * .30 + w * .10 * math.sin(-2 + 1.4 * on), RED, a, w * .03); circle(x - w * .22, y - w * .10, w * .04, RED, a * (.4 + .6 * on))
def treadmill(x, y, w, a=1.0, t=0.0, face=1):
    """walking treadmill on y; the belt surface is y - w * .10. Draw the walker there."""
    if a <= .01 or P.glow: return
    c = P.c; f = face; frect(x - w * .5, y - w * .10, w, w * .10, w * .04, (.24, .27, .34), a); frect(x - w * .46, y - w * .115, w * .92, w * .04, 6, (.12, .13, .16), a); [ln(x - w * .44 + (w * .11 * i - f * t * 210) % (w * .88), y - w * .095, x - w * .42 + (w * .11 * i - f * t * 210) % (w * .88), y - w * .095, (.50, .54, .62), a, 7) for i in range(8)]; ln(x + f * w * .42, y - w * .08, x + f * w * .50, y - w * .70, (.52, .56, .64), a, w * .035); ln(x + f * w * .50, y - w * .70, x + f * w * .28, y - w * .60, (.52, .56, .64), a, w * .03); frect(x + f * w * .50 - w * .07, y - w * .80, w * .14, w * .14, 8, (.20, .22, .28), a); frect(x + f * w * .50 - w * .05, y - w * .78, w * .10, w * .06, 3, ACC, a)
def lightbulb(x, y, r, a=1.0, t=0.0, on=1.0):
    """idea bulb, glass centre at (x, y)."""
    if a <= .01: return
    if on > 0: stage_glow(x, y, r * 1.9, GOLD, .45 * a * on)
    if P.glow: return
    circle(x, y, r, mixcol((.40, .42, .46), (1, .86, .38), on), a); path(P.c, [(x - r * .52, y + r * .78), (x - r * .36, y + r * 1.16), (x + r * .36, y + r * 1.16), (x + r * .52, y + r * .78)], mixcol((.40, .42, .46), (1, .86, .38), on), a); path(P.c, [(x - r * .3, y + r * .9), (x - r * .28, y + r * .1), (x, y + r * .4), (x + r * .28, y + r * .1), (x + r * .3, y + r * .9)], (.62, .40, .12), a, r * .10); frect(x - r * .38, y + r * 1.10, r * .76, r * .40, r * .10, (.66, .68, .74), a); [ln(x - r * .38, y + r * (1.22 + .13 * j), x + r * .38, y + r * (1.22 + .13 * j), (.42, .44, .50), a, r * .05) for j in range(2)]
def brick(x, y, w, a=1.0, rot=0.0):
    if a <= .01 or P.glow: return
    c = P.c; c.save(); c.translate(x, y - w * .25); c.rotate(rot); frect(-w / 2, -w * .25, w, w * .5, 6, (.74, .34, .24), a); [circle(w * k, 0, w * .085, (.46, .19, .14), a) for k in (-.28, 0, .28)]; ln(-w * .46, -w * .21, w * .46, -w * .21, (.88, .50, .38), a, 6); c.restore()
