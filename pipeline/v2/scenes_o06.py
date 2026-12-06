"""o06 'Two bosses, one bad month' (people story). Script: scripts/overnight/o06.json. Stat: Gallup, ~50% of US adults have left a job to get away from a manager."""
from stage import *

TEAM = [1100, 1260, 1420, 1580]
NEW = 3

def office(ctx, t, boss_x, boss_col, chart=1., team_a=1., newcol=GREYF, team_pose=STAND, boss_pose=STAND, boss_h=310):
    floor(ctx, t, .7)
    wall_chart(ctx, 1340, 400, 380, 200, chart, RED)
    table(ctx, 1020, 1660, 760, team_a)
    for i, x in enumerate(TEAM):
        person(ctx, x, 220 if i != NEW else 200, team_pose, t + i * .5, team_a, newcol if i == NEW else GREYF)
    person(ctx, boss_x, boss_h, boss_pose, t, 1, boss_col)

def sc_hook(ctx, u, d, t):
    floor(ctx, t); wall_chart(ctx, CX, 400, 420, 220, cl((u + .5) / 1.6), RED)   # Reviewer: hook moves from frame 0
    person(ctx, 560, 310, mix(STAND, POINT, eo(seg(u, .2, .8)) * (.85 + .15 * math.sin(t * 6))), t, 1, RED); lab(ctx, 'BOSS ONE', 560, 960, 1, RED)
    yr = int(lerp(0, 10, eio(seg(u, 2.0, d * .9)))); big(ctx, f'YEAR {yr}', CX, 760, 70, WHITE, eo(seg(u, 1.8, 2.3)))
    spot(ctx, 1360, .6); person(ctx, 1360, 310, STAND, t, 1, ACC); lab(ctx, 'BOSS TWO', 1360, 960, 1, ACC)
    crowd(ctx, [700, 780, 1220, 1500], t, .5, 180)
    big(ctx, '10 YEARS LATER?', CX, 660, 80, WHITE, eo(seg(u, d * .55, d * .7)))
    over(ctx, 'A STORY ABOUT BOSSES')

def sc_s02(ctx, u, d, t):
    bx = lerp(250, 760, eio(seg(u, 0, d * .8)))
    office(ctx, t, bx, RED, 1, 1, GREYF, STAND, walk_pose(t * 6, 22) if u < d * .8 else STAND)
    bubble(ctx, 'NUMBERS ARE DOWN.', 760, 420, eo(seg(u, d * .7, d)), RED, 26, 1)

def sc_s03(ctx, u, d, t):
    q = eo(seg(u, d * .35, d * .6))
    if q > 0: spot(ctx, TEAM[NEW], q, RED, 140)
    office(ctx, t, 760, RED, 1, 1, mix_col(GREYF, RED, q), STAND, POINT)
    if q > 0: line(ctx, 840, 640, lerp(840, TEAM[NEW] - 60, q), 640, 3, RED, .5 * q)
    bubble(ctx, '"THIS IS YOUR FAULT."', 760, 420, eo(seg(u, d * .55, d * .75)), RED, 30, 1)

def sc_s05(ctx, u, d, t):
    bx = lerp(250, 760, eio(seg(u, 0, d * .8)))
    office(ctx, t, bx, ACC, 1, 1, GREYF, STAND, walk_pose(t * 6, 22) if u < d * .8 else STAND)
    lab(ctx, 'SAME NUMBERS. SAME MEETING.', 1340, 560, eo(seg(u, d * .3, d * .7)), WHITE, 20)

def sc_s06(ctx, u, d, t):
    floor(ctx, t, .7); wall_chart(ctx, CX, 380, 380, 190, 1, RED)
    person(ctx, 1350, 360, mix(STAND, POINT, eo(seg(u, 0, d * .3))), t, 1, WHITE); lab(ctx, 'HIS BOSS', 1350, 960, 1)
    bubble(ctx, 'WHAT WENT WRONG?', 1350, 420, eo(seg(u, d * .1, d * .35)) * (1 - seg(u, d * .6, d * .7)), WHITE, 26, -1)
    q = eo(seg(u, d * .6, d * .8)); spot(ctx, 640, q); person(ctx, 640, 310, STAND, t, 1, ACC)
    bubble(ctx, '"THAT\'S ON ME."', 640, 440, q, ACC, 32, 1)
    crowd(ctx, [880, 960, 1040], t, .5, 200)

def sc_s07(ctx, u, d, t):
    floor(ctx, t); spot(ctx, 900, .6, ACC, 320)
    x = lerp(700, 820, eio(seg(u, 0, d * .5))); person(ctx, x, 310, walk_pose(t * 5, 18) if u < d * .5 else STAND, t, 1, ACC)
    q = eo(seg(u, d * .3, d * .6)); person(ctx, 1040, 220, mix(SLUMP, STAND, q), t, 1, mix_col(GREYF, WHITE, q))
    bubble(ctx, '"WHAT DO YOU NEED FROM ME?"', 900, 420, eo(seg(u, d * .5, d * .7)), ACC, 28, -1)
    lab(ctx, 'QUIETLY. ONE ON ONE.', 900, 960, eo(seg(u, d * .2, d * .5)), ACC)

