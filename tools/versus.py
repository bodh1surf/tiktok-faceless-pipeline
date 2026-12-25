"""Ours next to the best similar creators.  python3 tools/versus.py VIDEO [out.jpg]
Top row ours, then four million-view references: the first 3 seconds, then the middle and the end, at phone size. Ask of each row: which looks more finished, which would you keep watching, and why. The biggest gap goes in the review."""
import glob, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); v = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else '/tmp/versus.jpg'
REF = [glob.glob(f'{R}/research/videos/{a}/top{n}_*.mp4')[0] for a, n in (('_.anti_cheat._', 2), ('cryothum', 1), ('lucerum', 1), ('richardknows22', 2))]
S = Image.new('RGB', (8 * 300, 5 * 300), (60, 60, 60)); d = ImageDraw.Draw(S)
for r, p in enumerate([v] + REF):
    D = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
    for i, t in enumerate((0, .5, 1, 2, 3, D * .35, D * .65, D - 1.2)):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', p, '-frames:v', '1', '/tmp/_v.png'], check=True); im = Image.open('/tmp/_v.png').convert('RGB'); im.thumbnail((294, 294), Image.LANCZOS); S.paste(im, (i * 300 + (300 - im.width) // 2, r * 300 + (300 - im.height) // 2))
    d.text((6, r * 300 + 4), 'OURS' if r == 0 else os.path.relpath(p, R).split('/')[2], fill=(255, 255, 0), font_size=18)
S.save(out, quality=88); print('wrote', out)
