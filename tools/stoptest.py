"""Would you stop?  python3 tools/stoptest.py VIDEO [out.jpg] [--seed N]
Our opening against five competitor openings, shuffled, as phones side by side (0.0 s on top, 1.0 s below), no names on the picture.
1) open the picture, rank all six by which one you would stop for, 2) only then open the printed .key file. PASS = ours is in the top 3. Bottom 3 = new opening."""
import glob, hashlib, os, random, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from phonesheet import grab, phone
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POOL = sorted(p for d in ('references/batch-1-shazamed', 'references/batch-2', 'research/videos/*') for p in glob.glob(f'{R}/{d}/*.mp4'))
def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; v = a[0]; out = a[1] if len(a) > 1 else os.path.splitext(v)[0] + '-stoptest.jpg'
    seed = sys.argv[sys.argv.index('--seed') + 1] if '--seed' in sys.argv else hashlib.md5(v.encode()).hexdigest()
    if '--seed' in sys.argv: a = [x for x in a if x != seed]
    r = random.Random(seed); six = r.sample(POOL, 5) + [v]; r.shuffle(six); S = Image.new('RGB', (6 * 400, 2 * 860 + 30), (60, 60, 60)); d = ImageDraw.Draw(S)
    for i, p in enumerate(six):
        for j, t in enumerate((0, 1.0)): S.paste(phone(grab(p, t)), (i * 400 + 5, j * 860 + 30))
        d.text((i * 400 + 190, 8), 'ABCDEF'[i], fill=(255, 255, 0), font_size=20)
    S.save(out, quality=88); key = os.path.splitext(out)[0] + '.key'
    open(key, 'w').write('\n'.join(f"{'ABCDEF'[i]} {'OURS' if p == v else os.path.relpath(p, R)}" for i, p in enumerate(six)) + '\n')
    print('wrote', out, '| rank all six first, then read', key)
if __name__ == '__main__': main()
