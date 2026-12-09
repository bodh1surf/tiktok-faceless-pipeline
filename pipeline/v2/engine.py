"""16:9 faceless motivational video engine.
Usage: python3 engine.py <video_dir> [comma-separated preview seconds]
Reads <dir>/script.json + timing.json + voice.wav and scenes from scenes_<dir>.py.
Writes <dir>/out.mp4 (voice only, no music: add a trending sound in TikTok).
"""
import json, math, os, random, subprocess, sys, importlib
import numpy as np, cairo
from PIL import Image, ImageFilter
from multiprocessing import Pool

_D = sys.argv[1] if len(sys.argv) > 1 else None
ASPECT = json.load(open(f'{_D}/script.json')).get('aspect', '16:9') if _D else '16:9'
VERT = ASPECT == '9:16'
W, H = (1080, 1920) if VERT else (1920, 1080)   # logical canvas: all scene code draws in these coordinates
_C0 = json.load(open(f'{_D}/script.json')) if _D else {}
# Owner standard (2026-12-05): 4K + 60 fps. Override per video with "fps" / "scale" in script.json (scale 1 = 1080p).
FPS = _C0.get('fps', 60); SC = int(__import__('os').environ.get('VM_SCALE', _C0.get('scale', 2))); OW, OH = W * SC, H * SC   # output pixels
# Channel theme (owner, 2026-12-05): emerald accent #2BD97C, red #E5322D only for losses. See research/style-guide.md.
# GOLD is kept as the name of the accent so existing scene files still work.
# Colour tests (owner 2026-12-06): green is no longer fixed. script.json "theme": green | mono | red | grey (dark backgrounds).
# Light (white-background) themes need inverted ink + no glow: not built yet.
_TH = {'green': ((0x2B, 0xD9, 0x7C), (7, 10, 8), (11, 16, 13)), 'mono': ((242, 242, 242), (8, 8, 8), (14, 14, 14)),
       'red': ((0xE5, 0x32, 0x2D), (10, 7, 7), (16, 10, 10)), 'grey': ((0xB8, 0xB8, 0xB8), (9, 9, 9), (13, 13, 13))}[_C0.get('theme', 'green')]
# Quality-gap look v3 (9 Dec 2026, research/quality-gap): "look": "v3" in script.json. One warm gold accent #F5B82E on every
# video (theme ignored), red only for losses, huge 3-word Anton captions, no ghost words / floors, everything above 62% height.
V3 = _C0.get('look') == 'v3'
if V3: _TH = ((0xF5, 0xB8, 0x2E), (8, 8, 8), (20, 17, 12))
WHITE = (0.949, 0.949, 0.949); ACCENT = tuple(c / 255 for c in _TH[0]); GOLD = ACCENT; RED = (0xE5 / 255, 0x32 / 255, 0x2D / 255); GREY = (0.45, 0.45, 0.45)
if _C0.get('theme') == 'red' and not V3: RED = (0.42, 0.42, 0.42)   # red theme: red is the hero colour, losses go dim grey
YG, CX, CY, CAP_Y = (1330, 540, 1000, 520) if VERT else (880, 960, 560, 190)
if V3 and not VERT: YG, CY, CAP_Y = 660, 420, 175   # safe area: TikTok UI covers the bottom ~35%
_CFG = json.load(open(f'{_D}/script.json')) if _D else {}
CAP_SIZE = _CFG.get('cap_size', 165 if V3 else 92 if VERT else 74)
CAP_FONT = _CFG.get('cap_font', 'Anton' if V3 else 'Inter ExtraBold')   # e.g. 'Montserrat' (fonts/ has the free TTFs)
END_HOLD = 2.2; BOXED = _C0.get('theme') in ('mono', 'grey') and not V3; BASE_Z = _CFG.get('base_zoom', 1.0); LIFT = _CFG.get('lift', 0); XFADE = _CFG.get('xfade', 0.35); FADE_OUT = _CFG.get('fade_out', 0.7)

# ---------- maths ----------
def cl(x, a=0., b=1.): return max(a, min(b, x))
def seg(u, a, b): return cl((u - a) / (b - a)) if b > a else float(u >= a)
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return 3 * x * x - 2 * x * x * x
def lerp(a, b, t): return a + (b - a) * t
def rgba(ctx, c, a=1.): ctx.set_source_rgba(c[0], c[1], c[2], a)

# ---------- drawing primitives ----------
# Windows: cairo 1.18 resolves fonts via DirectWrite, which only knows Inter as family "Inter" (with
# Inter-SemiBold.ttf + Inter-ExtraBold.ttf installed: normal weight -> SemiBold, bold -> ExtraBold).
_WIN_FONT = {'Inter ExtraBold': ('Inter', cairo.FONT_WEIGHT_BOLD), 'Inter SemiBold': ('Inter', cairo.FONT_WEIGHT_NORMAL)} if sys.platform == 'win32' else {}
def font(ctx, size, w='Inter ExtraBold'):
    fam, wt = _WIN_FONT.get(w, (w, cairo.FONT_WEIGHT_NORMAL if w == 'Anton' else cairo.FONT_WEIGHT_BOLD))
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, wt); ctx.set_font_size(size)

def text_c(ctx, s, x, y, size, col=WHITE, a=1., w='Inter ExtraBold', spacing=0):
    size = max(28, size); font(ctx, size, w)   # Reviewer E3: nothing under 28 px
    if spacing:
        widths = [ctx.text_extents(ch).x_advance + spacing for ch in s]; tw = sum(widths) - spacing; cx = x - tw / 2
        for ch, wd in zip(s, widths):
            ctx.move_to(cx, y); rgba(ctx, col, a); ctx.show_text(ch); cx += wd
        ctx.new_path(); return tw
    e = ctx.text_extents(s); ctx.move_to(x - e.x_advance / 2, y); rgba(ctx, col, a); ctx.show_text(s); ctx.new_path(); return e.x_advance

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

