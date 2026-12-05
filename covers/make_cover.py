"""Series cover generator (Cover Designer).

Makes a 1080x1920 TikTok cover in the channel's emerald theme.
The profile grid shows roughly the centre 3:4 (y 240-1680), so all key
content sits inside that box.

Usage: python covers/make_cover.py covers/covers.json [id]
"""
import json, math, os, random, sys
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "pipeline", "v2", "fonts")
W, H = 1080, 1920
GREEN = (0x2B / 255, 0xD9 / 255, 0x7C / 255)
WHITE = (0xF2 / 255,) * 3
GREY = (0x8A / 255,) * 3
EDGE = (0x07 / 255, 0x0A / 255, 0x08 / 255)
CENTRE = (0x12 / 255, 0x1A / 255, 0x15 / 255)


def load_font(name):
    # Register TTF with fontconfig via a private dir; cairo toy API uses family names.
    return name


def background(cr):
    g = cairo.RadialGradient(W / 2, H * 0.45, 50, W / 2, H * 0.45, H * 0.75)
    g.add_color_stop_rgb(0, *CENTRE)
    g.add_color_stop_rgb(1, *EDGE)
    cr.set_source(g)
    cr.paint()


def spotlight(cr, x, top, bottom, w_top, w_bot):
    cr.move_to(x - w_top / 2, top)
    cr.line_to(x + w_top / 2, top)
    cr.line_to(x + w_bot / 2, bottom)
    cr.line_to(x - w_bot / 2, bottom)
    cr.close_path()
    g = cairo.LinearGradient(0, top, 0, bottom)
    g.add_color_stop_rgba(0, *GREEN, 0.0)
    g.add_color_stop_rgba(1, *GREEN, 0.16)
    cr.set_source(g)
    cr.fill()
    # floor pool
    cr.save()
    cr.translate(x, bottom)
    cr.scale(1, 0.18)
    rg = cairo.RadialGradient(0, 0, 0, 0, 0, w_bot / 2)
    rg.add_color_stop_rgba(0, *GREEN, 0.28)
    rg.add_color_stop_rgba(1, *GREEN, 0)
    cr.set_source(rg)
    cr.arc(0, 0, w_bot / 2, 0, 2 * math.pi)
    cr.fill()
    cr.restore()


def rounded(cr, x, y, w, h, r):
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    cr.close_path()


def figure(cr, x, floor, s, col, glow):
    def shape():
        cr.new_path()
        cr.arc(x, floor - 1.55 * s, 0.36 * s, 0, 2 * math.pi)
        rounded(cr, x - 0.55 * s, floor - 1.12 * s, 1.1 * s, 1.12 * s, 0.4 * s)
    if glow:
        for i in range(10, 0, -1):
            cr.save()
            cr.set_source_rgba(*GREEN, 0.035)
            shape()
            cr.set_line_width(i * 5)
            cr.set_line_join(cairo.LINE_JOIN_ROUND)
            cr.stroke()
            cr.restore()
    cr.set_source_rgb(*col)
    shape()
    cr.fill()


def text_extent(cr, s):
    return cr.text_extents(s)


def glow_text(cr, s, x, y, col, glow_alpha=0.0):
    if glow_alpha:
        for i in range(12, 0, -1):
            cr.save()
            cr.move_to(x, y)
            cr.text_path(s)
            cr.set_source_rgba(*col, glow_alpha / 6)
            cr.set_line_width(i * 3)
            cr.set_line_join(cairo.LINE_JOIN_ROUND)
            cr.stroke()
            cr.restore()
    cr.move_to(x, y)
    cr.set_source_rgb(*col)
    cr.show_text(s)


def spaced(cr, s, cx, y, size, tracking, col):
    cr.set_font_size(size)
    widths = [cr.text_extents(c).x_advance for c in s]
    total = sum(widths) + tracking * (len(s) - 1)
    x = cx - total / 2
    cr.set_source_rgb(*col)
    for c, w in zip(s, widths):
        cr.move_to(x, y)
        cr.show_text(c)
        x += w + tracking


def grain(surface, amount=10, seed=7):
    from PIL import Image
    import numpy as np
    buf = surface.get_data()
    a = np.ndarray((H, W, 4), np.uint8, buf).copy()
    rng = np.random.default_rng(seed)
    n = rng.normal(0, amount, (H, W, 1))
    a[..., :3] = np.clip(a[..., :3].astype(float) + n, 0, 255).astype(np.uint8)
    img = Image.frombuffer("RGBA", (W, H), a.tobytes(), "raw", "BGRA", 0, 1).convert("RGB")
    return img


def make(c, out):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cr = cairo.Context(surf)
    background(cr)

    face = "Anton"
    cr.select_font_face(face)

    # series bar (top of grid-safe box)
    cr.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    spaced(cr, c["series"].upper(), W / 2, 330, 30, 9, GREY)
    # episode pill
    label = "#%02d" % c["number"]
    cr.set_font_size(34)
    ext = cr.text_extents(label)
    pw, ph = ext.x_advance + 56, 62
    rounded(cr, W / 2 - pw / 2, 362, pw, ph, ph / 2)
    cr.set_source_rgba(*GREEN, 1)
    cr.set_line_width(3)
    cr.stroke()
    cr.move_to(W / 2 - ext.x_advance / 2, 362 + ph / 2 + ext.height / 2)
    cr.set_source_rgb(*GREEN)
    cr.show_text(label)

    # title lines: list of [text, "white"|"green", size]
    cr.select_font_face(face)
    y = 470
    for text, colname, size in c["title"]:
        col = GREEN if colname == "green" else WHITE
        cr.set_font_size(size)
        ext = cr.text_extents(text)
        # shrink to fit 92% width
        if ext.width > W * 0.9:
            size = size * W * 0.9 / ext.width
            cr.set_font_size(size)
            ext = cr.text_extents(text)
        y += size * 0.92
        glow_text(cr, text, W / 2 - ext.x_bearing - ext.width / 2, y,
                  col, 0.5 if colname == "green" else 0)
        y += size * 0.12

    # scene: spotlight + you figure + grey crowd, floor line
    floor = 1580
    spotlight(cr, W / 2, y + 20, floor, 50, 300)
    cr.set_source_rgba(*GREY, 0.5)
    cr.set_line_width(3)
    cr.set_dash([14, 12])
    cr.move_to(70, floor + 2)
    cr.line_to(W - 70, floor + 2)
    cr.stroke()
    cr.set_dash([])
    for dx in (-300, -190, 190, 300):
        figure(cr, W / 2 + dx, floor, 62, (0.33, 0.35, 0.34), False)
    figure(cr, W / 2, floor, 88, WHITE, True)

    # bottom tagline (still inside grid box)
    if c.get("tagline"):
        cr.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        spaced(cr, c["tagline"].upper(), W / 2, 1650, 28, 7, GREEN)

    surf.flush()
    img = grain(surf, 6)
    img.save(out, quality=95)
    return out


if __name__ == "__main__":
    cfg = json.load(open(sys.argv[1]))
    only = sys.argv[2] if len(sys.argv) > 2 else None
    for c in cfg:
        if only and c["id"] != only:
            continue
        out = os.path.join(HERE, "out", c["id"] + ".png")
        print(make(c, out))
