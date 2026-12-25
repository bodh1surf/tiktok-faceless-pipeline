"""The picture for a cover, drawn for the cover: python3 cover_still.py <id> (from pipeline/bold) -> covers/stills/<id>.jpg (1080x1920)
scenes_<id>.py needs `def cover(F, T):` with F = floor, T = top of the art. Everything between x 60-1020 and y T-F is safe: the words sit above T and the
profile grid cuts the picture off below about y 1680. One hero object as big as fits, one person at most, whole heads."""
import importlib, os, sys
H0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H0)
vid = sys.argv.pop(1)
import bkit; bkit.W, bkit.H, bkit.VERT, bkit.CX, bkit.CY, bkit.TOP, bkit.FLOOR = 1080, 1920, True, 540, 960, 1200, 1650
import numpy as np, engine
from PIL import Image
S = importlib.import_module(f'scenes_{vid}'); S.LOOP_AT = 0
S.SCENES = [lambda t: S.cover(bkit.FLOOR, bkit.TOP)]
engine.scene_group = lambda S_, i, t, a, dx, zoom: S.SCENES[0](t)
os.environ['NOCAP'] = '1'; engine.CTX.update(cfg={}, S=S, starts=[0.0], total=5, caps=[], split=True, voice_end=5)
b = np.frombuffer(engine.frame_bytes(60), np.uint8).reshape(1920, 1080, 3)[:, :, ::-1]
out = os.path.join(H0, f'../../covers/stills/{vid}.jpg'); Image.fromarray(np.ascontiguousarray(b)).save(out, quality=94); print('wrote', os.path.normpath(out))
