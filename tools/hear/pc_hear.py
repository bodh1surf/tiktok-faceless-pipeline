#!/usr/bin/env python3
"""pc_hear.py - the internet half of Claude's ears. Run on the owner's Windows PC
(via Remote Control), because the cloud container blocks model downloads and Shazam.

Setup once:  py -3.11 -m pip install -r tools/hear/requirements-pc.txt

  py -3.11 tools/hear/pc_hear.py transcribe FILE [--model small]
      Speech-to-text with word timings (faster-whisper, runs offline after the
      first model download). On a music track any words found = VOCALS (banned).
  py -3.11 tools/hear/pc_hear.py shazam FILE
      Names the song (title, artist, Shazam link) - checks a sound is the researched one.
  py -3.11 tools/hear/pc_hear.py listen SECONDS [--out FILE.wav]
      Records what the PC is playing (system audio loopback, e.g. a TikTok Studio
      draft playing in Chrome), saves a WAV, then runs shazam + transcribe on it.
  py -3.11 tools/hear/pc_hear.py all FILE      transcribe + shazam
Prints JSON. Push any WAV you want deep-checked so the cloud hear.py can analyse it.
"""
import argparse, asyncio, json, os, sys, time, warnings

# Windows console is cp1252: song titles with non-ASCII chars would crash print().
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
# soundcard loopback warns "data discontinuity" on Windows; harmless, keep output clean.
warnings.filterwarnings("ignore", message="data discontinuity")


def transcribe(path, model="small"):
    from faster_whisper import WhisperModel
    m = WhisperModel(model, device="cpu", compute_type="int8")
    segs, info = m.transcribe(path, word_timestamps=True, vad_filter=True)
    out = [{"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()} for s in segs]
    return {"language": info.language, "lang_prob": round(info.language_probability, 2),
            "segments": out, "text": " ".join(s["text"] for s in out),
            "speech_found": bool(out)}


def shazam(path):
    from shazamio import Shazam
    async def run():
        return await Shazam().recognize(path)
    r = asyncio.run(run())
    t = r.get("track")
    if not t:
        return {"match": None}
    return {"match": True, "title": t.get("title"), "artist": t.get("subtitle"),
            "url": t.get("url"), "shazam_key": t.get("key")}


def listen(seconds, out=None):
    import numpy as np, soundcard as sc, wave
    spk = sc.default_speaker()
    mic = sc.get_microphone(id=str(spk.name), include_loopback=True)
    sr = 48000
    data = mic.record(samplerate=sr, numframes=int(sr * seconds))
    out = out or os.path.join(os.getcwd(), f"listen_{time.strftime('%Y%m%d_%H%M%S')}.wav")
    pcm = (np.clip(data, -1, 1) * 32767).astype("<i2")
    with wave.open(out, "wb") as w:
        w.setnchannels(pcm.shape[1]); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())
    peak = float(np.abs(data).max())
    return out, peak


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["transcribe", "shazam", "listen", "all"])
    ap.add_argument("arg")
    ap.add_argument("--model", default="small")
    ap.add_argument("--out")
    a = ap.parse_args()
    res = {}
    path = a.arg
    if a.cmd == "listen":
        path, peak = listen(float(a.arg), a.out)
        res["recorded"] = path
        res["peak"] = round(peak, 3)
        if peak < 0.001:
            res["warning"] = "silence recorded - is the clip playing and not muted?"
    if a.cmd in ("shazam", "all", "listen"):
        try:
            res["shazam"] = shazam(path)
        except Exception as e:
            res["shazam"] = {"error": str(e)}
    if a.cmd in ("transcribe", "all", "listen"):
        res["transcript"] = transcribe(path, a.model)
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
