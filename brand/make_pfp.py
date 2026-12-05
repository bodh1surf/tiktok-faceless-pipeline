"""TikTok profile picture for @xnqds: lone figure under a green light shaft.
Flat, minimal, no pills/glow-text. Usage: python brand/make_pfp.py"""
import os, math, cairo
import numpy as np
from PIL import Image
S = 1080
HERE = os.path.dirname(os.path.abspath(__file__))
G = (0x2B/255, 0xD9/255, 0x7C/255)

surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
cr = cairo.Context(surf)
cr.set_source_rgb(0x07/255, 0x0A/255, 0x08/255); cr.paint()
# light shaft (soft, from top centre)
for i in range(40):
    w = 60 + i * 9
    cr.move_to(S/2 - w*0.25, 0); cr.line_to(S/2 + w*0.25, 0)
    cr.line_to(S/2 + w, 790); cr.line_to(S/2 - w, 790); cr.close_path()
    cr.set_source_rgba(*G, 0.010); cr.fill()
# floor pool
cr.save(); cr.translate(S/2, 790); cr.scale(1, 0.14)
rg = cairo.RadialGradient(0, 0, 0, 0, 0, 420)
rg.add_color_stop_rgba(0, *G, 0.35); rg.add_color_stop_rgba(1, *G, 0)
cr.set_source(rg); cr.arc(0, 0, 420, 0, 2*math.pi); cr.fill(); cr.restore()
# figure: human-proportioned silhouette (8 heads tall), standing, back to viewer
cr.set_source_rgb(0.95, 0.95, 0.95)
cx, foot, h = S/2, 790, 520
u = h / 8.0                      # one head unit
cr.save(); cr.translate(cx, foot - h + u*0.5); cr.scale(0.82, 1)
cr.arc(0, 0, u*0.5, 0, 2*math.pi); cr.restore(); cr.fill()
pts = [(-0.14,1.0),(-0.18,1.25),(-0.95,1.45),(-1.05,1.75),(-1.05,3.6),(-1.02,3.95),(-0.88,3.95),(-0.86,3.7),
       (-0.84,2.3),(-0.72,2.2),(-0.66,4.0),(-0.62,4.2),(-0.52,7.7),(-0.62,8.0),(-0.08,8.0),
       (-0.06,4.4),(0.06,4.4),(0.08,8.0),(0.62,8.0),(0.52,7.7),(0.62,4.2),(0.66,4.0),
       (0.72,2.2),(0.84,2.3),(0.86,3.7),(0.88,3.95),(1.02,3.95),(1.05,3.6),(1.05,1.75),(0.95,1.45),(0.18,1.25),(0.14,1.0)]
top = foot - h
cr.move_to(cx + pts[0][0]*u, top + pts[0][1]*u)
for x, y in pts[1:]:
    cr.line_to(cx + x*u, top + y*u)
cr.close_path(); cr.fill()
surf.flush()
a = np.ndarray((S, S, 4), np.uint8, surf.get_data()).copy()
a[..., :3] = np.clip(a[..., :3] + np.random.default_rng(3).normal(0, float(os.environ.get("GRAIN", 5)), (S, S, 1)), 0, 255).astype(np.uint8)
img = Image.frombuffer("RGBA", (S, S), a.tobytes(), "raw", "BGRA", 0, 1).convert("RGB")
out = os.path.join(HERE, "pfp-xnqds.png"); img.save(out); print(out)
# circle preview as TikTok shows it
m = Image.new("L", (S, S), 0)
from PIL import ImageDraw; ImageDraw.Draw(m).ellipse((0, 0, S, S), fill=255)
pv = Image.new("RGB", (S, S), (255, 255, 255)); pv.paste(img, mask=m)
pv.resize((200, 200)).save(os.path.join(HERE, "pfp-preview-small.png"))
