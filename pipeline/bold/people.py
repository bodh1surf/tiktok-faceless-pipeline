"""Posed people + real places for the bold look. In a scenes file: from people import *   (after from bkit import *)
person(x, FLOOR, 420, 'walk', kind='you')          one pose (feet or seat on y)
person(x, FLOOR, 420, 'stand', to='cheer', u=seg(t, t0, t0 + .4))   blend two poses on a word = show the verb
Poses: """
from bkit import *
import bkit

# angles in degrees from straight down, + = towards the facing side: (torso lean, head nod, R upper arm, R forearm, L upper arm, L forearm, R thigh, R shin, L thigh, L shin)
POSES = {
 'stand':  (2, 0, 10, 14, -10, -4, 5, 3, -5, -3),
 'walk':   (6, 4, 34, 60, -30, -8, 28, 6, -24, -40),
 'run':    (18, 6, 60, 140, -50, 30, 62, -10, -30, -85),
 'sit':    (4, 6, 26, 70, 18, 60, 88, 2, 84, -4),
 'slump':  (24, 34, 14, 22, 8, 14, 6, -2, -4, -8),
 'cheer':  (-3, -8, 132, 160, -132, -160, 12, 4, -12, -4),
 'point':  (2, 0, 88, 90, -12, 10, 8, 2, -8, -4),
 'phone':  (6, 24, 30, 140, -8, 4, 5, 2, -5, -3),
 'think':  (4, 10, 22, 158, 20, 80, 5, 2, -5, -3),
 'carry':  (-6, 0, 62, 88, 56, 84, 14, 0, -12, -10),
 'push':   (26, 4, 82, 88, 76, 84, 34, -4, -34, -44),
 'refuse': (-8, -4, 84, 170, 70, 160, 8, 2, -8, -4),
 'kneel':  (10, 8, 40, 60, 20, 40, 88, 0, 6, -88),
 'huddle': (30, 30, 42, 74, 30, 70, 122, -8, 116, -14),
 'write':  (16, 26, 40, 82, 20, 66, 88, 2, 84, -4),
 'fly':    (58, -14, -30, -34, -40, -44, -26, -30, -34, -38),
 'tuck':   (62, -34, -34, -40, -44, -50, 74, -30, 66, -36),
 'dive':   (70, 6, 150, 160, 140, 150, 40, -10, 26, -20),
 'talk':   (3, 0, 48, 100, -8, 10, 6, 3, -6, -3),
}
__doc__ += ', '.join(POSES) + ". 'lie' = asleep on (x, y).  Places: bedroom, shop, classroom, office, street, kitchen, livingroom, diner."
SEG = dict(torso=.30, ua=.155, fa=.15, th=.225, sh=.225, head=.105)   # lengths as a share of height
SKIN = {'you': (CYAN_C, CYAN_E), 'white': ((.95, .95, .92), (.95, .95, .92)), 'grey': ((.52, .53, .55), (.52, .53, .55)), 'dim': ((.30, .31, .33), (.30, .31, .33)), 'gold': (GOLD, GOLD), 'red': (RED, RED)}

