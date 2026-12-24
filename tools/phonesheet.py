"""See a video the way a phone shows it, before anyone zooms in.  python3 tools/phonesheet.py VIDEO [out.jpg]
One picture: 12 moments (first at 0.0 s, 0.5 s, 1.5 s) at real phone size (390 px wide), with TikTok's buttons and caption area greyed.
Rule: if you cannot read it or tell what is happening here, it fails. Look at this sheet FIRST, full-size frames second."""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
def dur(v): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True, check=True).stdout)
def grab(v, t, w=390):
    p = tempfile.mktemp('.png'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', v, '-frames:v', '1', '-vf', f'scale={w}:-2', p], check=True)
    im = Image.open(p).convert('RGB'); im.load(); os.remove(p); return im
def phone(im, ui=True):
    """390x844 phone; 16:9 sits in the middle with black bars, exactly like the app."""
    s = Image.new('RGB', (390, 844)); s.paste(im, (0, (844 - im.height) // 2 if im.height < 690 else (844 - im.height) // 3))
    if ui:
        o = Image.new('RGBA', s.size); d = ImageDraw.Draw(o)
        for k in range(5): d.ellipse((338, 400 + k * 62, 380, 442 + k * 62), fill=(255, 255, 255, 70))
        d.rectangle((12, 700, 300, 716), fill=(255, 255, 255, 80)); d.rectangle((12, 726, 260, 740), fill=(255, 255, 255, 60)); d.rectangle((0, 770, 390, 844), fill=(20, 20, 20, 255))
        s = Image.alpha_composite(s.convert('RGBA'), o).convert('RGB')
    return s
def main():
    v = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(v)[0] + '-phone.jpg'; D = dur(v)
    ts = [0, .5, 1.5] + [1.5 + (D - 2) * k / 9 for k in range(1, 10)]; S = Image.new('RGB', (6 * 400, 2 * 870), (60, 60, 60)); d = ImageDraw.Draw(S)
    for i, t in enumerate(ts): x, y = i % 6 * 400 + 5, i // 6 * 870 + 20; S.paste(phone(grab(v, t)), (x, y)); d.text((x, y - 16), f'{t:.1f} s', fill=(255, 255, 0))
    S.save(out, quality=88); print('wrote', out)
if __name__ == '__main__': main()
