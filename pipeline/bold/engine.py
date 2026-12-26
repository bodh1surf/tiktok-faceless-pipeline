"""Bold-look engine. python3 engine.py <video_dir> <scenes_module> [preview seconds,comma]  (run from pipeline/bold)
Needs <dir>/script.json voice.wav timing.json words.json. Writes <dir>/out.mp4 (1080p60 voice only) or <dir>/prev_*.png."""
import json, math, os, subprocess, sys, importlib, random
import numpy as np, cairo
from PIL import Image, ImageFilter
from bkit import *
import bkit

CTX = {}
_rng = random.Random(3)
DUST = [(_rng.uniform(0, W), _rng.uniform(0, H), _rng.uniform(5, 26), _rng.uniform(.03, .08), _rng.uniform(-40, 40), _rng.uniform(-25, 12)) for _ in range(40)]

def build_caps(cfg, words):
    caps = []
    for li, l in enumerate(cfg['lines']):
        ws = words[li]; chunks = []
        for ch in l['caps'].split('|'):
            items = []
            for tk in ch.split():
                key = '*' in tk; tk = tk.replace('*', ''); n = 1
                if '=' in tk: tk, n = tk.rsplit('=', 1); n = int(n)
                items.append((tk.replace('_', ' ').rstrip(',:;') if '$' not in tk else tk, key, n))
            chunks.append(items)
        tot = sum(n for ch in chunks for _, _, n in ch)
        if tot != len(ws):
            print(f'caption word mismatch line {li}: caps {tot} vs spoken {len(ws)}'); s0, e0 = (ws[0]['s'], ws[-1]['e'])
            ws = [{'s': s0 + (e0 - s0) * i / tot} for i in range(tot)]
        i = 0
        for ch in chunks:
            caps.append([ws[i]['s'], None, [(w, k) for w, k, _ in ch]]); i += sum(n for _, _, n in ch)
    for i in range(len(caps)): caps[i][1] = caps[i + 1][0] if i + 1 < len(caps) else caps[i][0] + 4
    return caps

def split_caps(caps):
    """a chunk that would shrink below 3/4 size is shown as two, so every caption is big. Needs a cairo context; run once on the first frame."""
    if VERT: return caps
    out = []
    for s, e, wl in caps:
        w = sum(tw(q, CAP_SIZE) for q, _ in wl) + tw(' ', CAP_SIZE) * (len(wl) - 1)
        if w <= W * .84 / .75 or len(wl) < 2 or e - s < .5: out.append([s, e, wl]); continue
        ln_ = [len(q) + 1 for q, _ in wl]; k = min(range(1, len(wl)), key=lambda i: abs(sum(ln_[:i]) - sum(ln_[i:]))); m = s + (e - s) * sum(ln_[:k]) / sum(ln_); out += [[s, m, wl[:k]], [m, e, wl[k:]]]
    return out

def draw_tag(t, a=1.0):
    """the series name, on screen from the first second: only 1-2% of viewers reach a spoken 'next in...' at the end."""
    c = CTX['cfg']; s = c.get('series')
    if not s: return
    n = f"  {c['part']}" if c.get('part') else ''; a = eo(seg(t, .9, 1.3)); sz = 78; y = H - 58 if not VERT else 1545; w = tw(s.upper(), sz); frect(56, y - 35, 13, 70, 3, ACC, a)
    text(s.upper(), 90, y, sz, WHITE, a * .92, 'l', outline=7); text(n, 90 + w, y, sz, GOLD, a, 'l', outline=7)

def draw_caption(t, caps, end_t):
    cur = None
    for s, e, wl in caps:
        if s - .03 <= t: cur = (s, e, wl)
    if cur is None or t >= end_t: cur = caps[0]
    s, e, wl = cur; c = P.c; size = CAP_SIZE; maxw = W * .84
    def width(ws, sz): return sum(tw(w, sz) for w, _ in ws) + tw(' ', sz) * (len(ws) - 1)
    lines = [wl]
    if width(wl, size) > maxw:
        if VERT and len(wl) > 1:   # wrap to two lines
            k = len(wl) // 2 + (len(wl) % 2); lines = [wl[:k], wl[k:]]
        size = min(size, size * maxw / max(width(l, size) for l in lines))
    k = 1 + .06 * (1 - eo((t - s) / .12)) if t > .05 else 1.0   # pop scale
    a = cl((t - s + .03) / .05) if t > .05 else 1.0
    lh = size * 1.08; y0 = CAP_Y - (len(lines) - 1) * lh / 2
    for li, ws in enumerate(lines):
        y = y0 + li * lh; tot = width(ws, size); x = CX - tot / 2
        with at(CX, y, k):
            for w, key in ws:
                ww = tw(w, size); text(w, x, y, size, ACC if key else WHITE, a, 'l', outline=size * .09); x += ww + tw(' ', size)

def scene_group(S, i, t, a, dx, zoom):
    P.zoom = zoom; c = P.c; c.save(); c.translate(dx + 8 * math.sin(t * 1.2 + i), H * (.006 if CTX['cfg'].get('cut') != 'slide' else .045) * math.sin(t * 1.3 + i * 2) + (70 if VERT else 150)); c.translate(CX, CY); zz = zoom + (.03 if VERT else 0); c.scale(zz, zz); c.translate(-CX, -CY)
    c.push_group(); S.SCENES[i](t); c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()

