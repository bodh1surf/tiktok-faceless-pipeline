"""Picture sheet of every pose, look, place and object.  python3 people_demo.py [out.png]   (run from pipeline/bold)"""
import sys; OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/people.png'; sys.argv = sys.argv[:1]
from people import *; from props import *; from PIL import Image
def poses(names):
    def f():
        for i, n in enumerate(names): x = 160 + i * 270; person(x, FLOOR, 420, n, 'you' if i % 2 else 'white'); text(n, x, FLOOR + 70, 60)
    return f
def looks():
    for i, n in enumerate(LOOKS): person(70 + i * 1880 / len(LOOKS), FLOOR, 330 if n == 'kid' else 420, 'talk' if i % 2 else 'stand', look=n, face=1 if i % 3 else -1); text(n, 70 + i * 1880 / len(LOOKS), FLOOR + 70, 40)
def row(*items):
    def f():
        n = len(items)
        for i, (nm, d) in enumerate(items): x = W * (i + .5) / n; d(x); text(nm, x, FLOOR + 80, 56, GOLD)
    return f
def bed(): x, y = bedroom(); lie(x, y, 520)
def sh(): d = shop('CORNER SHOP'); person(330, FLOOR, 420, 'point', 'you'); person(d, FLOOR, 330, 'stand', look='man')
def cr(): classroom('2 + 2 = ?'); desk(1350, laptop=True); person(1250, FLOOR, 400, 'sit', look='kid'); person(420, FLOOR, 420, 'phone', 'you')
def off(): office(); desk(960, w=460, laptop=True); chair(700); person(700, FLOOR, 400, 'sit', 'you'); person(1500, FLOOR, 420, 'refuse', look='boss', face=-1)
def stre(): street(); person(700, FLOOR, 420, 'run', 'you'); person(1300, FLOOR, 420, 'slump', look='gran')
def kit(): y = kitchen(); person(900, FLOOR, 420, 'carry', look='mom')
def lr(): livingroom(); sofa(620, FLOOR, 620); person(620, FLOOR, 420, 'sit', 'you'); tv(1450, FLOOR, 520, 1, .5)
def di(): diner(); person(900, FLOOR, 420, 'cheer', look='woman')
def tr(): train(1, 1.0); person(500, FLOOR, 400, 'sit', 'you'); person(1300, FLOOR, 420, 'phone', look='woman')
P1 = row(('shoes', lambda x: shoes(x, FLOOR, 330)), ('wallet', lambda x: wallet(x, FLOOR, 330, cash=2)), ('wallet+photo', lambda x: wallet(x, FLOOR, 330, pic=True)), ('groceries', lambda x: groceries(x, FLOOR, 230)), ('plates', lambda x: plates(x, FLOOR, 260)))
P2 = row(('van', lambda x: van(x, FLOOR, 600)), ('car2', lambda x: car2(x, FLOOR, 520)), ('sink', lambda x: sink(x, FLOOR - 100, 380, t=1)))
P3 = row(('tin', lambda x: tin(x, FLOOR, 330)), ('tin open', lambda x: tin(x, FLOOR, 330, openp=1)), ('receipt', lambda x: receipt(x, FLOOR, 190)), ('photo', lambda x: photo(x, FLOOR, 240, who='mom', person=person)), ('meal', lambda x: meal(x, FLOOR, 330)))
P4 = row(('remote', lambda x: remote(x, FLOOR, 110)), ('cal_page', lambda x: cal_page(x, FLOOR - 160, 280, big='27')), ('cal_stack', lambda x: cal_stack(x, FLOOR, 190, 14, big='27')), ('key', lambda x: key(x, FLOOR - 120, 280)), ('pencil', lambda x: pencil(x, FLOOR - 120, 320, rot=-.4)), ('mug', lambda x: mug(x, FLOOR, 190, t=1)))
P5 = row(('tshirt', lambda x: tshirt(x, FLOOR, 330, print_='1')), ('note', lambda x: note(x, FLOOR - 120, 290)), ('gift', lambda x: gift(x, FLOOR, 230)), ('phone_call', lambda x: phone_call(x, FLOOR, 190, t=.1)), ('building', lambda x: building(x, FLOOR, 250, 6, name='HQ')), ('table', lambda x: table(x, FLOOR, 280)))
R1 = row(('tome', lambda x: tome(x, FLOOR, 220, title='LITTLE|HOUSE', art='cabin')), ('tome pot', lambda x: tome(x, FLOOR, 220, title='COOKING', art='pot', col=(.70, .24, .22), thick=.3)), ('books', lambda x: books(x, FLOOR, 260, 5)), ('notebook', lambda x: notebook(x, FLOOR - 130, 330, u=.7)), ('mailbox', lambda x: mailbox(x, FLOOR, 240)))
R2 = row(('stove+pan', lambda x: pan(x, stove(x, FLOOR, 270, t=1), 210, burn=1, t=1)), ('chicken', lambda x: chicken(x, FLOOR, 280, t=1)), ('eggs', lambda x: eggs(x, FLOOR, 360, t=1)), ('cupdown', lambda x: cupdown(x, FLOOR, 200)), ('tipjar', lambda x: tipjar(x, FLOOR, 200)))
R3 = row(('trunk', lambda x: trunk(x, FLOOR, 300, openp=1)), ('signpost', lambda x: signpost(x, FLOOR, 290, 'TALK')), ('papers', lambda x: papers(x, FLOOR - 130, 150)), ('medal', lambda x: medal(x, FLOOR - 80, 170)), ('plant', lambda x: plant(x, FLOOR, 190)))
R4 = row(('newspaper', lambda x: newspaper(x, FLOOR - 160, 230, head='DAILY')), ('dog', lambda x: dog(x, FLOOR, 330, t=1)), ('huddle', lambda x: person(x, FLOOR, 520, 'huddle', look='poor')), ('write', lambda x: person(x, FLOOR, 460, 'write', look='gran')))
def fa(): farm(); person(700, FLOOR, 420, 'walk', look='gran')
def ca(): dx = campus(); person(dx, FLOOR, 460, 'huddle', look='poor'); person(500, FLOOR, 420, 'run', look='student')
def ha(): hall(); person(960, FLOOR, 420, 'cheer', look='chef')
def ho(): hospital(); person(700, FLOOR, 420, 'carry', look='nurse')
def pa(): park(); person(800, FLOOR, 420, 'walk', look='worker')
SHEETS = [poses(list(POSES)[:7]), poses(list(POSES)[7:]), looks, P1, P2, P3, P4, P5, bed, sh, cr, off, stre, kit, lr, tr, di, R1, R2, R3, R4, fa, ca, ha, ho, pa]
ims = []
for f in SHEETS:
    m = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); P.c = cairo.Context(m); P.c.set_source_rgb(.03, .035, .04); P.c.paint(); P.t = 1.0; P.glow = False; f(); m.write_to_png('/tmp/_s.png'); ims.append(Image.open('/tmp/_s.png').convert('RGB').resize((960, 540), Image.LANCZOS))
S = Image.new('RGB', (1920, 540 * ((len(ims) + 1) // 2)))
for i, im in enumerate(ims): S.paste(im, (i % 2 * 960, i // 2 * 540))
S.save(OUT); print('wrote', OUT)