import builtins as _bi
POST_TEXT = _bi.__dict__.setdefault('_VM_POST_TEXT', [])   # shared by __main__ and the 'engine' module the scenes import
def pill(ctx, s, x, y, a=1., size=26, filled=True, col=WHITE):
    if a <= 0: return                  # Reviewer E3 + owner: sharp-corner tag (no rounded pills), >= 30 px text
    size = max(34, size); font(ctx, size); e = ctx.text_extents(s); pw, ph = e.x_advance + size * 1.0, size * 1.6   # Reviewer o03 r2: tag text >= 34 px
    rrect(ctx, x - pw / 2, y - ph / 2, pw, ph, 2)
    if filled:
        rgba(ctx, col, a); ctx.fill(); ctx.move_to(x - e.x_advance / 2, y + size * .36)
        if .3 * col[0] + .59 * col[1] + .11 * col[2] > .45:   # Reviewer o03 r4 / o05 r3: light fill -> solid #111 text, drawn AFTER the bloom
            POST_TEXT.append((ctx.get_matrix(), x - e.x_advance / 2, y + size * .36, size, s, a))
        else: ctx.set_source_rgba(1, 1, 1, a); ctx.show_text(s)   # dark accent/red fill -> white text
    else:
        rgba(ctx, col, a); ctx.set_line_width(3.5); ctx.stroke(); ctx.move_to(x - e.x_advance / 2, y + size * .36); ctx.show_text(s)
    ctx.new_path()

def line(ctx, x1, y1, x2, y2, w=7, col=WHITE, a=1.):
    if a <= 0: return
    ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); rgba(ctx, col, a); ctx.move_to(x1, y1); ctx.line_to(x2, y2); ctx.stroke()

def ground(ctx, a=1., dashed=False, x0=160, x1=W - 160, y=YG):
    ctx.save(); ctx.set_line_width(3); rgba(ctx, WHITE, .35 * a)
    if dashed: ctx.set_dash([14, 12])
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke(); ctx.restore()
    g = cairo.RadialGradient(CX, y, 10, CX, y, 700); g.add_color_stop_rgba(0, 1, 1, 1, .09 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.save(); ctx.translate(CX, y); ctx.scale(1, .12); ctx.translate(-CX, -y); ctx.arc(CX, y, 700, 0, 7); ctx.set_source(g); ctx.fill(); ctx.restore()

def spotlight(ctx, x, a=1., top=60, col=WHITE, spread=200):
    if a <= 0: return
    g = cairo.LinearGradient(0, top, 0, YG); g.add_color_stop_rgba(0, *col, 0.0); g.add_color_stop_rgba(1, *col, .14 * a)
    ctx.move_to(x - 30, top); ctx.line_to(x + 30, top); ctx.line_to(x + spread, YG); ctx.line_to(x - spread, YG); ctx.close_path(); ctx.set_source(g); ctx.fill()

def glow_dot(ctx, x, y, r, col=GOLD, a=1.):
    g = cairo.RadialGradient(x, y, 1, x, y, r); g.add_color_stop_rgba(0, *col, .45 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 7); ctx.fill()

def arrow(ctx, x1, y1, x2, y2, p, a=1., col=WHITE, w=5, head=22):
    p = cl(p)
    if p <= 0: return
    ex, ey = lerp(x1, x2, p), lerp(y1, y2, p); line(ctx, x1, y1, ex, ey, w, col, a)
    ang = math.atan2(y2 - y1, x2 - x1)
    for d in (2.6, -2.6): line(ctx, ex, ey, ex + math.cos(ang + d) * head, ey + math.sin(ang + d) * head, w, col, a)

def money(v):
    return f'${v:,.0f}'

# ---------- stick figure ----------
STAND = dict(lean=0, lt1=-7, lt2=-5, rt1=7, rt2=5, la1=-14, la2=-10, ra1=14, ra2=10, head=0)
SLUMP = dict(lean=16, lt1=-5, lt2=-4, rt1=6, rt2=5, la1=10, la2=8, ra1=20, ra2=14, head=24)
THINK = dict(lean=0, lt1=-7, lt2=-5, rt1=7, rt2=5, la1=-14, la2=-10, ra1=40, ra2=160, head=-8)
ARMSUP = dict(lean=0, lt1=-12, lt2=-10, rt1=12, rt2=10, la1=-150, la2=-165, ra1=150, ra2=165, head=-10)
POINT = dict(lean=0, lt1=-7, lt2=-5, rt1=7, rt2=5, la1=-14, la2=-10, ra1=80, ra2=88, head=0)
SHRUG = dict(lean=0, lt1=-7, lt2=-5, rt1=7, rt2=5, la1=-60, la2=-150, ra1=60, ra2=150, head=6)

def walk_pose(ph, amp=24):
    s = math.sin(ph); c2 = math.sin(ph + math.pi)
    return dict(lean=4, lt1=amp * s, lt2=amp * s - max(0, -s) * 22, rt1=amp * c2, rt2=amp * c2 - max(0, -c2) * 22,
                la1=-amp * .8 * s, la2=-amp * .8 * s + 15, ra1=-amp * .8 * c2, ra2=-amp * .8 * c2 + 15, head=0)

def mix(p, q, t): return {k: lerp(p.get(k, 0), q.get(k, 0), t) for k in set(p) | set(q)}
def flip(p):
    q = dict(p); q['lean'] = -p['lean']
    for k in ('lt1', 'lt2', 'rt1', 'rt2', 'la1', 'la2', 'ra1', 'ra2'): q[k] = -p[k]
    q['head'] = -p.get('head', 0); return q

def breathe(p, t, amt=2.5):
    q = dict(p); q['la2'] = p['la2'] - amt * math.sin(t * 2); q['ra2'] = p['ra2'] + amt * math.sin(t * 2); return q

def vec(a, l): r = math.radians(a); return math.sin(r) * l, math.cos(r) * l

def figure(ctx, x, yg, h, pose, a=1., col=WHITE, dashed=False, lw=None, hip_y=None):
    if a <= 0: return
    thigh, shin, torso, upa, fore, hr = .24 * h, .23 * h, .30 * h, .17 * h, .16 * h, .085 * h
    lw = lw or (max(10, h * .085) if V3 else max(4, h * .026)); feet = []   # v3: solid, thick silhouettes
    for s in ('l', 'r'):
        t1 = vec(pose[s + 't1'], thigh); t2 = vec(pose[s + 't2'], shin); feet.append((t1, (t1[0] + t2[0], t1[1] + t2[1])))
    hy = hip_y if hip_y is not None else yg - max(f[1][1] for f in feet)
    ctx.save(); ctx.translate(x, hy)
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); rgba(ctx, col, a)
    if dashed: ctx.set_dash([lw * 2.2, lw * 1.6])
    for k, f in feet: ctx.move_to(0, 0); ctx.line_to(*k); ctx.line_to(*f); ctx.stroke()
    sx, sy = math.sin(math.radians(pose['lean'])) * torso, -math.cos(math.radians(pose['lean'])) * torso
    ctx.move_to(0, 0); ctx.line_to(sx, sy); ctx.stroke()
    for s in ('l', 'r'):
        u = vec(pose[s + 'a1'], upa); f = vec(pose[s + 'a2'], fore)
        ctx.move_to(sx, sy + 6); ctx.line_to(sx + u[0], sy + 6 + u[1]); ctx.line_to(sx + u[0] + f[0], sy + 6 + u[1] + f[1]); ctx.stroke()
    ha = math.radians(pose['lean'] * .6 + pose.get('head', 0) * .5)
    ctx.arc(sx + math.sin(ha) * (hr + lw * 1.2), sy - math.cos(ha) * (hr + lw * 1.2), hr, 0, 2 * math.pi)
    if V3: ctx.fill_preserve()
    ctx.stroke()
    ctx.restore(); return hy

