"""Look test for the neon kit: one still with car, bars, slab, coin, house, figure.
python lookdev_neon.py OUT.png [W H] (env ENGINE=CYCLES SAMPLES=.. THEME=gold|white|red)"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from neon3d import *
import kit3d
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = args[0]; W, H = (int(a) for a in (args[1:3] if len(args) >= 3 else (960, 540)))
sc, T = setup(W, H, 30, 1, os.environ.get("THEME", "gold"), int(os.environ.get("SAMPLES", 24)))
mirror_floor(T); stars()
E = mat_emit("edge", T["accent"], 7); EW = mat_emit("edgew", T["neutral"], 5); ER = mat_emit("edger", T["loss"], 7)
TX = mat_emit("txt", T["neutral"], 4); TA = mat_emit("txta", T["accent"], 6)
c = car("car", "sedan", E, (0, 0, 0), R(0)); spin_wheels(c, 0.4)
c2 = car("car2", "old", EW, (-6.5, 2.5, 0), R(10))
for i, h in enumerate((0.8, 1.6, 2.7, 4.2)):
    b = bar(f"b{i}", 0.7, 0.7, E, loc=(4.2 + i * 1.1, 2.2, 0)); set_bar_height(b, h)
s = slab("s", 2.6, 0.75, "$500 / MONTH", E, TA, T["accent"], loc=(0, -0.3, 3.0), size=0.42)
coin("coin", 0.45, E, loc=(2.6, -1.2, 0.9))
house("h", EW, loc=(-3.5, 6, 0))
M = mat_rim("fig", T["neutral"])
J = kit3d.figure("fig", (-2.4, -0.6, 0), M, 1.05, R(20)); kit3d.pose(J, 0.3)
light("AREA", "key", (3, -6, 7), 600, size=6, rot=(R(45), 0, R(25)))
cam, tgt = camera(30)
cam.location = (-3.0, -9.5, 1.6); tgt.location = (0.6, 0, 1.0)
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