# clothes + hair, so two people in one story are never mistaken for each other. (top, trousers, hair, hair style)
LOOKS = {
 'mom':    ((.86, .38, .36), (.33, .30, .42), (.36, .20, .12), 'bun'),
 'dad':    ((.27, .45, .66), (.36, .33, .29), (.22, .16, .12), 'short'),
 'gran':   ((.62, .50, .74), (.42, .38, .46), (.80, .80, .82), 'bun'),
 'grandad':((.48, .52, .36), (.36, .33, .29), (.80, .80, .82), 'sides'),
 'friend': ((.24, .62, .42), (.28, .32, .42), (.88, .62, .20), 'cap'),
 'woman':  ((.90, .62, .22), (.30, .34, .46), (.16, .12, .12), 'long'),
 'man':    ((.72, .46, .26), (.28, .32, .42), (.40, .26, .14), 'short'),
 'boss':   ((.20, .24, .34), (.20, .24, .34), (.24, .20, .18), 'suit'),
 'chef':   ((.93, .93, .90), (.28, .32, .42), (.42, .27, .16), 'toque'),
 'cook':   ((.30, .50, .74), (.36, .33, .44), (.42, .27, .16), 'long'),
 'waitress':((.36, .68, .66), (.30, .34, .46), (.62, .26, .14), 'bun'),
 'student':((.34, .42, .70), (.40, .36, .32), (.20, .15, .12), 'short'),
 'student2':((.70, .30, .34), (.28, .32, .42), (.62, .44, .22), 'short'),
 'poor':   ((.36, .35, .30), (.30, .28, .25), (.34, .30, .26), 'short'),
 'nurse':  ((.38, .62, .80), (.38, .62, .80), (.20, .14, .12), 'bun'),
 'worker': ((.93, .55, .18), (.26, .32, .44), (.95, .80, .20), 'hat'),
 'driver': ((.48, .52, .36), (.30, .28, .26), (.20, .26, .20), 'cap'),
 'captain':((.14, .19, .34), (.14, .19, .34), (.12, .15, .26), 'cap'),
 'janitor':((.33, .47, .55), (.33, .47, .55), (.72, .72, .74), 'sides'),
 'grad':   ((.17, .27, .50), (.17, .27, .50), (.10, .15, .30), 'grad'),
 'cleaner':((.33, .47, .55), (.33, .47, .55), (.40, .26, .14), 'short'),
 'ranger': ((.62, .56, .36), (.34, .38, .26), (.50, .38, .22), 'hat'),
 'pilot':  ((.24, .44, .78), (.24, .44, .78), (.72, .48, .22), 'bun'),
 'granny': ((.24, .44, .78), (.24, .44, .78), (.86, .86, .88), 'bun'),
 'oseolakid': ((.95, .76, .22), (.30, .46, .62), (.10, .07, .06), 'short', (.42, .28, .20)),
 'oseola': ((.24, .44, .78), (.24, .44, .78), (.86, .86, .88), 'bun', (.42, .28, .20)),
 'engineer':((.90, .92, .95), (.26, .30, .42), (.10, .09, .10), 'short'),
 'major':  ((.44, .40, .52), (.28, .26, .32), (.74, .74, .76), 'sides'),
 'soldier':((.44, .50, .30), (.36, .40, .26), (.34, .38, .22), 'cap'),
 'police': ((.20, .32, .56), (.16, .22, .38), (.12, .18, .34), 'cap'),
 'skier':  ((.92, .44, .20), (.22, .34, .60), (.90, .80, .24), 'helmet'),
 'swim':   ((.95, .95, .93), (.16, .28, .56), (.88, .26, .26), 'swimcap'),
 'swim2':  ((.95, .95, .93), (.44, .18, .24), (.92, .78, .24), 'swimcap'),
 'officer':((.16, .22, .42), (.12, .15, .26), (.14, .19, .36), 'peak'),
 'guard':  ((.24, .30, .46), (.15, .17, .26), (.13, .13, .16), 'spike'),
 'dealer': ((.52, .40, .28), (.30, .26, .24), (.30, .22, .16), 'bowler'),
 'conman': ((.30, .26, .34), (.24, .22, .28), (.18, .16, .20), 'fedora'),
 'sailor': ((.94, .74, .24), (.22, .30, .46), (.62, .40, .18), 'long'),
 'annie':  ((.36, .24, .40), (.26, .18, .30), (.60, .58, .58), 'bonnet'),
 'hiker':  ((.62, .30, .34), (.32, .36, .48), (.88, .88, .90), 'bun'),
 'princess':((.30, .52, .58), (.66, .44, .22), (.76, .24, .32), 'turban'),
 'lincoln':((.25, .27, .36), (.20, .21, .29), (.17, .17, .22), 'stovepipe'),
 'lincolnb':((.25, .27, .36), (.20, .21, .29), (.17, .17, .22), 'stovepipe beard'),
 'fauja':  ((.24, .27, .40), (.24, .27, .40), (.92, .52, .16), 'pagri', (.80, .60, .44)),
 'faujarun':((.96, .82, .22), (.18, .24, .40), (.92, .52, .16), 'pagri', (.80, .60, .44)),
 'villageboy':((.90, .88, .80), (.62, .56, .44), (.14, .11, .10), 'short', (.80, .60, .44)),
 'villager':((.44, .62, .56), (.86, .82, .72), (.14, .11, .10), 'short', (.78, .58, .42)),
 'nun':    ((.17, .18, .24), (.17, .18, .24), (.17, .18, .24), 'veil'),
 'nunrun': ((.24, .56, .72), (.17, .20, .30), (.17, .18, .24), 'veil'),
 'priest': ((.14, .14, .18), (.14, .14, .18), (.60, .58, .56), 'collar'),
 'edmond': ((.90, .86, .74), (.52, .42, .30), (.10, .08, .08), 'short', (.52, .35, .25)),
 'planthand':((.72, .52, .36), (.40, .36, .30), (.10, .08, .08), 'short', (.50, .34, .25)),
 'planter':((.88, .84, .72), (.72, .66, .52), (.80, .72, .48), 'hat'),
 'james':  ((.30, .36, .44), (.22, .24, .32), (.12, .13, .18), 'beanie', (.54, .37, .27)),
 'rocker': ((.12, .11, .14), (.16, .15, .20), (.10, .09, .11), 'long'),
 'actor':  ((.86, .84, .80), (.22, .24, .34), (.36, .24, .16), 'short'),
 'doctor': ((.93, .95, .97), (.34, .42, .50), (.52, .34, .18), 'short'),
 'payeng': ((.92, .90, .84), (.40, .46, .40), (.12, .10, .10), 'short', (.60, .42, .30)),
 'forester':((.44, .48, .30), (.38, .36, .26), (.34, .38, .22), 'cap', (.64, .45, .33)),
 'galton': ((.22, .24, .32), (.22, .24, .32), (.70, .68, .64), 'sides'),
 'tunaking':((.94, .94, .92), (.22, .28, .44), (.94, .94, .92), 'toque'),
 'harry':  ((.46, .54, .44), (.36, .34, .32), (.86, .86, .86), 'sides'),
 'mestral':((.52, .46, .34), (.34, .32, .28), (.44, .34, .24), 'fedora'),
 'elsie':  ((.86, .88, .92), (.62, .66, .74), (.52, .32, .18), 'long'),
 'frances':((.94, .80, .82), (.74, .58, .62), (.72, .50, .26), 'bun'),
 'doyle':  ((.34, .30, .28), (.24, .22, .24), (.40, .34, .30), 'suit'),
 'gerety': ((.34, .50, .46), (.24, .26, .32), (.40, .22, .14), 'bun'),
 'wakamiya':((.56, .40, .66), (.30, .30, .40), (.70, .70, .74), 'bun'),
 'kingsguard':((.13, .15, .24), (.17, .20, .34), (.09, .09, .12), 'bowler'),
 'chemist':((.90, .92, .94), (.30, .30, .36), (.28, .20, .16), 'short'),
 'ernestine':((.86, .30, .44), (.18, .18, .26), (.78, .78, .80), 'bun', (.56, .39, .28)),
 'sister': ((.34, .58, .70), (.18, .18, .26), (.44, .40, .40), 'bun', (.56, .39, .28)),
 'schoolgirl':((.18, .24, .42), (.18, .24, .42), (.12, .10, .12), 'long'),
 'bedman': ((.62, .74, .84), (.62, .74, .84), (.30, .22, .16), 'short'),
 'cabbie': ((.44, .36, .30), (.26, .28, .34), (.32, .28, .28), 'cap'),
 'mp':     ((.22, .20, .26), (.26, .24, .30), (.24, .20, .18), 'stovepipe'),
 'mp2':    ((.34, .26, .22), (.24, .22, .26), (.70, .68, .66), 'sides'),
 'baza':   ((.28, .34, .44), (.24, .24, .30), (.30, .26, .24), 'stovepipe'),
 'bates':  ((.24, .34, .50), (.22, .26, .36), (.20, .26, .40), 'cap'),
 'joan':   ((.82, .30, .46), (.30, .26, .40), (.86, .70, .40), 'long'),
 'dexter': ((.44, .30, .52), (.72, .66, .54), (.34, .28, .24), 'fedora'),
 'barber': ((.92, .94, .96), (.24, .28, .38), (.12, .11, .13), 'short'),
 'barista':((.18, .40, .34), (.16, .18, .22), (.22, .16, .13), 'short'),
 'nonna':  ((.62, .30, .34), (.28, .26, .32), (.78, .78, .80), 'bun'),
 'wesley': ((.36, .52, .48), (.30, .30, .38), (.82, .82, .84), 'bun'),
 'moses':  ((.42, .46, .62), (.42, .46, .62), (.92, .92, .94), 'bun'),
 'goodyoung':((.46, .44, .30), (.40, .36, .26), (.32, .22, .15), 'short'),
 'good57': ((.30, .42, .58), (.26, .26, .32), (.62, .58, .54), 'short'),
 'good97': ((.42, .34, .52), (.28, .28, .34), (.90, .90, .92), 'sides'),
 'manjhi': ((.92, .90, .84), (.86, .82, .74), (.86, .42, .26), 'turban', (.62, .44, .32)),
 'hokhanh':((.36, .46, .34), (.30, .30, .26), (.12, .11, .12), 'short'),
 'monk':   ((.92, .52, .16), (.86, .44, .12), (.93, .92, .89), 'sides'),
 'yano':   ((.40, .52, .66), (.28, .28, .34), (.14, .13, .15), 'short'),
 'yanowife':((.80, .44, .50), (.30, .28, .36), (.14, .13, .15), 'bun'),
 'ando':   ((.90, .90, .88), (.26, .28, .36), (.18, .17, .19), 'sides'),
 'masako': ((.52, .62, .44), (.32, .30, .36), (.14, .13, .15), 'bun'),
 'guinness':((.30, .22, .18), (.20, .18, .22), (.90, .88, .84), 'long'),
 'spaniard':((.60, .20, .18), (.30, .24, .20), (.62, .66, .72), 'bowler'),
 'fan':    ((.95, .80, .30), (.36, .34, .32), (.34, .22, .15), 'short'),
 'marysmith':((.40, .34, .42), (.30, .26, .30), (.34, .30, .34), 'bonnet'),
 'miner':  ((.86, .44, .20), (.30, .34, .46), (.92, .92, .92), 'hat', (.80, .60, .46)),
 'foreman':((.24, .46, .40), (.30, .34, .46), (.94, .78, .20), 'hat', (.80, .60, .46)),
 'printer':((.30, .26, .30), (.24, .22, .26), (.52, .40, .28), 'long'),
 'osborne':((.36, .48, .68), (.36, .48, .68), (.74, .62, .40), 'hat'),
 'corrigan':((.46, .32, .22), (.40, .36, .30), (.36, .24, .16), 'helmet'),
 'bell':   ((.22, .22, .28), (.20, .24, .36), (.20, .22, .30), 'cap'),
 'nola':   ((.42, .56, .80), (.32, .34, .44), (.90, .90, .92), 'bun'),
 'nolayoung':((.42, .56, .80), (.32, .34, .44), (.44, .30, .18), 'bun'),
 'shah':   ((.24, .48, .62), (.26, .30, .40), (.12, .10, .10), 'short', (.72, .52, .38)),
 'neighbor':((.90, .86, .76), (.62, .56, .44), (.90, .90, .90), 'sides', (.72, .52, .38)),
 'girl':   ((.80, .42, .58), (.34, .36, .54), (.30, .18, .12), 'bun'),
 'kid':    ((.95, .76, .22), (.30, .46, .62), (.46, .28, .14), 'short'),
}
LOW = ('sit', 'write', 'kneel', 'huddle'); UPRIGHT = ('stand', 'walk', 'run')
def person(x, y, h, pose='stand', kind='white', a=1.0, face=1, to=None, u=0.0, bob=True, swing=0.0, look=None, mood=None):
    """x = hips, y = ground under the feet. face 1 right, -1 left. to/u blends into a second pose.
    look = clothes and hair (LOOKS); 'you' is always plain cyan, so leave look out for the viewer's own figure.
    walk/run cycle the limbs by themselves. Returns hand points ((rx, ry), (lx, ly)) and the head centre, to attach props."""
    if a <= 0.01: return
    t = P.t
    def ang(p):
        v = list(POSES[p])
        if p in ('walk', 'run'):
            s = math.sin(t * (7 if p == 'walk' else 12) + x * 0); k = (1 + s) / 2; w = list(v)
            for i, j in ((2, 4), (3, 5), (6, 8), (7, 9)): w[i], w[j] = lerp(v[i], v[j], k), lerp(v[j], v[i], k)
            v = w
        elif bob:
            b = math.sin(t * 3.0 + x * .01); v[0] += 2.2 * b; v[2] += 4.5 * b; v[4] -= 4 * b; v[1] += 3 * math.sin(t * 2.1 + x)
        return v
    A = ang(pose)
    if to:
        B = ang(to); q = eio(u)
        if pose in LOW and to not in UPRIGHT: B[6:] = A[6:]      # someone sitting stays seated: only the arms and back change
        A = [lerp(m, n, q) for m, n in zip(A, B)]
    def step(p, deg, L): r = math.radians(deg); return p[0] + face * math.sin(r) * L * h, p[1] + math.cos(r) * L * h
    # hips at origin first, then drop so the lowest foot touches y
    hip = (0.0, 0.0); k1 = step(hip, A[6], SEG['th']); f1 = step(k1, A[7], SEG['sh']); k2 = step(hip, A[8], SEG['th']); f2 = step(k2, A[9], SEG['sh'])
    oy = y - max(f1[1], f2[1], 0) - .028 * h
    mv = lambda p: (p[0] + x, p[1] + oy)
    r = math.radians(A[0]); neck = (face * math.sin(r) * SEG['torso'] * h, -math.cos(r) * SEG['torso'] * h)
    sh = (neck[0] * .90, neck[1] * .90); e1 = step(sh, A[2], SEG['ua']); h1 = step(e1, A[3], SEG['fa']); e2 = step(sh, A[4], SEG['ua']); h2 = step(e2, A[5], SEG['fa'])
    rn = math.radians(A[0] + A[1]); head = (neck[0] + face * math.sin(rn) * .115 * h, neck[1] - math.cos(rn) * .115 * h)
    c = P.c; None if getattr(P, 'noshadow', False) else shadow(x, y, h * .42, a)
    if P.glow and kind != 'you': return mv(h1), mv(h2), mv(head)
    col = SKIN[kind][1 if P.glow else 0]; back = tuple(v * .72 for v in col)
    def limb(pts, w, cc):
        c.new_path(); c.move_to(*mv(pts[0]))
        for p in pts[1:]: c.line_to(*mv(p))
        rgba(cc, a * (.7 if P.glow else 1)); c.set_line_width(w * h); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    lk = LOOKS[look] if look and kind != 'you' else None; dk = lambda v: tuple(q * .70 for q in v); foot = lambda f: (f[0] + face * .05 * h, f[1])
    if lk and len(lk) > 4 and not P.glow: col = lk[4]; back = tuple(v * .72 for v in col)
    limb((sh, e2, h2), .058, back); limb((hip, k2, f2, foot(f2)), .070, back)      # far side, darker
    if lk: limb((sh, e2), .066, dk(lk[0])); limb((hip, k2, f2), .074, dk(lk[1]))
    limb((hip, k1, f1, foot(f1)), .070, col)
    if lk and len(lk) > 4 and look not in ('edmond', 'planthand', 'villageboy'): limb((f2, foot(f2)), .070, (.62, .62, .60)); limb((f1, foot(f1)), .070, (.93, .93, .90))      # shoes, not bare feet
    if lk: limb((hip, k2, f2), .074, dk(lk[1])) if len(lk) > 4 else None; limb((hip, k1, f1), .074, lk[1])
    if lk and lk[3] in ('bun', 'long'):                                             # hair behind the head
        q = SEG['head'] * h; hx, hy = mv(head); c.new_path()
        if lk[3] == 'bun': c.arc(hx - face * q * .95, hy - q * .55, q * .48, 0, 7)
        else: rrect(hx - (q * 1.18 if face > 0 else -q * .02), hy - q * .5, q * 1.16, q * 2.0, q * .5)
        rgba(lk[2], a); c.fill()
    limb((hip, (neck[0], neck[1])), .135, lk[0] if lk else col)
    if lk and lk[3] == 'suit': limb(((neck[0] + face * .035 * h, neck[1] - .01 * h), (neck[0] * .45 + face * .035 * h, neck[1] * .45)), .030, RED)
    if look == 'fauja':      # three-piece suit: shirt, tie, waistcoat buttons, lapel, all to the front
        nx, ny = neck; fr = lambda q, o: (nx * q + face * o * h, ny * q); limb((fr(.98, .030), fr(.42, .036)), .058, (.95, .95, .93)); limb((fr(.80, .036), fr(.34, .040)), .024, RED); limb((fr(.36, .034), fr(.14, .030)), .060, (.36, .40, .56))
        for q in (.32, .22, .12): c.new_path(); c.arc(*mv(fr(q, .042)), .009 * h, 0, 7); rgba(GOLD, a); c.fill()
    c.new_path(); c.arc(*mv(head), SEG['head'] * h, 0, 7); rgba(col, a * (.7 if P.glow else 1)); c.fill()
    if lk:
        q = SEG['head'] * h; c.save(); c.translate(*mv(head)); c.rotate(rn * face); c.scale(face, 1); rgba(lk[2], a); c.new_path()
        if lk[3] == 'cap': c.arc(0, -q * .12, q * 1.04, math.pi, 0); c.close_path(); c.fill(); rrect(q * .55, -q * .26, q * 1.0, q * .22, q * .1); c.fill()
        elif lk[3] == 'hat': c.arc(0, -q * .12, q * 1.06, math.pi, 0); c.close_path(); c.fill(); rrect(-q * 1.25, -q * .26, q * 2.6, q * .20, q * .1); c.fill()
        elif lk[3] == 'toque': rrect(-q * .92, -q * 1.35, q * 1.84, q * 1.05, q * .12); rgba((.96, .96, .94), a); c.fill(); [(c.arc(q * xx, -q * 1.45, q * .55, 0, 7), c.fill()) for xx in (-.55, .05, .60)]
        elif lk[3] == 'grad': c.arc(0, -q * .10, q * 1.04, math.pi, 0); c.close_path(); c.fill(); c.move_to(-q * 1.5, -q * .92); c.line_to(0, -q * 1.35); c.line_to(q * 1.5, -q * .92); c.line_to(0, -q * .50); c.close_path(); rgba((.20, .30, .54), a); c.fill(); rgba(GOLD, a); c.set_line_width(q * .10); c.move_to(0, -q * .92); c.line_to(-q * 1.05, -q * .78); c.line_to(-q * (1.05 + .12 * math.sin(t * 5)), -q * .05); c.stroke()
        elif lk[3] == 'helmet': c.arc(0, -q * .05, q * 1.12, math.radians(165), math.radians(352)); c.close_path(); c.fill(); rrect(q * .06, -q * .16, q * .98, q * .46, q * .2); rgba((.90, .36, .60), a); c.fill(); rrect(q * .15, -q * .08, q * .82, q * .30, q * .13); rgba((.80, .90, .96), a); c.fill()
        elif lk[3] == 'swimcap': c.arc(0, -q * .10, q * 1.05, math.radians(172), math.radians(356)); c.close_path(); c.fill()
        elif lk[3] == 'peak': c.move_to(-q * .98, -q * .25); c.line_to(-q * 1.16, -q * .98); c.curve_to(-q * .3, -q * 1.35, q * .6, -q * 1.3, q * 1.16, -q * .92); c.line_to(q * .98, -q * .25); c.close_path(); c.fill(); rrect(-q * 1.0, -q * .50, q * 2.0, q * .28, q * .06); rgba((.80, .22, .22), a); c.fill(); rrect(q * .55, -q * .28, q * .92, q * .18, q * .09); rgba((.06, .06, .09), a); c.fill(); c.arc(q * .5, -q * .74, q * .13, 0, 7); rgba(GOLD, a); c.fill()
        elif lk[3] == 'spike': c.arc(0, -q * .16, q * 1.06, math.pi, 0); c.close_path(); c.fill(); rrect(-q * 1.2, -q * .28, q * 2.5, q * .18, q * .09); c.fill(); c.move_to(-q * .14, -q * 1.15); c.line_to(0, -q * 1.75); c.line_to(q * .14, -q * 1.15); c.close_path(); rgba(GOLD, a); c.fill(); c.arc(q * .42, -q * .66, q * .20, 0, 7); c.fill()
        elif lk[3] == 'bowler': c.arc(0, -q * .32, q * .92, math.pi, 0); c.close_path(); c.fill(); rrect(-q * 1.3, -q * .40, q * 2.6, q * .20, q * .1); c.fill()
        elif lk[3] == 'fedora': c.move_to(-q * .92, -q * .30); c.line_to(-q * .74, -q * 1.12); c.curve_to(-q * .3, -q * 1.30, 0, -q * .98, q * .3, -q * 1.22); c.line_to(q * .72, -q * 1.10); c.line_to(q * .95, -q * .30); c.close_path(); c.fill(); rrect(-q * 1.45, -q * .40, q * 2.95, q * .18, q * .09); c.fill(); rrect(-q * .90, -q * .60, q * 1.82, q * .20, 0); rgba((.72, .24, .24), a); c.fill()
        elif lk[3][:9] == 'stovepipe':
            rrect(-q * .80, -q * 2.05, q * 1.60, q * 1.65, q * .06); c.fill(); rrect(-q * 1.32, -q * .52, q * 2.64, q * .20, q * .1); c.fill(); rrect(-q * .80, -q * .78, q * 1.60, q * .22, 0); rgba((.34, .34, .40), a); c.fill(); c.arc(-q * .62, q * .02, q * .34, 0, 7); rgba((.20, .15, .12), a); c.fill()
            if 'beard' in lk[3]: c.new_path(); c.move_to(q * 1.0, q * .42); c.curve_to(q * 1.15, q * 1.0, q * .85, q * 1.62, q * .50, q * 1.66); c.curve_to(-q * .15, q * 1.55, -q * .95, q * .95, -q * .98, 0); c.curve_to(-q * .60, -q * .12, -q * .28, q * .02, -q * .02, q * .44); c.curve_to(q * .12, q * .82, q * .80, q * .84, q * 1.0, q * .42); c.close_path(); rgba((.20, .15, .12), a); c.fill()
        elif lk[3] == 'pagri':
            c.save(); c.new_path(); c.move_to(q * 1.0, q * .42); c.curve_to(q * 1.2, q * 1.2, q * .8, q * 1.95, q * .42, q * 2.0); c.curve_to(-q * .1, q * 1.8, -q * .7, q * 1.0, -q * .78, q * .05); c.curve_to(-q * .5, 0, -q * .2, q * .2, q * .05, q * .44); c.curve_to(q * .2, q * .84, q * .84, q * .84, q * 1.0, q * .42); c.close_path(); rgba((.94, .94, .92), a); c.fill(); c.restore(); rgba(lk[2], a)
            c.new_path(); c.arc(0, -q * .34, q * 1.12, math.radians(165), math.radians(372)); c.curve_to(q * .6, -q * .46, q * .1, -q * .62, -q * .1, -q * .30); c.curve_to(-q * .4, -q * .10, -q * .8, -q * .06, -q * 1.08, -q * .06); c.close_path(); c.fill(); rgba(tuple(v * .74 for v in lk[2]), a); c.set_line_width(q * .09); [(c.new_path(), c.move_to(-q * (1.02 - .12 * i), -q * (.22 + .26 * i)), c.curve_to(-q * .4, -q * (.42 + .26 * i), q * .1, -q * (.80 + .20 * i), q * .45, -q * (1.10 + .10 * i)), c.stroke()) for i in range(3)]
        elif lk[3] == 'veil':
            c.new_path(); c.arc(0, -q * .06, q * 1.12, math.radians(128), math.radians(318)); c.curve_to(q * .30, -q * .42, -q * .10, -q * .30, -q * .18, q * .30); c.curve_to(-q * .22, q * .8, -q * .5, q * 1.5, -q * .9, q * 2.0); c.line_to(-q * 1.75, q * 1.7); c.close_path(); c.fill(); rgba((.95, .95, .95), a); c.set_line_width(q * .24); c.new_path(); c.arc(0, -q * .02, q * .98, math.radians(196), math.radians(312)); c.stroke()
        elif lk[3] == 'collar': c.arc(-q * .1, 0, q * 1.02, math.radians(150), math.radians(322)); c.curve_to(q * .30, -q * .30, -q * .30, -q * .25, -q * .91, q * .52); c.close_path(); c.fill(); rrect(-q * .55, q * .98, q * 1.0, q * .24, q * .06); rgba((.97, .97, .97), a); c.fill()
        elif lk[3] == 'beanie': c.arc(0, -q * .10, q * 1.07, math.pi, 0); c.close_path(); c.fill(); rrect(-q * 1.10, -q * .34, q * 2.20, q * .32, q * .14); rgba(tuple(v * 1.7 for v in lk[2]), a); c.fill()
        elif lk[3] == 'turban': c.arc(0, -q * .22, q * 1.10, math.radians(172), math.radians(368)); c.close_path(); c.fill(); c.set_line_width(q * .10); rgba((.92, .74, .34), a); [(c.new_path(), c.arc(q * .1, q * (.45 - .32 * i), q * 1.15, math.radians(225), math.radians(315)), c.stroke()) for i in range(3)]; c.new_path(); c.arc(q * .55, -q * .55, q * .17, 0, 7); c.fill(); c.move_to(q * .45, -q * .65); c.curve_to(q * .30, -q * 1.5, -q * .1, -q * 1.9, -q * .5, -q * 1.9); c.curve_to(q * .1, -q * 1.6, q * .45, -q * 1.2, q * .62, -q * .65); c.close_path(); rgba((.94, .94, .90), a); c.fill()
        elif lk[3] == 'bonnet': c.arc(0, 0, q * 1.05, math.radians(150), math.radians(322)); c.curve_to(q * .30, -q * .30, -q * .30, -q * .25, -q * .91, q * .52); c.close_path(); c.fill(); rrect(-q * 1.15, -q * .92, q * 2.3, q * .20, q * .1); rgba((.20, .15, .24), a); c.fill(); rrect(-q * .66, -q * 1.45, q * 1.32, q * .60, q * .16); c.fill(); c.arc(-q * .35, -q * 1.0, q * .20, 0, 7); rgba((.82, .34, .44), a); c.fill()
        elif lk[3] == 'sides': c.arc(-q * .82, q * .02, q * .36, 0, 7); c.fill()
        else: c.arc(0, 0, q * 1.05, math.radians(150), math.radians(322)); c.curve_to(q * .30, -q * .30, -q * .30, -q * .25, -q * .91, q * .52); c.close_path(); c.fill()
        m = mood if mood is not None else 1 if (to or pose) in ('cheer', 'talk') else -1 if (to or pose) in ('slump', 'think') else 0; sq = .12 if (t + x * .013) % 3.1 < .12 else 1      # eyes (they blink) and a mouth that fits the pose
        for ex in (.34, .72): c.save(); c.translate(q * ex, q * .10); c.scale(1, sq); c.new_path(); c.arc(0, 0, q * .085, 0, 7); rgba((.12, .11, .13), a); c.fill(); c.restore()
        rgba((.12, .11, .13), a)
        c.new_path(); c.set_line_width(q * .075); c.set_line_cap(cairo.LINE_CAP_ROUND)
        if m > 0: c.arc(q * .54, q * .38, q * .20, .25, math.pi - .25)
        elif m < 0: c.arc(q * .54, q * .66, q * .20, math.pi + .45, -.45)
        else: c.move_to(q * .42, q * .48); c.line_to(q * .68, q * .48)
        c.stroke(); c.restore()
    limb((sh, e1, h1), .058, tuple(min(1, v * 1.0) for v in col) if kind == 'you' else tuple(min(1, v * 1.08) for v in col))
    if lk: limb((sh, e1), .066, lk[0])
    if P.log is not None:
        hx, hy = mv(head); q = SEG['head'] * h; P.log.append(('pawn', kind, bkit._dev(hx - q, hy - q, hx + q, hy + q), a, h))
    return mv(h1), mv(h2), mv(head)

def lie(x, y, h, kind='you', a=1.0, zzz=True):
    """asleep on a surface at y, head to the left."""
    c = P.c; b = 1 + .03 * math.sin(P.t * 2)
    if a <= .01 or (P.glow and kind != 'you'): return
    col = SKIN[kind][1 if P.glow else 0]; rgba(col, a * (.7 if P.glow else 1))
    c.new_path(); c.arc(x - .36 * h, y - .11 * h, .105 * h, 0, 7); c.fill()
    rrect(x - .24 * h, y - .19 * h * b, .74 * h, .17 * h * b, .08 * h); c.fill()
    if zzz and not P.glow:
        for i in range(3):
            q = (P.t * .5 + i / 3) % 1; text('Z', x - .22 * h + 90 * q, y - .30 * h - 150 * q, 40 + 34 * q, WHITE, a * math.sin(q * math.pi), outline=5)

# ---- places: dark, low-contrast sets that fill the frame behind the action ----
WALL, EDGE = (.075, .09, .115), (.23, .27, .33)
def _wall(col=WALL, a=1.0):
    y0 = TOP - 40
    if P.glow: return
    c = P.c                                        # a pool of light in the middle of the room, falling off to the corners
    for yy, hh, k in ((y0, FLOOR - y0, 1.0), (FLOOR, H - FLOOR + 40, .72)):
        g = cairo.RadialGradient(CX, FLOOR - 220, 60, CX, FLOOR - 220, max(W * .62, 700)); g.add_color_stop_rgba(0, *[min(1, v * 2.3 * k) for v in col], a); g.add_color_stop_rgba(.55, *[v * 1.25 * k for v in col], a); g.add_color_stop_rgba(1, *[v * .55 * k for v in col], a)
        c.set_source(g); c.rectangle(-60, yy, W + 120, hh); c.fill()
    ln(-40, FLOOR, W + 40, FLOOR, EDGE, a, 6)
def _panel(x, y, w, h, fill, a=1.0, r=10, edge=EDGE, lw=6): box(x, y, w, h, edge, a, lw, fill, r)

@place
def bedroom(a=1.0, bed_x=None, night=True):
    _wall((.06, .075, .12) if night else (.12, .115, .10), a); wx = W * .80
    _panel(wx, TOP + 110, 230, 230, (.03, .05, .11) if night else (.42, .55, .62), a); ln(wx, TOP, wx, TOP + 220, EDGE, a, 6); circle(wx + 50, TOP + 70, 28, (.92, .92, .82) if night else GOLD, a)
    bx = W * .42 if bed_x is None else bed_x; bw = min(760, W * .72)
    _panel(bx - bw / 2 + 12, FLOOR - 150, 34, 300, (.24, .17, .11), a); _panel(bx, FLOOR - 70, bw, 110, (.18, .24, .38), a, 26); _panel(bx - bw * .36, FLOOR - 140, 170, 56, (.75, .77, .80), a, 24)
    return bx, FLOOR - 125        # lie() here
