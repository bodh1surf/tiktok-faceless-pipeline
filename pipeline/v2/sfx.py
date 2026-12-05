"""Quiet SFX layer (our own synthesized sounds, no copyright): whoosh on moves, tick on counters, pop on labels,
soft impact on the payoff. Mixed ~20-26 dB under the voice so the TikTok sound added later stays clean.
Usage from a scenes file: def sfx_events(scenes, total): return [(t_seconds, 'whoosh'|'tick'|'pop'|'impact'|'riser', gain), ...]
"""
import os, numpy as np, soundfile as sf
SR = 24000
rng = np.random.RandomState(7)

def _env(n, a, r):
    e = np.ones(n, np.float32); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    e[na:] = np.exp(-np.linspace(0, r, n - na)); return e

def _lp(x, k):  # cheap one-pole low-pass, k in (0,1): smaller = darker
    y = np.empty_like(x); acc = 0.
    for i, v in enumerate(x): acc += k * (v - acc); y[i] = acc
    return y

def whoosh(d=.45):
    n = int(d * SR); x = rng.randn(n).astype(np.float32)
    # band sweep: mix of two low-passes, brighter in the middle
    a = _lp(x, .05); b = _lp(x, .25); m = np.sin(np.linspace(0, np.pi, n)) ** 2
    y = (a * (1 - m) + b * m) * np.sin(np.linspace(0, np.pi, n)) ** 1.5
    return y / (np.abs(y).max() + 1e-9)

def tick():
    n = int(.018 * SR); x = rng.randn(n).astype(np.float32); x = x - _lp(x, .3)
    return x * np.exp(-np.linspace(0, 9, n)) / 2

def pop():
    n = int(.09 * SR); t = np.arange(n) / SR; f = np.linspace(1100, 700, n)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45)).astype(np.float32)

def impact():
    n = int(1.1 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (48 + 40 * np.exp(-t * 18)) * t) * np.exp(-t * 4.5)
    air = _lp(rng.randn(n).astype(np.float32), .08) * np.exp(-t * 7) * 1.4
    y = body + air; return (y / np.abs(y).max()).astype(np.float32)

def riser(d=1.2):
    n = int(d * SR); x = rng.randn(n).astype(np.float32); ramp = np.linspace(0, 1, n) ** 2
    y = _lp(x, .03) * (1 - ramp) + _lp(x, .35) * ramp; y *= ramp
    return y / (np.abs(y).max() + 1e-9)

GEN = dict(whoosh=whoosh, tick=tick, pop=pop, impact=impact, riser=riser)
LEVEL = dict(whoosh=.10, tick=.10, pop=.07, impact=.30, riser=.08)

def build(d, events, total):
    v, sr = sf.read(os.path.join(d, 'voice.wav'), dtype='float32')
    if v.ndim > 1: v = v.mean(1)
    n = int(total * SR) + SR; fx = np.zeros(n, np.float32)
    cache = {}
    for t, kind, g in events:
        if kind == 'riser': s = riser()
        else: s = cache.setdefault(kind, GEN[kind]())
        i = int(t * SR) - (len(s) if kind == 'riser' else 0); i = max(0, i); j = min(n, i + len(s))
        fx[i:j] += s[:j - i] * LEVEL[kind] * g
    out = np.zeros(n, np.float32); out[:len(v)] += v[:n]
    out += fx * np.abs(v).max()
    p = os.path.join(d, 'voice_sfx.wav'); sf.write(p, np.clip(out, -1, 1), SR); return p
