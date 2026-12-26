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
 (100, "m99-fished-forty-years", "m99.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "CAUGHT NOTHING FOR", ["40 YEARS."], "THEN THEO CHECKED THE HOOK"),
 (101, "m101-traded-dads-sandwich", "m101.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "SHE NEVER ATE ONE", ["TRADED."], "DAD KNEW THE WHOLE TIME"),
 (102, "m103-city-bus-to-florida", "m103.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "HE TURNED LEFT, NOT RIGHT", ["1,300 MILES."], "IN A NEW YORK CITY BUS"),
 (103, "m97-fine-doubled-lateness", "m97.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "THEY ADDED A FINE", ["TWICE AS LATE."], "THE FINE MADE IT WORSE"),
 (104, "m105-janitor-graduated", "m105.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "HE MOPPED IT FOR 19 YEARS", ["GRADUATED."], "FROM THE SCHOOL HE CLEANED"),
 (105, "m107-eleven-birthdays", "m107.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "SHE TEXTED A STRANGER", ["11 YEARS."], "HE NEVER SAID WRONG NUMBER"),
 (106, "m109-secret-eight-billion", "m109.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "HE GAVE IT AWAY IN SECRET", ["$8 BILLION."], "HIS PARTNERS HAD NO IDEA"),
 (107, "m111-war-after-the-war", "m111.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "THE WAR WAS OVER", ["29 YEARS."], "HE THOUGHT IT WAS A TRICK"),
 (108, "m113-sixty-years-to-space", "m113.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "SHE WAITED FOR SPACE", ["60 YEARS."], "THE FLIGHT TOOK TEN MINUTES"),
 (109, "m115-struck-seven-times", "m115.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "STRUCK BY LIGHTNING", ["7 TIMES."], "THEN A BEAR TOOK HIS TROUT"),
 (110, "m117-nasa-super-soaker", "m117.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "A NASA ENGINEER MADE THIS", ["$200M TOY."], "HE HAD TO SUE FOR HIS SHARE"),
 (93, "m82-quiet-kid-signs-checks", "m82.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "NOBODY LAUGHED LAST", ["THE CHECKS."], "THE QUIET KID NOW SIGNS THEM"),
 (94, "m83-ray-carried-one-photo", "m83.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "NOT OF HIS KIDS", ["1 PHOTO."], "THE BACK SAID ONE WORD"),
 (95, "m90-buffett-after-fifty", "m90.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "HE BOUGHT HIS FIRST AT 11", ["99.6%."], "OF IT CAME AFTER AGE 50"),
 (111, "m119-eddie-the-eagle", "m119.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "HE FINISHED LAST TWICE", ["LAST."], "THEN THEY CHANGED THE RULES"),
 (112, "m121-slowest-swimmer-won", "m121.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "SLOWEST IN OLYMPIC HISTORY", ["HE WON."], "HE SWAM THE RACE ALONE"),
 (113, "m123-fake-captain", "m123.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "THE UNIFORM WAS SECONDHAND", ["FAKE."], "HE ARRESTED A REAL MAYOR"),
 (114, "m125-sold-the-eiffel-tower", "m125.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "A CON MAN IN PARIS", ["FOR SALE."], "HE SOLD IT, THEN TRIED AGAIN"),
 (115, "m127-shipped-himself-home", "m127.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "TOO BROKE FOR A TICKET", ["IN A BOX."], "LONDON TO AUSTRALIA"),
 (96, "m84-commute-six-weeks", "m84.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "230 HOURS A YEAR", ["5.75 WEEKS."], "SPENT DRIVING TO WORK"),
 (116, "m129-sailed-alone-at-fourteen", "m129.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "A COURT SAID NO", ["AGE 14."], "SHE SAILED AROUND THE WORLD"),
 (117, "m131-barrel-over-niagara", "m131.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "SHE SENT THE CAT FIRST", ["NIAGARA."], "IN A BARREL, AT 63"),
 (118, "m133-grandma-gatewood", "m133.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "SHE SAID: JUST A WALK", ["2,000 MILES."], "IN SNEAKERS, AT 67"),
 (119, "m135-princess-caraboo", "m135.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "NOBODY KNEW HER LANGUAGE", ["MADE UP."], "THE PRINCESS WAS CALLED MARY"),
 (120, "m137-lincolns-beard", "m137.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "A LETTER FROM A GIRL OF 11", ["THE BEARD."], "LINCOLN WROTE BACK"),
 (131, "m139-wine-dyed-red", "m139.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "54 WINE STUDENTS", ["SAME WINE?"], "ONE WAS JUST DYED RED"),
 (132, "m141-subway-fall", "m141.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "A TEST ON THE SUBWAY", ["5 SECONDS."], "OR NEARLY TWO MINUTES"),
 (133, "m143-rigged-wheel", "m143.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "A STRANGE EXPERIMENT", ["IT WAS RIGGED."], "AND IT STILL WORKED"),
 (134, "m145-lost-in-the-mall", "m145.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "THEY REMEMBERED IT", ["NEVER HAPPENED."], "LOST IN THE MALL"),
 (135, "m147-smoke-filled-room", "m147.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "THREE STUDENTS, ONE ROOM", ["NOBODY MOVED."], "THE ROOM FILLED WITH SMOKE"),
 (136, "m149-marathon-in-a-suit", "m149.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "FIRST DAY OF TRAINING", ["HE WORE A SUIT."], "HE WAS EIGHTY-NINE"),
 (137, "m151-iron-nun", "m151.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "THE IRON NUN", ["AGE GROUP: NONE."], "SO THEY MADE ONE FOR HER"),
 (138, "m153-vanilla-boy", "m153.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "WHO SOLVED VANILLA?", ["HE WAS TWELVE."], "BOTANISTS COULD NOT DO IT"),
 (139, "m155-two-melons", "m155.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "SOLD AT AUCTION", ["TWO MELONS."], "FORTY-FIVE THOUSAND DOLLARS"),
 (140, "m157-21-mile-commute", "m157.jpg", {"fx": .5, "fy": .5, "px": .5, "py": .5, "h": 1.0}, "HIS COMMUTE", ["21 MILES."], "HE WALKED IT"),
]
if __name__ == "__main__":
    p = os.path.join(H, "covers_new.json"); json.dump([T.entry2(*v) for v in V], open(p, "w"), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(H, "make_cover_v2.py"), p] + sys.argv[1:], check=True)
