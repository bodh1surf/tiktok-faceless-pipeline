"""Builds layout-B ("editorial number") cover entries and appends/replaces them in covers_v2.json.
Edit SPECS below, then: python covers/layout_b.py && python covers/make_cover_v2.py covers/covers_v2.json oNN"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
MARK = "MONEY MATH — {:02d}"
THEMES = {"green": [0x2B, 0xD9, 0x7C], "mono": [242, 242, 242], "red": [0xE5, 0x32, 0x2D], "grey": [0xB8, 0xB8, 0xB8]}  # = engine.py _TH
HN = "HUMAN NATURE \u2014 {:02d}"

def entry(vid, slug, n, still, crop, label, hero, sub=None, series=None, fade=1640, fade_top=330):
    items = [{"text": (series or MARK).format(n), "x": 64, "y": 300, "size": 22, "track": 4, "col": "grey"},
             {"text": label, "x": 52, "y": 520, "size": 28, "track": 5, "col": "white", "fit": 980}]
    single = len(hero) == 1
    size = min(480, 1010 / (0.6 * max(len(h) for h in hero)))  # never bleed: a cut digit changes the number
    y = 566 + 0.73 * size
    for h in hero:
        items.append({"text": h, "x": 30, "y": round(y), "size": round(size), "weight": "xbold", "col": "green", "fit": 990})
        y += size * 0.98
    if sub:
        items.append({"text": sub, "x": 52, "y": round(y - size * 0.98 + 80), "size": 24, "track": 3, "col": "grey", "fit": 980})
    theme = "green"
    sj = os.path.join(HERE, "..", "pipeline", "v2", vid, "script.json")
    if os.path.exists(sj):
        theme = json.load(open(sj)).get("theme", "green")
    return {"id": f"{vid}-{slug}", "theme": theme, "accent": THEMES[theme], "video": f"videos/ours/overnight/{vid}-{slug}.mp4", "frame": f"covers/stills/{still}",
            "layout": "B", "crop": crop, "fade_bottom": fade, "fade_top": fade_top, "items": items}

SPECS = [
 ("o01", "credit-card-trap", 2, "o01.png", {"fx": .193, "fy": .82, "px": .62, "py": .86, "h": .95}, "A $5,000 CARD BILL REALLY COSTS", ["$13.7K"], "AT 22% APR, PAYING $100 A MONTH"),
 ("o02", "retire-number", 3, "o02.png", {"fx": .188, "fy": .82, "px": .62, "py": .86, "h": .95}, "YOUR RETIREMENT NUMBER", ["×25"], "YEARLY SPENDING × 25"),
 ("o03", "quiet-millionaires", 4, "o03.png", {"fx": .5, "fy": .825, "px": .5, "py": .86, "h": 1.0}, "MILLIONAIRES WHO INHERITED NOTHING", ["79%"], "RAMSEY STUDY · 10,000+ MILLIONAIRES"),
 ("o04", "time-vs-ownership", 5, "o04.png", {"fx": .395, "fy": .815, "px": .25, "py": .86, "h": 1.0}, "THE RICHEST PERSON YOU KNOW WORKS", ["0 HRS"], "$2M AT 4% = $80K A YEAR"),
 ("o05", "coffee-myth", 6, "o05.png", {"fx": .246, "fy": .69, "px": .5, "py": .8, "h": .7}, "WHERE YOUR MONEY ACTUALLY GOES", ["63%"], "HOUSING · CAR · FOOD. NOT COFFEE."),
 ("o06", "two-bosses", 1, "o06.png", {"fx": .713, "fy": .81, "px": .3, "py": .95, "h": .9}, "TWO BOSSES. ONE BAD MONTH.", ["THAT'S", "ON ME."], None, HN, 1560),
 ("o07", "who-claps", 2, "o07.png", {"fx": .502, "fy": .825, "px": .5, "py": .95, "h": .9}, "NOT EVERYONE WANTS YOU TO WIN", ["WHO", "CLAPS?"], None, HN),
 ("o08", "200-days", 3, "o08.png", {"fx": .308, "fy": .825, "px": .7, "py": .86, "h": .95}, "DAYS LEFT WITH YOUR PARENTS", ["~200"], "10 DAYS A YEAR × 20 YEARS", HN),
 ("o09", "go-quiet", 4, "o09.png", {"fx": .32, "fy": .81, "px": .5, "py": .86, "h": 1.0}, "STOP TELLING PEOPLE YOUR PLANS", ["28 MIN"], "VS 39 MIN WHEN KEPT PRIVATE", HN),
 ("o11", "lost-wallets", 5, "o11.png", {"fx": .77, "fy": .8, "px": .5, "py": .86, "h": .75}, "17,000 LOST WALLETS", ["72%"], "CAME BACK WITH $94 INSIDE", HN),
]

if __name__ == "__main__":
    p = os.path.join(HERE, "covers_v2.json")
    cfg = [c for c in json.load(open(p)) if not c["id"].startswith(tuple(s[0] + "-" for s in SPECS))]
    cfg += [entry(*s) for s in SPECS]
    json.dump(cfg, open(p, "w"), indent=1, ensure_ascii=False)
    print(len(SPECS), "layout-B entries written")
