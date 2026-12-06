"""best01b: hook test variant B (loss framing) of best01. Only the hook scene differs; every other scene is reused.
Spoken: "Spending your next pay rise could cost you nearly half a million dollars."
Visual: red loss counter already falling from frame 0 (-$3,240 -> -$472,000), coins dropping, figure shrugs.
"""
from scenes_best01 import *

def sc_hook(ctx, u, d, t):
    floor(ctx, t); you(ctx, 520, t, mix(POINT, SHRUG, eo(seg(u, .4, 1.2))))
    p = (u + .55) / (d + .2)                      # already moving on frame 0
    v = 472_000 * eio(cl(p)) ** 1.6
    counter(ctx, max(3240, v), 1180, 560, 170, RED, neg=True)
    text_c(ctx, 'WHAT IT COSTS YOU', 1180, 620, 22, WHITE, .6, 'Inter ExtraBold', 9)
    for k in range(6):   # coins fall instead of rising
        q = ((u + .3) * .55 + k * .17) % 1; coin(ctx, 1000 + k * 72, 660 + 300 * eio(q), 20, .9 * (1 - q))
    over(ctx, 'THE RAISE TRAP')
