"""THE cover template (owner 2026-12-06): one look on every video so the grid reads as one series.
SINCE 24 DEC: new covers use entry2() via covers/new_covers.py. The list below is history; its PNGs stay as they are.
Greyscale film still from the video + giant white mono hero (number or 1-2 words) + one emerald rule,
small mono label above, small mono sub below, "NO. NN" series mark top-left. Only text/number/still change.
No pills, no rounded shapes. Edit VIDEOS, then: python covers/template.py  (writes covers_template.json + out/<id>.png)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
G = [0x2B, 0xD9, 0x7C]

def entry(n, vid, still, crop, label, hero, sub, dim=.25):
    items = [{"text": "NO. %02d" % n, "x": 64, "y": 300, "size": 24, "track": 6, "col": "green"},
             {"text": label, "x": 52, "y": 500, "size": 28, "track": 5, "col": "white", "fit": 980}]
    size = min(440, 990 / (0.6 * max(len(h) for h in hero)))
    y = 566 + .73 * size
    for h in hero:
        items.append({"text": h, "x": 40, "y": round(y), "size": round(size), "weight": "xbold", "col": "white", "fit": 990}); y += size * .98
    y = y - size * .98 + 60
    items.append({"kind": "line", "x0": 52, "x1": 252, "y": round(y), "col": "green", "a": 1})
    items.append({"text": sub, "x": 52, "y": round(y + 50), "size": 24, "track": 3, "col": "grey", "fit": 980})
    return {"id": vid, "frame": f"covers/stills/{still}", "crop": dict(crop, grey=True, dim=dim), "accent": G,
            "fade_top": 330, "fade_bottom": 1600, "items": items}

def entry2(n, vid, still, crop, label, hero, sub, dim=.12):
    """Covers from 24 Dec 2026 (audit changes 47-50): the video's own colours, its main OBJECT in the still (not just a figure), text you can
    read at grid size (nothing under 40 px), giant word kept. label <= 26 characters, sub <= 30, or they shrink: check() refuses that."""
    e = entry(n, vid, still, crop, label, hero, sub, dim); e["crop"]["grey"] = False; e["jpg"] = True
    lab, small = e["items"][1], e["items"][-1]; e["items"][0].update(size=42, track=4, x=52, y=290); lab.update(size=58, track=1, weight="xbold", y=488); small.update(size=48, track=0, weight="xbold", col="white", y=small["y"] + 26)
    e["items"][-2].update(x1=400, w=8); e.update(fade_top=200, fade_bottom=None, vig=.3)
    for t, lim in ((label, 26), (sub, 30)):
        if len(t) > lim: raise SystemExit(f'{vid}: "{t}" is {len(t)} characters, limit {lim} (it would be too small to read)')
    return e

VIDEOS = [  # posting order = series number
 ("o01-credit-card-trap", "o01.png", {"fx": .193, "fy": .82, "px": .62, "py": .9, "h": .95}, "A $5,000 CARD BILL REALLY COSTS", ["$13.7K"], "22% APR, PAYING $100 A MONTH"),
 ("b01-someone-elses-dream", "b01.png", {"fx": .52, "fy": .83, "px": .5, "py": .9, "h": 1.0}, "YOU'RE BUILDING SOMEONE ELSE'S", ["DREAM."], "40 HOURS A WEEK. FOR THEM."),
 ("o06-two-bosses", "o06.png", {"fx": .713, "fy": .81, "px": .3, "py": .97, "h": .9}, "TWO BOSSES. ONE BAD MONTH.", ["THAT'S", "ON ME."], "THE ONE PEOPLE STAY FOR"),
 ("o07-who-claps", "o07.png", {"fx": .502, "fy": .825, "px": .5, "py": .97, "h": .9}, "NOT EVERYONE WANTS YOU TO WIN", ["WHO", "CLAPS?"], "WATCH WHO GOES QUIET"),
 ("b02-twenties-going", "b02.png", {"fx": .27, "fy": .83, "px": .55, "py": .9, "h": 1.0}, "DAYS FROM 25 TO 35", ["3,650"], "YOUR TWENTIES ARE ALREADY GOING"),
 ("o11-lost-wallets", "o11.png", {"fx": .77, "fy": .8, "px": .5, "py": .9, "h": .75}, "17,000 LOST WALLETS", ["72%"], "CAME BACK WITH $94 INSIDE"),
 ("b03-same-friends", "b03.png", {"fx": .506, "fy": .83, "px": .5, "py": .9, "h": 1.0}, "YOUR FRIENDS ARE KEEPING YOU THE", ["SAME."], "5 YEARS AGO = NOW", .6),
 ("o02-retire-number", "o02.png", {"fx": .188, "fy": .82, "px": .62, "py": .9, "h": .95}, "YOUR RETIREMENT NUMBER", ["×25"], "YEARLY SPENDING × 25"),
 ("b05-house-twice", "b05.png", {"fx": .65, "fy": .83, "px": .5, "py": .95, "h": .8}, "YOU'LL PAY FOR YOUR HOUSE", ["TWICE."], "$300K HOME → $718K PAID"),
 ("b04-never-ready", "b04.png", {"fx": .33, "fy": .83, "px": .75, "py": .9, "h": 1.0}, "YOU'RE NEVER GOING TO FEEL", ["READY."], "START ANYWAY"),
 ("b06-phone-upgrades", "b06.png", {"fx": .36, "fy": .83, "px": .5, "py": .9, "h": .9}, "YOUR PHONE UPGRADES COULD COST YOU", ["$70,000"], "$750/YR INVESTED AT 7% FOR 30 YRS", .6),
 ("o03-quiet-millionaires", "o03.png", {"fx": .5, "fy": .825, "px": .5, "py": .9, "h": 1.0}, "MILLIONAIRES WHO INHERITED NOTHING", ["79%"], "MOST MILLIONAIRES DON'T LOOK RICH"),
 ("o04-time-vs-ownership", "o04.png", {"fx": .395, "fy": .815, "px": .25, "py": .9, "h": 1.0}, "THE RICHEST PERSON YOU KNOW WORKS", ["0 HOURS"], "$2M AT 4% = $80K A YEAR"),
 ("o05-coffee-myth", "o05.png", {"fx": .246, "fy": .69, "px": .5, "py": .86, "h": .7}, "SKIPPING COFFEE WON'T MAKE YOU RICH", ["$5"], "HOUSING, CAR, FOOD = 63% OF SPENDING"),
 ("o08-200-days", "o08.png", {"fx": .308, "fy": .825, "px": .7, "py": .9, "h": .95}, "IF YOUR PARENTS ARE 60, YOU HAVE", ["200 DAYS"], "LEFT WITH THEM. MAYBE."),
 ("m01-kid-who-asked-why", "m01.png", {"fx": .5, "fy": .5, "px": .5, "py": .78, "h": .62}, "THE KID WHO ASKED", ["WHY?"], "MIGHT END UP THE RICHEST ONE"),
 ("m02-ignore-anyone-who-judges-you", "m02.png", {"fx": .5, "fy": .703, "px": .5, "py": .95, "h": .514}, "ANYONE WHO JUDGES YOU", ["IGNORE."], "THEY WON'T REMEMBER YOUR NAME"),
 ("m03-detention-friend", "m03.png", {"fx": .72, "fy": .714, "px": .5, "py": .97, "h": .85}, "FIRST MILLION WITH YOUR", ["DETENTION", "FRIEND."], "FROM SENT OUT OF CLASS TO THE BOARDROOM"),
 ("m04-rich-alone-is-dumb", "m04.png", {"fx": .5, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE DUMBEST WAY TO GET RICH", ["ALONE."], "GET RICH WITH YOUR PEOPLE"),
 ("m05-fails-the-most-tests", "m05.png", {"fx": .5, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE STUDENT WHO FAILS THE MOST", ["RICHEST?"], "SCHOOL GRADES ANSWERS. LIFE PAYS ATTEMPTS."),
 ("m06-best-friend-edge", "m06.png", {"fx": .36, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE BIGGEST EDGE IN BUSINESS", ["BEST", "FRIEND."], "DIFFERENT SKILLS. SAME HUNGER."),
 ("m07-talk-to-her", "m07.png", {"fx": .5, "fy": .714, "px": .5, "py": .97, "h": .85}, "WHAT HAPPENS WHEN SHE SAYS NO", ["NOTHING."], "ONE WORD. NOT A LIFE SENTENCE."),
 ("m08-what-are-you-afraid-of", "m08.png", {"fx": .38, "fy": .714, "px": .5, "py": .97, "h": .85}, "WHAT ARE YOU SO AFRAID OF", ["NOBODY", "WATCHING."], "FEAR KEEPS YOU EXACTLY WHERE YOU ARE"),
 ("m09-quiet-friend", "m09.png", {"fx": .44, "fy": .714, "px": .5, "py": .97, "h": .85}, "DON'T COUNT OUT THE QUIET FRIEND", ["QUIET."], "LOUD PEOPLE ANNOUNCE. QUIET PEOPLE ARRIVE."),
 ("m10-or-we-can-go-up", "m10.png", {"fx": .80, "fy": .714, "px": .5, "py": .97, "h": .85}, "STAY WHERE YOU ARE, OR", ["GO UP."], "THE BOTTOM IS CROWDED. THE TOP HAS ROOM."),
 ("d01-except-you", "d01.png", {"fx": .70, "fy": .714, "px": .5, "py": .97, "h": .85}, "NOBODY HERE IS LOCKED IN", ["EXCEPT", "YOU."], "KEEP THE LIGHT ON."),
 ("m11-leaves-party-early", "m11.png", {"fx": .25, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE ONE WHO LEAVES THE PARTY", ["EARLY."], "FUN ISN'T THE PROBLEM. STAYING IS."),
 ("m12-sweets-kid", "m12.png", {"fx": .36, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE KID WHO SOLD SWEETS AT SCHOOL", ["RICHER."], "THE RULE-BENDER GOT A BUSINESS."),
 ("m13-headphones-bus", "m13.png", {"fx": .38, "fy": .714, "px": .5, "py": .97, "h": .85}, "HEADPHONES ON THE BUS. NOT MUSIC.", ["LEARNING."], "300+ HOURS A YEAR. ON A BUS."),
 ("m14-never-raised-his-hand", "m14.png", {"fx": .45, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE KID WHO NEVER RAISED HIS HAND", ["FEAR."], "THE FUTURE IS ON THE OTHER SIDE."),
 ("m15-their-opinions", "m15.png", {"fx": .45, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE GUY WHO RAN PAST HIS WHOLE STREET", ["LET THEM", "TALK."], "0.0 MILES VS 10."),
 ("m16-stop-begging", "m16.png", {"fx": .40, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE GUY WHO ALWAYS TEXTED FIRST", ["STOP", "BEGGING."], "LOVE YOU BEG FOR WAS NEVER YOURS."),
 ("m17-went-quiet", "m17.png", {"fx": .47, "fy": .714, "px": .5, "py": .97, "h": .85}, "THE GUY WHO WENT QUIET FOR A YEAR", ["365", "DAYS."], "NOBODY CLAPPING. THEN RESULTS."),
 ("m18-act-like-it", "m18.png", {"fx": .60, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE BROKE KID WHO WALKED LIKE A CEO", ["ACT", "LIKE IT."], "UNTIL YOU BECOME IT."),
 ("m19-nobody-saw", "m19.png", {"fx": .32, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE KID NOBODY SAW AT SCHOOL", ["NOBODY", "SAW HIM."], "NOW THEY ASK HIM FOR A JOB."),
 ("m20-smartest-kid-broke", "m20.png", {"fx": .32, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE SMARTEST KID YOU KNOW", ["SMART.", "BROKE."], "START BEFORE YOU'RE READY."),
 ("m21-find-yourself-first", "m21.png", {"fx": .37, "fy": .714, "px": .5, "py": .97, "h": .78}, "BEFORE YOU FIND YOUR SOULMATE", ["FIND", "YOURSELF."], "THEN THE RIGHT ONE FINDS YOU."),
 ("m22-stop-caring", "m22.png", {"fx": .41, "fy": .714, "px": .5, "py": .97, "h": .78}, "STOP CARING WHAT THEY THINK", ["NOBODY'S", "WATCHING."], "DO THE WEIRD THING."),
 ("m23-next-time", "m23.png", {"fx": .35, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE FRIEND WHO ALWAYS SAYS", ["NEXT TIME", "= NEVER."], "BE THE FRIEND WHO SAYS TODAY."),
 ("m24-choice-is-yours", "m24.png", {"fx": .61, "fy": .714, "px": .5, "py": .97, "h": .78}, "EVERY MORNING YOU PICK ONE", ["PICK", "YOUR HARD."], "THE CHOICE IS YOURS."),
 ("m25-told-no-fifty", "m25.png", {"fx": .32, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE KID WHO GOT TOLD NO", ["50 NO'S.", "1 YES."], "EVERY NO IS A REP."),
 ("m26-friend-never-pays", "m26.png", {"fx": .36, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE FRIEND WHO NEVER PAYS", ["HE NEVER", "PAYS."], "HE'S SHOWING YOU WHO HE IS."),
 ("m29-janitor-eight-million", "m29.png", {"fx": .32, "fy": .714, "px": .5, "py": .97, "h": .78}, "A JANITOR DIED WITH", ["$8", "MILLION."], "HE WAS PATIENT."),
 ("m30-waiter-every-name", "m30.png", {"fx": .34, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE WAITER WHO KNEW NAMES", ["NOW HE", "OWNS IT."], "LEARN THE NAMES."),
 ("m27-tax-refund-loan", "m27.png", {"fx": .43, "fy": .714, "px": .5, "py": .97, "h": .78}, "YOUR TAX REFUND", ["NOT A BONUS.", "A LOAN."], "YOUR OWN MONEY, PAID LATE."),
 ("m28-car-loan-second-car", "m28.png", {"fx": .40, "fy": .714, "px": .5, "py": .97, "h": .78}, "YOUR CAR LOAN", ["BUYS YOU", "2 CARS."], "YOU ONLY DRIVE ONE."),
 ("m31-forgotten-apps", "m31.png", {"fx": .36, "fy": .714, "px": .5, "py": .97, "h": .78}, "APPS YOU FORGOT", ["$1,080", "A YEAR."], "CANCEL WHAT YOU FORGOT."),
 ("m32-first-paycheck", "m32.png", {"fx": .36, "fy": .714, "px": .5, "py": .97, "h": .78}, "HIS FIRST PAYCHECK", ["$500", "AT 16."], "IT NEVER STOPPED WORKING."),
 ("m36-stop-waiting-motivation", "m36.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "MOTIVATION IS A RESULT", ["STOP", "WAITING."], "ACTION COMES FIRST."),
 ("m39-discipline-beats-talent", "m39.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "SHOW UP ANYWAY", ["DISCIPLINE", "WINS."], "TALENT STARTS THE RACE."),
 ("m42-comfort-is-expensive", "m42.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE BILL ARRIVES LATE", ["COMFORT", "COSTS."], "BE UNCOMFORTABLE NOW."),
 ("m35-not-lazy-scared", "m35.png", {"fx": .27, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE REAL REASON", ["NOT LAZY.", "SCARED."], "ONE START AWAY."),
 ("m40-be-boring-five-years", "m40.png", {"fx": .40, "fy": .714, "px": .5, "py": .97, "h": .78}, "BORING IS THE PRICE", ["BE BORING", "5 YEARS."], "THEN LOOK LUCKY."),
 ("m37-phone-is-winning", "m37.png", {"fx": .22, "fy": .714, "px": .5, "py": .97, "h": .78}, "3 HOURS A DAY", ["PHONE", "WINNING."], "TAKE YOUR HOURS BACK."),
 ("m34-coffee-costs-fortune", "m34.png", {"fx": .42, "fy": .714, "px": .5, "py": .97, "h": .78}, "$5 A DAY IS $172K", ["COFFEE", "COSTS."], "IF YOU NEVER INVEST."),
 ("m33-rule-of-72", "m33.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "DIVIDE BY YOUR RATE", ["ONE", "NUMBER."], "72 DOUBLES YOUR MONEY."),
 ("m45-circle-sets-ceiling", "m45.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "WHO'S IN YOUR CIRCLE?", ["YOUR", "CEILING."], "YOUR CIRCLE SETS IT."),
 ("m46-do-it-tired", "m46.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "TIRED IS A FEELING", ["DO IT", "TIRED."], "QUITTING IS A CHOICE."),
 ("m47-open-a-book", "m47.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "TEN PAGES A DAY", ["OPEN A", "BOOK."], "THAT IS 12 BOOKS A YEAR."),
 ("m38-free-money-401k-match", "m38.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "YOUR EMPLOYER OWES YOU", ["FREE", "MONEY."], "THE 401K MATCH."),
 ("m50-allowed-to-start-over", "m50.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "NOT TOO LATE", ["START", "OVER."], "YOU ARE ALLOWED."),
 ("m51-fail-faster", "m51.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "SLOW FAILURE HURTS MORE", ["FAIL", "FASTER."], "SHIP THE ROUGH VERSION."),
 ("m52-future-self-watching", "m52.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "THEY FEEL EVERY CHOICE", ["FUTURE", "YOU."], "IS WATCHING."),
 ("m55-say-no-more", "m55.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "EVERY YES COSTS YOU", ["SAY NO", "MORE."], "NO IS A FULL SENTENCE."),
 ("m56-you-are-what-you-repeat", "m56.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "NOT WHAT YOU SAY", ["REPEAT", "IT."], "YOU ARE WHAT YOU DO DAILY."),
 ("m57-sleep-is-your-edge", "m57.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "FOUR HOURS IS NOT A FLEX", ["SLEEP IS", "YOUR EDGE."], "DEFEND YOUR BEDTIME."),
 ("m61-protect-your-mornings", "m61.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "THE FIRST HOUR IS YOURS", ["PROTECT", "MORNINGS."], "NOBODY ELSE WILL."),
 ("m60-stop-comparing-beginning", "m60.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "YOU SEE THEIR CHAPTER 20", ["STOP", "COMPARING."], "YOUR CHAPTER 1 COUNTS."),
 ("m62-stop-explaining-goals", "m62.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "TELL NO ONE YOUR PLAN", ["WORK IN", "SILENCE."], "LET RESULTS MAKE THE NOISE."),
 ("m41-loan-term-costs-thousands", "m41.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "SAME LOAN. SAME RATE.", ["LOAN", "TERMS."], "THEY COST THOUSANDS."),
 ("m49-unused-gym-costs-thousands", "m49.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "$40 A MONTH ADDS UP", ["YOUR GYM", "COSTS."], "CANCEL WHAT YOU DO NOT USE."),
 ("m43-bank-pays-you-nothing", "m43.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "0.5% VS 4% ON $10,000", ["BANK PAYS", "NOTHING."], "MOVE IT IN ONE EVENING."),
 ("m48-ask-for-the-raise", "m48.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "$3,000 A YEAR, INVESTED", ["ASK FOR", "THE RAISE."], "WORTH $414,711 IN 35 YEARS."),
 ("m44-money-quietly-shrinking", "m44.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "3% INFLATION, 20 YEARS", ["MONEY IS", "SHRINKING."], "~$28,000 LEFT OF $50,000."),
 ("m58-save-ten-percent", "m58.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "$300 A MONTH AT 7%", ["SAVE TEN", "PERCENT."], "$365,991 IN 30 YEARS."),
 ("m53-start-now-not-later", "m53.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "10 YEARS COST $280,968", ["START NOW,", "NOT LATER."], "TIME BEATS EFFORT."),
 ("m54-lunch-stealing-from-you", "m54.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "$15 A DAY, 5 DAYS A WEEK", ["LUNCH IS", "STEALING."], "$3,750 A YEAR."),
 ("m59-hourly-pay-is-fake", "m59.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "$24 AN HOUR ON PAPER", ["PAY IS", "FAKE."], "REALLY ~$16."),
]

if __name__ == "__main__":
    cfg = [entry(i + 1, *v) for i, v in enumerate(VIDEOS)]
    p = os.path.join(HERE, "covers_template.json"); json.dump(cfg, open(p, "w"), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(HERE, "make_cover_v2.py"), p], check=True)