def sc_s08(ctx, u, d, t):
    floor(ctx, t); crowd(ctx, [560, 760, 1160, 1360], t, .9)
    pill(ctx, 'EASY ON YOU', 700, 460, eo(seg(u, d * .2, d * .5)), 30, False, WHITE)
    big(ctx, '≠', CX, 480, 90, RED, eo(seg(u, d * .5, d * .7)))
    pill(ctx, 'A GOOD BOSS', 1220, 460, eo(seg(u, d * .6, d * .8)), 30, True, ACC)

def sc_s09(ctx, u, d, t):
    floor(ctx, t)
    q1 = eo(seg(u, d * .1, d * .4)); q2 = eo(seg(u, d * .5, d * .8))
    crowd(ctx, [400, 500, 600], t, q1, 200); spot(ctx, 760, q1 * .6); person(ctx, 760, 300, ARMSUP, t, q1, ACC)
    lab(ctx, 'BLAME: IN PUBLIC', 600, 960, q1, ACC)
    spot(ctx, 1300, q2 * .5); person(ctx, 1240, 300, POINT, t, q2, ACC); person(ctx, 1420, 220, STAND, t, q2, WHITE)
    lab(ctx, 'FIX: IN PRIVATE', 1330, 960, q2, ACC)

def sc_s10(ctx, u, d, t):
    floor(ctx, t)
    person(ctx, 560, 310, mix(STAND, SLUMP, eo(seg(u, 0, d))), t, 1, RED); lab(ctx, '10 YEARS LATER', 560, 960, 1, RED)
    for k in range(4):   # people keep walking out the door
        c = (u * .35 + k / 4) % 1; person(ctx, lerp(900, 1900, c), 210, walk_pose(t * 6 + k, 20), t, .8 * math.sin(c * math.pi), GREYF)
    door(ctx, 1500, 480, 170, 400, .7, 1, WHITE)
    big(ctx, f'QUIT: {int(1 + 11 * eio(seg(u, .2, d)))}', 900, 440, 70, RED)

def sc_s11(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, .2, d * .9))
    icon(ctx, 'building', 1600, 760, 2.6, eo(seg(u, 0, .5)), ACC); lab(ctx, 'HIS OWN COMPANY', 1600, 960, eo(seg(u, 0, .5)), ACC)
    person(ctx, lerp(500, 1250, p), 300, walk_pose(t * 6, 22), t, 1, ACC)
    for k in range(4):
        person(ctx, lerp(320 - k * 120, 1100 - k * 140, p), 220, walk_pose(t * 6 + k, 20), t, 1, mix_col(GREYF, ACC, p))
    pill(ctx, 'HALF HIS TEAM FOLLOWED', 900, 440, eo(seg(u, d * .55, d * .8)), 26, True, ACC)

def sc_s12(ctx, u, d, t):
    floor(ctx, t); p = eio(seg(u, d * .3, d))
    for k in range(10):
        leave = k % 2 == 1; x = 380 + k * 130 + (900 * p if leave else 0)
        person(ctx, x, 200, walk_pose(t * 6 + k, 18) if leave and p > 0 else STAND, t + k, 1 - .7 * p * leave, GREYF)
    big(ctx, '1 IN 2', CX, 520, 120, ACC, eo(seg(u, 0, .5))); lab(ctx, 'QUIT TO ESCAPE A MANAGER · GALLUP', CX, 580, eo(seg(u, .2, .7)))

def sc_s13(ctx, u, d, t):
    floor(ctx, t)
    big(ctx, 'PEOPLE QUIT', CX, 520, 120, WHITE, eo(seg(u, 0, .5)))
    big(ctx, 'PEOPLE.', CX, 680, 150, ACC, eo(seg(u, d * .5, d * .7)))

def sc_lesson(ctx, u, d, t):
    p = eo(seg(u, .3, .9)) * (1 - .7 * seg(u, 1.2, 2.6))
    ctx.save(); punch(ctx, eo(seg(u, .3, 1)) * .6); rays(ctx, CX, 600, p, t); floor(ctx, t)
    spot(ctx, CX, 1, ACC, 420); person(ctx, CX, 310, ARMSUP, t, 1, ACC)
    for i, x in enumerate((640, 780, 1140, 1280)): person(ctx, x, 220, ARMSUP if (t + i * .3) % 2 < 1 else STAND, t + i, 1, WHITE)
    ctx.restore(); wash(ctx, p * (1 - seg(u, .6, 1.3)))

def sc_end(ctx, u, d, t):
    sc_hook(ctx, 0, 3, t); end_cmd(ctx, 'BE BOSS TWO.', u)

def sfx_events(scenes, total):
    return standard_sfx(scenes, ticks=('s10',), pops=(('s02', .7), ('s03', .55), ('s06', .15), ('s06', .6), ('s07', .5), ('s08', .2), ('s08', .6), ('s11', .55)),
                        impacts=(('s03', .55), ('s12', .0), ('s13', .5), ('lesson', .15)))
