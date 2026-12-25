"""Everything a review would catch, before the 5-minute render.  python3 tools/precheck.py <id> [folder=/tmp/pre]      (about 20 s, bold look)
Runs the layout check (small labels included) and the "nothing still for 0.8 s" check straight from the scenes file, and writes three pictures:
 <id>-phone.jpg   the end of every line at real phone size: look at this first    <id>-stills.jpg  the same moments, big
 <id>-blind.jpg   captions cut off and shuffled, for the blind picture test (answers in <id>-blind.key)
Send the Reviewer these pictures. Render only when the stills are passed: a fault fixed here costs seconds, after a render it costs a whole round."""
import json, os, random, subprocess, sys, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T0 = time.time()
vid = sys.argv[1]; out = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else '/tmp/pre'); os.makedirs(out, exist_ok=True)
vdir = f'{R}/pipeline/v2/{vid}'; mod = f'scenes_{vid}'
sys.path[:0] = [f'{R}/pipeline/bold', f'{R}/tools']; sys.argv = ['x', vdir, mod]
import cairo, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw
import bkit as K, engine as E, phonesheet
SC = 6
def init(): E.setup(vdir, mod)
def small(i):
    m = cairo.ImageSurface(cairo.FORMAT_RGB24, K.W // SC, K.H // SC); m.set_device_scale(1 / SC, 1 / SC); K.P.c = cairo.Context(m); E.draw(i / 10, False); m.flush()
    a = np.ndarray((K.H // SC, m.get_stride() // 4, 4), np.uint8, m.get_data())[:, :K.W // SC, :3]; return (a @ np.array([.114, .587, .299])).astype(np.float32)
def big(t): return E.frame_bytes(int(t * K.FPS))
def main():
    lay = subprocess.Popen([sys.executable, f'{R}/tools/layoutcheck.py', vid], stdout=subprocess.PIPE, text=True)
    total = E.setup(vdir, mod); W = json.load(open(f'{vdir}/words.json')); lines = [l for l in W if l]; ts = [0.0, .5] + [max(0, l[-1]['e'] - .1) for l in lines]
    with Pool(os.cpu_count(), init) as p: big_ = p.map_async(big, ts, 1); g = p.map(small, range(int(total * 10)), 8); big_ = big_.get()
    still = [float(np.abs(b - a).mean()) < .6 for a, b in zip(g, g[1:])]; runs, i = [], 0
    while i < len(still):
        j = i
        while j < len(still) and still[j]: j += 1
        if j - i > 8: runs.append(f'{i / 10:.1f}-{j / 10:.1f} s')
        i = max(j, i + 1)
    f = [Image.fromarray(np.ascontiguousarray(np.frombuffer(b, np.uint8).reshape(K.H, K.W, 3)[:, :, ::-1])) for b in big_]
    share = sum(still) / len(still); bad = bool(runs) or share >= .10
    print(lay.communicate()[0].strip()); print('FAIL' if bad else 'PASS', f'M5 still {share:.2f} of the time, nothing moves at: {", ".join(runs) or "never"}')
    n = len(f); cols = 6; S = Image.new('RGB', (cols * 400, (n + cols - 1) // cols * 480), (60, 60, 60)); d = ImageDraw.Draw(S)      # the middle of the phone, where the video is
    for i, im in enumerate(f):
        ph = phonesheet.phone(im.resize((390, 390 * K.H // K.W), Image.LANCZOS)); y0 = 0 if K.VERT else 230; S.paste(ph.crop((0, y0, 390, y0 + 455)), (i % cols * 400 + 5, i // cols * 480 + 20)); d.text((i % cols * 400 + 5, i // cols * 480 + 4), f'{ts[i]:.1f} s', fill=(255, 255, 0))
    S.save(f'{out}/{vid}-phone.jpg', quality=90)
    w = 800 if not K.VERT else 450; h = w * K.H // K.W; c = 2 if not K.VERT else 4; S = Image.new('RGB', (c * w, (n + c - 1) // c * h))
    for i, im in enumerate(f): S.paste(im.resize((w, h), Image.LANCZOS), (i % c * w, i // c * h))
    S.save(f'{out}/{vid}-stills.jpg', quality=88)
    y0, y1 = (.27, .77) if K.VERT else (.27, .87); L = [(im.crop((0, int(K.H * y0), K.W, int(K.H * y1))), ' '.join(x['w'] for x in l)) for im, l in zip(f[2:], lines)]; random.Random(vid).shuffle(L)
    w = 640; h = w * L[0][0].height // L[0][0].width; S = Image.new('RGB', (3 * w, (h + 6) * ((len(L) + 2) // 3)), (70, 70, 70)); d = ImageDraw.Draw(S)
    for i, (im, _) in enumerate(L): x, y = i % 3 * w, i // 3 * (h + 6); S.paste(im.resize((w, h), Image.LANCZOS), (x, y)); d.text((x + 10, y + 8), str(i + 1), fill=(255, 255, 0), font_size=34)
    S.save(f'{out}/{vid}-blind.jpg', quality=88); open(f'{out}/{vid}-blind.key', 'w').write('\n'.join(f'{i + 1} {s}' for i, (_, s) in enumerate(L)) + '\n')
    ok = not bad and lay.returncode == 0; print(f'PRECHECK {vid}: {"PASS, look at the three pictures in " + out if ok else "FAIL, fix before rendering"} ({time.time() - T0:.0f} s)'); sys.exit(0 if ok else 1)
if __name__ == '__main__': main()
