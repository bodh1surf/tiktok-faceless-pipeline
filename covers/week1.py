"""Test-week covers (owner 2026-12-06): every video gets a DIFFERENT cover style so analytics can
compare them. 16 styles, S01-S16, one per video, nothing repeats. Accent follows the video's theme.

Usage (repo root): python covers/week1.py [id-prefix]   -> covers/out/<id>.png + covers/cover-log.csv
"""
import csv, json, math, os, sys
import cairo
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_cover_v2 as M

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
W, H = M.W, M.H
THEMES = {"green": (0x2B, 0xD9, 0x7C), "mono": (242, 242, 242), "red": (0xE5, 0x32, 0x2D), "grey": (0xB8, 0xB8, 0xB8)}
BGS = {"green": (7, 10, 8), "mono": (8, 8, 8), "red": (10, 7, 7), "grey": (9, 9, 9)}


def theme(vid):
    p = os.path.join(ROOT, "pipeline", "v2", vid, "script.json")
    return json.load(open(p)).get("theme", "green") if os.path.exists(p) else "green"


def still(name, crop, dim=0.0):
    img = Image.open(os.path.join(HERE, "stills", name)).convert("RGB")
    return M.crop_still(img, dict(crop, dim=dim))


def flat(rgb):
    return Image.new("RGB", (W, H), rgb)


class Canvas:
    """Cairo overlay drawn on top of a PIL base image."""
    def __init__(self, base, acc):
        self.base, self.acc = base, tuple(v / 255 for v in acc)
        self.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); self.c = cairo.Context(self.s)

    def font(self, fam, size, bold=False, italic=False):
        self.c.select_font_face(fam, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                                cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        self.c.set_font_size(size)

    def width(self, t):
        return self.c.text_extents(t).x_advance

    def text(self, t, x, y, col, align="left", track=0, alpha=1.0):
        c = self.c; ws = [c.text_extents(ch).x_advance for ch in t] if track else [self.width(t)]
        total = sum(ws) + track * (len(t) - 1) if track else ws[0]
        x = x - total if align == "right" else x - total / 2 if align == "center" else x
        c.set_source_rgba(*col, alpha)
        if not track:
            c.move_to(x, y); c.show_text(t); return total
        for ch, w in zip(t, ws):
            c.move_to(x, y); c.show_text(ch); x += w + track
        return total

    def fit(self, t, fam, size, maxw, bold=False, italic=False):
        self.font(fam, size, bold, italic); w = self.width(t)
        if w > maxw: size *= maxw / w; self.font(fam, size, bold, italic)
        return size

    def rect(self, x, y, w, h, col, alpha=1.0, stroke=None):
        self.c.rectangle(x, y, w, h); self.c.set_source_rgba(*col, alpha)
        if stroke: self.c.set_line_width(stroke); self.c.stroke()
        else: self.c.fill()

    def line(self, x0, y0, x1, y1, col, w=1.5, alpha=1.0, dash=None):
        self.c.set_dash(dash or []); self.c.move_to(x0, y0); self.c.line_to(x1, y1)
        self.c.set_source_rgba(*col, alpha); self.c.set_line_width(w); self.c.stroke(); self.c.set_dash([])

    def render(self, grain=7, vig=0.55, fade_top=None, fade_bottom=None):
        self.s.flush()
        ov = np.ndarray((H, W, 4), np.uint8, self.s.get_data()).astype(np.float32)
        out = np.asarray(self.base, np.float32) * (1 - ov[..., 3:4] / 255) + ov[..., [2, 1, 0]]
        return M.finish(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)), grain, vig, fade_bottom=fade_bottom, fade_top=fade_top)


WH, GR, BK = (0.95, 0.95, 0.95), (0.54, 0.54, 0.54), (0.04, 0.04, 0.04)
MONO, INTER, INTERX, SERIF, ANTON = "JetBrains Mono", "Inter", "Inter ExtraBold", "Liberation Serif", "Anton"


