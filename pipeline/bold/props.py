"""Objects you can name at a glance. In a scenes file: from props import *   (after bkit and people)
Every one takes (x, y, w): x = middle, y = the ground or shelf it stands on, w = width in pixels; a = opacity. See them all: python3 people_demo.py /tmp/demo.png
Draw a new object here, not inside a scenes file, and add it to people_demo.py. If a stranger can't name it with the captions off, redraw it.
shoe, shoes, wallet, van, car2, groceries, plates, sink, tin, receipt, photo, table, meal, tv, sofa, remote, cal_page, cal_stack, key, pencil, mug, tshirt, note, gift, phone_call, building, train"""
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