def person_icon(ctx, x, yg, s, col=GREY, a=1.):
    if a <= 0: return
    rgba(ctx, col, a); ctx.arc(x, yg - s * 1.55, s * .32, 0, 2 * math.pi); ctx.fill()
    rrect(ctx, x - s * .45, yg - s * 1.12, s * .9, s * 1.12, s * .3); ctx.fill()

def coin(ctx, x, y, r, a=1., col=GOLD):
    ctx.new_path(); ctx.set_line_width(max(3, r * .12)); rgba(ctx, col, a); ctx.arc(x, y, r, 0, 7); ctx.stroke(); text_c(ctx, '$', x, y + r * .42, r * 1.15, col, a)

def jar(ctx, x, y, w, h, fill, a=1., col=WHITE, fcol=GOLD):
    if fill > 0:
        fh = (h - 16) * cl(fill); rrect(ctx, x - w / 2 + 10, y + h - 8 - fh, w - 20, fh, 10); rgba(ctx, fcol, .85 * a); ctx.fill()
    ctx.set_line_width(6); rgba(ctx, col, a); rrect(ctx, x - w / 2, y, w, h, 18); ctx.stroke()
    line(ctx, x - w / 2 - 8, y, x + w / 2 + 8, y, 8, col, a)

def clock(ctx, x, y, r, t, a=1., col=WHITE, speed=1.):
    ctx.new_path(); ctx.set_line_width(6); rgba(ctx, col, a); ctx.arc(x, y, r, 0, 7); ctx.stroke()
    for k in range(12):
        an = k * math.pi / 6; line(ctx, x + math.cos(an) * r * .82, y + math.sin(an) * r * .82, x + math.cos(an) * r * .92, y + math.sin(an) * r * .92, 4, col, a * .7)
    m = t * speed * 2 * math.pi; line(ctx, x, y, x + math.sin(m) * r * .75, y - math.cos(m) * r * .75, 6, col, a)
    line(ctx, x, y, x + math.sin(m / 12) * r * .5, y - math.cos(m / 12) * r * .5, 8, col, a)

def calendar(ctx, x, y, w, h, top, big, a=1., col=WHITE, bigcol=WHITE, bigsize=None):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 20); rgba(ctx, col, a); ctx.set_line_width(6); ctx.stroke()
    line(ctx, x - w / 2 + 4, y - h / 2 + h * .24, x + w / 2 - 4, y - h / 2 + h * .24, 5, col, a)
    text_c(ctx, top, x, y - h / 2 + h * .165, h * .085, col, a, 'Inter ExtraBold', 4)
    text_c(ctx, big, x, y + h * .28, bigsize or h * .42, bigcol, a)
    for rx in (-w * .25, w * .25): line(ctx, x + rx, y - h / 2 - 22, x + rx, y - h / 2 + 18, 8, col, a)

def star(ctx, x, y, r, a=1., col=GOLD):
    rgba(ctx, col, a)
    for i in range(10):
        rr = r if i % 2 == 0 else r * .42; an = -math.pi / 2 + i * math.pi / 5
        (ctx.move_to if i == 0 else ctx.line_to)(x + math.cos(an) * rr, y + math.sin(an) * rr)
    ctx.close_path(); ctx.fill()

