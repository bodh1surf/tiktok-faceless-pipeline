#!/usr/bin/env python3
"""hear.py - let Claude "hear" a video or audio file (cloud, no network needed).

Usage:
  python tools/hear/hear.py FILE [--refs DIR ...] [--out DIR] [--music-only]

Prints a plain report and writes FILE_hear.png (spectrogram + loudness curve)
that Claude can look at with the Read tool. Checks:
  - loudness (integrated LUFS, peak dBFS, clipping), level over time, silences
  - tempo (BPM) and rough key of the music bed
  - voice-band vs music balance over time (is the music drowning the voice?)
  - which researched reference sound it matches (Chromaprint fingerprint vs
    references/sound-id-clips + references/batch-*), so a draft's sound can be
    checked against the researched list without Shazam.
Speech-to-text and Shazam song ID need the internet: run pc_hear.py on the PC.
"""
import argparse, os, subprocess, sys, tempfile, glob, json
import numpy as np

SR = 22050
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_REFS = [os.path.join(ROOT, "references", d) for d in ("sound-id-clips", "batch-1-shazamed", "batch-2")]
AUDIO_EXT = (".mp3", ".wav", ".m4a", ".aac", ".ogg", ".flac", ".mp4", ".mov", ".webm", ".mkv")


def decode(path, sr=SR, mono=True):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vn", "-f", "f32le", "-ar", str(sr)]
    if mono:
        cmd += ["-ac", "1"]
    else:
        cmd += ["-ac", "2"]
    cmd += ["-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    y = np.frombuffer(raw, dtype=np.float32)
    return y if mono else y.reshape(-1, 2)


def loudness(path):
    import pyloudnorm as pyln
    y = decode(path, 48000, mono=False)
    if len(y) < 48000 * 0.5:
        return None, float(20 * np.log10(np.abs(y).max() + 1e-9)), 0
    lufs = pyln.Meter(48000).integrated_loudness(y)
    peak = float(20 * np.log10(np.abs(y).max() + 1e-9))
    clipped = int((np.abs(y) >= 0.999).sum())
    return lufs, peak, clipped


def fingerprint(path, seconds=120):
    import chromaprint
    y = decode(path, 11025)[: 11025 * seconds]
    pcm = (np.clip(y, -1, 1) * 32767).astype("<i2").tobytes()
    fp = chromaprint.Fingerprinter()
    fp.start(11025, 1)
    fp.feed(pcm)
    raw, _ = chromaprint.decode_fingerprint(fp.finish())
    return (np.array(raw, dtype=np.int64) & 0xFFFFFFFF).astype(np.uint32)


def fp_similarity(a, b, max_shift=None):
    """Best bit-agreement over time offsets (handles clips cut at different points)."""
    if len(a) < 8 or len(b) < 8:
        return 0.0, 0
    if len(a) > len(b):
        a, b = b, a
    best, best_off = 0.0, 0
    n = len(a)
    for off in range(-(n - 8), len(b) - 8):
        lo_a, lo_b = max(0, -off), max(0, off)
        m = min(n - lo_a, len(b) - lo_b)
        if m < 8:
            continue
        x = np.bitwise_xor(a[lo_a:lo_a + m], b[lo_b:lo_b + m])
        bits = np.unpackbits(x.view(np.uint8)).sum()
        sim = 1 - bits / (32.0 * m)
        if sim > best:
            best, best_off = sim, off
    return float(best), best_off


def match_refs(path, ref_dirs):
    q = fingerprint(path)
    results = []
    for d in ref_dirs:
        for f in sorted(glob.glob(os.path.join(d, "*"))):
            if not f.lower().endswith(AUDIO_EXT) or os.path.abspath(f) == os.path.abspath(path):
                continue
            try:
                sim, off = fp_similarity(q, fingerprint(f))
            except Exception:
                continue
            results.append((sim, off * 0.1238, os.path.relpath(f, ROOT)))
    results.sort(reverse=True)
    return results


def analyse(path, out_dir, ref_dirs, music_only):
    import librosa
    y = decode(path)
    dur = len(y) / SR
    rep = {"file": os.path.relpath(path, ROOT) if path.startswith(ROOT) else path, "seconds": round(dur, 2)}
    lufs, peak, clipped = loudness(path)
    rep["integrated_lufs"] = None if lufs is None else round(lufs, 1)
    rep["peak_dbfs"] = round(peak, 1)
    rep["clipped_samples"] = clipped

    hop = 512
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    rms_db = 20 * np.log10(rms + 1e-9)
    t = librosa.frames_to_time(np.arange(len(rms)), sr=SR, hop_length=hop)
    silent = rms_db < -45
    sil_spans, start = [], None
    for i, s in enumerate(silent):
        if s and start is None:
            start = t[i]
        if (not s or i == len(silent) - 1) and start is not None:
            if t[i] - start >= 0.4:
                sil_spans.append((round(start, 1), round(t[i], 1)))
            start = None
    rep["silences_over_0.4s"] = sil_spans[:15]
    dead = float((rms_db < -100).mean())
    rep["digital_silence_share"] = round(dead, 2)
    rep["music_bed"] = ("NONE - gaps between lines are dead silent (voice-only render; sound must be added in Studio)"
                        if dead > 0.03 else "present (audio never drops to dead silence)")

    tempo, _ = librosa.beat.beat_track(y=y, sr=SR)
    rep["tempo_bpm"] = round(float(np.atleast_1d(tempo)[0]), 1)
    chroma = librosa.feature.chroma_cqt(y=y, sr=SR).mean(axis=1)
    notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
    major = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
    minor = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
    best = max(((np.corrcoef(np.roll(p, k), chroma)[0, 1], f"{notes[k]} {m}") for k in range(12) for p, m in ((major, "major"), (minor, "minor"))))
    rep["rough_key"] = best[1]

    S = np.abs(librosa.stft(y, hop_length=hop)) ** 2
    freqs = librosa.fft_frequencies(sr=SR)
    voice = S[(freqs >= 300) & (freqs <= 3400)].sum(axis=0)
    low = S[freqs < 250].sum(axis=0)
    high = S[freqs > 5000].sum(axis=0)
    tot = S.sum(axis=0) + 1e-12
    rep["energy_share"] = {"bass<250Hz": round(float(low.sum() / tot.sum()), 2),
                           "voice 300-3400Hz": round(float(voice.sum() / tot.sum()), 2),
                           "air>5kHz": round(float(high.sum() / tot.sum()), 2)}
    flat = librosa.feature.spectral_flatness(y=y, hop_length=hop)[0]
    rep["spectral_flatness_mean"] = round(float(flat.mean()), 3)

    if ref_dirs:
        m = match_refs(path, ref_dirs)[:5]
        rep["closest_reference_sounds"] = [{"similarity": round(s, 3), "offset_s": round(o, 1), "ref": f} for s, o, f in m]
        rep["reference_match_note"] = ">=0.85 same recording; 0.75-0.85 possible (check by ear-picture); <0.75 no match (random noise floor ~0.67)"

    # picture Claude can look at
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import librosa.display
    fig, ax = plt.subplots(3, 1, figsize=(14, 9), sharex=True, gridspec_kw={"height_ratios": [3, 1, 1]})
    D = librosa.amplitude_to_db(np.abs(librosa.stft(y, hop_length=hop)), ref=np.max)
    librosa.display.specshow(D, sr=SR, hop_length=hop, x_axis="time", y_axis="log", ax=ax[0], cmap="magma")
    ax[0].set_title(f"{os.path.basename(path)}  |  {rep['integrated_lufs']} LUFS  peak {rep['peak_dbfs']} dBFS  {rep['tempo_bpm']} BPM  {rep['rough_key']}")
    ax[1].plot(t, rms_db, lw=0.7)
    ax[1].set_ylabel("level dB")
    ax[1].axhline(-45, color="r", lw=0.5)
    vt = librosa.frames_to_time(np.arange(len(voice)), sr=SR, hop_length=hop)
    ax[2].plot(vt, 10 * np.log10(voice / tot + 1e-9), lw=0.6, label="voice band share")
    ax[2].plot(vt, 10 * np.log10(low / tot + 1e-9), lw=0.6, label="bass share")
    ax[2].legend(loc="lower right", fontsize=8)
    ax[2].set_ylabel("dB share")
    ax[2].set_xlabel("seconds")
    plt.tight_layout()
    os.makedirs(out_dir, exist_ok=True)
    png = os.path.join(out_dir, os.path.splitext(os.path.basename(path))[0] + "_hear.png")
    plt.savefig(png, dpi=80)
    rep["picture"] = png
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--refs", nargs="*", default=None, help="reference dirs (default: references/sound-id-clips, batch-1-shazamed, batch-2)")
    ap.add_argument("--no-refs", action="store_true")
    ap.add_argument("--out", default="/tmp/hear")
    ap.add_argument("--music-only", action="store_true")
    a = ap.parse_args()
    refs = [] if a.no_refs else [d for d in (a.refs or DEFAULT_REFS) if os.path.isdir(d)]
    print(json.dumps(analyse(os.path.abspath(a.file), a.out, refs, a.music_only), indent=2))


if __name__ == "__main__":
    main()
