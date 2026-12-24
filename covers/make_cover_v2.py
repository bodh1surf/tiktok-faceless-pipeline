"""Cover generator v2 (Cover Designer), built from research/covers/README.md.

Film-still covers: a real frame from the video, cropped 9:16 like an editorial poster,
one hero number, tiny mono labels, sharp hairline tags. No pills, no rounded boxes,
no centred headline, no glow on text, one accent (emerald).

Usage:
  python covers/make_cover_v2.py covers/covers_v2.json [id]
Frame source per cover (one of):
  "frame": path to a PNG/JPG still (best: clean 4K still with captions off, see grab_frame.py)
  "video": path + "t": seconds (falls back to ffmpeg grab; captions will be in it)
Output: covers/out/<id>.png (1080x1920). Grid-safe box is y 240-1680.
"""
import json, os, subprocess, sys, tempfile
import cairo
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
W, H = 1080, 1920
GREEN = (0x2B / 255, 0xD9 / 255, 0x7C / 255)
WHITE = (0xF2 / 255,) * 3
GREY = (0x8A / 255,) * 3
COLS = {"green": GREEN, "white": WHITE, "grey": GREY}
MONO = {"regular": "JetBrains Mono", "medium": "JetBrains Mono Medium",
        "bold": "JetBrains Mono", "xbold": "JetBrains Mono ExtraBold"}


def load_frame(c):
    if c.get("frame"):
        return Image.open(os.path.join(ROOT, c["frame"])).convert("RGB")
    tmp = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(c["t"]), "-i", os.path.join(ROOT, c["video"]),
                    "-frames:v", "1", tmp], check=True)
    return Image.open(tmp).convert("RGB")


def crop_still(img, cr):
    """cr: fx, fy = figure feet position in frame (0-1); px, py = where feet land on the cover (0-1);
    h = crop height as fraction of frame height (smaller = more zoom)."""
    FW, FH = img.size
    ch = FH * cr.get("h", 1.0)
    cw = ch * 9 / 16
    x0 = cr["fx"] * FW - cr["px"] * cw
    y0 = cr["fy"] * FH - cr["py"] * ch
    x0 = min(max(0, x0), FW - cw)
    y0 = min(max(0, y0), FH - ch)
    out = img.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    if cr.get("grey"):  # template: greyscale still so every cover in the grid matches
        out = out.convert("L").convert("RGB")
    if cr.get("dim"):
        out = Image.blend(Image.new("RGB", (W, H), (7, 10, 8)), out, 1 - cr["dim"])
    return out


def mono(ctx, weight, size):
    w = cairo.FONT_WEIGHT_BOLD if weight == "bold" else cairo.FONT_WEIGHT_NORMAL
    ctx.select_font_face(MONO[weight], cairo.FONT_SLANT_NORMAL, w)
    ctx.set_font_size(size)


def text(ctx, t):
    mono(ctx, t.get("weight", "medium"), t["size"])
    if t.get("fit"):  # shrink to fit a max width
        w0 = ctx.text_extents(t["text"]).x_advance
        if w0 > t["fit"]:
            t = dict(t, size=t["size"] * t["fit"] / w0); mono(ctx, t.get("weight", "medium"), t["size"])
    track = t.get("track", 0)
    widths = [ctx.text_extents(ch).x_advance for ch in t["text"]]
    total = sum(widths) + track * (len(widths) - 1)
    x = t["x"] - (total if t.get("align") == "right" else 0)
    ctx.set_source_rgb(*COLS[t.get("col", "white")])
    for ch, w in zip(t["text"], widths):
        ctx.move_to(x, t["y"]); ctx.show_text(ch); x += w + track
    return total