def cross(ctx, x, y, s, p, a=1.):
    line(ctx, x - s, y - s, lerp(x - s, x + s, eo(p * 2)), lerp(y - s, y + s, eo(p * 2)), 10, RED, a)
    if p > .5: line(ctx, x + s, y - s, lerp(x + s, x - s, eo(p * 2 - 1)), lerp(y - s, y + s, eo(p * 2 - 1)), 10, RED, a)

# ---------- captions ----------
def spoken_caption(ctx, sc, u, first=False):
    """Reviewer fix E1/E2 (2026-12-06): captions are the spoken words, max 4 per chunk, split on pauses.
    A chunk stays until the next one starts, so the caption area is never blank while the voice plays."""
    ch = sc['chunks']
    k = max([i for i, c in enumerate(ch) if c[0]['s'] - CAP_LEAD <= u] or [0])
    words = ch[k]; size = CAP_SIZE; font(ctx, size, CAP_FONT); sp = ctx.text_extents(' ').x_advance
    pad = [28 if (w['acc'] and BOXED) else 0 for w in words]
    ws = [ctx.text_extents(w['t']).x_advance for w in words]; tw = sum(ws) + sum(pad) + sp * (len(ws) - 1)
    if tw > W - 160:   # long hook line: shrink to fit
        f = (W - 160) / tw; size *= f; font(ctx, size, CAP_FONT); sp *= f; ws = [x * f for x in ws]; pad = [x * f for x in pad]; tw = (W - 160)
    x = CX - tw / 2; y = CAP_Y
    if VERT is False:   # Reviewer b01 (1): dark scrim behind the caption so scene shapes never fight it
        g = cairo.LinearGradient(0, 0, 0, CAP_Y + (60 if V3 else 110)); g.add_color_stop_rgba(0, 0, 0, 0, .8); g.add_color_stop_rgba(.7, 0, 0, 0, .6); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.rectangle(0, 0, W, CAP_Y + (60 if V3 else 110)); ctx.set_source(g); ctx.fill()
    fade_out = 1 - eo(seg(u, sc['b'] - sc['a'] - .12, sc['b'] - sc['a'])) if sc is not SCENES[-2] else 1 - eo(seg(u, sc['vend'] - sc['a'] + .5, sc['vend'] - sc['a'] + .8))
    for w, ww, pd in zip(words, ws, pad):
        x += pd / 2
        p = 1. if (first and k == 0) else eo((u - (w['s'] - CAP_LEAD)) / CAP_POP)
        if p > 0:
            s_ = lerp(.85, 1, p); ctx.save(); ctx.translate(x + ww / 2, y - size * .35); ctx.scale(s_, s_)
            font(ctx, size, CAP_FONT)
            if w['acc'] and BOXED:   # Reviewer b01 (9): mono/grey accent = white box, dark text (discplined.mind boxed key words)
                ctx.rectangle(-ww / 2 - 12, -size * .5, ww + 24, size * 1.02); rgba(ctx, RED if w['acc'] == 'red' else WHITE, p * fade_out); ctx.fill()
                ctx.move_to(-ww / 2, size * .35); rgba(ctx, (.04, .04, .04), p * fade_out); ctx.show_text(w['t']); ctx.restore()
            else:
                ctx.move_to(-ww / 2, size * .35); rgba(ctx, RED if w['acc'] == 'red' else GOLD if w['acc'] else WHITE, p * fade_out); ctx.show_text(w['t']); ctx.restore()
        x += ww + sp + pd / 2

def caption(ctx, sc, u, instant=False):
    cap = sc['cap']
    if not cap: return
    out, on = [], False                # *word* = accent colour, ^word^ = red (losses only)
    for w in cap.split(' '):
        if w[:1] in '*^': on = 'red' if w[0] == '^' else True
        out.append((w.replace('*', '').replace('^', ''), on))
        if '*' in w[1:] or '^' in w[1:]: on = False
    size = CAP_SIZE; font(ctx, size, CAP_FONT); sp = ctx.text_extents(' ').x_advance
    widths = [ctx.text_extents(w).x_advance for w, _ in out]
    rows, cur, cw = [], [], 0          # wrap into lines that fit the frame
    for i, ww in enumerate(widths):
        if cur and cw + sp + ww > W - 140: rows.append((cur, cw)); cur, cw = [], 0
        cur.append(i); cw += (sp if len(cur) > 1 else 0) + ww
    rows.append((cur, cw))
    vdur = max(.3, (sc['vend'] - sc['a']) * .7); n = len(out)
    fade_out = 1 - eo(seg(u, sc['b'] - sc['a'] - .2, sc['b'] - sc['a']))
    y0 = CAP_Y - (len(rows) - 1) * size * .55
    for r, (idxs, rw) in enumerate(rows):
        x = CX - rw / 2; y = y0 + r * size * 1.1
        for i in idxs:
            (w, acc), ww = out[i], widths[i]
            t0 = sc['wt'][i] - CAP_LEAD if sc.get('wt') else i / max(1, n) * vdur   # exact spoken-word time if words.json exists
            p = 1. if instant else eo((u - t0) / CAP_POP)
            if p > 0:
                s_ = lerp(.85, 1, p); ctx.save(); ctx.translate(x + ww / 2, y - size * .35); ctx.scale(s_, s_)
                font(ctx, size, CAP_FONT); ctx.move_to(-ww / 2, size * .35); rgba(ctx, RED if acc == 'red' else GOLD if acc else WHITE, p * fade_out); ctx.show_text(w); ctx.restore()
            x += ww + sp