@place
def shop(name='SHOP', a=1.0, x=None):
    _wall(a=a); x = W * .64 if x is None else x; w = min(760, W * .78); h = FLOOR - TOP - 20
    _panel(x, FLOOR - h / 2, w, h, (.11, .13, .16), a, 6); _panel(x - w * .20, FLOOR - h * .32, w * .46, h * .46, (.62, .48, .24), a, 6, EDGE); lampglow(x - w * .2, FLOOR - h * .4, w * .42, a)
    for i, c in enumerate(((.80, .30, .26), (.24, .52, .50), (.93, .72, .30), (.36, .42, .66), (.80, .30, .26))): bx = x - w * .365 + w * .083 * i; bh = h * (.13 + .05 * (i % 2)); frect(bx - w * .028, FLOOR - h * .12 - bh, w * .056, bh, 6, c, a); frect(bx - w * .013, FLOOR - h * .12 - bh - h * .03, w * .026, h * .035, 3, (.92, .90, .84), a)
    frect(x - w * .42, FLOOR - h * .12, w * .44, h * .03, 3, (.36, .23, .14), a); _panel(x + w * .29, FLOOR - h * .30, w * .24, h * .60, (.05, .06, .07), a, 6)
    n = 8
    for i in range(n):
        q = x - w / 2 + w * i / n; poly([(q, FLOOR - h * .74), (q + w / n, FLOOR - h * .74), (q + w / n, FLOOR - h * .60), (q, FLOOR - h * .60)], EDGE, a, 0, (.80, .20, .18) if i % 2 else (.90, .89, .85))
    text(name, x, FLOOR - h * .87, fit(name, w * .9, h * .20), WHITE, a)
    lampglow(x, FLOOR - h * .87, w * .5, a * .6)
    return x + w * .29            # door x
@place
def classroom(board='', a=1.0):
    _wall((.10, .11, .12), a); bw = min(900, W * .8); cy = TOP + 120
    _panel(CX, cy, bw, 250, (.07, .19, .14), a, 6, (.45, .33, .20), 14)
    if board: text(board, CX, cy, fit(board, bw - 80, 120), (.90, .94, .90), a)
    return FLOOR
@noglow
def desk(x, y=None, w=330, a=1.0, laptop=False):
    y = FLOOR if y is None else y; ln(x - w * .42, y - 130, x - w * .42, y, (.42, .31, .20), a, 16); ln(x + w * .42, y - 130, x + w * .42, y, (.42, .31, .20), a, 16); frect(x - w / 2, y - 152, w, 26, 8, (.62, .45, .28), a)
    if laptop: poly([(x - 80, y - 152), (x - 60, y - 270), (x + 90, y - 270), (x + 80, y - 152)], (.75, .78, .82), a, 6, (.16, .30, .38))
@noglow
def chair(x, y=None, a=1.0, face=1):
    y = FLOOR if y is None else y
    for d in (-45, 45): ln(x + d, y - 105, x + d, y, EDGE, a, 14)
    frect(x - 62, y - 118, 124, 22, 8, (.34, .39, .47), a); ln(x - face * 58, y - 110, x - face * 72, y - 290, (.34, .39, .47), a, 20)
@place
def office(a=1.0):
    _wall((.085, .10, .125), a); n = 5 if not VERT else 3
    for i in range(n): _panel(W * (i + .5) / n, TOP + 95, W / n - 50, 210, (.09, .13, .20), a, 4)
    for i in range(18):
        r = random.Random(i); circle(r.uniform(40, W - 40), TOP + r.uniform(15, 180), 5, GOLD, a * .55)
@place
def street(a=1.0):
    y0 = TOP - 40; frect(-40, y0, W + 80, FLOOR - y0, 0, (.045, .055, .085), a); r = random.Random(4); x = -60
    while x < W + 60:
        w = r.uniform(150, 270); h = r.uniform(.45, .98) * (FLOOR - TOP); frect(x, FLOOR - h, w - 10, h, 0, (.09, .105, .135), a)
        for i in range(int((w - 50) // 46)):
            for j in range(int((h - 60) // 62)):
                if r.random() < .38: frect(x + 26 + i * 46, FLOOR - h + 30 + j * 62, 22, 30, 2, GOLD, a * r.uniform(.25, .7))
        x += w
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.055, .06, .07), a); ln(-40, FLOOR, W + 40, FLOOR, EDGE, a, 8)
    for i in range(9): frect(((i * 260 - P.t * 0) % (W + 260)) - 130, FLOOR + (H - FLOOR) * .55, 130, 14, 4, (.45, .43, .33), a)
@place
def farm(a=1.0, night=0.0):
    """open fields, a farmhouse and a fence, sunset or night."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgba(0, .05, .06, .12, a); g.add_color_stop_rgba(1, lerp(.42, .10, night), lerp(.22, .11, night), lerp(.14, .20, night), a); c.set_source(g); c.rectangle(-60, y0, W + 120, FLOOR - y0); c.fill()
    lampglow(W * .72, FLOOR - 130, 420, a * (1 - night)); circle(W * .72, FLOOR - 130, 62, (.98, .72, .36), a * (1 - .9 * night))
    for x, q, col in ((W * .25, 620, (.16, .20, .14)), (W * .85, 760, (.13, .17, .12))): c.new_path(); c.save(); c.translate(x, FLOOR + 40); c.scale(q, 170); c.arc(0, 0, 1, math.pi, 0); c.restore(); rgba(col, a); c.fill()
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.15, .13, .08), a); [ln(CX + (i - 4) * 60, FLOOR, CX + (i - 4) * 330, H + 40, (.21, .17, .10), a, 10) for i in range(9)]
    for i in range(12): x = i * 175 - 20; ln(x, FLOOR - 78, x, FLOOR, (.34, .27, .19), a, 13)
    for yy in (62, 30): ln(-40, FLOOR - yy, W + 40, FLOOR - yy, (.34, .27, .19), a, 9)
    return FLOOR
@place
def campus(a=1.0, dx=None):
    """old university front: brick wall, tall arched windows with bars, a wooden double door under a stone arch at dx, lanterns, ivy. Returns the doorway middle."""
    _wall((.20, .115, .095), a); dx = W * .68 if dx is None else dx; n = 7 if not VERT else 4; y0 = TOP - 40
    if P.glow: return dx
    for j in range(11):
        yy = y0 + 20 + j * 42; ln(-40, yy, W + 40, yy, (.15, .085, .07), a, 4)
        for i in range(17): xx = i * 124 + (62 if j % 2 else 0) - 40; ln(xx, yy, xx, yy + 42, (.15, .085, .07), a, 4)
    def arch(x, w, h, col, base):
        c = P.c; c.new_path(); c.move_to(x - w / 2, base); c.line_to(x - w / 2, base - h + w / 2); c.arc(x, base - h + w / 2, w / 2, math.pi, 0); c.line_to(x + w / 2, base); c.close_path(); rgba(col, a); c.fill()
    for i in range(n):
        x = W * (i + .5) / n; on = i % 3 == 0
        if abs(x - dx) < 230: continue
        arch(x, 156, 300, (.55, .49, .40), FLOOR - 120); arch(x, 126, 280, (.96, .78, .42) if on else (.12, .16, .22), FLOOR - 126); ln(x, FLOOR - 126, x, FLOOR - 404, (.55, .49, .40), a, 8); [ln(x - 62, FLOOR - 126 - q, x + 62, FLOOR - 126 - q, (.55, .49, .40), a, 7) for q in (75, 150, 215)]; frect(x - 92, FLOOR - 124, 184, 16, 3, (.62, .56, .46), a)
    arch(dx, 330, 440, (.58, .52, .43), FLOOR); arch(dx, 262, 400, (.40, .25, .14), FLOOR); ln(dx, FLOOR, dx, FLOOR - 398, (.22, .13, .07), a, 8); [frect(dx + q - 40, FLOOR - 250, 80, 110, 6, (.32, .19, .10), a) for q in (-64, 64)]; [frect(dx + q - 40, FLOOR - 115, 80, 90, 6, (.32, .19, .10), a) for q in (-64, 64)]; [circle(dx + q, FLOOR - 128, 9, GOLD, a) for q in (-14, 14)]
    for q in (-215, 215): lampglow(dx + q, FLOOR - 330, 210, a * .8); frect(dx + q - 14, FLOOR - 350, 28, 42, 4, (1.0, .84, .50), a)
    frect(dx - 215, FLOOR - 14, 430, 26, 4, (.55, .49, .40), a); return dx
@place
def hall(a=1.0, seats=True):
    """stage with a curtain, for talks, prizes and shows."""
    _wall((.13, .055, .06), a)
    for i in range(16 if not VERT else 9): frect(i * 122 - 20, TOP - 40, 74, FLOOR - TOP + 40, 26, (.36, .09, .10), a)
    lampglow(CX, TOP + 60, 620, a); frect(-40, FLOOR, W + 80, 26, 0, (.40, .27, .16), a)
    return FLOOR
@place
def hospital(a=1.0):
    _wall((.10, .135, .145), a)
    for i in range(3 if not VERT else 2): _panel(W * (.2 + .3 * i), TOP + 95, 250, 200, (.10, .16, .24), a, 8, (.45, .55, .58))
    frect(-40, FLOOR - 150, W + 80, 12, 0, (.40, .52, .54), a); return FLOOR
@place
def park(a=1.0, night=0.0):
    farm(a, night)
    for x, k in ((W * .10, 1.0), (W * .90, 1.15)): ln(x, FLOOR - 190 * k, x, FLOOR, (.30, .20, .13), a, 34); [circle(x + q, FLOOR - yy * k, r * k, (.17, .33, .22), a) for q, yy, r in ((-70, 270, 90), (70, 280, 95), (0, 350, 105))]
    return FLOOR
@place
def kitchen(a=1.0):
    _wall((.15, .125, .10), a)
    for i in range(4 if not VERT else 2): _panel(W * .14 + i * 270, TOP + 70, 245, 160, (.27, .20, .14), a, 6, (.36, .27, .18)); ln(W * .14 + i * 270 + 90, TOP + 95, W * .14 + i * 270 + 90, TOP + 130, (.62, .56, .46), a, 7)
    lx = W * .82; ln(lx, TOP - 40, lx, TOP + 30, (.34, .30, .26), a, 7); lampglow(lx, TOP + 70, 440, a * .8); poly([(lx - 75, TOP + 80), (lx + 75, TOP + 80), (lx + 28, TOP + 25), (lx - 28, TOP + 25)], GOLD, a, 0, (.80, .30, .24))
    frect(-40, FLOOR - 170, W + 80, 26, 0, (.66, .60, .52), a); frect(-40, FLOOR - 144, W + 80, 144, 0, (.21, .16, .12), a)
    for i in range(8): ln(i * 270 + 40, FLOOR - 130, i * 270 + 40, FLOOR - 10, (.28, .21, .15), a, 6)
    return FLOOR - 170            # worktop y

def lampglow(x, y, r, a=1.0, col=(1.0, .80, .48)):
    if P.glow or a <= .01: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, .34 * a); g.add_color_stop_rgba(.4, *col, .12 * a); g.add_color_stop_rgba(1, *col, 0); P.c.set_source(g); P.c.new_path(); P.c.arc(x, y, r, 0, 7); P.c.fill()
@place
def diner(a=1.0, name='DINER', nx=None):
    """red booths, checkered floor, neon sign, two hanging lamps."""
    _wall((.19, .10, .095), a); n = 4 if not VERT else 2
    frect(-40, FLOOR - 250, W + 80, 18, 0, (.85, .80, .70), a)
    for i in range(int(W / 120) + 1): frect(i * 120 - 30, FLOOR + 6, 60, 22, 0, (.72, .68, .60), a * .5); frect(i * 120 + 30, FLOOR + 28, 60, 26, 0, (.72, .68, .60), a * .5)
    for lx in ((W * .26, W * .74) if not VERT else (W * .5,)): ln(lx, TOP - 40, lx, TOP + 10, (.4, .34, .3), a, 7); lampglow(lx, TOP + 50, 460, a); poly([(lx - 70, TOP + 60), (lx + 70, TOP + 60), (lx + 26, TOP + 5), (lx - 26, TOP + 5)], GOLD, a, 0, (.90, .30, .26))
    if name: nx = nx or CX; lampglow(nx, TOP - 70, 330, a, (1.0, .25, .22)); text(name, nx, TOP - 84, 125, (1.0, .42, .38), a)
    return FLOOR
@place
def livingroom(a=1.0, night=0.0, window=True):
    _wall((.17, .13, .105) if night < .5 else (.13, .105, .115), a)
    lx = W - 150 if not VERT else W - 110; ln(lx, FLOOR, lx, TOP + 90, (.34, .27, .20), a, 12); lampglow(lx, TOP + 90, 420, a * (.55 + .35 * night)); poly([(lx - 62, TOP + 110), (lx + 62, TOP + 110), (lx + 38, TOP + 10), (lx - 38, TOP + 10)], GOLD, a, 0, (.93, .76, .45))
    for px, pw, ph, pc in ((W * .40, 150, 110, (.26, .34, .36)), (W * .49, 90, 120, (.38, .27, .24))): _panel(px, TOP + 60, pw, ph, pc, a, 4, (.36, .28, .20), 8)
    frect(W * .18, FLOOR + 24, W * .64, 40, 20, (.25, .13, .13), a)
    if window:
        wx = 230; _panel(wx, TOP + 190, 260, 260, (.42 - .36 * night, .55 - .46 * night, .62 - .44 * night), a, 8); ln(wx, TOP + 60, wx, TOP + 320, EDGE, a, 6)
    return FLOOR

# ---- camera: wrap a scene body so it moves with a purpose. with shot(t, t0, t1, z0=1, z1=1.25, at_=(x, y)): ... ----
class shot:
    """push in on (z1 > z0), pull back from (z1 < z0) or follow (pan=(dx, dy)) a point between t0 and t1."""
    def __init__(s, t, t0, t1, z0=1.0, z1=1.25, at_=None, pan=(0, 0)):
        s.u = eio(seg(t, t0, t1)); s.z = lerp(z0, z1, s.u); s.p = at_ or (CX, FLOOR); s.pan = pan
    def __enter__(s):
        c = P.c; c.save(); c.translate(s.p[0] + s.pan[0] * s.u, s.p[1] + s.pan[1] * s.u); c.scale(s.z, s.z); c.translate(-s.p[0], -s.p[1])
    def __exit__(s, *e): P.c.restore()
@place
def lot(a=1.0, night=0.0, store=True):
    """empty car park behind a closed store: painted bays, a lamp post, evening sky."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .08, .09, .17); g.add_color_stop_rgb(1, *(lerp(p, q, night) for p, q in zip((.42, .24, .20), (.10, .11, .20)))); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    if store: frect(W * .52, FLOOR - 270, W * .40, 270, 4, (.16, .17, .21), a); frect(W * .52, FLOOR - 270, W * .40, 46, 0, (.24, .25, .30), a); [frect(W * .55 + i * W * .12, FLOOR - 190, W * .09, 190, 4, (.10, .11, .14), a) for i in range(3)]
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.10, .105, .12), a)
    for i in range(9): x = W * (i + .5) / 9; poly([(x - 6, FLOOR + 8), (x + 6, FLOOR + 8), (x + (x - CX) * .28 + 12, FLOOR + 150), (x + (x - CX) * .28 - 12, FLOOR + 150)], (.62, .62, .58), a * .8, 0, (.62, .62, .58))
    lx = W * .08; ln(lx, FLOOR, lx, TOP + 10, (.34, .36, .40), a, 12); ln(lx, TOP + 12, lx + 80, TOP + 12, (.34, .36, .40), a, 10); lampglow(lx + 80, TOP + 30, 380, a); return FLOOR
@place
def bareroom(a=1.0, dark=0.0):
    """empty test room: one swinging bulb, nothing else."""
    _wall(tuple(v * (1 - .6 * dark) for v in (.15, .16, .17)), a); q = CX + 95 * math.sin(P.t * 1.9); ln(CX, TOP - 40, q, TOP + 40, (.36, .38, .42), a, 6); lampglow(q, TOP + 60, 640, a * (1 - dark)); circle(q, TOP + 56, 20, (.98, .92, .72), a * (1 - .8 * dark)); frect(-40, FLOOR - 26, W + 80, 26, 0, (.20, .21, .23), a); return FLOOR