# ---------------- styles ----------------
def s01_film_still(v, cv):           # A: figure off-centre, small label + mid-size number top-right
    y = v.get("y", 560)
    cv.font(MONO, 24); cv.text(v["label"], 1016, y, GR, "right", 5)
    cv.line(600, y + 25, 1016, y + 25, GR, alpha=.5)
    cv.font("JetBrains Mono ExtraBold", 118); cv.fit(v["hero"], "JetBrains Mono ExtraBold", 118, 950)
    cv.text(v["hero"], 1016, y + 150, cv.acc, "right")

def s02_editorial_number(v, cv):     # B: giant mono number, tiny labels
    cv.font(MONO, 22); cv.text(v["mark"], 64, 300, GR, track=4)
    cv.font(MONO, 28); cv.text(v["label"], 52, 520, WH, track=5)
    size = cv.fit(v["hero"], "JetBrains Mono ExtraBold", 480, 990)
    cv.text(v["hero"], 30, 566 + .73 * size, cv.acc)
    cv.font(MONO, 24); cv.text(v["sub"], 52, 566 + .73 * size + 80, GR, track=3)

def s03_price_tags(v, cv):           # C: sharp hairline tags pointing at figures, no headline
    for t in v["tags"]:
        M.COLS["green"] = cv.acc; M.tag(cv.c, t)

def s04_pure_still(v, cv):           # no text at all
    pass

def s05_question(v, cv):             # sentence-case question, Inter, bottom-left over the floor
    size = cv.fit(v["lines"][0], INTERX, 96, 960)
    y = v.get("y", 560)
    for i, l in enumerate(v["lines"]):
        cv.font(INTERX, size); cv.text(l, 60, y, cv.acc if i == len(v["lines"]) - 1 else WH); y += size * 1.08

def s06_split(v, cv):                # two halves, two numbers, hairline divider
    cv.line(540, 260, 540, 1660, WH, 1.5, .6)
    for (lab, num, x, col) in [(v["left"][0], v["left"][1], 270, GR), (v["right"][0], v["right"][1], 810, cv.acc)]:
        cv.rect(x - 250, 340, 500, 640, (0.03, 0.03, 0.03)); cv.rect(x - 250, 340, 500, 640, col, .8, stroke=1.5)
        cv.font(MONO, 22); cv.text(lab, x, 480, GR, "center", 4)
        s = cv.fit(num, "JetBrains Mono ExtraBold", 150, 470); cv.text(num, x, 680, col, "center")
        cv.font(MONO, 22); cv.text("PER WEEK", x, 800, GR, "center", 4)
    cv.rect(0, 1610, W, H - 1610, (0.035, 0.035, 0.035))
    cv.font(MONO, 22); cv.text(v["mark"], 540, 1580, GR, "center", 5)

def s07_close_up(v, cv):             # tight crop on the figure, one small label bottom-left
    cv.font(MONO, 26); cv.text(v["label"], 64, 1540, WH, track=6)
    cv.rect(64, 1560, 120, 3, cv.acc)

def s08_serif_quote(v, cv):          # big serif quote, no frame
    cv.font(SERIF, 420, italic=True); cv.text("“", 50, 760, cv.acc, alpha=.9)
    y = 900
    for l in v["lines"]:
        cv.font(SERIF, 150, italic=True); cv.fit(l, SERIF, 150, 960, italic=True); cv.text(l, 64, y, WH); y += 160
    cv.font(MONO, 24); cv.text(v["by"], 64, y + 40, GR, track=4)

def s09_subtitle(v, cv):             # movie-subtitle line on a cinematic still (letterbox bars)
    cv.rect(0, 0, W, 330, BK); cv.rect(0, H - 330, W, 330, BK)
    y = 1440
    for l in v["lines"]:
        cv.fit(l, "Inter Medium", 50, 940); cv.c.set_source_rgba(0, 0, 0, .8)
        cv.text(l, 542, y + 3, BK, "center"); cv.text(l, 540, y, (1, .93, .45), "center"); y += 64

