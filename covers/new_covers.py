"""New covers (from 24 Dec 2026). Add a line, run: python3 covers/new_covers.py [id-prefix]   -> covers/out/<id>.jpg
Still = a frame that shows the video's main OBJECT big, captions off: cd pipeline/bold && NOCAP=1 python3 engine.py ../v2/bt07 scenes_bt07 12.5
The object sits in the bottom half, clear of the words (crop h 1.0, py .96 is a good start). Check it at 130 px wide, the size in the profile grid."""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import template as T
V = [  # (series number, id, still in covers/stills, crop, label <=26, [hero lines], sub <=30)
]
if __name__ == "__main__":
    p = os.path.join(H, "covers_new.json"); json.dump([T.entry2(*v) for v in V], open(p, "w"), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(H, "make_cover_v2.py"), p] + sys.argv[1:], check=True)