@place
def lake(a=1.0, day=.5, dock=.56, mist=.5):
    """quiet lake at dawn with a wooden dock on the left; people stand or sit on it at FLOOR, the water is beyond x = W * dock. day 0 night, 1 sunrise."""
    y0 = TOP - 40; hy = FLOOR - 95; c = P.c
    if P.glow: return W * dock
    g = cairo.LinearGradient(0, y0, 0, hy); g.add_color_stop_rgb(0, .07, .09, .18); g.add_color_stop_rgb(1, *(lerp(p, q, day) for p, q in zip((.14, .16, .28), (.92, .55, .36)))); c.rectangle(-40, y0, W + 80, hy - y0); c.set_source(g); c.fill()
    sx, sy = W * .80, hy - 40 - 60 * day; lampglow(sx, sy, 420, a * day, (1.0, .76, .46)); circle(sx, sy, 62, (.99, .82, .50), a * min(1, day * 1.6))
    for x, w, h, col in ((W * .10, 760, 150, (.13, .17, .23)), (W * .55, 900, 105, (.11, .15, .20)), (W * .98, 640, 165, (.13, .17, .23))): poly([(x - w / 2, hy), (x - w * .22, hy - h * .8), (x, hy - h), (x + w * .24, hy - h * .7), (x + w / 2, hy)], col, a, 0, col)
    g = cairo.LinearGradient(0, hy, 0, H); g.add_color_stop_rgb(0, *(lerp(p, q, day) for p, q in zip((.10, .15, .26), (.46, .38, .42)))); g.add_color_stop_rgb(.45, .09, .15, .24); g.add_color_stop_rgb(1, .03, .05, .09); c.rectangle(-40, hy, W + 80, H - hy + 40); c.set_source(g); c.fill()
    for i in range(16): r = random.Random(i); yy = hy + 14 + r.random() ** 1.5 * 260; x = r.random() * W + 40 * math.sin(P.t * .9 + i); ln(x - 60, yy, x + 60, yy, (.72, .66, .66), a * .5 * (.6 + .4 * math.sin(P.t * 2.4 + i * 2)), 6)
    for i in range(3): x = (i * W * .42 + P.t * 26) % (W * 1.3) - W * .15; g = cairo.RadialGradient(x, 0, 0, x, 0, 330); g.add_color_stop_rgba(0, .8, .82, .88, .16 * mist); g.add_color_stop_rgba(1, .8, .82, .88, 0); c.save(); c.translate(0, hy - 8); c.scale(1, .16); c.set_source(g); c.arc(x, 0, 330, 0, 7); c.fill(); c.restore()
    for i in range(3): bx = (i * 260 + P.t * 70) % (W + 300) - 150; by = TOP + 30 + 46 * i + 12 * math.sin(P.t * 2 + i); q = 15 * math.sin(P.t * 9 + i * 2); [ln(bx, by, bx + s * 28, by - 9 - q, (.10, .11, .16), a, 7) for s in (-1, 1)]
    dx = W * dock
    for x in (dx * .25, dx * .62, dx - 40): ln(x, FLOOR + 20, x, FLOOR + 190, (.24, .17, .12), a, 26)
    frect(-40, FLOOR, dx + 40, 30, 4, (.50, .36, .24), a); [ln(x * 74, FLOOR + 2, x * 74, FLOOR + 28, (.32, .22, .15), a, 4) for x in range(1, int(dx / 74) + 1)]; return dx
@place
def daycare(a=1.0, dx=None, name='DAY CARE'):
    """bright front of a day care with a coloured door at dx."""
    _wall((.20, .17, .13), a); dx = W * .70 if dx is None else dx; w = 250; h = 430
    for i in range(int(W / 150) + 1): circle(i * 150 + 30, TOP + 4, 46, ((.85, .34, .30), (.93, .72, .30), (.30, .62, .50), (.32, .52, .78))[i % 4], a)
    frect(-40, TOP - 46, W + 80, 50, 0, (.30, .24, .18), a); _panel(dx, FLOOR - h / 2, w, h, (.30, .52, .72), a, 12, (.90, .84, .70), 14); _panel(dx, FLOOR - h * .68, w * .56, h * .30, (.98, .86, .54), a, 10, (.90, .84, .70), 8); circle(dx + w * .34, FLOOR - h * .42, 13, GOLD, a); lampglow(dx, FLOOR - h * .7, 330, a)
    if name: text(name, dx, FLOOR - h - 42, fit(name, 380, 84), (.98, .92, .78), a, outline=8)
    return dx
@place
def canteen(a=1.0):
    """school lunch hall: big windows and a menu board."""
    _wall((.17, .165, .13), a)
    for i in range(3 if not VERT else 2): x = W * (.18 + .32 * i); _panel(x, TOP + 105, 330, 210, (.40, .52, .58), a, 6, (.60, .54, .42), 12); ln(x, TOP + 5, x, TOP + 205, (.60, .54, .42), a, 8); lampglow(x, TOP + 110, 330, a * .5, (.85, .92, 1.0))
    frect(-40, FLOOR - 96, W + 80, 14, 0, (.44, .36, .24), a); return FLOOR
@place
def hallway(a=1.0):
    """empty school corridor: tiled wall, ceiling lights, shiny floor. Put lockers() on it."""
    _wall((.14, .155, .15), a)
    for i in range(3 if not VERT else 2): x = W * (.2 + .3 * i); frect(x - 130, TOP - 34, 260, 20, 6, (.92, .95, .90), a); lampglow(x, TOP - 10, 340, a * .7, (.92, 1.0, .94))
    for i in range(9): x = W * (i + .5) / 9; ln(x, FLOOR + 6, x + (x - CX) * .3, FLOOR + 150, (.17, .19, .19), a, 5)
    return FLOOR
@place
def airport(a=1.0, plane=True):
    """departure gate: tall windows with a parked plane outside."""
    _wall((.10, .12, .16), a)
    for i in range(5 if not VERT else 3): x = W * (i + .5) / (5 if not VERT else 3); _panel(x, TOP + 140, W / (5 if not VERT else 3) - 24, 330, (.16, .24, .38), a, 4, (.44, .48, .54), 10)
    if plane: y = TOP + 215; x = W * .42; frect(x - 330, y - 44, 640, 82, 41, (.82, .85, .88), a); poly([(x - 320, y - 30), (x - 250, y - 30), (x - 300, y - 130), (x - 345, y - 130)], (.80, .30, .28), a, 0, (.80, .30, .28)); poly([(x - 60, y + 10), (x + 70, y + 10), (x - 120, y + 84)], (.62, .66, .72), a, 0, (.62, .66, .72)); [circle(x - 200 + 48 * i, y - 14, 10, (.20, .28, .40), a) for i in range(9)]
    frect(-40, FLOOR - 60, W + 80, 10, 0, (.34, .38, .44), a); return FLOOR
@place
def beach(a=1.0, sea=.55):
    """Florida beach at sunset: sea on the right from x = W * sea, sand on the left, a palm, a low sun. Returns the water line x."""
    y0 = TOP - 40; hy = FLOOR - 150; c = P.c
    if P.glow: return W * sea
    g = cairo.LinearGradient(0, y0, 0, hy); g.add_color_stop_rgb(0, .10, .14, .30); g.add_color_stop_rgb(1, .93, .56, .40); c.rectangle(-40, y0, W + 80, hy - y0); c.set_source(g); c.fill()
    lampglow(W * .80, hy - 60, 460, a, (1.0, .74, .42)); circle(W * .80, hy - 50, 74, (.99, .80, .46), a)
    g = cairo.LinearGradient(0, hy, 0, H); g.add_color_stop_rgb(0, .20, .44, .56); g.add_color_stop_rgb(1, .05, .16, .26); c.rectangle(-40, hy, W + 80, H - hy); c.set_source(g); c.fill()
    for i in range(22): r = random.Random(i); yy = hy + 12 + r.random() * 290; x = r.random() * W + 46 * math.sin(P.t * 1.4 + i); ln(x - 60, yy, x + 60, yy, (.92, .80, .70), a * .45 * (.6 + .4 * math.sin(P.t * 2.6 + i * 2)), 5)
    q = 16 * math.sin(P.t * 1.6); sx = W * sea; c.new_path(); c.move_to(-40, hy + 24); c.line_to(sx * .55, hy + 40); c.curve_to(sx * .85, hy + 60, sx * .85 + q, FLOOR - 10, sx + q, FLOOR + 30); c.curve_to(sx + 40 + q, FLOOR + 80, sx + 90, H - 60, sx + 120, H + 40); c.line_to(-40, H + 40); c.close_path(); rgba((.93, .92, .88), a * .7); c.set_line_width(12); c.stroke_preserve(); rgba((.80, .64, .42), a); c.fill(); return sx
def palm(x, y, h, a=1.0):
    """palm tree standing on y, its leaves sway."""
    c = P.c
    if P.glow: return
    c.new_path(); c.move_to(x, y); c.curve_to(x + h * .06, y - h * .4, x - h * .02, y - h * .7, x + h * .12, y - h * .92); rgba((.42, .29, .18), a); c.set_line_width(h * .055); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); tx, ty = x + h * .12, y - h * .92
    for i, d in enumerate((-165, -140, -95, -45, -12, 18)): r = math.radians(d + 4 * math.sin(P.t * 1.8 + i)); ex, ey = tx + math.cos(r) * h * .36, ty + math.sin(r) * h * .26 + h * .10; c.new_path(); c.move_to(tx, ty); c.curve_to(tx + (ex - tx) * .35, ty + math.sin(r) * h * .30, ex, ey - h * .12, ex, ey); c.curve_to(ex - (ex - tx) * .2, ey - h * .06, tx + (ex - tx) * .4, ty + math.sin(r) * h * .12, tx, ty); rgba((.20, .50, .32) if i % 2 else (.16, .42, .28), a); c.fill()
@place
def whitehouse(a=1.0):
    """the White House on its lawn at dusk: columns, triangle roof, flag."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .08, .11, .22); g.add_color_stop_rgb(1, .30, .32, .46); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); by = FLOOR - 70; w = (.86, .87, .90); d = (.62, .65, .72)
    frect(CX - 640, by - 250, 1280, 250, 0, w, a); frect(CX - 660, by - 268, 1320, 22, 0, d, a)
    for i in range(12):
        x = CX - 590 + i * 107
        if abs(x - CX) > 215: [frect(x - 24, by - yy, 48, 78, 4, (.98, .84, .52) if (i + j) % 3 else (.22, .28, .38), a) for j, yy in enumerate((222, 112))]
    frect(CX - 210, by - 290, 420, 290, 0, (.74, .76, .82), a); [frect(CX - 200 + i * 92, by - 280, 32, 280, 4, (.97, .97, .98), a) for i in range(5)]; frect(CX - 45, by - 130, 90, 130, 4, (.30, .26, .24), a); c.new_path(); c.move_to(CX - 235, by - 285); c.line_to(CX, by - 380); c.line_to(CX + 235, by - 285); c.close_path(); rgba((.95, .95, .97), a); c.fill()
    ln(CX, by - 380, CX, by - 480, (.8, .82, .86), a, 6); q = 6 * math.sin(P.t * 5); c.new_path(); c.move_to(CX, by - 478); c.curve_to(CX + 30, by - 490 + q, CX + 55, by - 466 - q, CX + 88, by - 478); c.line_to(CX + 88, by - 430); c.curve_to(CX + 55, by - 418 - q, CX + 30, by - 442 + q, CX, by - 430); c.close_path(); rgba((.80, .26, .26), a); c.fill(); frect(CX, by - 476, 36, 24, 0, (.22, .34, .62), a)
    frect(-40, by, W + 80, 80, 0, (.16, .30, .18), a); frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.10, .105, .12), a); [ln(x * 60, FLOOR - 74, x * 60, FLOOR, (.10, .11, .13), a, 6) for x in range(0, 33)]; ln(-40, FLOOR - 62, W + 40, FLOOR - 62, (.10, .11, .13), a, 7); return FLOOR
@place
def snowhill(a=1.0, jump=True):
    """night ski-jump hill: mountains, floodlit slope falling to the right, the ramp tower on the left, snowfall. Returns f(u) = (x, y, angle) on the ramp, u 0 top to 1 lip."""
    y0 = TOP - 40; c = P.c; r0 = (150, 330); r1 = (640, 560); r2 = (900, 575)
    def path(u): q = 1 - u; x = q * q * r0[0] + 2 * u * q * r1[0] + u * u * r2[0]; y = q * q * r0[1] + 2 * u * q * r1[1] + u * u * r2[1]; dx = 2 * q * (r1[0] - r0[0]) + 2 * u * (r2[0] - r1[0]); dy = 2 * q * (r1[1] - r0[1]) + 2 * u * (r2[1] - r1[1]); return x, y, math.atan2(dy, dx)
    if P.glow: return path
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .06, .09, .20); g.add_color_stop_rgb(1, .24, .34, .52); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for x, w, h, k in ((W * .72, 1000, 330, .8), (W * .30, 900, 260, .7), (W * .98, 700, 270, 1.0)): poly([(x - w / 2, FLOOR), (x - w * .1, FLOOR - h * .86), (x, FLOOR - h), (x + w * .16, FLOOR - h * .78), (x + w / 2, FLOOR)], (.20 * k, .26 * k, .40 * k), a, 0, (.20 * k, .26 * k, .40 * k)); poly([(x - w * .1, FLOOR - h * .86), (x, FLOOR - h), (x + w * .1, FLOOR - h * .86), (x + w * .03, FLOOR - h * .82), (x - w * .03, FLOOR - h * .87)], (.72, .78, .88), a, 0, (.72, .78, .88))
    for i in range(12): r = random.Random(i + 40); x = W * (i + .5) / 12 + r.uniform(-40, 40); h = r.uniform(70, 120); [poly([(x - h * (.30 - .06 * k), FLOOR - h * .26 * k), (x, FLOOR - h * (.52 + .24 * k)), (x + h * (.30 - .06 * k), FLOOR - h * .26 * k)], (.10, .17, .22), a, 0, (.10, .17, .22)) for k in range(3)]
    if jump:
        for u in (.12, .36, .60, .84): x, y, _ = path(u); ln(x, y, x, FLOOR, (.34, .30, .32), a, 16); ln(x, y + 60, x + 96, FLOOR, (.26, .24, .27), a, 8)
        c.new_path(); c.move_to(*r0); [c.line_to(*path(i / 24)[:2]) for i in range(1, 25)]; c.set_line_cap(cairo.LINE_CAP_ROUND); rgba((.38, .42, .52), a); c.set_line_width(44); c.stroke_preserve(); rgba((.93, .95, .99), a); c.set_line_width(22); c.stroke()
    c.new_path(); c.move_to(-40, FLOOR - 8); c.curve_to(W * .4, FLOOR - 26, W * .7, FLOOR + 6, W + 40, FLOOR - 6); c.line_to(W + 40, H + 40); c.line_to(-40, H + 40); c.close_path(); g = cairo.LinearGradient(0, FLOOR - 20, 0, H); g.add_color_stop_rgb(0, .80, .86, .95); g.add_color_stop_rgb(1, .34, .42, .58); c.set_source(g); c.fill()
    for i in range(60): r = random.Random(i); q = (P.t * (.10 + .08 * r.random()) + r.random()) % 1; circle(r.random() * W + 30 * math.sin(P.t + i), lerp(y0, H, q), 2.5 + 3 * r.random(), (.95, .97, 1), a * .75)
    return path
@place
def sea(a=1.0, dark=0.0, land=0):
    """open ocean with rolling waves; dark 0 golden evening, 1 storm. land 1 = palms and hills on the right. Returns the water line y; draw boats on it, then seafront()."""
    y0 = TOP - 40; c = P.c; wy = FLOOR - 40
    if P.glow: return wy
    m = lambda p, q: tuple(lerp(u, v, dark) for u, v in zip(p, q)); g = cairo.LinearGradient(0, y0, 0, wy); g.add_color_stop_rgb(0, *m((.12, .18, .38), (.05, .07, .12))); g.add_color_stop_rgb(1, *m((.96, .62, .42), (.22, .28, .36))); c.rectangle(-40, y0, W + 80, wy - y0 + 70); c.set_source(g); c.fill()
    if dark < .5: lampglow(W * .74, wy - 110, 420, a, (1.0, .74, .42)); circle(W * .74, wy - 90, 70, (1, .84, .52), a)
    for i in range(5): x = (i * 460 + P.t * 14) % (W + 400) - 200; yy = y0 + 60 + 44 * (i * 3 % 4); [oval_(x + 70 * k, yy + 8 * (k % 2), 88, 26, m((.82, .62, .60), (.16, .19, .25)), a * .75) for k in range(3)]
    if land: poly([(W * .62, wy), (W * .74, wy - 120), (W * .84, wy - 80), (W * .94, wy - 150), (W + 60, wy - 90), (W + 60, wy)], (.16, .30, .26), a, 0, (.16, .30, .26)); [palm(x, wy - 6, h, a) for x, h in ((W * .80, 210), (W * .90, 260))]
    waves(wy + 6, m((.20, .46, .62), (.12, .20, .30)), a, 10 + 22 * dark, .8, 0); return wy
def waves(y, col, a, amp, sp, ph):
    c = P.c; c.new_path(); c.move_to(-60, H + 60); [c.line_to(x, y + amp * math.sin(x * .011 + P.t * sp * 2 + ph) + amp * .4 * math.sin(x * .027 - P.t * sp * 3 + ph)) for x in range(-60, W + 100, 24)]; c.line_to(W + 80, H + 60); c.close_path(); rgba(col, a); c.fill()
@place
def seafront(a=1.0, dark=0.0):
    """the nearer waves, drawn after a boat so it sits in the water."""
    if P.glow: return
    m = lambda p, q: tuple(lerp(u, v, dark) for u, v in zip(p, q)); waves(FLOOR + 14, m((.14, .36, .54), (.09, .16, .25)), a, 12 + 20 * dark, 1.0, 1.4); waves(FLOOR + 96, m((.09, .27, .44), (.06, .12, .20)), a, 14 + 18 * dark, 1.3, 3.0)
@place
def falls(a=1.0, x0=.52):
    """Niagara: river on a cliff from the left to x = W * x0, then a wall of falling water and mist. Returns (lip x, river y, pool y)."""
    y0 = TOP - 40; c = P.c; lx = W * x0; ry = 430; py = FLOOR + 40
    if P.glow: return lx, ry, py
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .12, .18, .32); g.add_color_stop_rgb(1, .50, .60, .70); c.rectangle(-40, y0, W + 80, H - y0); c.set_source(g); c.fill()
    for i in range(16): r = random.Random(i + 60); x = i * 62 - 20; h = r.uniform(50, 100); poly([(x - h * .3, ry - 4), (x, ry - h), (x + h * .3, ry - 4)], (.10, .20, .18), a, 0, (.10, .20, .18))
    frect(-40, ry + 40, lx + 60, H - ry, 0, (.23, .21, .22), a); [frect(-40, ry + 90 + 74 * i, lx + 50, 10, 0, (.17, .155, .17), a) for i in range(7)]
    frect(-40, ry, lx + 40, 52, 0, (.26, .56, .70), a); [ln((i * 97 + P.t * 260) % (lx + 60) - 30, ry + 12 + 12 * (i % 3), (i * 97 + P.t * 260) % (lx + 60) + 24, ry + 12 + 12 * (i % 3), (.78, .92, .97), a * .7, 5) for i in range(12)]
    w = 330; c.new_path(); c.move_to(lx - 30, ry); c.curve_to(lx + w * .7, ry + 4, lx + w, ry + 60, lx + w, py + 60); c.line_to(lx - 6, py + 60); c.close_path(); g = cairo.LinearGradient(lx, 0, lx + w, 0); g.add_color_stop_rgb(0, .30, .62, .76); g.add_color_stop_rgb(1, .72, .88, .94); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    for i in range(46): r = random.Random(i); q = (P.t * (1.1 + .5 * r.random()) + r.random()) % 1; x = lx + r.random() * w; yy = lerp(ry - 40, py + 60, q * q); ln(x, yy, x + 2, yy + 70, (.95, .98, 1), a * .6, 5 + 5 * r.random())
    c.restore(); g = cairo.LinearGradient(0, py - 30, 0, H); g.add_color_stop_rgb(0, .24, .50, .62); g.add_color_stop_rgb(1, .06, .20, .30); c.rectangle(lx - 6, py - 10, W, H - py + 60); c.set_source(g); c.fill()
    for i in range(22): r = random.Random(i + 9); q = (P.t * .5 + r.random()) % 1; circle(lx + r.uniform(-20, w + 170), py + 10 - 170 * q, 40 + 60 * q, (.90, .95, .98), a * .20 * (1 - q))
    return lx, ry, py
@place
def trail(a=1.0, u=0.0):
    """autumn mountain trail: blue ridges, red and gold trees that slide past as u grows, a dirt path at FLOOR."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .16, .22, .40); g.add_color_stop_rgb(1, .92, .66, .48); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for k, (h, col) in enumerate(((330, (.42, .44, .58)), (240, (.32, .36, .48)), (160, (.22, .29, .36)))): c.new_path(); c.move_to(-60, FLOOR); [c.line_to(x, FLOOR - h * (.72 + .28 * math.sin((x + u * 160 * (k + 1)) * (.0042 + .0011 * k) + k * 2))) for x in range(-60, W + 90, 30)]; c.line_to(W + 80, FLOOR); c.close_path(); rgba(col, a); c.fill()
    for i in range(15):
        r = random.Random(i); x = (i * 150 - u * 900 + r.uniform(-30, 30)) % (W + 330) - 150; h = r.uniform(150, 230); col = ((.80, .38, .20), (.88, .62, .24), (.62, .26, .20), (.36, .44, .24))[i % 4]; ln(x, FLOOR, x, FLOOR - h * .6, (.26, .18, .14), a, 14); [circle(x + dx * h, FLOOR - h * dy, h * .24, tuple(v * k for v in col), a) for dx, dy, k in ((-.16, .62, .82), (.17, .66, .9), (0, .84, 1.0))]
    frect(-40, FLOOR - 6, W + 80, H - FLOOR + 46, 0, (.30, .22, .16), a); [oval_((i * 137 - u * 1500) % (W + 120) - 60, FLOOR + 24 + 44 * (i % 4), 26, 8, ((.70, .36, .20), (.80, .58, .26), (.42, .32, .24))[i % 3], a) for i in range(26)]; return FLOOR