def tag(ctx, t):
    """Sharp-cornered hairline price tag, optional leader line to a point."""
    mono(ctx, t.get("weight", "medium"), t["size"])
    e = ctx.text_extents(t["text"])
    pad_x, pad_y = t["size"] * 0.7, t["size"] * 0.55
    bw, bh = e.x_advance + 2 * pad_x, t["size"] + 2 * pad_y
    x = t["x"] - (bw if t.get("align") == "right" else 0)
    y = t["y"]
    col = COLS[t.get("col", "white")]
    if t.get("fill"):
        ctx.rectangle(x, y, bw, bh); ctx.set_source_rgb(*col); ctx.fill()
        ctx.set_source_rgb(0.03, 0.04, 0.035)
    else:
        ctx.rectangle(x + 0.75, y + 0.75, bw - 1.5, bh - 1.5)
        ctx.set_source_rgb(0.03, 0.04, 0.035); ctx.fill_preserve()
        ctx.set_source_rgb(*col); ctx.set_line_width(1.5); ctx.stroke()
        ctx.set_source_rgb(*col)
    ctx.move_to(x + pad_x, y + pad_y + t["size"] * 0.78); ctx.show_text(t["text"])
    if t.get("to"):
        ax = x if t["to"][0] < x else x + bw
        ctx.move_to(ax, y + bh / 2); ctx.line_to(*t["to"])
        ctx.set_source_rgba(*col, 0.8); ctx.set_line_width(1.5); ctx.stroke()
        ctx.arc(t["to"][0], t["to"][1], 4, 0, 7); ctx.fill()


def hline(ctx, l):
    ctx.move_to(l["x0"], l["y"]); ctx.line_to(l["x1"], l["y"])
    ctx.set_source_rgba(*COLS[l.get("col", "grey")], l.get("a", 0.6)); ctx.set_line_width(l.get("w", 1.5)); ctx.stroke()


def finish(img, grain=7, vig=0.55, seed=11, fade_bottom=None, fade_top=None):
    a = np.asarray(img, np.float32)
    if fade_top:  # darken above this y (hides in-frame over-line titles)
        ramp = np.clip((fade_top - np.arange(H, dtype=np.float32)) / fade_top, 0, 1)
        a = a * (1 - 0.9 * ramp ** 0.6)[:, None, None]
    if fade_bottom:  # darken from this y to the bottom (hides in-frame labels under the feet)
        ramp = np.clip((np.arange(H, dtype=np.float32) - fade_bottom) / (H - fade_bottom), 0, 1)
        a = a * (1 - 0.88 * ramp ** 0.7)[:, None, None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - vig * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2, 0, 1)
    a = a * v[..., None]
    a += np.random.default_rng(seed).normal(0, grain, (H, W, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def make(c):
    # per-video accent (matches the video's theme); "green" items use it
    COLS["green"] = tuple(v / 255 for v in c.get("accent", (0x2B, 0xD9, 0x7C)))
    bg = crop_still(load_frame(c), c["crop"])
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for item in c.get("items", []):
        {"text": text, "tag": tag, "line": hline}[item.get("kind", "text")](ctx, item)
    surf.flush()
    ov = np.ndarray((H, W, 4), np.uint8, surf.get_data()).astype(np.float32)
    rgb, al = ov[..., [2, 1, 0]], ov[..., 3:4] / 255.0
    base = np.asarray(bg, np.float32)
    out = base * (1 - al) + rgb  # premultiplied over
    img = finish(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), c.get("grain", 7), fade_bottom=c.get("fade_bottom"), fade_top=c.get("fade_top"), vig=c.get("vig", 0.55))
    # new covers are JPG (~10x smaller than PNG, TikTok re-compresses anyway); ids that already have a PNG in a POST.md keep it
    png = os.path.join(HERE, "out", c["id"] + ".png"); path = png if os.path.exists(png) and not c.get("jpg") else png[:-4] + ".jpg"
    img.save(path, **({} if path == png else {"quality": 92, "subsampling": 0}))
    return path


if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for c in cfg:
        if not only or c["id"].startswith(only):
            print(make(c))