# ---------- loading ----------
D = _D
S = json.load(open(f'{D}/script.json')); T = json.load(open(f'{D}/timing.json'))
SCENES = [dict(name=l['scene'], cap=l['cap'], text=l.get('text', ''), a=t['start'], b=t['next'], vend=t['end'], word=l.get('word'), punch=l.get('punch'), nocap=l.get('nocap'), split=l.get('split')) for l, t in zip(S['lines'], T)]
# Exact caption timing (2026-12-05): each caption word pops in when its word is spoken (words.py -> words.json).
# CAP_LEAD starts the pop slightly early so the word is fully on screen as it is heard.
CAP_LEAD = _CFG.get('cap_lead', 0.05); CAP_POP = _CFG.get('cap_pop', 0.12)
if os.path.exists(f'{D}/words.json') and not _CFG.get('even_captions'):
    import words as _words
    for sc, wl, t in zip(SCENES, json.load(open(f'{D}/words.json')), T):
        if sc['cap']:
            sc['wt'] = [x - sc['a'] for x in _words.caption_times(sc['cap'].replace('*', '').replace('^', '').split(' '), wl, t['start'], t['end'])]
elif __name__ == '__main__' and not _CFG.get('even_captions'):
    print('no words.json: captions use estimated timing (run: python words.py', D + ')')