@place
def london(a=1.0):
    """the Thames at dusk: clock tower, long roofline, bridge, road in front."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .10, .13, .26); g.add_color_stop_rgb(1, .52, .36, .38); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); d = (.13, .13, .20)
    x = W * .80; frect(x - 48, FLOOR - 420, 96, 340, 0, d, a); poly([(x - 60, FLOOR - 420), (x + 60, FLOOR - 420), (x, FLOOR - 520)], d, a, 0, d); circle(x, FLOOR - 362, 38, (.98, .90, .66), a); ln(x, FLOOR - 362, x, FLOOR - 388, d, a, 6); ln(x, FLOOR - 362, x + 18, FLOOR - 352, d, a, 6)
    frect(W * .22, FLOOR - 230, W * .56, 160, 0, d, a); [poly([(W * .22 + 90 * i, FLOOR - 230), (W * .22 + 90 * i + 20, FLOOR - 300), (W * .22 + 90 * i + 40, FLOOR - 230)], d, a, 0, d) for i in range(12)]; [frect(W * .24 + 62 * i, FLOOR - 196, 22, 60, 3, (.86, .66, .36), a * .7) for i in range(17)]
    frect(-40, FLOOR - 92, W + 80, 92, 0, (.16, .24, .36), a); [ln((i * 173 + 40 * math.sin(P.t + i)) % W, FLOOR - 70 + 16 * (i % 4), (i * 173 + 40 * math.sin(P.t + i)) % W + 90, FLOOR - 70 + 16 * (i % 4), (.80, .60, .50), a * .35, 5) for i in range(16)]
    frect(-40, FLOOR - 10, W + 80, H - FLOOR + 50, 0, (.15, .16, .20), a); ln(-40, FLOOR - 10, W + 40, FLOOR - 10, (.70, .70, .74), a, 8); return FLOOR
@place
def plantation(a=1.0, xs=(200, 560, 1420, 1760), pods=0.0, flowers=1.0):
    """tropical island: green hills, sea line, palms, vanilla vines climbing on poles at xs."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .16, .34, .46); g.add_color_stop_rgb(1, .60, .66, .52); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(4): qx = (i * 560 + 46 * P.t) % (W + 500) - 250; [oval_(qx + dx, y0 + 60 + 34 * (i % 3) + dy, rw, 26, (.80, .84, .80), a * .5) for dx, dy, rw in ((0, 0, 120), (70, -16, 70), (-70, 6, 80))]
    for i in range(3): qx = (P.t * (150 + 30 * i) + 700 * i) % (W + 300) - 150; qy = y0 + 70 + 46 * i + 18 * math.sin(P.t * 2 + i); fl = 26 * math.sin(P.t * 9 + i); [ln(qx, qy, qx + s * 40, qy - 14 - fl, (.93, .94, .92), a, 9) for s in (-1, 1)]      # sea birds
    frect(-40, FLOOR - 210, W + 80, 210, 0, (.20, .44, .54), a); [ln((i * 211 + 60 * math.sin(P.t * 1.3 + i)) % W, FLOOR - 196 + 9 * (i % 6), (i * 211 + 60 * math.sin(P.t * 1.3 + i)) % W + 70, FLOOR - 196 + 9 * (i % 6), (.66, .82, .84), a * .5, 4) for i in range(18)]
    for x, r, k in ((W * .16, 420, (.20, .38, .28)), (W * .58, 520, (.16, .34, .26)), (W * .96, 440, (.21, .40, .28))): c.save(); c.translate(x, FLOOR); c.scale(r, r * .62); c.new_path(); c.arc(0, 0, 1, math.pi, 0); c.close_path(); c.restore(); rgba(k, a); c.fill()
    frect(-40, FLOOR - 60, W + 80, 62, 0, (.20, .36, .20), a); frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.22, .17, .12), a); import props; [props.vine(x, FLOOR, 420, a, P.t + x, flowers, pods) for x in xs]; return FLOOR
@place
def factory(a=1.0):
    """factory floor: high windows, big press machines, yellow line."""
    if P.glow: return FLOOR
    _wall((.11, .12, .15), a); [_panel(150 + 270 * i, TOP + 50, 220, 90, (.30, .38, .46), a, 4) for i in range(7)]
    for x in (300, 1640): _panel(x, FLOOR - 170, 380, 340, (.24, .36, .40), a, 10); frect(x - 150, FLOOR - 300, 300, 90, 8, (.10, .12, .14), a); q = .5 + .5 * math.sin(P.t * 4 + x); frect(x - 90, FLOOR - 300 + 40 * q, 180, 40, 4, (.72, .74, .78), a); circle(x + 130, FLOOR - 160, 20, RED if q > .5 else (.30, .12, .12), a); [frect(x - 140 + 60 * i, FLOOR - 180, 40, 40, 5, (.50, .56, .60), a) for i in range(3)]
    frect(-40, FLOOR + 40, W + 80, 14, 0, (.86, .70, .22), a); return FLOOR
@place
def arena(a=1.0):
    """packed stadium under a big dome, floodlit field."""
    if P.glow: return FLOOR
    y0 = TOP - 40; frect(-40, y0, W + 80, FLOOR - y0, 0, (.10, .13, .20), a); [ln(W * .5, y0 - 330, -100 + 212 * i, FLOOR - 330, (.26, .31, .40), a, 7) for i in range(11)]
    for r in range(6): [circle(20 + 47 * i + 22 * (r % 2), FLOOR - 320 + 42 * r + 4 * math.sin(P.t * 6 + i * 2 + r), 15, ((.80, .42, .36), (.40, .56, .76), (.88, .74, .42), (.56, .66, .56))[(i * 3 + r) % 4], a * .55) for i in range(42)]
    frect(-40, FLOOR - 76, W + 80, 76, 0, (.18, .24, .34), a); frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.16, .36, .22), a); return FLOOR
@place
def sandbar(a=1.0, grow=0.0):
    """wide river and a bare sandbar; grow 0-1 fills it with bamboo and trees."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .24, .34, .46); g.add_color_stop_rgb(1, .86, .72, .52); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); circle(W * .78, y0 + 120, 54, (1, .90, .66), a)
    frect(-40, FLOOR - 120, W + 80, 120, 0, (.34, .48, .56), a); [ln((i * 197 + 50 * math.sin(P.t * 1.2 + i)) % W, FLOOR - 108 + 13 * (i % 7), (i * 197 + 50 * math.sin(P.t * 1.2 + i)) % W + 80, FLOOR - 108 + 13 * (i % 7), (.76, .82, .82), a * .5, 4) for i in range(18)]
    frect(-40, FLOOR - 34, W + 80, H - FLOOR + 74, 0, tuple(lerp(p, q, grow) for p, q in zip((.74, .62, .42), (.24, .30, .16))), a)
    n = int(44 * grow + .5)
    for i in range(n):
        r = random.Random(i * 7 + 3); k = min(1, 44 * grow - i); x = r.uniform(-20, W + 20); h = r.uniform(230, 400) * k; sw = 5 * math.sin(P.t * 1.4 + i)
        if i % 3 == 0: [ln(x + 13 * j, FLOOR - 20, x + 13 * j + sw * 2, FLOOR - 20 - h * (.8 + .1 * j), (.40, .54, .26), a, 9) for j in range(3)]; [ln(x + 13 * j + sw * q, FLOOR - 20 - h * q, x + 13 * j + 34 * (1 if j % 2 else -1) + sw, FLOOR - 34 - h * q, (.36, .56, .28), a, 8) for j in range(3) for q in (.45, .65, .8)]
        else: ln(x, FLOOR - 20, x + sw * .5, FLOOR - h * .6, (.28, .20, .14), a, 16); [circle(x + dx * h + sw, FLOOR - h * dy, h * rr, ((.18, .38, .20), (.22, .44, .22), (.16, .34, .20))[i % 3], a) for dx, dy, rr in ((0, .82, .22), (-.16, .66, .17), (.16, .68, .18))]
    return FLOOR
@place
def sky(a=1.0, alt=0.0):
    """open sky; alt 0 = just over the roofs, 1 = above the clouds."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0 - 120, 0, H); [g.add_color_stop_rgb(o, *[lerp(p, q, alt) for p, q in zip(k1, k2)]) for o, k1, k2 in ((0, (.20, .36, .58), (.05, .11, .28)), (1, (.62, .74, .80), (.34, .52, .74)))]; c.rectangle(-40, y0, W + 80, H - y0 + 40); c.set_source(g); c.fill(); gy = lerp(FLOOR - 30, H + 700, alt)
    for i in range(16): bw = 100 + 30 * (i % 3); frect(i * 130 - 40, gy, bw, 400, 4, ((.44, .42, .44), (.52, .46, .42), (.38, .40, .46))[i % 3], a); poly([(i * 130 - 54, gy), (i * 130 - 40 + bw / 2, gy - 60), (i * 130 - 26 + bw, gy)], (.46, .26, .22), a, 0, (.46, .26, .22))
    for i in range(7): qx = (i * 410 + 40 * P.t) % (W + 600) - 300; qy = y0 + 90 + (i * 197 % 560) + 260 * alt * (1 if i % 2 else 0); [oval_(qx + dx, qy + dy, rw, rh, (.95, .96, .98), a * .55) for dx, dy, rw, rh in ((0, 0, 150, 34), (60, -26, 80, 32), (-70, -14, 76, 28))]
    return FLOOR