def s10_inverted(v, cv):             # solid accent poster, dark ink
    cv.font(MONO, 26, bold=True); cv.text(v["label"], 60, 420, BK, track=5)
    s = cv.fit(v["hero"], "JetBrains Mono ExtraBold", 520, 980); cv.text(v["hero"], 40, 560 + .73 * s, BK)
    cv.line(60, 640 + .73 * s, 1020, 640 + .73 * s, BK, 3)
    cv.font(MONO, 26); cv.text(v["sub"], 60, 700 + .73 * s, BK, track=3)

def s11_one_word(v, cv):             # one huge condensed word (Anton), small figure underneath
    s = cv.fit(v["word"], ANTON, 520, 1000); cv.text(v["word"], 540, 520 + .75 * s, cv.acc, "center")
    cv.font(MONO, 24); cv.text(v["sub"], 540, 600 + .75 * s, WH, "center", 5)

def s12_headline(v, cv):             # newspaper front page: serif headline, rules, dateline
    cv.line(60, 330, 1020, 330, WH, 4); cv.line(60, 342, 1020, 342, WH, 1.5)
    cv.font(MONO, 22); cv.text(v["dateline"], 60, 385, GR, track=3)
    y = 520
    for l in v["lines"]:
        cv.fit(l, SERIF, 130, 960, bold=True); cv.text(l, 60, y, WH); y += 140
    cv.line(60, y - 60, 1020, y - 60, WH, 1.5, .7)
    cv.font(SERIF, 40, italic=True); cv.text(v["deck"], 60, y + 10, cv.acc)

def s13_vertical(v, cv):             # giant text running up the left edge
    c = cv.c; c.save(); c.translate(250, 1680); c.rotate(-math.pi / 2)
    s = cv.fit(v["text"], ANTON, 300, 1440); cv.text(v["text"], 0, 0, cv.acc); c.restore()
    cv.font(MONO, 24); cv.text(v["sub"], 1016, 300, GR, "right", 4)

def s14_receipt(v, cv):              # paper receipt with dotted leaders and a total
    x0, y0, w = 190, 360, 700; rows = v["rows"]; h = 300 + 70 * len(rows)
    cv.rect(x0, y0, w, h, (0.93, 0.92, 0.88))
    for i in range(0, w, 28):  # torn bottom edge
        cv.c.move_to(x0 + i, y0 + h); cv.c.line_to(x0 + i + 14, y0 + h + 14); cv.c.line_to(x0 + i + 28, y0 + h)
    cv.c.set_source_rgb(0.93, 0.92, 0.88); cv.c.fill()
    cv.font(MONO, 30, bold=True); cv.text(v["title"], x0 + w / 2, y0 + 80, BK, "center", 4)
    cv.line(x0 + 40, y0 + 115, x0 + w - 40, y0 + 115, BK, 2, .7, [6, 6])
    y = y0 + 180
    for k, val in rows:
        cv.font(MONO, 30); cv.text(k, x0 + 40, y, BK); cv.text(val, x0 + w - 40, y, BK, "right"); y += 70
    cv.line(x0 + 40, y - 40, x0 + w - 40, y - 40, BK, 2, .7, [6, 6])
    cv.font("JetBrains Mono ExtraBold", 56); cv.text(v["total"][0], x0 + 40, y + 40, BK)
    cv.text(v["total"][1], x0 + w - 40, y + 40, (0.75, 0.1, 0.1) if v.get("total_red") else BK, "right")