def draw(t, glow):
    S = CTX['S']; P.glow = glow; P.t = t; c = P.c; st = CTX['starts']
    if not glow:
        c.set_source_rgb(.03, .035, .04); c.paint()
        g = cairo.RadialGradient(CX, CY, 100, CX, CY, max(W, H) * .7); g.add_color_stop_rgba(0, .10, .12, .14, .6); g.add_color_stop_rgba(1, 0, 0, 0, 0); c.set_source(g); c.paint()
        for x, y, r, al, vx, vy in DUST:
            px, py = (x + vx * t) % W, (y + vy * t) % H; g = cairo.RadialGradient(px, py, 0, px, py, r); g.add_color_stop_rgba(0, 1, 1, 1, al); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.arc(px, py, r, 0, 7); c.fill()
    n = len(st); i = max([k for k in range(n) if t >= st[k] - .0] or [0])
    d = max(.5, (st[i + 1] if i + 1 < n else CTX['total']) - st[i]); q = (t - st[i]) / d      # camera: every scene pushes in, or every third one pulls back; a clean cut lands with a small punch
    zoom = (1.0 + .075 * q if i % 3 != 2 else 1.075 - .075 * q) + (.05 * (1 - eo((t - st[i]) / .22)) if i else 0); zoom = 1.0 + .055 * eo(t / .8) + .025 * q if i == 0 else zoom; P.truck = (18 - 36 * q) * (1 if i % 2 else -1)      # first scene: a fast push in that shows depth at once
    if CTX['cfg'].get('cut') != 'slide': u = 1.0
    else: zoom = 1.0 + .012 * math.sin(t * .9 + i); u = eo(seg(t, st[i], st[i] + .22)) if i > 0 else 1.0
    if i > 0 and u < 1: scene_group(S, i - 1, t, 1 - u, -u * W * .12, 1.0)
    if i > 0 and u < 1: scene_group(S, i, t, u, (1 - u) * W * .14, zoom)
    else: scene_group(S, i, t, 1.0, 0, zoom)
    c.identity_matrix()
    if not glow:                                    # vignette: the corners fall away, the eye stays on the middle
        g = cairo.RadialGradient(CX, H * .52, min(W, H) * .42, CX, H * .52, math.hypot(W, H) * .56); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .62); c.set_source(g); c.paint()
    if glow: c.scale(1 / GS, 1 / GS)
    else:
        if not CTX.get('split'): CTX['caps'] = split_caps(CTX['caps']); CTX['split'] = True
        if not os.environ.get('NOCAP'): draw_tag(t); draw_caption(t, CTX['caps'], CTX['voice_end'] + S.LOOP_AT + .2)

def setup(vdir, mod):
    cfg = json.load(open(f'{vdir}/script.json', encoding='utf-8')); words = json.load(open(f'{vdir}/words.json')); timing = json.load(open(f'{vdir}/timing.json'))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); S = importlib.import_module(mod)
    starts = [min(w[0]['s'], tm['start']) if w else tm['start'] for w, tm in zip(words, timing)]; starts[0] = 0.0
    voice_end = timing[-1]['end']; total = voice_end + S.TAIL
    CTX.update(cfg=cfg, words=words, timing=timing, S=S, caps=build_caps(cfg, words), starts=starts, total=total, voice_end=voice_end)
    S.init(cfg, words, timing, starts); return total

def frame_bytes(i):
    t = i / FPS
    m = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); P.c = cairo.Context(m); draw(t, False); m.flush()
    g = cairo.ImageSurface(cairo.FORMAT_RGB24, W // GS, H // GS); P.c = cairo.Context(g); P.c.set_source_rgb(0, 0, 0); P.c.paint(); P.c.scale(1 / GS, 1 / GS); draw(t, True); g.flush()
    A = np.ndarray((H, W, 4), np.uint8, m.get_data())[:, :, :3].astype(np.uint16)
    gi = Image.fromarray(np.ascontiguousarray(np.ndarray((H // GS, W // GS, 4), np.uint8, g.get_data())[:, :, :3]))
    g1 = np.asarray(gi.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR), np.uint16); g2 = np.asarray(gi.filter(ImageFilter.GaussianBlur(2.5)).resize((W, H), Image.BILINEAR), np.uint16)
    G = (g1 * 12 + g2 * 3) // 8; A = np.maximum(A, G) + G // 6
    return np.minimum(A, 255).astype(np.uint8).tobytes()

def _init(vdir, mod): setup(vdir, mod)

def main():
    vdir, mod = sys.argv[1], sys.argv[2]; total = setup(vdir, mod)
    if len(sys.argv) > 3:
        for s in sys.argv[3].split(','):
            b = np.frombuffer(frame_bytes(int(float(s) * FPS)), np.uint8).reshape(H, W, 3)[:, :, ::-1]
            Image.fromarray(np.ascontiguousarray(b)).save(f'{vdir}/prev_{float(s):05.2f}.png')
        return
    from multiprocessing import Pool
    n = int(total * FPS); out = f'{vdir}/out.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{vdir}/voice_sfx.wav' if os.path.exists(f'{vdir}/voice_sfx.wav') else f'{vdir}/voice.wav',
        '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,apad', '-c:v', 'libx264', '-preset', os.environ.get('VM_PRESET', 'medium'), '-crf', '17', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get('JOBS', os.cpu_count())), _init, (vdir, mod)) as pool:
        for k, b in enumerate(pool.imap(frame_bytes, range(n), chunksize=6)):
            ff.stdin.write(b)
            if k % 600 == 0: print(f'{k}/{n}', flush=True)
    ff.stdin.close(); ff.wait(); print('wrote', out, f'{total:.1f}s')

if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import engine; engine.main()