_N1 = dict(zip('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(), range(20)))
_N10 = dict(zip('twenty thirty forty fifty sixty seventy eighty ninety'.split(), range(20, 100, 10)))
_NM = {'hundred': 100, 'thousand': 1000, 'million': 10 ** 6, 'billion': 10 ** 9}
_UNITS = {'percent', 'years', 'year', 'months', 'month', 'days', 'day', 'hours', 'hour', 'minutes', 'minute', 'weeks', 'week', 'dollars', 'dollar', 'times', 'people', 'wallets'}
def _k(v): return f'${v // 1000}K' if v >= 1000 and v % 1000 == 0 else f'${v:,}'
def _numify(wl, text, cap=''):
    """Reviewer N1/N2 (2026-12-06): spoken number phrases -> digits ($5,000 / 22% / 365), keep sentence punctuation for chunk breaks."""
    tt = text.split()
    _capd = cap.replace('*', '').replace('^', '').replace('~', '')
    raw = [(tt[i] if len(tt) == len(wl) else w['w']) for i, w in enumerate(wl)]
    out, i = [], 0
    def nw(k): return _words.norm(raw[k]) if k < len(raw) else ''
    while i < len(wl):
        w0 = nw(i); j, total, cur, isnum = i, 0, 0, False
        while j < len(wl):
            x = nw(j)
            if x in _N1: cur += _N1[x]
            elif x in _N10: cur += _N10[x]
            elif x in _NM and (isnum or x != 'hundred' or True) and (isnum or j > i):
                m = _NM[x]
                if m == 100: cur = (cur or 1) * 100
                else: total += (cur or 1) * m; cur = 0
            elif x == 'a' and j == i and nw(j + 1) in _NM: cur = 0
            elif x == 'and' and isnum and (nw(j + 1) in _N1 or nw(j + 1) in _N10): pass
            else: break
            if x != 'a' and x != 'and': isnum = True
            if raw[j][-1:] in '.,?!;:': j += 1; break
            j += 1
        if isnum and j > i:
            v = total + cur; last = raw[j - 1]; nxt = nw(j); n_words = j - i
            unit = nxt in _UNITS and last[-1:] not in '.,?!;:'
            if v >= 10 or n_words > 1 or (unit and (v > 1 or nxt in ('dollars', 'dollar', 'percent'))):
                t = f'{v:,}'; k = j
                if unit and nxt in ('dollars', 'dollar'): t = '$' + t; last = raw[j]; k = j + 1
                elif unit and nxt == 'percent': t = t + '%'; last = raw[j]; k = j + 1
                elif not unit and (f'${v:,}' in _capd or _k(v) in _capd): t = '$' + t   # Reviewer r3 (a): unit carried from the script caption
                elif not unit and f'{v}%' in _capd: t = t + '%'
                elif unit: t = t + ' ' + raw[j].strip('",').rstrip('.?!;:').upper(); last = raw[j]; k = j + 1   # "11 YEARS" stays together
                out.append(dict(t=t, raw=t, s=wl[i]['s'], e=wl[k - 1]['e'], num=True, end=last[-1:] in '.?!', comma=last[-1:] in ',;:'))
                i = k; continue
        r = raw[i]; out.append(dict(t=r.strip('",').rstrip('.?!;:').upper(), raw=r, s=wl[i]['s'], e=wl[i]['e'], num=False, end=r.rstrip('"')[-1:] in '.?!', comma=r.rstrip('"')[-1:] in ',;:'))
        i += 1
    return out

_ADJ = {'own', 'good', 'bad', 'new', 'old', 'big', 'small', 'same', 'real', 'best', 'worst', 'first', 'last', 'next', 'other', 'every', 'each', 'most', 'more', 'less', 'whole', 'only', 'one', 'two', 'easy', 'hard', 'who\'s', 'whos', 'american', 'average', 'typical', 'single', 'extra', 'true', 'great'}
_GLUE = {'who', 'whos', 'his', 'her', 'its', 'of', 'the', 'a', 'an', 'to', 'you', 'it', 'that', 'than', 'and', 'or', 'in', 'on', 'for', 'with', 'is', 'are', 'your', 'their', 'my', 'his', 'her', 'at', 'by', 'from', 'be', 'not'}
def _split(c, mx):
    """Reviewer b01 (2): a 5-word clause stays whole; longer ones split where no chunk starts with a glue word ('of', 'you', ...)."""
    n = len(c)
    if n <= mx + 1 and not (n == mx + 1 and False): return [c]
    best = None
    def bad(ch):   # Reviewer N5: never end on a glue word or an adjective; avoid starting on glue
        e = _words.norm(ch[-1]['t']); b0 = _words.norm(ch[0]['t'])
        return (2 if b0 in _GLUE and b0 not in ('you', 'not', 'the', 'a', 'an', 'your', 'their', 'his', 'her', 'my') else 0) + (6 if e in _GLUE or e in _ADJ or e in ('that\'s', 'thats', 'who\'d', 'whod', 'who\'ll', 'wholl', 'about', 'than', 'like', 'into', 'onto', 'over', 'these', 'those', 'this', 'he', 'she', 'they', 'we', 'i', 'do', 'does', 'so', 'but', 'if', 'when', 'what', 'how', 'just', 'can', 'will', 'would') or e.endswith(('ican', 'ful', 'ous', 'ive')) else 0) + abs(len(ch) - 3) * .3
    import itertools
    for cuts in (cu for k in range(-(-n // (mx + 2)), -(-n // mx) + 1) for cu in itertools.combinations(range(2, n - 1), k - 1)):
        k = len(cuts) + 1
        b = (0,) + cuts + (n,); chs = [c[b[i]:b[i + 1]] for i in range(k)]
        if any(len(x) > mx + 2 or len(x) < 2 for x in chs): continue
        sc_ = sum(bad(x) for x in chs) + sum(.8 * (len(x) - mx) for x in chs if len(x) > mx)
        if best is None or sc_ < best[0]: best = (sc_, chs)
    if best and best[0] >= 6 and n <= 6: return [c]   # Reviewer o06 r3: no clean cut -> keep the clause whole
    return best[1] if best else [c[i:i + mx] for i in range(0, n, mx)]

def _chunks(sc, wl):
    acc = {}
    on = False
    for w in sc['cap'].split(' '):
        if w[:1] in '*^': on = 'red' if w[0] == '^' else True
        if on and _words.norm(w.replace('*', '').replace('^', '')) not in _GLUE: acc[_words.norm(w.replace('*', '').replace('^', '').replace(',', '').lstrip('$'))] = on
        if '*' in w[1:] or '^' in w[1:]: on = False
    toks = _numify(wl, sc.get('text', ''), sc.get('cap', ''))
    mx = _CFG.get('cap_words', 3 if V3 else 4)
    first_line = sc is SCENES[0]
    items = [dict(t=w['t'], s=w['s'] - sc['a'], acc=True if w['num'] else acc.get(_words.norm(w['raw'])), end=w['end'], comma=w['comma']) for w in toks]
    clauses, cur = [], []                      # N2: break at sentence ends / commas first
    for w in items:
        cur.append(w)
        if w['end'] or w['comma']: clauses.append(cur); cur = []
    if cur: clauses.append(cur)
    merged = []
    for c in clauses:                          # tiny clauses join their neighbour inside the same sentence
        if merged and not merged[-1][-1]['end'] and len(merged[-1]) + len(c) <= mx and (len(c) <= 2 or len(merged[-1]) <= 2): merged[-1] = merged[-1] + c
        else: merged.append(c)
    out = []
    if sc.get('split'):                        # per-line override from script.json: "split": [8, 4] = chunk sizes in spoken words
        k = 0
        for n in sc['split']: out.append(items[k:k + n]); k += n
        if k < len(items): out.append(items[k:])
        merged = []
    for ci, c in enumerate(merged):            # then balanced chunks of <= mx words (hook: one long line, Reviewer b02 (4))
        out += _split(c, 7 if (first_line and ci == 0) else mx)
    if len(out) > 1 and len(out[-1]) == 1 and len(out[-2]) < 5 and not out[-2][-1]['end'] and not out[-1][0]['t'][:1].isdigit() and not out[-1][0]['t'][:1] == '$': last = out.pop(); out[-1] += last   # no orphan last word
    sc_len = sc['vend'] - sc['a']
    def _dur(j): return (out[j + 1][0]['s'] if j + 1 < len(out) else sc_len) - out[j][0]['s']
    j = 0
    while len(out) > 1 and j < len(out) and not sc.get('split'):       # Reviewer o06 r4: no flash chunks; anything on screen < 0.7 s merges into a neighbour
        if _dur(j) < 0.7:
            cand = [k for k in (j - 1, j + 1) if 0 <= k < len(out)]
            ok = [k for k in cand if not out[min(j, k)][-1]['end']] or cand   # prefer not to merge across a sentence end
            nb = min(ok, key=lambda k: len(out[k]))
            a_, b_ = min(j, nb), max(j, nb)
            if len(out[a_]) + len(out[b_]) <= mx + 3: out[a_:b_ + 1] = [out[a_] + out[b_]]; j = max(0, a_ - 1); continue
        j += 1
    assert sum(len(c) for c in out) == len(toks), ('caption lost words', sc['name'])   # Reviewer b02 (3): every spoken word lands in a chunk
    seen = False
    for c in out:                              # Reviewer b02 (8): one accent per caption
        hit = False
        for w in c:
            if w['acc'] and hit: w['acc'] = None
            elif w['acc']: hit = True
    return out
if os.path.exists(f'{D}/words.json') and _CFG.get('captions', 'spoken') == 'spoken':
    import words as _words
    for sc, wl in zip(SCENES, json.load(open(f'{D}/words.json'))):
        if wl and sc['cap'] is not None and not sc.get('punch') and not sc.get('nocap'): sc['chunks'] = _chunks(sc, wl)
# E1 fallback for summary captions: never let a partial caption sit; fully shown by 70% of the line
for sc in SCENES:
    if sc.get('wt'):
        lim = .7 * (sc['vend'] - sc['a']); wt = [min(x, lim) for x in sc['wt']]
        for i in range(1, len(wt)): wt[i] = min(wt[i], wt[i - 1] + .6)
        sc['wt'] = wt
# E9: end <= 1 s after the last word (money videos keep >= 61.2 s for Creator Rewards)
_vend = SCENES[-1]['vend']
TOTAL = round(max(_vend + 1.0, 61.2 if _vend > 58.5 else 0), 2) if _CFG.get('tight_end', True) else (S['total'] if 'total' in S else SCENES[-1]['b'] + END_HOLD)
SCENES[-1]['b'] = min(SCENES[-1]['b'], TOTAL)
if _CFG.get('tight_end', True): SCENES[-1]['b'] = max(SCENES[-1]['a'] + 1.0, min(SCENES[-1]['b'], _vend - .35))   # end card overlaps the last words   # 'total' in script.json pins exact length
SCENES.append(dict(name='end' if SCENES[-1]['name'] != 'end' else 'outro', cap='', a=SCENES[-1]['b'], b=TOTAL, vend=TOTAL))
MOD = importlib.import_module(f'scenes_{D}')
FN = {k[3:]: v for k, v in vars(MOD).items() if k.startswith('sc_')}

yy, xx = (np.mgrid[0:OH, 0:OW].astype(np.float32) / SC)
VIG = np.exp(-(((xx - CX) / (1150 if not VERT else 700)) ** 2 + ((yy - CY) / (700 if not VERT else 1050)) ** 2))
BG = (np.array(_TH[1], np.float32) + np.array(_TH[2], np.float32) * VIG[..., None])  # #070A08 edge -> #121A15 centre
DUST = np.random.RandomState(1).rand(110, 4)

def draw_scene(ctx, i, t):
    sc = SCENES[i]; u, d = t - sc['a'], sc['b'] - sc['a']
    z = BASE_Z * (1.0 + .09 * (u / max(d, .1)) + .015 * math.sin(t * .9))   # Reviewer E7: never fully still
    if sc.get('punch'): return          # Reviewer b03/b04: a punch line is always alone (no visual, no outline word)
    if sc.get('word') and not V3: giant_word(ctx, sc['word'], u, d)
    ox, oy = CX, CY + 60
    ctx.save(); ctx.translate(ox, oy); ctx.scale(z, z); ctx.translate(-ox + 24 * math.sin(t * .8), -oy + 10 * math.sin(t * .95) - LIFT)   # Reviewer b02 r2 (4): stronger idle camera drift
    FN[sc['name']](ctx, u, d, t); ctx.restore()

def giant_word(ctx, w, u, d):
    """Owner-approved 2026-12-06 (discplined.mind 881K look): huge outline keyword behind the scene, slow drift."""
    size = min(460, (W - 120) / max(1, len(w)) * 1.9)
    ctx.save(); font(ctx, size, 'Anton'); e = ctx.text_extents(w)
    z = 1.0 + .06 * (u / max(d, .1)); ctx.translate(CX, CY + 40); ctx.scale(z, z)
    ctx.move_to(-e.x_advance / 2, e.height / 2); ctx.text_path(w)
    a = .2 * eo(u / .5) * (1 - eo(seg(u, d - .3, d)))   # Reviewer b01 (5): 8% was invisible on a phone
    ctx.set_line_width(3); rgba(ctx, WHITE, a); ctx.stroke(); ctx.restore()

def frame(fi):
    POST_TEXT.clear(); t = fi / FPS
    idx = max(i for i, s in enumerate(SCENES) if s['a'] <= t) if t < TOTAL else len(SCENES) - 1
    sc = SCENES[idx]; u = t - sc['a']
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); ctx = cairo.Context(surf); ctx.set_antialias(cairo.ANTIALIAS_BEST); ctx.scale(SC, SC)
    for dx, dy, ds, dp in DUST:
        ctx.arc((dx * W + t * 8 * (dp - .5)) % W, (dy * H - t * 9 * dp) % H, 1 + ds * 1.8, 0, 7); ctx.set_source_rgba(1, 1, 1, .1 + .16 * dp); ctx.fill()
    TR = SCENES[idx].get('tr') or _CFG.get('transition', 'exit')
    if idx > 0 and u < .42 and TR in ('slide', 'zoom', 'wipe'):   # owner 2026-12-06: more transition styles, still no double exposure
        p = eio(u / .42)
        if TR == 'slide':
            ctx.save(); ctx.translate(-W * p, 0); draw_scene(ctx, idx - 1, t); ctx.restore()
            ctx.save(); ctx.translate(W * (1 - p), 0); draw_scene(ctx, idx, t); ctx.restore()
        elif TR == 'zoom':
            po = eio(u / .24)
            if po < 1:
                ctx.save(); ctx.translate(CX, CY); ctx.scale(1 + .3 * po, 1 + .3 * po); ctx.translate(-CX, -CY)
                ctx.push_group(); draw_scene(ctx, idx - 1, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - po); ctx.restore()
            pi_ = eio((u - .14) / .28)
            if pi_ > 0:
                ctx.save(); ctx.translate(CX, CY); ctx.scale(.82 + .18 * pi_, .82 + .18 * pi_); ctx.translate(-CX, -CY)
                ctx.push_group(); draw_scene(ctx, idx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(pi_); ctx.restore()
        else:   # wipe: an accent bar sweeps across, revealing the new scene behind it
            xw = lerp(-120, W + 120, p)
            ctx.save(); ctx.rectangle(xw, -50, W + 200, H + 100); ctx.clip(); draw_scene(ctx, idx - 1, t); ctx.restore()
            ctx.save(); ctx.rectangle(-50, -50, xw + 50, H + 100); ctx.clip(); draw_scene(ctx, idx, t); ctx.restore()
            ctx.new_path(); ctx.rectangle(xw - 14, -50, 28, H + 100); rgba(ctx, GOLD, .9); ctx.fill()
    elif idx > 0 and u < .42:  # Reviewer E5: old scene exits first (0.25 s), new one enters after; no double exposure
        po = eio(u / .25)
        if po < 1:
            ctx.save(); ctx.translate(CX, CY); ctx.scale(1 - .06 * po, 1 - .06 * po); ctx.translate(-CX, -CY)
            ctx.push_group(); draw_scene(ctx, idx - 1, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - po); ctx.restore()
        pi_ = eio((u - .17) / .25)
        if pi_ > 0:
            ctx.save(); ctx.translate(CX, CY); ctx.scale(1.05 - .05 * pi_, 1.05 - .05 * pi_); ctx.translate(-CX, -CY)
            ctx.push_group(); draw_scene(ctx, idx, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(pi_); ctx.restore()
    else:
        draw_scene(ctx, idx, t)
    if fi % 15 == 0 and not sc.get('punch') and (u >= .42 or idx == 0) and sc['name'] != 'outro':   # Reviewer b04: report visuals entering the caption band (top 12%)
        _al = np.ndarray((OH, OW, 4), np.uint8, surf.get_data())[:int(OH * (.27 if V3 else .19)), :, 3]
        if (_al > 110).mean() > .0003: sys.stderr.write(f'CAPTION-BAND HIT {t:.1f}s\n')
    if sc.get('punch'):                 # full-screen punch line: big centred caption
        global CAP_SIZE, CAP_Y
        _cs, _cy = CAP_SIZE, CAP_Y; CAP_SIZE, CAP_Y = (200 if V3 else 150 if not VERT else 130), CY + 40
        pz = 1 + .07 * eio(u / max(sc['b'] - sc['a'], .1))   # Reviewer b02 r2 (4): punch line slowly pushes in, never a still frame
        ctx.save(); ctx.translate(CX, CY + 40); ctx.scale(pz, pz); ctx.translate(-CX, -CY - 40)
        caption(ctx, sc, u); ctx.restore(); CAP_SIZE, CAP_Y = _cs, _cy
    elif idx == len(SCENES) - 1 and SCENES[-2].get('chunks') and u < .12:
        spoken_caption(ctx, SCENES[-2], t - SCENES[-2]['a'])   # last words keep their caption over the end card
    elif sc.get('chunks'):
        spoken_caption(ctx, sc, u, first=(idx == 0))
    elif not sc.get('nocap'):
        caption(ctx, sc, u, instant=(idx == 0))
    buf = np.ndarray((OH, OW, 4), np.uint8, surf.get_data()).astype(np.float32)
    rgb = buf[..., [2, 1, 0]]; a = buf[..., 3:4] / 255.
    img = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
    g1 = np.asarray(img.resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(4)).resize((OW, OH), Image.BILINEAR), np.float32)
    g2 = np.asarray(img.resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5)).resize((OW, OH), Image.BILINEAR), np.float32)
    out = BG * (1 - a) + rgb + g1 * .75 + g2 * .45
    if POST_TEXT:   # tag text on light fills, sharp and solid (no glow)
        ps = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH); pc = cairo.Context(ps); pc.set_antialias(cairo.ANTIALIAS_BEST)
        for m, tx, ty, size, s, al in POST_TEXT:
            pc.set_matrix(m); font(pc, size); pc.move_to(tx, ty); pc.set_source_rgba(.067, .067, .067, al); pc.show_text(s)
        POST_TEXT.clear()
        pb = np.ndarray((OH, OW, 4), np.uint8, ps.get_data()).astype(np.float32); pa = pb[..., 3:4] / 255.
        out = out * (1 - pa) + pb[..., [2, 1, 0]]
    out *= cl((TOTAL - t) / FADE_OUT)
    noise = np.random.RandomState(fi).randint(-4, 5, (OH // (2 * SC), OW // (2 * SC), 1)).repeat(2 * SC, 0).repeat(2 * SC, 1).astype(np.float32)
    return np.clip(out + noise, 0, 255).astype(np.uint8).tobytes()

if __name__ == '__main__':
    if len(sys.argv) > 2:
        for s in sys.argv[2].split(','):
            Image.frombytes('RGB', (OW, OH), frame(int(float(s) * FPS))).save(f'{D}/prev_{s}.jpg', quality=85)
        sys.exit()
    frames = range(int(round(TOTAL * FPS)))
    audio = f'{D}/voice.wav'
    if hasattr(MOD, 'sfx_events'):   # optional quiet SFX layer mixed under the voice (sfx.py)
        import sfx; audio = sfx.build(D, MOD.sfx_events(SCENES, TOTAL), TOTAL)
    ff = subprocess.Popen([__import__('shutil').which('ffmpeg') or __import__('imageio_ffmpeg').get_ffmpeg_exe(), '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
                           '-i', audio, '-af', 'apad,loudnorm=I=-14:TP=-1.5', '-shortest',
                           '-c:v', 'libx264', '-preset', __import__('os').environ.get('VM_PRESET', 'slow'), '-crf', '20', '-profile:v', 'high', '-level', '5.2', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                           '-movflags', '+faststart', f'{D}/out.mp4'], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for k, b in enumerate(pool.imap(frame, frames, chunksize=6)):
            ff.stdin.write(b)
            if k % 120 == 0: print(k, '/', len(frames), flush=True)
    ff.stdin.close(); ff.wait(); print('done', TOTAL)