def s15_dot_grid(v, cv):             # one dot per day; the remaining ones lit
    n, lit, cols = v["n"], v["lit"], 25
    r, gap = 12, 38; gw = cols * gap; x0 = (W - gw) / 2 + gap / 2; y0 = 640
    for i in range(n):
        x, y = x0 + (i % cols) * gap, y0 + (i // cols) * gap
        cv.c.arc(x, y, r if i >= n - lit else r * .45, 0, 7)
        cv.c.set_source_rgba(*(cv.acc if i >= n - lit else GR), 1 if i >= n - lit else .5); cv.c.fill()
    cv.font(MONO, 26); cv.text(v["label"], 540, 520, WH, "center", 5)
    cv.font("JetBrains Mono ExtraBold", 64); cv.text(v["hero"], 540, y0 + (n // cols + 1) * gap + 70, cv.acc, "center")

def s16_lowercase(v, cv):            # tiny lowercase line, huge negative space
    y = 900
    for l in v["lines"]:
        cv.font("Inter Light", 44); cv.text(l, 540, y, WH, "center"); y += 60


# ---------------- the 16 covers ----------------
O = "videos/ours/overnight/"
COVERS = [
 dict(id="o01-credit-card-trap", style="S14 receipt", fn=s14_receipt, base=("o01.png", {"fx": .193, "fy": .82, "px": .62, "py": .86, "h": .95}, .7),
      title="CARD STATEMENT", rows=[("BALANCE", "$5,000"), ("APR", "22%"), ("PAYMENT", "$100/MO"), ("TIME", "11.4 YRS"), ("INTEREST", "$8,700")],
      total=("TOTAL", "$13,700"), total_red=True),
 dict(id="o02-retire-number", style="S02 editorial number", fn=s02_editorial_number, base=("o02.png", {"fx": .188, "fy": .82, "px": .62, "py": .86, "h": .95}, 0),
      mark="MONEY MATH — 03", label="YOUR RETIREMENT NUMBER", hero="×25", sub="YEARLY SPENDING × 25", fades=(330, 1640)),
 dict(id="o03-quiet-millionaires", style="S03 price tags", fn=s03_price_tags, base=("o03.png", {"fx": .5, "fy": .825, "px": .5, "py": .86, "h": 1.0}, 0),
      tags=[{"text": "79%  NO INHERITANCE", "x": 64, "y": 760, "size": 34, "weight": "bold", "col": "green", "fill": True, "to": [540, 1150]},
            {"text": "TEACHER", "x": 1016, "y": 960, "size": 28, "col": "white", "align": "right", "to": [950, 1150]},
            {"text": "ENGINEER", "x": 64, "y": 960, "size": 28, "col": "white", "to": [130, 1150]}], fades=(330, 1640)),
 dict(id="o04-time-vs-ownership", style="S06 split", fn=s06_split, split=("o04-6s.png", .29, .71),
      left=("WORKS FOR MONEY", "60 HRS"), right=("OWNS THINGS", "10 HRS"), mark="SAME INCOME", fades=(None, 1420)),
 dict(id="o05-coffee-myth", style="S12 newspaper headline", fn=s12_headline, base=("o05.png", {"fx": .246, "fy": .69, "px": .5, "py": .86, "h": .7}, .45),
      dateline="THE MONEY PAGE · HOUSEHOLD SPENDING", lines=["Skipping coffee", "won't make", "you rich."], deck="Housing, cars and food take 63%.", fades=(None, 1700)),
 dict(id="o06-two-bosses", style="S08 serif quote", fn=s08_serif_quote, base=("o06.png", {"fx": .713, "fy": .81, "px": .3, "py": .95, "h": .9}, .82),
      lines=["That's", "on me."], by="— THE BOSS PEOPLE STAY FOR", fades=(None, 1500)),
 dict(id="o07-who-claps", style="S05 question", fn=s05_question, base=("o07.png", {"fx": .502, "fy": .825, "px": .5, "py": .62, "h": .9}, 0),
      lines=["who actually", "claps for you?"], fades=(330, None)),
 dict(id="o08-200-days", style="S15 dot grid", fn=s15_dot_grid, base=None,
      n=400, lit=200, label="DAYS LEFT WITH YOUR PARENTS", hero="~200 DAYS"),
 dict(id="o09-go-quiet", style="S11 one word", fn=s11_one_word, base=("o09.png", {"fx": .32, "fy": .81, "px": .5, "py": .92, "h": 1.0}, .1),
      word="QUIET.", sub="STOP TELLING PEOPLE YOUR PLANS", fades=(330, None)),
 dict(id="o11-lost-wallets", style="S10 inverted poster", fn=s10_inverted, base="accent",
      label="17,000 LOST WALLETS", hero="72%", sub="CAME BACK WITH $94 INSIDE"),
 dict(id="b01-someone-elses-dream", style="S04 pure still (no text)", fn=s04_pure_still, base=("b01.png", {"fx": .52, "fy": .83, "px": .5, "py": .8, "h": 1.0}, 0)),
 dict(id="b02-twenties-going", style="S13 vertical text", fn=s13_vertical, base=("b02.png", {"fx": .27, "fy": .83, "px": .62, "py": .8, "h": 1.0}, .15),
      text="3,650 DAYS", sub="25 → 35"),
 dict(id="b03-same-friends", style="S07 close-up", fn=s07_close_up, base=("b03.png", {"fx": .506, "fy": .6, "px": .5, "py": .42, "h": .36}, 0),
      label="SAME PEOPLE. SAME YOU."),
 dict(id="b04-never-ready", style="S16 lowercase minimal", fn=s16_lowercase, base=("b04.png", {"fx": .33, "fy": .83, "px": .75, "py": .86, "h": 1.0}, .55),
      lines=["you're never going", "to feel ready."]),
 dict(id="b05-house-twice", style="S01 film still + label", fn=s01_film_still, base=("b05.png", {"fx": .65, "fy": .83, "px": .5, "py": .95, "h": .8}, 0),
      label="$300K HOME · TOTAL PAID", hero="$718,500", y=560, fades=(330, None)),
 dict(id="b06-phone-upgrades", style="S09 subtitle still", fn=s09_subtitle, base=("b06.png", {"fx": .36, "fy": .83, "px": .5, "py": .8, "h": .9}, 0),
      lines=["your phone upgrades", "cost you $70,000."]),
]


def build(v):
    vid = v["id"][:3]; th = theme(vid); acc = THEMES[th]
    b = v.get("base")
    if v.get("split"):
        name, l, r = v["split"]; img = Image.open(os.path.join(HERE, "stills", name)).convert("RGB")
        L = M.crop_still(img, {"fx": l, "fy": .815, "px": .5, "py": .9, "h": .9}).crop((270, 0, 810, H))
        R = M.crop_still(img, {"fx": r, "fy": .815, "px": .5, "py": .9, "h": .9}).crop((270, 0, 810, H))
        base = flat(BGS[th]); base.paste(L, (0, 0)); base.paste(R, (540, 0))
    elif b == "accent":
        base = flat(acc)
    elif b is None:
        base = flat(BGS[th])
    else:
        base = still(b[0], b[1], b[2])
    cv = Canvas(base, acc); v["fn"](v, cv)
    ft, fb = v.get("fades", (None, None))
    img = cv.render(grain=5 if b == "accent" else 7, vig=.25 if b == "accent" else .55, fade_top=ft, fade_bottom=fb)
    out = os.path.join(HERE, "out", v["id"] + ".png"); img.save(out); return out, th


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    log = []
    for v in COVERS:
        if v["id"].startswith(only):
            p, th = build(v); print(p)
        log.append({"id": v["id"].split("-")[0], "cover_file": f"covers/out/{v['id']}.png", "cover_style": v["style"], "theme": theme(v["id"][:3])})
    with open(os.path.join(HERE, "cover-log.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "cover_file", "cover_style", "theme"]); w.writeheader(); w.writerows(log)
