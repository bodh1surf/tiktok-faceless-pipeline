"""New covers (from 24 Dec 2026). Add a line, run: python3 covers/new_covers.py [id-prefix]   -> covers/out/<id>.jpg
Still = drawn for the cover (not a video frame, those got cropped): add cover(F, T) to scenes_<id>.py, then cd pipeline/bold && python3 cover_still.py <id>
Use the crop below as it is. Check it at 130 px wide, the size in the profile grid."""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import template as T
V = [  # (series number, id, still in covers/stills, crop, label <=26, [hero lines], sub <=30)
 (85, "m78-mom-kept-the-receipt", "m78.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "MOM KEPT IT FOR 40 YEARS", ["ONE", "RECEIPT."], "WHAT DID YOURS GIVE UP?"),
 (86, "m79-friend-never-pays", "m79.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "YOUR FRIEND OWES YOU", ["$300.", "SO WHAT?"], "HE PAID IN SOMETHING ELSE"),
 (87, "m80-tv-27-work-weeks", "m80.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "YOUR TV COSTS YOU", ["27", "WEEKS."], "OF FULL-TIME WORK. A YEAR."),
]
if __name__ == "__main__":
    p = os.path.join(H, "covers_new.json"); json.dump([T.entry2(*v) for v in V], open(p, "w"), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(H, "make_cover_v2.py"), p] + sys.argv[1:], check=True)
