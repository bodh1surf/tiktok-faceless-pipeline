"""Finish the Blender test: captions (Anton, word-by-word, green key word), glow, vignette, grain.

Usage: python3 finish.py FRAMES_DIR FPS OUT.mp4
"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

frames, fps, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
first = sorted(f for f in os.listdir(frames) if f.startswith("f_"))[0]
W, H = Image.open(os.path.join(frames, first)).size
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "v2", "fonts", "Anton-Regular.ttf")
GREEN, WHITE = (0x2B, 0xD9, 0x7C), (0xF2, 0xF2, 0xF2)

# (start s, end s, [(word, colour)]) - words appear as spoken
CAPS = [
    (0.00, 0.55, [("EVERYONE", WHITE)]),
    (0.55, 2.00, [("EVERYONE", WHITE), ("WAITS.", WHITE)]),
    (2.00, 2.35, [("YOU", WHITE)]),
    (2.35, 99, [("YOU", WHITE), ("MOVE.", GREEN)]),
]

def caption_png(words, path):
    size = int(H * 0.11)
    font = ImageFont.truetype(FONT, size)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    gap = int(size * 0.28)
    widths = [d.textlength(w, font=font) for w, _ in words]
    x = (W - (sum(widths) + gap * (len(words) - 1))) / 2
    y = int(H * 0.07)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
    for (w, c), wd in zip(words, widths):
        d.text((x, y), w, font=font, fill=c + (255,))
        if c == GREEN:
            g.text((x, y), w, font=font, fill=c + (200,))
        x += wd + gap
    glow = glow.filter(ImageFilter.GaussianBlur(size * 0.18))
    Image.alpha_composite(glow, img).save(path)

tmp = os.path.join(frames, "_caps"); os.makedirs(tmp, exist_ok=True)
inputs, chain, last = [], [], "base"
for i, (a, b, words) in enumerate(CAPS):
    p = os.path.join(tmp, f"cap{i}.png"); caption_png(words, p); inputs += ["-loop", "1", "-i", p]
    chain.append(f"[{last}][{i+1}:v]overlay=0:0:enable='between(t,{a},{b})':shortest=1[o{i}]"); last = f"o{i}"

flt = (f"[0:v]format=gbrp,split[a][b];[b]gblur=sigma={W/90:.1f}[bl];"
       f"[a][bl]blend=all_mode=screen:all_opacity=0.35,vignette=angle=0.55,"
       f"noise=alls=5:allf=t,format=yuv420p[base];" + ";".join(chain))
cmd = ["ffmpeg", "-y", "-framerate", str(fps), "-i", os.path.join(frames, "f_%04d.png"), *inputs,
       "-filter_complex", flt, "-map", f"[{last}]", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
       "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-r", str(fps), out]
subprocess.run(cmd, check=True)
print("wrote", out)
