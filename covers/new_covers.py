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
 (88, "m81-first-book-at-65", "m81.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "HER FIRST BOOK CAME AT", ["65."], "WHO TOLD YOU IT'S TOO LATE?"),
 (89, "m85-cookbook-at-49", "m85.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "FIRST COOKBOOK AT AGE", ["49."], "SHE BURNED THINGS FIRST"),
 (90, "m86-ten-percent-stopped", "m86.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "WOULD YOU HAVE STOPPED?", ["ONLY", "10% DID."], "HE WAS COUGHING IN A DOORWAY"),
 (91, "m87-talk-to-the-stranger", "m87.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "WE ALL GUESS IT WRONG", ["SAY HI."], "NINE EXPERIMENTS AGREE"),
 (92, "m89-waitress-table-six", "m89.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "SHE KEPT HIS CUP CLEAN", ["TABLE 6."], "HE STOPPED COMING IN"),
 (97, "m91-shocked-themselves", "m91.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "ALONE FOR 15 MINUTES", ["12 OF 18."], "PRESSED THE SHOCK BUTTON"),
 (98, "m93-framed-the-c", "m93.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "HER WORST GRADE", ["FRAMED."], "THEN HER PROFESSOR SAW IT"),
 (99, "m95-one-parking-lot", "m95.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "DAD NEVER RAISED HIS VOICE", ["AGAIN."], "52 SUNDAYS IN ONE LOT"),
]
if __name__ == "__main__":
    p = os.path.join(H, "covers_new.json"); json.dump([T.entry2(*v) for v in V], open(p, "w"), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(H, "make_cover_v2.py"), p] + sys.argv[1:], check=True)