@place
def fair(a=1.0):
    """country fair: green field, striped tents, bunting."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .24, .40, .54); g.add_color_stop_rgb(1, .74, .74, .60); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); oval_(W * .3, FLOOR + 30, 900, 190, (.30, .42, .26), a); oval_(W * .85, FLOOR + 30, 800, 230, (.26, .38, .24), a)
    for x, w, k in ((W * .10, 340, (.76, .28, .26)), (W * .90, 380, (.26, .42, .62))): [poly([(x - w / 2 + w * i / 8, FLOOR - 170), (x - w / 2 + w * (i + 1) / 8, FLOOR - 170), (x, FLOOR - 330)], k, a, 0, k if i % 2 else (.92, .90, .84)) for i in range(8)]; [frect(x - w * .46 + w * .92 * i / 8, FLOOR - 172, w * .92 / 8 + 1, 172, 0, tuple(v * .86 for v in (k if i % 2 else (.92, .90, .84))), a) for i in range(8)]; ln(x, FLOOR - 330, x, FLOOR - 390, (.5, .4, .3), a, 6)
    for i in range(24): x = i * 84; y = y0 + 34 + 26 * math.sin(i * .55) + 5 * math.sin(P.t * 3 + i); poly([(x, y), (x + 56, y + 4), (x + 28, y + 54)], RED, a, 0, ((.86, .34, .30), (.94, .78, .34), (.34, .56, .72))[i % 3])
    frect(-40, FLOOR - 8, W + 80, H - FLOOR + 48, 0, (.26, .38, .20), a); return FLOOR
@place
def fishmarket(a=1.0):
    """wholesale fish hall: hanging lamps, rows of pale tuna on pallets, wet floor."""
    if P.glow: return FLOOR
    _wall((.09, .12, .15), a); [(ln(x, TOP - 40, x, TOP + 30, EDGE, a, 5), poly([(x - 46, TOP + 60), (x + 46, TOP + 60), (x + 20, TOP + 26), (x - 20, TOP + 26)], EDGE, a, 0, (.34, .40, .46)), lampglow(x, TOP + 90, 240, a * .8, (.80, .92, 1))) for x in range(160, W, 400)]
    for r in range(2): [(oval_(120 + 270 * i + 130 * r, FLOOR - 190 + 56 * r, 104, 26, (.44, .52, .58), a), oval_(120 + 270 * i + 130 * r, FLOOR - 198 + 56 * r, 90, 12, (.62, .70, .74), a)) for i in range(8)]
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.10, .14, .17), a); [ln(90 + 230 * i, FLOOR + 50 + 26 * (i % 3), 210 + 230 * i, FLOOR + 50 + 26 * (i % 3), (.26, .34, .40), a, 6) for i in range(9)]; return FLOOR
@place
def millstreet(a=1.0, split=0.0):
    """old English mill street, brick terraces both sides, chimney; split 0-1 lights the left row blue and the right row gold."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .16, .19, .26); g.add_color_stop_rgb(1, .46, .44, .44); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); frect(W * .5 - 34, FLOOR - 420, 68, 420, 4, (.30, .24, .24), a); [circle(W * .5 + 30 + 120 * q, FLOOR - 440 - 60 * q, 30 + 60 * q, (.44, .44, .46), a * .5 * (1 - q)) for q in ((P.t * .2 + i / 5) % 1 for i in range(5))]
    for s, tint in ((-1, (.36, .54, .86)), (1, (.96, .74, .34))):
        for i in range(4):
            x = W * .5 + s * (250 + 215 * i) - 105; h = 250 + 26 * i; br = tuple(lerp(v, w_ * .55, .45 * split) for v, w_ in zip((.42, .24, .20), tint)); frect(x, FLOOR - h, 212, h, 0, br, a); poly([(x - 8, FLOOR - h), (x + 220, FLOOR - h), (x + 196, FLOOR - h - 58), (x + 16, FLOOR - h - 58)], br, a, 0, (.22, .22, .27)); frect(x + 150, FLOOR - h - 96, 34, 60, 2, (.36, .22, .19), a)
            wc = tuple(lerp(v, w_, split) for v, w_ in zip((.80, .66, .40), tint)); [frect(x + dx, FLOOR - h + dy, 54, 58, 3, wc, a * (.95 if (i + dx) % 2 else .75)) for dx in (26, 126) for dy in (30,)]; frect(x + 126, FLOOR - 118, 54, 62, 3, wc, a); frect(x + 28, FLOOR - 128, 56, 128, 3, (.16, .18, .22), a)
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.17, .17, .19), a); return FLOOR
@place
def mall(a=1.0):
    """bright shopping mall: two floors of lit shops, an escalator, a fountain light, shiny floor."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .16, .17, .26); g.add_color_stop_rgb(1, .34, .31, .38); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); cols = ((.86, .46, .42), (.40, .62, .80), (.92, .74, .36), (.50, .72, .54), (.72, .52, .78))
    for i in range(6):
        x = i * 345 - 60; k = cols[i % 5]; frect(x, FLOOR - 190, 315, 190, 6, tuple(v * .34 for v in k), a); frect(x + 14, FLOOR - 150, 180, 136, 4, tuple(.35 + v * .55 for v in k), a); frect(x + 212, FLOOR - 150, 84, 150, 4, (.14, .13, .18), a); frect(x, FLOOR - 200, 315, 34, 6, k, a)
        frect(x + 40, y0 + 34, 300, 118, 6, tuple(v * .30 for v in cols[(i + 2) % 5]), a); frect(x + 56, y0 + 58, 268, 82, 4, tuple(.25 + v * .45 for v in cols[(i + 2) % 5]), a)
    frect(-40, FLOOR - 236, W + 80, 26, 0, (.62, .64, .72), a); [ln(x * 70, FLOOR - 236, x * 70, FLOOR - 290, (.62, .64, .72), a * .7, 5) for x in range(29)]; ln(-40, FLOOR - 290, W + 40, FLOOR - 290, (.74, .76, .84), a, 8)
    g = cairo.LinearGradient(0, FLOOR, 0, H); g.add_color_stop_rgb(0, .42, .39, .45); g.add_color_stop_rgb(1, .12, .11, .15); c.rectangle(-40, FLOOR, W + 80, H - FLOOR + 40); c.set_source(g); c.fill(); return FLOOR
@place
def waiting(a=1.0, smoke=0.0, vent=1500):
    """plain waiting room: pale green wall, picture, door on the left, a wall vent at x = vent (its middle is y = 400)."""
    y0 = TOP - 40; c = P.c
    if P.glow: return vent, 400
    _wall((.20, .27, .26), a); frect(-40, FLOOR - 150, W + 80, 150, 0, (.15, .20, .20), a); ln(-40, FLOOR - 150, W + 40, FLOOR - 150, (.36, .44, .42), a, 7)
    frect(70, FLOOR - 400, 210, 402, 6, (.44, .33, .24), a); frect(92, FLOOR - 376, 166, 376, 4, (.54, .41, .30), a); circle(236, FLOOR - 190, 11, GOLD, a)
    frect(vent - 110, 336, 220, 128, 8, (.60, .64, .66), a); [frect(vent - 94, 352 + 26 * i, 188, 13, 4, (.10, .12, .13), a) for i in range(4)]
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.11, .13, .14), a); return vent, 400
@place
def pool(a=1.0, tiny=False):
    """Olympic pool hall: stands, flags, blue water with lane ropes from FLOOR - 120 down. tiny = a small hotel pool with palms and loungers. Returns the water line y."""
    y0 = TOP - 40; c = P.c; wy = FLOOR - 110
    if P.glow: return wy
    if tiny:
        g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .10, .12, .26); g.add_color_stop_rgb(1, .72, .46, .40); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
        frect(80, FLOOR - 390, 560, 400, 6, (.36, .28, .32), a); [frect(120 + 130 * i, FLOOR - 350 + 120 * j, 84, 78, 6, (.98, .82, .50) if (i * 3 + j) % 4 == 0 else (.18, .17, .24), a) for i in range(4) for j in range(3)]
        frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.50, .42, .38), a); return wy
    frect(-40, y0, W + 80, FLOOR - y0, 0, (.09, .15, .23), a)
    for row in range(4): frect(-40, y0 + 70 + 62 * row, W + 80, 8, 0, (.17, .25, .35), a); [circle((i + .5 * (row % 2)) * 66 + 10, y0 + 56 + 62 * row + 5 * math.sin(P.t * 6 + i * 1.7 + row), 17, ((.34, .40, .50), (.44, .36, .42), (.28, .42, .50), (.48, .46, .40))[(i * 5 + row * 3) % 4], a) for i in range(31)]
    for i in range(16): x = i * 130 + 20; poly([(x, y0 + 4), (x + 74, y0 + 4), (x + 37, y0 + 48)], ((.80, .30, .30), (.92, .74, .30), (.30, .62, .50), (.36, .50, .84))[i % 4], a, 0, ((.80, .30, .30), (.92, .74, .30), (.30, .62, .50), (.36, .50, .84))[i % 4])
    g = cairo.LinearGradient(0, wy, 0, H); g.add_color_stop_rgb(0, .22, .62, .82); g.add_color_stop_rgb(1, .05, .24, .44); c.rectangle(-40, wy, W + 80, H - wy + 40); c.set_source(g); c.fill(); frect(-40, wy - 16, W + 80, 18, 0, (.80, .84, .88), a)
    for k, y in enumerate((wy + 46, wy + 178)): [frect(i * 62 - 40 + 6 * math.sin(P.t * 2 + k), y + 4 * math.sin(P.t * 3 + i * .6), 50, 14, 7, (.90, .30, .28) if i % 2 else (.94, .94, .94), a * .9) for i in range(34)]
    for i in range(26): r = random.Random(i); yy = wy + 20 + r.random() * 260; x = r.random() * W + 40 * math.sin(P.t * 1.5 + i); ln(x - 40, yy, x + 40, yy, (.80, .94, 1), a * .35 * (.6 + .4 * math.sin(P.t * 3 + i)), 5)
    return wy
@place
def paris(a=1.0):
    """Paris rooftops at dusk with street lamps. Draw eiffel() yourself, on FLOOR."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .10, .10, .24); g.add_color_stop_rgb(1, .78, .44, .42); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(12):
        r = random.Random(i + 5); x = i * 168 - 30; h = 150 + r.random() * 90; col = (.24, .18, .27) if i % 2 else (.20, .16, .25); frect(x, FLOOR - h, 162, h, 0, col, a); poly([(x - 4, FLOOR - h), (x + 18, FLOOR - h - 52), (x + 144, FLOOR - h - 52), (x + 166, FLOOR - h)], (.14, .13, .20), a, 0, (.14, .13, .20)); frect(x + 100, FLOOR - h - 82, 20, 34, 2, (.30, .18, .20), a)
        [frect(x + 18 + 46 * p, FLOOR - h + 22 + 62 * q, 28, 40, 3, (.98, .80, .46) if (i * 7 + p * 3 + q) % 3 == 0 else (.12, .11, .18), a) for p in range(3) for q in range(3) if 22 + 62 * q + 40 < h]
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.15, .13, .18), a)
    for x in (70, 1850): ln(x, FLOOR, x, FLOOR - 270, (.10, .10, .13), a, 12); lampglow(x, FLOOR - 285, 170, a); circle(x, FLOOR - 285, 24, (1, .88, .58), a)
    return FLOOR
@place
def oldtown(a=1.0, dx=None):
    """cobbled square with gabled houses; dx = put the red-brick town hall there (clock tower, big door)."""
    y0 = TOP - 40; c = P.c
    if P.glow: return dx or 0
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .12, .16, .26); g.add_color_stop_rgb(1, .48, .46, .46); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(9):
        r = random.Random(i + 2); x = i * 222 - 30; h = 170 + r.random() * 60; col = ((.42, .30, .24), (.34, .34, .32), (.44, .38, .26), (.30, .28, .34))[i % 4]; frect(x, FLOOR - h, 210, h, 0, col, a); poly([(x - 8, FLOOR - h), (x + 105, FLOOR - h - 92), (x + 218, FLOOR - h)], (.28, .16, .14), a, 0, (.28, .16, .14))
        for p in range(2):
            for q in range(2): frect(x + 34 + 86 * p, FLOOR - h + 24 + 84 * q, 52, 56, 4, (.96, .80, .48) if (i + p + q) % 3 == 0 else (.14, .15, .20), a); ln(x + 60 + 86 * p, FLOOR - h + 24 + 84 * q, x + 60 + 86 * p, FLOOR - h + 80 + 84 * q, col, a, 5)
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.20, .19, .21), a); [oval_((i * 74 + 37 * (j % 2)) - 20, FLOOR + 26 + 40 * j, 30, 11, (.27, .26, .28), a) for i in range(28) for j in range(4)]
    if dx:
        b, d = (.55, .27, .22), (.40, .19, .17); frect(dx - 330, FLOOR - 330, 660, 332, 0, b, a); [ln(dx - 330, FLOOR - 40 * j, dx + 330, FLOOR - 40 * j, d, a * .6, 3) for j in range(1, 8)]; poly([(dx - 350, FLOOR - 330), (dx - 270, FLOOR - 400), (dx + 270, FLOOR - 400), (dx + 350, FLOOR - 330)], (.20, .22, .26), a, 0, (.20, .22, .26))
        frect(dx - 95, FLOOR - 470, 190, 200, 0, b, a); poly([(dx - 110, FLOOR - 468), (dx, FLOOR - 540), (dx + 110, FLOOR - 468)], (.20, .22, .26), a, 0, (.20, .22, .26)); circle(dx, FLOOR - 405, 46, (.95, .92, .82), a); ln(dx, FLOOR - 405, dx, FLOOR - 436, INK_, a, 6); ln(dx, FLOOR - 405, dx + 22, FLOOR - 396, INK_, a, 6)
        [frect(dx + q, FLOOR - 262, 74, 118, 30, (.98, .82, .50), a) for q in (-290, -190, 116, 216)]; [frect(dx + q, FLOOR - 118, 74, 70, 4, (.16, .16, .22), a) for q in (-290, -190, 116, 216)]; frect(dx - 74, FLOOR - 200, 148, 202, 60, (.78, .70, .58), a); frect(dx - 60, FLOOR - 184, 120, 186, 50, (.30, .19, .13), a); ln(dx, FLOOR - 180, dx, FLOOR, (.20, .12, .09), a, 5)
    return dx or 0
INK_ = (.10, .10, .13)
def oval_(x, y, rx, ry, col, a=1.0): c = P.c; c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); rgba(col, a); c.fill()
def swimmer(x, y, h, look='driver', t=0.0, a=1.0):
    """someone swimming towards the right, y = water surface: arms turn, only the top half shows."""
    c = P.c; c.save(); c.rectangle(x - h * 2, y - h * 3, h * 4, h * 3); c.clip(); th = t * 4.5
    for k in (math.pi, 0):
        sx, sy = x - h * .1, y - h * .12; ex, ey = sx + math.cos(th + k) * h * .62, sy + math.sin(th + k) * h * .62; ln(sx, sy, ex, ey, SKIN['white'][0], a, h * .17)
    c.restore(); q = h * .30; hx, hy = x + h * .30, y - h * .34 + 6 * math.sin(t * 4)
    circle(hx, hy, q, SKIN['white'][0], a)
    if P.glow: return
    c.new_path(); c.arc(hx, hy, q * 1.04, math.radians(180), math.radians(330 if look[:4] != 'swim' else 356)); c.close_path(); rgba({'swim': (.88, .26, .26), 'swim2': (.92, .78, .24)}.get(look, (.30, .22, .16)), a); c.fill()
    for ex in (.30, .68): c.new_path(); c.arc(hx + q * ex, hy + q * .1, q * .09, 0, 7); rgba((.12, .11, .13), a); c.fill()
    rgba((.12, .11, .13), a); c.new_path(); c.arc(hx + q * .5, hy + q * .36, q * .22, .2, math.pi - .2); c.set_line_width(q * .09); c.stroke()
    for i in range(3): ln(x - h * (1.0 + .3 * i), y + 10 + 12 * i, x + h * (.3 - .2 * i), y + 10 + 12 * i, (.95, .96, .97), a * .8, 8)
@place
def jungle(a=1.0, dusk=.4):
    """thick jungle: far hills, trunks, vines, big leaves that sway at both sides."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .05, .11, .12); g.add_color_stop_rgb(1, .20, .34, .24); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); lampglow(W * .62, TOP + 90, 420, a * .8, (.86, .92, .60))
    for i in range(12): r = random.Random(i + 5); x = W * (i + .5) / 12 + r.uniform(-40, 40); w = r.uniform(26, 58); frect(x, y0, w, FLOOR - y0, 0, (.10, .15, .12) if i % 2 else (.13, .19, .14), a)
    for i in range(6): x = W * (i + .7) / 6.4; c.new_path(); c.move_to(x, y0); c.curve_to(x + 30, y0 + 90, x + 120, y0 + 130 + 34 * math.sin(P.t * 2.1 + i), x + 170, y0); rgba((.16, .32, .18), a); c.set_line_width(9); c.stroke()
    for i in range(16): r = random.Random(i + 70); circle((r.random() * W + 60 * math.sin(P.t * 1.1 + i)) % W, y0 + 60 + r.random() * 380 + 26 * math.sin(P.t * 1.7 + i * 2), 5, (.96, .92, .50), a * (.35 + .6 * abs(math.sin(P.t * 2.6 + i))))
    def leaf(x, y, L, d, col):
        q = math.radians(d + 8 * math.sin(P.t * 2.2 + x * .01)); ex, ey = x + math.cos(q) * L, y + math.sin(q) * L; nx, ny = -math.sin(q) * L * .20, math.cos(q) * L * .20; mx, my = (x + ex) / 2, (y + ey) / 2
        c.new_path(); c.move_to(x, y); c.curve_to(mx + nx, my + ny, mx + nx, my + ny, ex, ey); c.curve_to(mx - nx, my - ny, mx - nx, my - ny, x, y); rgba(col, a); c.fill(); ln(x, y, ex, ey, shade_(col, 1.3), a, 4)
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.08, .12, .08), a)
    for i in range(16): r = random.Random(i + 40); leaf(r.random() * W, FLOOR + 6, r.uniform(50, 110), -90 + r.uniform(-50, 50), (.14, .28, .16))
    for i, d in enumerate((-80, -58, -36, -16, 6)): leaf(-30, FLOOR + 20, 330 - 20 * i, d, ((.18, .42, .22), (.14, .34, .20))[i % 2]); leaf(W + 30, FLOOR + 20, 330 - 20 * i, 180 - d, ((.18, .42, .22), (.14, .34, .20))[i % 2])
    return FLOOR
def shade_(col, k): return tuple(min(1, v * k) for v in col)
@place
def storm(a=1.0, flash=0.0):
    """mountain forest under a black storm cloud, rain; flash 0-1 lights the sky."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .09 + .4 * flash, .10 + .4 * flash, .17 + .4 * flash); g.add_color_stop_rgb(1, .24 + .3 * flash, .28 + .3 * flash, .36 + .3 * flash); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for x, w, h, col in ((W * .20, 900, 300, (.15, .19, .26)), (W * .78, 1100, 340, (.13, .17, .24)), (W * .50, 800, 210, (.11, .15, .20))): poly([(x - w / 2, FLOOR), (x - w * .15, FLOOR - h * .8), (x, FLOOR - h), (x + w * .20, FLOOR - h * .7), (x + w / 2, FLOOR)], col, a, 0, col)
    for i in range(15):
        r = random.Random(i + 9); x = W * (i + .5) / 15 + r.uniform(-30, 30); h = r.uniform(90, 170)
        for k in range(3): poly([(x - h * (.30 - .06 * k), FLOOR - h * .26 * k), (x, FLOOR - h * (.52 + .24 * k)), (x + h * (.30 - .06 * k), FLOOR - h * .26 * k)], (.08, .16, .13), a, 0, (.08, .16, .13))
    for row, (dy, k) in enumerate(((66, .8), (10, 1.0))):
        for i in range(16): x = W * i / 15 + 26 * math.sin(P.t * .8 + row * 2); circle(x, y0 + dy + 10 * (i * 7 % 3), 84 + 16 * (i * 5 % 3), tuple((v + .3 * flash) * k for v in (.15, .16, .21)), a)
    frect(-40, y0 - 60, W + 80, 90, 0, tuple(v + .3 * flash for v in (.15, .16, .21)), a)
    for i in range(46): r = random.Random(i); q = (P.t * 1.5 + r.random()) % 1; x = r.random() * (W + 80); yy = lerp(y0 + 60, FLOOR, q); ln(x, yy, x - 9, yy + 34, (.62, .70, .82), a * .45, 3)
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.10, .14, .11), a); return FLOOR
@place
def launchpad(a=1.0, sky=.5):
    """desert launch site at dawn: mesas, a gantry tower, ground lights."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .07, .09, .22); g.add_color_stop_rgb(1, .30 + .5 * sky, .24 + .22 * sky, .30 + .06 * sky); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(34): r = random.Random(i + 3); circle(r.random() * W, y0 + r.random() * 190, 2.4, (.95, .95, 1), a * (.4 + .5 * abs(math.sin(P.t * 2 + i))))
    for x, w, h in ((W * .12, 420, 130), (W * .45, 520, 90), (W * .90, 480, 150)): poly([(x - w / 2, FLOOR), (x - w * .36, FLOOR - h), (x + w * .34, FLOOR - h), (x + w / 2, FLOOR)], (.26, .15, .16), a, 0, (.26, .15, .16))
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.17, .12, .12), a); [circle(W * (i + .5) / 9, FLOOR + 14, 7, GOLD, a * (.5 + .5 * math.sin(P.t * 4 + i))) for i in range(9)]; return FLOOR
@place
def space(a=1.0):
    """deep space with drifting stars; the floor stays empty."""
    y0 = TOP - 40
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, H - y0 + 40, 0, (.03, .035, .08), a)
    for i in range(90): r = random.Random(i); circle((r.random() * W - P.t * (8 + 20 * r.random())) % W, y0 + r.random() * (H - y0), 1.5 + 2.2 * r.random(), (.95, .95, 1), a * (.4 + .5 * abs(math.sin(P.t * 2 + i))))
    return FLOOR
@place
def lab(a=1.0):
    """workshop: shelves with parts, blueprint, bench lamps."""
    _wall((.10, .14, .17), a); _panel(W * .20, TOP + 130, 360, 190, (.12, .28, .50), a, 4, (.60, .68, .76), 8)
    if not P.glow:
        [ln(W * .20 - 160, TOP + 60 + 34 * i, W * .20 + 160, TOP + 60 + 34 * i, (.34, .52, .74), a, 2) for i in range(5)]; circle(W * .17, TOP + 130, 46, (.12, .28, .50), a); ln(W * .17 - 46, TOP + 130, W * .17 + 150, TOP + 130, (.80, .88, .95), a, 5)
        for j in (0, 1):
            yy = TOP + 80 + 120 * j; frect(W * .60, yy, W * .36, 14, 0, (.46, .34, .22), a)
            for i in range(7): r = random.Random(i + 9 * j); w = r.uniform(34, 70); h = r.uniform(30, 74); frect(W * .61 + i * W * .05, yy - h, w, h, 6, ((.76, .40, .30), (.36, .60, .56), (.80, .66, .34), (.44, .50, .62))[(i + j) % 4], a)
    lampglow(W * .5, TOP - 20, 420, a); return FLOOR
@place
def zoo(a=1.0):
    """penguin yard: painted ice wall, pool, rail, trees behind, daylight."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .22, .34, .50); g.add_color_stop_rgb(1, .56, .70, .80); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(12): r = random.Random(i * 5); circle(i * 175 + r.uniform(-30, 30) + 4 * math.sin(P.t + i), y0 + r.uniform(150, 200), r.uniform(100, 140), ((.18, .34, .28), (.14, .28, .24))[i % 2], a)
    for i, (x, h) in enumerate(((-40, 210), (210, 270), (520, 200), (820, 250), (1180, 190), (1450, 260), (1750, 220))): c.new_path(); c.move_to(x - 60, FLOOR); c.line_to(x - 10, FLOOR - h); c.line_to(x + 180, FLOOR - h - 24); c.line_to(x + 330, FLOOR); c.close_path(); rgba(((.66, .74, .82), (.58, .68, .78))[i % 2], a); c.fill()
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.40, .46, .54), a); frect(-40, FLOOR + 90, W + 80, H, 0, (.12, .34, .48), a); [ln((i * 263 + 40 * math.sin(P.t + i)) % W, FLOOR + 130 + 34 * (i % 4), (i * 263 + 40 * math.sin(P.t + i)) % W + 110, FLOOR + 130 + 34 * (i % 4), (.50, .72, .82), a * .5, 6) for i in range(12)]
    return FLOOR
