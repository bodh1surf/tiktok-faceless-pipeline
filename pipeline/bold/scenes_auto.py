"""Data-driven scenes: no hand-drawn file per video. Each script.json line has "sc":
 {"place":"kitchen", "who":"mom", "verb":"cheer", "obj":"mug", "big":"$472K", "at":"word", "col":"gold|green|red", "lay":0-3}
Layouts: 0 person left + object right + giant text; 1 object huge centre + text above; 2 two people (who, who2) + text; 3 giant text + small object + sparkles.
Use:  python3 engine.py ../v2/<id> scenes_auto   (engine imports this module; it reads the cfg in init)."""
from bkit import *
from people import *
from props import *
import people as _pp, props as _pr

TAIL = 0.9; LOOP_AT = 0.0; F = FLOOR
Q = Cue(); S = Q.S
SCENES = []; CFG = {}
COL = {'gold': GOLD, 'green': ACC, 'red': RED, 'white': WHITE, 'blue': BLUE}

def _find(mods, name):
    for m in mods:
        f = getattr(m, name, None)
        if callable(f): return f
    raise ValueError(f'unknown drawing: {name}')

def _obj(name, x, y, size, t, kw=None):
    import inspect
    f = _find((_pr, _pp), name); ps = list(inspect.signature(f).parameters); kw = dict(kw or {})
    for p in ('t', 'tt'):
        if p in ps and p not in kw: kw[p] = t
    return f(x, y, size, **kw)

def _scene(i, sc):
    place = sc.get('place', 'livingroom'); who = sc.get('who'); who2 = sc.get('who2'); verb = sc.get('verb', 'cheer'); obj = sc.get('obj')
    big = sc.get('big', ''); at = sc.get('at'); col = COL.get(sc.get('col', 'gold'), GOLD); lay = sc.get('lay', i % 4); num = sc.get('count'); kw = sc.get('kw')
    def sce(t):
        _find((_pp,), place)()
        k, a = Q.pop(t, i, at) if at else (1.0, 1.0)
        shown = big
        if num and big:       # count up to the number (num = [start, end]) in the big text, '{}' marks where
            n = lerp(num[0], num[1], eo(seg(t, S(i) + .2, (Q(i, at) if at else S(i) + 1.5) + .6))); shown = big.replace('{}', f'{int(n):,}')
        sz = sc.get('size', 260); osz = sc.get('osize', 1.0); bob = 14 * math.sin(t * 3 + i)
        def bigtext(s_, x, y, sz_, col_, a_): sz_ *= 1 + .035 * math.sin(t * 5 + i); text(s_, x, y, min(sz_, fit(s_, 1500 if lay in (1, 2, 3) else 800, sz_)), col_, a_, outline=16)
        def person_(x, who_, face=1, ph=0):
            u = .55 + .35 * math.sin(t * 7 + ph)
            if who_ == 'you': person(x, F, 600, 'stand', kind='you', face=face, to=verb, u=u)
            else: person(x, F, 600, 'stand', look=who_, face=face, to=verb, u=u, mood=sc.get('mood', 1))
        if lay == 0:
            if who: person_(380, who)
            if obj: _obj(obj, 1060, F + bob, 480 * osz, t, kw)
            if shown: bigtext(shown, 1450, 400, sz * max(.01, k), col, a)
        elif lay == 1:
            if obj: _obj(obj, 960, F + bob, 520 * osz * (.7 + .3 * min(1, k)), t, kw)
            if shown: bigtext(shown, 960, 430, sz * max(.01, k), col, a)
            if who: person_(240, who, ph=1)
        elif lay == 2:
            if who: person_(360, who)
            if who2: person_(1560, who2, face=-1, ph=2)
            elif obj: _obj(obj, 1500, F + bob, 440 * osz, t, kw)
            if shown: bigtext(shown, 960, 450, sz * max(.01, k), col, a)
        else:
            if shown: bigtext(shown, 960, 420, sz * 1.15 * max(.01, k), col, a)
            if obj: _obj(obj, 480 if who else 960, F + bob, 420 * osz, t, kw)
            if who: person_(1480, who, face=-1)
            sparkles(t, 16, col, .6)
        if lay != 3: sparkles(t, 14, col, .55)
    return sce

def init(cfg, words, timing, starts):
    Q.init(cfg, words, timing, starts); CFG.update(cfg); SCENES.clear()
    for i, l in enumerate(cfg['lines']): SCENES.append(_scene(i, l.get('sc', {})))

def cover(F_, T):
    sc = (CFG.get('cover') or CFG['lines'][0].get('sc', {})); _find((_pp,), sc.get('place', 'livingroom'))()
    if sc.get('obj'): _obj(sc['obj'], 960, F_ + 10, 640, 0, sc.get('kw'))
