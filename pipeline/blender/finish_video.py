"""Finish a Blender render: word-timed captions (Anton, *accent* words green with glow), soft glow,
vignette, voice audio. Writes a high-quality master and a <10 MB upload copy (TikTok Studio Chrome limit).

Usage: python finish_video.py FRAMES_DIR VOICE_DIR OUT_MASTER.mp4 [OUT_UPLOAD.mp4] [--fps 60]
  FRAMES_DIR  f_0001.jpg ... from the Blender script
  VOICE_DIR   pipeline/v2/oNN (script.json, timing.json, words.json, voice.wav)
"""
import sys, os, json, glob, shutil, subprocess, argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v2"))
import words as W

ap = argparse.ArgumentParser()
ap.add_argument("frames"); ap.add_argument("vdir"); ap.add_argument("master"); ap.add_argument("upload", nargs="?")
ap.add_argument("--fps", type=int, default=60); ap.add_argument("--accent", default="2BD97C"); ap.add_argument("--cap-y", type=float, default=0.065); ap.add_argument("--mb", type=float, default=9.3)
a = ap.parse_args()

def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe: return exe
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
FF = ffmpeg()

S = json.load(open(os.path.join(a.vdir, "script.json"), encoding="utf-8"))
T = json.load(open(os.path.join(a.vdir, "timing.json")))
WJ = json.load(open(os.path.join(a.vdir, "words.json")))
frames = sorted(glob.glob(os.path.join(a.frames, "f_*.jpg")) + glob.glob(os.path.join(a.frames, "f_*.png")))
first = Image.open(frames[0]); FW, FH = first.size
TOTAL = len(frames) / a.fps

FONT = ImageFont.truetype(os.path.join(HERE, "..", "v2", "fonts", "Anton-Regular.ttf"), int(FH * 0.085))
GREEN, WHITE = tuple(int(a.accent[i:i + 2], 16) for i in (0, 2, 4)), (0xF2, 0xF2, 0xF2)

# caption states: each line's words pop in when spoken, line stays until the next line starts
caps = []
for i, (ln, tm) in enumerate(zip(S["lines"], T)):
    raw = ln["cap"].split(" ")
    words = [(w.replace("*", ""), None) for w in raw]
    acc, on = [], False
    for w in raw:
        if w.startswith("*"): on = True
        acc.append(on)
        if w.endswith("*"): on = False
    times = W.caption_times([w for w, _ in words], WJ[i], tm["start"], tm["end"])
    end = T[i + 1]["start"] if i + 1 < len(T) else TOTAL
    caps.append(dict(words=[w for w, _ in words], acc=acc, times=[x - 0.05 for x in times], start=max(0, times[0] - 0.05), end=end))

def caption_layer(cap, t):
    img = Image.new("RGBA", (FW, FH), (0, 0, 0, 0)); glow = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (FW, FH), (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow)
    d = ImageDraw.Draw(img); g = ImageDraw.Draw(glow)
    gap = int(FONT.size * 0.25)
    wd = [d.textlength(w, font=FONT) for w in cap["words"]]
    x = (FW - (sum(wd) + gap * (len(wd) - 1))) / 2; y = int(FH * a.cap_y)
    any_acc = False
    for w, ww, ac, t0 in zip(cap["words"], wd, cap["acc"], cap["times"]):
        p = min(1.0, max(0.0, (t - t0) / 0.12))
        if p > 0:
            col = (GREEN if ac else WHITE) + (int(255 * p),)
            dy = int((1 - p) * FONT.size * 0.25)
            sd.text((x, y + dy + FONT.size * 0.04), w, font=FONT, fill=(0, 0, 0, int(210 * p)))
            d.text((x, y + dy), w, font=FONT, fill=col)
            if ac: g.text((x, y + dy), w, font=FONT, fill=GREEN + (int(200 * p),)); any_acc = True
        x += ww + gap
    img = Image.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(FONT.size * 0.12)), img)
    if any_acc:
        img = Image.alpha_composite(glow.filter(ImageFilter.GaussianBlur(FONT.size * 0.16)), img)
    return img

# vignette mask
yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
vig = 1 - 0.45 * np.clip((((xx - FW / 2) / (FW * 0.62)) ** 2 + ((yy - FH / 2) / (FH * 0.62)) ** 2), 0, 1) ** 1.3
vig = vig[..., None]

tmp_video = a.master + ".noaudio.mp4"
enc = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{FW}x{FH}",
                        "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15",
                        "-pix_fmt", "yuv420p", tmp_video], stdin=subprocess.PIPE)
cache = {}
for n, f in enumerate(frames):
    t = n / a.fps
    im = Image.open(f).convert("RGB")
    bl = im.resize((FW // 4, FH // 4)).filter(ImageFilter.GaussianBlur(FW / 400)).resize((FW, FH))
    arr = np.asarray(im, np.float32); b = np.asarray(bl, np.float32)
    arr = 255 - (255 - arr) * (255 - b * 0.35) / 255          # screen blend glow
    arr = arr * vig
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
    for ci, c in enumerate(caps):
        if c["start"] <= t < c["end"]:
            settled = t > c["times"][-1] + 0.15
            key = (ci, "done") if settled else None
            layer = cache.get(key) if key else None
            if layer is None:
                layer = caption_layer(c, t)
                if key: cache[key] = layer
            im = Image.alpha_composite(im, layer)
    enc.stdin.write(im.convert("RGB").tobytes())
    if n % 300 == 0: print(f"frame {n}/{len(frames)}", flush=True)
enc.stdin.close(); enc.wait()

voice = os.path.join(a.vdir, "voice.wav")
subprocess.run([FF, "-y", "-loglevel", "error", "-i", tmp_video, "-i", voice, "-filter_complex",
                f"[1:a]apad,atrim=0:{TOTAL:.3f}[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", a.master], check=True)
os.remove(tmp_video)
print("master:", a.master, os.path.getsize(a.master) // 1024, "KB")

if a.upload:
    kbps = int(a.mb * 8 * 1024 / TOTAL) - 96
    log = a.upload + ".2pass"
    base = [FF, "-y", "-loglevel", "error", "-i", a.master, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{kbps}k",
            "-pix_fmt", "yuv420p", "-passlogfile", log]
    subprocess.run(base + ["-pass", "1", "-an", "-f", "mp4", os.devnull], check=True)
    subprocess.run(base + ["-pass", "2", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", a.upload], check=True)
    for p in glob.glob(log + "*"): os.remove(p)
    print("upload:", a.upload, os.path.getsize(a.upload) // 1024, "KB")