@place
def glade(a=1.0, snow=0):
    """sunny wood with a stream running through it, long grass, light beams."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .16, .28, .24); g.add_color_stop_rgb(1, .52, .62, .36); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(11): r = random.Random(i * 11); x = i * 190 - 30 + r.uniform(-40, 40); w = r.uniform(26, 48); frect(x, y0, w, FLOOR - y0, 0, (.20, .22, .16), a); circle(x + 10 + 5 * math.sin(P.t + i), y0 + 76, r.uniform(90, 126), ((.16, .32, .20), (.20, .38, .22))[i % 2], a)
    for i in range(3): x = 360 + 560 * i + 12 * math.sin(P.t * .6 + i); c.new_path(); c.move_to(x, y0); c.line_to(x + 90, y0); c.line_to(x - 60, FLOOR); c.line_to(x - 260, FLOOR); c.close_path(); rgba((1, .95, .70), a * .13); c.fill()
    frect(-40, FLOOR - 26, W + 80, H, 0, (.24, .36, .18), a); frect(-40, FLOOR + 84, W + 80, 120, 0, (.30, .52, .58), a); [ln((i * 211 + 90 * P.t) % W, FLOOR + 104 + 22 * (i % 4), (i * 211 + 90 * P.t) % W + 90, FLOOR + 104 + 22 * (i % 4), (.70, .86, .88), a * .6, 5) for i in range(14)]
    [ln(i * 41 + 6, FLOOR - 20, i * 41 + 6 + 8 * math.sin(P.t * 1.6 + i), FLOOR - 50 - 22 * (i % 3), (.32, .48, .22), a, 7) for i in range(48)]
    return FLOOR
@place
def icebay(a=1.0):
    """cold bay: snowy mountains, grey sea, pebble beach."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .30, .40, .54); g.add_color_stop_rgb(1, .78, .82, .84); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i, (x, h, w) in enumerate(((180, 300, 420), (680, 360, 520), (1220, 320, 460), (1720, 370, 500))):
        c.new_path(); c.move_to(x - w, FLOOR - 90); c.line_to(x, FLOOR - 90 - h * .82); c.line_to(x + w, FLOOR - 90); c.close_path(); rgba(((.34, .42, .52), (.28, .36, .46))[i % 2], a); c.fill()
        c.new_path(); c.move_to(x - w * .32, FLOOR - 90 - h * .56); c.line_to(x, FLOOR - 90 - h * .82); c.line_to(x + w * .32, FLOOR - 90 - h * .56); c.line_to(x + w * .14, FLOOR - 90 - h * .62); c.line_to(x, FLOOR - 90 - h * .52); c.line_to(x - w * .14, FLOOR - 90 - h * .62); c.close_path(); rgba((.92, .95, .97), a); c.fill()
    frect(-40, FLOOR - 96, W + 80, 100, 0, (.24, .40, .50), a); [ln((i * 197 + 50 * math.sin(P.t * 1.2 + i)) % W, FLOOR - 84 + 13 * (i % 6), (i * 197 + 50 * math.sin(P.t * 1.2 + i)) % W + 90, FLOOR - 84 + 13 * (i % 6), (.74, .84, .88), a * .6, 4) for i in range(20)]
    frect(-40, FLOOR - 16, W + 80, H, 0, (.46, .46, .46), a)
    for i in range(70): r = random.Random(i); shape_ = r.uniform(12, 30); circle(r.uniform(0, W), FLOOR + r.uniform(10, 210), shape_, ((.54, .54, .54), (.38, .39, .42), (.60, .57, .52))[i % 3], a)
    return FLOOR
@place
def snowstation(a=1.0, name='STATION'):
    """tiny wooden halt in deep snow: hut, sign, track, falling snow, blue dusk."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .14, .20, .36); g.add_color_stop_rgb(1, .52, .60, .74); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(13): r = random.Random(i * 3); x = i * 160 - 20; h = r.uniform(170, 270); [(c.new_path(), c.move_to(x - 70 + 16 * k, FLOOR - 60 - h * .26 * k), c.line_to(x, FLOOR - 60 - h * .26 * k - h * .42), c.line_to(x + 70 - 16 * k, FLOOR - 60 - h * .26 * k), c.close_path(), rgba(((.20, .30, .38), (.26, .36, .44))[i % 2], a), c.fill()) for k in range(3)]
    frect(-40, FLOOR - 66, W + 80, H, 0, (.84, .89, .95), a); x = W * .84
    frect(x - 190, FLOOR - 330, 380, 330, 0, (.48, .34, .24), a); [ln(x - 190 + 38 * i, FLOOR - 330, x - 190 + 38 * i, FLOOR, (.40, .28, .20), a, 4) for i in range(11)]; frect(x - 60, FLOOR - 230, 120, 230, 2, (.30, .20, .15), a); frect(x + 86, FLOOR - 220, 74, 74, 2, (1, .84, .48), a); c.new_path(); c.move_to(x - 240, FLOOR - 320); c.line_to(x, FLOOR - 440); c.line_to(x + 240, FLOOR - 320); c.close_path(); rgba((.93, .96, 1), a); c.fill(); circle(x + 123, FLOOR - 183, 66, (1, .80, .40), a * .10)
    frect(-40, FLOOR + 20, W + 80, 14, 0, (.46, .50, .58), a); frect(-40, FLOOR + 74, W + 80, 16, 0, (.40, .44, .52), a); [frect(40 + 130 * i, FLOOR + 12, 40, 96, 3, (.44, .34, .28), a * .8) for i in range(15)]
    for i in range(70): r = random.Random(i + 50); circle((r.random() * W + 40 * math.sin(P.t + i)) % W, y0 + (r.random() * (H - y0) + P.t * r.uniform(60, 130)) % (H - y0), r.uniform(3, 7), WHITE, a * .8)
    return FLOOR

def terrace(a=1.0, lit=None):
    """brick terrace street before dawn; lit = the window (0-5) that is on. Window i is at x = 250 + 300 * i, y = 440."""
    y0 = TOP - 40; c = P.c; o = FLOOR - 780
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .08, .10, .22); g.add_color_stop_rgb(1, .24, .26, .40); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill()
    for i in range(7):
        x = 100 + 300 * i - 150; frect(x, 350 + o, 300, 430, 0, ((.36, .22, .20), (.32, .20, .19))[i % 2], a); c.new_path(); c.move_to(x - 6, 352 + o); c.line_to(x + 60, 310 + o); c.line_to(x + 240, 310 + o); c.line_to(x + 306, 352 + o); c.close_path(); rgba((.18, .17, .22), a); c.fill(); frect(x + 206, 300 + o, 44, 40, 2, (.28, .18, .17), a)
        on = lit == i; frect(x + 100, 380 + o, 100, 120, 3, (.70, .66, .60), a); frect(x + 108, 388 + o, 84, 104, 2, (1, .86, .52) if on else (.12, .15, .24), a); ln(x + 150, 388 + o, x + 150, 492 + o, (.70, .66, .60), a, 6); ln(x + 108, 440 + o, x + 192, 440 + o, (.70, .66, .60), a, 6)
        frect(x + 106, 600 + o, 88, 180, 3, ((.20, .34, .34), (.34, .22, .18), (.22, .26, .40))[i % 3], a); circle(x + 180, 700 + o, 6, (.86, .72, .36), a)
        if on: lampglow(x + 150, 440 + o, 190, .5 * a)
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.15, .16, .20), a); ln(-40, FLOOR + 3, W + 40, FLOOR + 3, (.34, .35, .40), a, 7)
    return FLOOR
def mine(a=1.0, dark=0.0):
    """rough rock tunnel with timber props and lamps."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, H - y0 + 40, 0, (.20, .15, .13), a); r = random.Random(4)
    for i in range(46): x, y = r.uniform(-20, W), r.uniform(y0, FLOOR); q = r.uniform(40, 120); c.new_path(); [c.line_to(x + q * math.cos(k * 1.26 + i), y + q * .6 * math.sin(k * 1.26 + i)) for k in range(5)]; c.close_path(); rgba(((.26, .19, .16), (.17, .13, .11), (.30, .22, .18))[i % 3], a * .8); c.fill()
    c.new_path(); c.move_to(-40, y0); [c.line_to(-40 + 100 * i, y0 + 26 + 34 * (i % 2) + r.uniform(0, 26)) for i in range(21)]; c.line_to(W + 40, y0); c.close_path(); rgba((.10, .08, .07), a); c.fill()
    for x in (130, 1790): frect(x - 24, y0 + 30, 48, FLOOR - y0 - 30, 4, (.42, .29, .18), a)
    for x in (560, 1360): ln(x, y0, x, y0 + 60, (.10, .10, .10), a, 5); circle(x, y0 + 72, 16, (1, .88, .56), a); lampglow(x, y0 + 100, 340, a * (.55 + .06 * math.sin(P.t * 7 + x)))
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.13, .10, .09), a); [circle(i * 103 + 20, FLOOR + 14 + 20 * (i % 3), 9 + 5 * (i % 2), (.27, .21, .18), a) for i in range(19)]
    return FLOOR
def subway(a=1.0):
    """tiled station hall: pillars, a train window band, an exit sign."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, FLOOR - y0, 0, (.22, .26, .30), a); [ln(-40, y0 + 48 * i, W + 40, y0 + 48 * i, (.17, .20, .24), a, 3) for i in range(11)]; [ln(80 * i, y0, 80 * i, FLOOR, (.17, .20, .24), a, 3) for i in range(25)]
    frect(-40, y0 + 60, W + 80, 26, 0, (.70, .30, .24), a)
    for x in (60, 660, 1260, 1860): frect(x - 40, y0, 80, FLOOR - y0, 0, (.42, .45, .48), a); frect(x - 40, y0, 18, FLOOR - y0, 0, (.52, .55, .58), a)
    for x in (360, 960, 1560): frect(x - 130, y0 + 8, 260, 14, 5, (.94, .96, 1), a); lampglow(x, y0 + 30, 300, a * .5, (.86, .92, 1))
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.20, .21, .24), a); ln(-40, FLOOR + 3, W + 40, FLOOR + 3, (.86, .72, .26), a, 9)
    return FLOOR

def parliament(a=1.0, drip=0.0):
    """green benches, tall windows on the river with heavy curtains; drip 0-1 = curtains soaked in lime."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, FLOOR - y0, 0, (.24, .17, .12), a); [frect(x, y0, 10, FLOOR - y0, 0, (.32, .23, .16), a) for x in range(0, W, 120)]
    for x in (520, 1400):
        frect(x - 130, y0 + 20, 260, 270, 4, (.60, .66, .44), a); ln(x, y0 + 20, x, y0 + 290, (.42, .30, .18), a, 9); ln(x - 130, y0 + 150, x + 130, y0 + 150, (.42, .30, .18), a, 9)
        for s_ in (-1, 1): frect(x + s_ * 128 - 52, y0 + 6, 104, 340, 10, lerpc((.52, .14, .18), (.62, .62, .52), drip), a); [ln(x + s_ * 128 - 34 + 24 * i, y0 + 14, x + s_ * 128 - 34 + 24 * i, y0 + 336, (.30, .08, .11), a * .6, 6) for i in range(4)]
        if drip > 0: [shape_drop(x + s_ * 128 - 34 + 24 * i, y0 + 350 + ((P.t * 160 + i * 53 + x) % 120), 9, (.86, .92, .70), a * drip) for s_ in (-1, 1) for i in range(4)]
        ln(x - 200, y0 + 6, x + 200, y0 + 6, (.76, .60, .28), a, 13)
    frect(-40, FLOOR - 110, W + 80, 110, 6, (.12, .32, .22), a); [ln(x, FLOOR - 110, x, FLOOR, (.08, .24, .16), a, 6) for x in range(60, W, 150)]; frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.15, .11, .09), a)
    return FLOOR
