"""Template covers for the bolder test (bt01-bt06), NO. 79-84. Run: python covers/bolder_covers.py"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import template as T
V = [
 (79, "bt01-ten-years-costs-this", "bt01.png", {"fx": .42, "fy": .66, "px": .5, "py": .8, "h": 1.0}, "STARTING 10 YEARS LATE COSTS", ["~$420K"], "35 TO 65. SAME $300 A MONTH."),
 (80, "bt05-twenty-minutes-three-weeks", "bt05.png", {"fx": .75, "fy": .75, "px": .5, "py": .9, "h": .8}, "20 MINUTES A DAY IS", ["3 WEEKS."], "OF WORK EVERY YEAR."),
 (81, "bt03-sanders-sixties", "bt03.png", {"fx": .35, "fy": .66, "px": .5, "py": .85, "h": 1.0}, "COLONEL SANDERS STARTED IN HIS", ["SIXTIES."], "IT'S NOT TOO LATE."),
 (82, "bt02-one-percent-costs-this", "bt02.png", {"fx": .58, "fy": .66, "px": .5, "py": .8, "h": 1.0}, "ONE PERCENT IN FEES COSTS", ["$107K."], "FEES EAT YOUR RETURNS."),
 (83, "bt06-four-thousand-weeks", "bt06.png", {"fx": .5, "fy": .7, "px": .5, "py": .85, "h": .8}, "A LONG LIFE IS ONLY", ["4,160", "WEEKS."], "HOW WILL YOU SPEND YOURS?"),
 (84, "bt04-twelve-said-no", "bt04.png", {"fx": .5, "fy": .66, "px": .5, "py": .8, "h": 1.0}, "J.K. ROWLING WAS REJECTED", ["12 TIMES."], "THEN CAME HARRY POTTER."),
]
cfg = [T.entry(*v) for v in V]
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers_bolder.json")
json.dump(cfg, open(p, "w"), indent=1, ensure_ascii=False)
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_cover_v2.py"), p], check=True)
