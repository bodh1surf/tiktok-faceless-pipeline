"""Render a clean 4K still (captions off) from a pipeline/v2 video, for covers.
Usage (from repo root): python covers/grab_frame.py <video_dir e.g. best01> <seconds> <out.png>"""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.join(ROOT, "pipeline", "v2")); sys.path.insert(0, ".")
d, t, out = sys.argv[1], float(sys.argv[2]), os.path.abspath(os.path.join(ROOT, sys.argv[3]))
sys.argv = ["engine.py", d]
import engine as E
from PIL import Image
E.caption = lambda *a, **k: None
Image.frombytes("RGB", (E.OW, E.OH), E.frame(int(t * E.FPS))).save(out)
print(out)