def lerpc(p, q, u): return tuple(lerp(i, j, max(0, min(1, u))) for i, j in zip(p, q))
def shape_drop(x, y, r, col, a=1.0): circle(x, y, r, col, a); c = P.c; c.new_path(); c.move_to(x - r * .9, y - r * .3); c.line_to(x, y - r * 2.2); c.line_to(x + r * .9, y - r * .3); c.close_path(); rgba(col, a); c.fill()
def sewer(a=1.0):
    """inside a round brick sewer, clean water running along the floor."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, H - y0 + 40, 0, (.42, .25, .19), a)
    for j in range(9):
        for i in range(17): frect(i * 124 - 60 * (j % 2) - 20, y0 + j * 53, 116, 45, 4, ((.50, .31, .23), (.46, .28, .21), (.54, .34, .25))[(i * 5 + j * 3) % 3], a)
    [circle(960, FLOOR - 40, r, (.10, .07, .07), a * k) for r, k in ((330, .35), (290, .5), (250, 1))]; c.new_path(); c.arc(960, FLOOR - 40, 330, 0, 7); rgba((.62, .40, .30), a); c.set_line_width(26); c.stroke()
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.16, .34, .42), a); [ln((i * 233 + 160 * P.t) % (W + 200) - 100, FLOOR + 24 + 26 * (i % 4), (i * 233 + 160 * P.t) % (W + 200) + 20, FLOOR + 24 + 26 * (i % 4), (.54, .74, .82), a * .8, 6) for i in range(12)]
    for x in (330, 1590): circle(x, y0 + 90, 18, (1, .86, .5), a); lampglow(x, y0 + 100, 300, a * .6)
    return FLOOR
def barbershop(a=1.0):
    """small bright Japanese-style shop: mirrors, shelf, signal lamp."""
    y0 = TOP - 40
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, FLOOR - y0, 0, (.20, .27, .33), a); [ln(-40, y0 + 90 * i, W + 40, y0 + 90 * i, (.24, .32, .38), a, 4) for i in range(6)]
    for x in (420, 960, 1500): frect(x - 150, y0 + 40, 300, 260, 12, (.72, .78, .84), a); frect(x - 136, y0 + 54, 272, 232, 8, (.40, .52, .62), a); ln(x - 90, y0 + 240, x + 10, y0 + 80, WHITE, a * .35, 16); frect(x - 170, y0 + 330, 340, 18, 4, (.80, .84, .88), a); [frect(x - 130 + 46 * i, y0 + 330 - 44 - 10 * (i % 2), 28, 44 + 10 * (i % 2), 5, ((.86, .36, .34), (.36, .64, .84), (.94, .76, .34), (.48, .72, .52))[i % 4], a) for i in range(5)]
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.16, .18, .21), a); ln(-40, FLOOR + 3, W + 40, FLOOR + 3, (.46, .54, .60), a, 7)
    return FLOOR
def coffeebar(a=1.0):
    """Italian bar: bottles on lit shelves, a brass espresso machine at the back, warm light. Put counter() in front."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, FLOOR - y0, 0, (.30, .17, .12), a)
    for j in range(2):
        yy = y0 + 130 + 130 * j; frect(120, yy, 760, 14, 3, (.62, .42, .24), a); [(frect(150 + 58 * i, yy - 78 - 12 * (i % 3), 30, 78 + 12 * (i % 3), 8, ((.34, .56, .38), (.74, .40, .22), (.82, .70, .40), (.42, .34, .54), (.72, .24, .26))[(i + 2 * j) % 5], a), frect(159 + 58 * i, yy - 104 - 12 * (i % 3), 12, 30, 3, (.86, .80, .66), a)) for i in range(12)]
    for x in (500, 1420): lampglow(x, y0 + 60, 460, a * .8); ln(x, y0, x, y0 + 36, (.2, .14, .1), a, 6); c.new_path(); c.move_to(x - 56, y0 + 84); c.line_to(x + 56, y0 + 84); c.line_to(x + 20, y0 + 34); c.line_to(x - 20, y0 + 34); c.close_path(); rgba((.90, .66, .28), a); c.fill()
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.17, .11, .09), a); ln(-40, FLOOR + 3, W + 40, FLOOR + 3, (.58, .40, .24), a, 7)
    return FLOOR

def ridge(a=1.0, cut=0.0, t=0.0):
    """dry Indian hills, a rocky ridge across the middle; cut 0-1 opens a road through it."""
    c = P.c; y0 = TOP - 40
    if P.glow: return FLOOR
    c.save(); c.rectangle(-40, y0, W + 80, H); c.clip(); g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgba(0, .42, .30, .42, a); g.add_color_stop_rgba(1, .96, .68, .40, a); c.set_source(g); c.paint(); circle(1560, FLOOR - 310, 70, (1, .86, .56), a); c.restore()
    c.new_path(); c.move_to(-40, FLOOR); [c.line_to(x, FLOOR - y) for x, y in ((-40, 140), (200, 180), (420, 120), (1500, 140), (1720, 190), (W + 40, 140), (W + 40, 0))]; c.close_path(); rgba((.62, .42, .32), a); c.fill()
    L = ((620, FLOOR), (680, FLOOR - 220), (740, FLOOR - 320), (830, FLOOR - 400), (960, FLOOR - 450)); R = ((960, FLOOR - 450), (1080, FLOOR - 420), (1180, FLOOR - 340), (1260, FLOOR - 260), (1340, FLOOR)); d = 105 * cut
    for pts, s_, col in ((L, -1, (.52, .36, .28)), (R, 1, (.46, .31, .25))):
        c.new_path(); c.move_to(pts[0][0] + 0, pts[0][1]); [c.line_to(x + s_ * d * (1 if abs(x - 960) < 5 else 0), y) for x, y in pts]
        if s_ < 0: c.line_to(960 - d, FLOOR)
        else: c.line_to(960 + d, FLOOR)
        c.close_path(); rgba(col, a); c.fill()
    for x, y, r in ((760, 560, 46), (850, 470, 38), (720, 690, 52), (1130, 520, 44), (1210, 640, 54), (1120, 700, 40), (830, 640, 40)):
        y += FLOOR - 780
        if abs(x - 960) > d + r: c.new_path(); [c.line_to(x + r * math.cos(k * 1.05 + x) * (1 if k % 2 else .75), y + r * .7 * math.sin(k * 1.05 + x)) for k in range(6)]; c.close_path(); rgba((.62, .45, .35), a); c.fill()
    if cut > .02: c.new_path(); c.move_to(960 - d, FLOOR); c.line_to(960 - d * .5, FLOOR - 140); c.line_to(960 + d * .5, FLOOR - 140); c.line_to(960 + d, FLOOR); c.close_path(); rgba((.80, .62, .44), a); c.fill()
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.44, .30, .23), a); ln(-40, FLOOR + 3, W + 40, FLOOR + 3, (.66, .47, .35), a, 7)
    return FLOOR
def bigcave(a=1.0, t=0.0, trees=1.0):
    """inside a giant cave: hole in the roof, sunbeam, a jungle and a river on the floor."""
    c = P.c; y0 = TOP - 40
    if P.glow: return FLOOR
    frect(-40, y0, W + 80, H - y0 + 40, 0, (.13, .15, .19), a); c.new_path(); c.move_to(-40, y0); [c.line_to(x, y0 + 60 + 90 * abs(math.sin(x * .0061)) + 30 * math.sin(x * .021)) for x in range(-40, W + 41, 40)]; c.line_to(W + 40, y0); c.close_path(); rgba((.08, .09, .12), a); c.fill()
    circle(1160, y0 + 26, 1, (.9, .96, 1), a); c.save(); c.translate(1160, y0 + 34); c.scale(230, 56); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); rgba((.82, .93, .98), a); c.fill()
    c.new_path(); c.move_to(950, y0 + 40); c.line_to(1370, y0 + 40); c.line_to(1620, FLOOR); c.line_to(700, FLOOR); c.close_path(); g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgba(0, .86, .95, 1, .55 * a); g.add_color_stop_rgba(1, .86, .95, .8, .10 * a); c.set_source(g); c.fill()
    for x, h_ in ((120, 300), (260, 210), (1700, 330), (1830, 220)): c.new_path(); c.move_to(x - 90, FLOOR); c.line_to(x - 20, FLOOR - h_); c.line_to(x + 26, FLOOR - h_ * .9); c.line_to(x + 100, FLOOR); c.close_path(); rgba((.24, .26, .32), a); c.fill()
    if trees > 0:
        for i in range(11): x = 760 + 82 * i; h_ = (90 + 60 * abs(math.sin(i * 2.1))) * trees; ln(x, FLOOR, x + 4 * math.sin(t * 2 + i), FLOOR - h_, (.36, .27, .18), a, 9); circle(x + 4 * math.sin(t * 2 + i), FLOOR - h_, 40 * trees, ((.20, .50, .30), (.28, .60, .34), (.16, .42, .28))[i % 3], a)
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.14, .22, .22), a); frect(-40, FLOOR + 40, W + 80, 60, 0, (.20, .46, .56), a); [ln((i * 260 + 190 * t) % (W + 160) - 100, FLOOR + 56 + 14 * (i % 3), (i * 260 + 190 * t) % (W + 160), FLOOR + 56 + 14 * (i % 3), (.66, .86, .92), a * .8, 5) for i in range(9)]
    return FLOOR
def lava(a=1.0, t=0.0, fill=0.0):
    """black lava field under a pale Icelandic sky; fill 0-1 = the milky blue lagoon rising."""
    c = P.c; y0 = TOP - 40
    if P.glow: return FLOOR
    c.save(); c.rectangle(-40, y0, W + 80, H); c.clip(); g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgba(0, .20, .30, .44, a); g.add_color_stop_rgba(1, .66, .74, .82, a); c.set_source(g); c.paint(); c.restore()
    c.new_path(); c.move_to(-40, FLOOR); [c.line_to(x, FLOOR - y) for x, y in ((-40, 180), (180, 240), (330, 300), (520, 190), (800, 140), (1240, 160), (1480, 250), (1620, 300), (1800, 210), (W + 40, 180), (W + 40, 0))]; c.close_path(); rgba((.30, .36, .46), a); c.fill()
    c.new_path(); c.move_to(-40, H + 40); [c.line_to(x, FLOOR - 26 - 28 * abs(math.sin(x * .017)) - 16 * abs(math.sin(x * .043))) for x in range(-40, W + 41, 24)]; c.line_to(W + 40, H + 40); c.close_path(); rgba((.12, .12, .15), a); c.fill()
    if fill > 0: yy = FLOOR + 120 - 126 * fill; frect(-40, yy, W + 80, H - yy + 40, 0, (.52, .80, .90), a); ln(-40, yy, W + 40, yy, (.88, .97, 1), a, 8); [ln((i * 271 + 60 * t) % (W + 200) - 100, yy + 22 + 22 * (i % 4), (i * 271 + 60 * t) % (W + 200) + 20, yy + 22 + 22 * (i % 4), (.84, .96, 1), a * .8, 6) for i in range(12)]; [glowpuff((i * 237 + 40 * t) % (W + 100) - 50, yy - 20 - 24 * (i % 3), 60, a * .22 * fill) for i in range(9)]
    return FLOOR
def glowpuff(x, y, r, a): c = P.c; g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, .94, .97, 1, a * 1.6); g.add_color_stop_rgba(1, .94, .97, 1, 0); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def mexico(a=1.0):
    """warm Mexican plain with a volcano and cactus, for the pyramid that looks like a hill."""
    c = P.c; y0 = TOP - 40
    if P.glow: return FLOOR
    c.save(); c.rectangle(-40, y0, W + 80, H); c.clip(); g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgba(0, .22, .24, .44, a); g.add_color_stop_rgba(1, .96, .70, .50, a); c.set_source(g); c.paint(); c.restore()
    for i in range(4): cx = (i * 560 + 70 * P.t) % (W + 400) - 200; [frect(cx + dx, FLOOR - 430 + 46 * (i % 3) + dy, ww, 34, 17, (.98, .84, .74), a * .55) for dx, dy, ww in ((0, 0, 210), (40, -22, 120), (70, 20, 170))]
    c.new_path(); c.move_to(1180, FLOOR); c.line_to(1540, FLOOR - 350); c.line_to(1610, FLOOR - 350); c.line_to(W + 60, FLOOR); c.close_path(); rgba((.42, .34, .48), a); c.fill(); c.new_path(); c.move_to(1494, FLOOR - 300); c.line_to(1540, FLOOR - 350); c.line_to(1610, FLOOR - 350); c.line_to(1652, FLOOR - 302); c.line_to(1600, FLOOR - 314); c.line_to(1560, FLOOR - 290); c.close_path(); rgba((.95, .95, .98), a); c.fill()
    frect(-40, FLOOR, W + 80, H - FLOOR + 40, 0, (.40, .30, .20), a); ln(-40, FLOOR + 3, W + 40, FLOOR + 3, (.60, .46, .30), a, 7)
    return FLOOR
@place
def farisle(a=1.0, t=0.0, erupt=0.0, big=1.0, vx=None):
    """Tristan da Cunha: one snow-topped volcano alone in a wide sea, green shore along the front."""
    from props import volcano
    y = sea(a, .30 + .5 * erupt)
    if P.glow: return FLOOR
    volcano(W * .60 if vx is None else vx, y + 16, 1150 * big, a, t, erupt); waves(y + 14, (.16, .36, .48), a, 9, .8, 1); c = P.c; c.new_path(); c.move_to(-40, FLOOR - 6); c.curve_to(W * .3, FLOOR - 26, W * .7, FLOOR + 6, W + 40, FLOOR - 12); c.line_to(W + 40, H + 40); c.line_to(-40, H + 40); c.close_path(); rgba((.24, .40, .24), a); c.fill()
    [ln(i * 47 + 5, FLOOR + 6, i * 47 + 5 + 8 * math.sin(P.t * 1.8 + i), FLOOR - 26 - 14 * (i % 3), (.36, .54, .30), a, 7) for i in range(42)]; return FLOOR
@place
def socotra(a=1.0, t=0.0, trees=1.0):
    """dry rocky plateau over the sea with umbrella-shaped trees in the distance."""
    from props import dragontree
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .16, .34, .48); g.add_color_stop_rgb(1, .92, .74, .54); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); frect(-40, FLOOR - 150, W + 80, 160, 0, (.24, .52, .60), a)
    poly([(-40, FLOOR), (-40, FLOOR - 190), (240, FLOOR - 230), (520, FLOOR - 120), (820, FLOOR - 70), (1200, FLOOR - 96), (1500, FLOOR - 210), (W + 40, FLOOR - 180), (W + 40, FLOOR)], (.62, .44, .34), a, 0, (.62, .44, .34)); [dragontree(x, FLOOR - d, h, a * .9, P.t + x) for x, d, h in ((120, 150, 190), (1700, 150, 210), (1490, 160, 150))] if trees > 0 else None
    c.rectangle(-40, FLOOR - 24, W + 80, H); rgba((.74, .56, .40), a); c.fill(); [shape_stone((i * 211 + 60) % W, FLOOR + 40 + 52 * (i % 4), 34 + 9 * (i % 3), a) for i in range(14)]; return FLOOR
def shape_stone(x, y, r, a): oval_(x, y, r, r * .42, (.60, .44, .32), a)
@place
def bush(a=1.0):
    """Australian bush at golden hour: gum trees, dry grass, red earth."""
    y0 = TOP - 40; c = P.c
    if P.glow: return FLOOR
    g = cairo.LinearGradient(0, y0, 0, FLOOR); g.add_color_stop_rgb(0, .22, .30, .44); g.add_color_stop_rgb(1, .94, .70, .44); c.rectangle(-40, y0, W + 80, FLOOR - y0); c.set_source(g); c.fill(); poly([(-40, FLOOR), (-40, FLOOR - 130), (400, FLOOR - 170), (900, FLOOR - 120), (1400, FLOOR - 180), (W + 40, FLOOR - 130), (W + 40, FLOOR)], (.46, .44, .36), a, 0, (.46, .44, .36))
    for x, h in ((90, 400), (640, 350), (1330, 380), (1820, 410)):
        ln(x, FLOOR, x + 14, FLOOR - h * .86, (.82, .76, .66), a, 30); ln(x + 8, FLOOR - h * .5, x + 90, FLOOR - h * .84, (.76, .70, .60), a, 18); [oval_(x + dx + 5 * math.sin(P.t + dx), FLOOR - h * dy, 92, 40, ((.40, .50, .34), (.34, .44, .30))[i % 2], a) for i, (dx, dy) in enumerate(((-50, .90), (40, .98), (110, .88)))]
    frect(-40, FLOOR - 20, W + 80, H, 0, (.62, .38, .24), a); [ln(i * 53, FLOOR + 4, i * 53 + 12 * math.sin(P.t * 1.7 + i), FLOOR - 40 - 16 * (i % 3), (.84, .68, .38), a, 6) for i in range(38)]; return FLOOR
@place
def queue_bank(a=1.0):
    """dusty city street with a bank front on the right."""
    street(a)
    if P.glow: return FLOOR
    frect(W * .70, FLOOR - 400, W * .30 + 40, 400, 0, (.70, .64, .54), a); frect(W * .69, FLOOR - 420, W * .32, 34, 0, (.54, .48, .40), a); [frect(W * .72 + i * 150, FLOOR - 330, 34, 330, 4, (.84, .79, .70), a) for i in range(5)]; frect(W * .775, FLOOR - 230, 100, 230, 4, (.24, .20, .18), a); text('BANK', W * .85, FLOOR - 362, 74, (.26, .20, .16), a); return FLOOR
LOOKS.update({
 'islander': ((.30, .44, .62), (.40, .34, .30), (.46, .30, .18), 'beanie'),
 'islewife': ((.72, .34, .34), (.34, .34, .46), (.40, .24, .14), 'bun'),
 'fisher':   ((.88, .70, .24), (.28, .32, .42), (.30, .30, .34), 'beanie'),
 'labcoat':  ((.90, .92, .94), (.30, .34, .44), (.30, .20, .14), 'short'),
 'labwoman': ((.88, .90, .93), (.34, .30, .42), (.22, .14, .12), 'bun'),
 'socotri':  ((.92, .90, .84), (.62, .50, .38), (.90, .88, .82), 'beanie', (.60, .42, .30)),
 'tuvaluan': ((.94, .62, .24), (.24, .44, .52), (.12, .09, .09), 'short', (.60, .42, .30)),
 'tuvaluan2': ((.30, .62, .60), (.62, .30, .34), (.12, .09, .09), 'bun', (.58, .40, .28)),
 'harare':   ((.36, .52, .40), (.30, .30, .38), (.10, .08, .08), 'short', (.46, .31, .22)),
 'harare2':  ((.84, .58, .24), (.44, .28, .42), (.10, .08, .08), 'bun', (.50, .34, .24)),
 'harare3':  ((.42, .46, .70), (.36, .32, .30), (.10, .08, .08), 'cap', (.42, .28, .20)),
 'adams':    ((.46, .54, .38), (.40, .36, .32), (.44, .32, .22), 'short'),
 'juliet':   ((.86, .48, .44), (.40, .40, .56), (.60, .40, .22), 'long'),
 'rosamond': ((.92, .76, .36), (.42, .50, .42), (.56, .36, .20), 'bun'),
 'volunteer': ((.52, .62, .78), (.34, .34, .40), (.32, .22, .14), 'short'),
})
