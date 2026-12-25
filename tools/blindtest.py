"""Does the picture tell the story on its own?  python3 tools/blindtest.py VIDEO pipeline/v2/<id>/words.json [out.jpg]
One frame per spoken line (at the end of the line), captions cut off, shuffled and numbered. 1) write what is happening in each and name every object, 2) then open the .key file with the real lines.
PASS = at least 8 in 10 match and no object you couldn't name."""
import json, os, random, subprocess, sys
from PIL import Image, ImageDraw
v, wj = sys.argv[1:3]; out = sys.argv[3] if len(sys.argv) > 3 else '/tmp/blind.jpg'
W = [l for l in json.load(open(wj)) if l]; wh = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.strip().split(',')
vert = int(wh[1]) > int(wh[0]); y0, y1 = (.27, .77) if vert else (.27, .915); L = []
for i, l in enumerate(W):
    p = f'/tmp/_blind{i}.png'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f"{max(0, l[-1]['e'] - .15):.2f}", '-i', v, '-frames:v', '1', p], check=True)
    im = Image.open(p).convert('RGB'); L.append((im.crop((0, int(im.height * y0), im.width, int(im.height * y1))), ' '.join(w['w'] for w in l)))
random.Random(os.path.basename(v)).shuffle(L); cols = 3; w = 640; h = int(w * L[0][0].height / L[0][0].width); S = Image.new('RGB', (cols * w, (h + 6) * ((len(L) + cols - 1) // cols)), (70, 70, 70)); d = ImageDraw.Draw(S)
for i, (im, _) in enumerate(L): x, y = i % cols * w, i // cols * (h + 6); S.paste(im.resize((w, h), Image.LANCZOS), (x, y)); d.text((x + 10, y + 8), str(i + 1), fill=(255, 255, 0), font_size=34)
S.save(out, quality=88); key = os.path.splitext(out)[0] + '.key'; open(key, 'w').write('\n'.join(f'{i + 1} {s}' for i, (_, s) in enumerate(L)) + '\n'); print('wrote', out, '| describe every picture first, then read', key)
