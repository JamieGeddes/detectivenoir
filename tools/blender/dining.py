import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
reset()
L, W = 15.0, 1.6
T.shell(L, "d_carpet_train", north=[2.2, 4.4, 6.4, 8.7, 10.5], south=[2.2, 4.3, 6.4, 8.6, 10.6], step=.55)
T.end_door("P_van_door", L, label="LUGGAGE")
T.end_door("P_sleeper_door", 0, facing=1, label="SLEEPING CAR")
with group("P_side_door", (14.35, -W + .06, 0), 180): P.door(.9, 2.03, "mahogany", "glass_frosted")
with group("N_sideframe", (14.35, -W + .03, 0), 180): P.door_frame(.9, 2.03, "walnut", .12)
T.ceiling_lamps([2.5, 6.0, 9.5, 13.2])

def seat():
    """Dining seat facing +X, back at x=-0.2."""
    box((.46, .62, .12), (0, 0, .36), "velvet_blue", bevel=.045, seg=4); box((.44, .6, .3), (0, 0, .06), "mahogany", bevel=.01)
    loft([[(-.2 - .05 * t + .055 * cos(a) * (1 - .3 * t), .3 * math.copysign(abs(sin(a)) ** .5, sin(a)), .4 + .66 * t) for a in [tau * i / 24 for i in range(24)]] for t in (0, .2, .5, .8, .95, 1)], "velvet_blue", subsurf=1, angle=180)
    tube([(-.25, -.3, .5), (-.26, -.3, 1.0), (-.26, -.18, 1.09), (-.26, .18, 1.09), (-.26, .3, 1.0), (-.25, .3, .5)], .018, "mahogany", 10)
def cloth():
    n = 60
    def ring(k, z, f): return [((.42 + k) * math.copysign(abs(cos(a)) ** .35, cos(a)) * (1 + f * sin(a * 11)), (.36 + k) * math.copysign(abs(sin(a)) ** .35, sin(a)) * (1 + f * cos(a * 9)), z) for a in [tau * i / n for i in range(n)]]
    loft([ring(.03, .5, .025), ring(.012, .62, .012), ring(.002, .735, 0), ring(-.02, .745, 0), ring(-.3, .746, 0)], "linen", angle=60)
    cyl(.03, .7, (0, 0, 0), "brass", seg=14); cyl(.16, .02, (0, 0, 0), "brass", seg=24)
def setting(x, r):
    with group("s", (x, 0, .747), r):
        lathe([(0, 0), (.06, 0), (.11, .012), (.108, .015), (.06, .005), (0, .005)], (0, 0, 0), "c_efe8da_20_0", 32); lathe([(.1, .0125), (.104, .014), (.102, .0155)], (0, 0, 0), "gold", 32)
        for y in (-.14, .14): box((.16, .013, .003), (0, y, 0), "chrome", bevel=.001)
def cup():
    lathe([(0, 0), (.05, 0), (.065, .008), (.05, .004), (0, .004)], (0, 0, 0), "c_efe8da_20_0", 28); lathe([(0, .005), (.02, .005), (.036, .03), (.04, .055), (.037, .055), (.032, .028), (0, .012)], (0, 0, 0), "c_efe8da_20_0", 28); cyl(.035, .001, (0, 0, .045), "c_3a1d0e_20_0", seg=20); tube([(.038, 0, .048), (.058, 0, .043), (.052, 0, .025), (.035, 0, .025)], .003, "c_efe8da_20_0", 8)
tables = [(2.2, 1, 1), (6.4, 1, 1), (8.7, 1, 0), (2.2, -1, 0), (6.4, -1, 1), (10.6, -1, 0)]
first = None
for x, s, lit in tables:
    if first is None:
        with group("B_seat", (x - .72, s * 1.22, 0)) as first: seat()
        with group("B_table", (x, s * 1.2, 0)) as tb: cloth(); setting(-.24, 0); setting(.24, 180)
        dup(first, (x + .72, s * 1.22, 0), 180)
    else:
        dup(first, (x - .72, s * 1.22, 0)); dup(first, (x + .72, s * 1.22, 0), 180); dup(tb, (x, s * 1.2, 0))
    if lit:
        with group("N_candle", (x, s * 1.12, .747)): T.candle()
with group("N_vase", (8.7, 1.3, .747)) as vs:
    lathe([(0, 0), (.025, 0), (.034, .03), (.014, .09), (.02, .11), (.016, .11), (0, .02)], (0, 0, 0), "glass_green", 20); [tube([(0, 0, .05), (.03 * cos(a), .03 * sin(a), .19)], .002, "leaf", 5) for a in (0, 2, 4)]; [sphere(.017, (.03 * cos(a), .03 * sin(a), .2), "c_b0202a_70_0", seg=12) for a in (0, 2, 4)]
dup(vs, (10.6, -1.3, .747)); dup(vs, (2.2, -1.32, .747))
for i, p in enumerate(((2.12, 1.0), (6.55, 1.0), (6.3, -1.0), (8.55, 1.05))):
    if i == 0:
        with group("N_cup", (*p, .747), 40) as cu: cup()
    else: dup(cu, (*p, .747), i * 70)
with group("N_cards", (6.4, -1.0, .75)):
    for i in range(14): box((.057, .088, .0012), (rnd.uniform(-.2, .16), rnd.uniform(-.1, .14), i * .0008), rnd.choice(["c_efe8da_60_0", "c_efe8da_60_0", "c_8a1c22_60_0"]), bevel=0, rot=(0, 0, rnd.uniform(0, 180)))
with group("P_menu", (2.38, -.98, .748), 8): grid(lambda u, v: ((u - .5) * .15, (v - .5) * .21, .012 * abs(2 * u - 1)), 6, 2, "d_menu")
with group("P_poster", (3.5, W - .03, 1.5)): P.picture(.36, .52, "d_poster_bird", "brass", .025)
with group("N_deco", (12.1, W - .03, 1.78)): P.picture(.9, .3, "d_citymap", "gold", .03)
# ---------- piano ----------
with group("B_piano", (12.1, 1.28, 0)):
    box((1.45, .34, 1.22), (0, .13, 0), "mahogany", bevel=.012); box((1.53, .42, .035), (0, .11, 1.22), "mahogany", bevel=.012); box((1.45, .3, .09), (0, -.17, .62), "mahogany", bevel=.012)
    for s in (-1, 1):
        box((.06, .32, .24), (s * .695, -.17, .62), "mahogany", bevel=.02); lathe([(.03, 0), (.045, .03), (.03, .08), (.045, .3), (.03, .56), (.045, .62)], (s * .66, -.27, 0), "mahogany", 18); box((.42, .02, .3), (s * .36, -.045, .85), "walnut", bevel=.014)
        with group("sc", (s * .5, -.05, 1.05)): lathe([(0, 0), (.03, 0), (.03, .01), (0, .012)], (0, 0, 0), "brass", 18, rot=(90, 0, 0)); tube([(0, 0, 0), (0, -.09, -.02), (0, -.1, .03)], .006, "brass"); cyl(.01, .07, (0, -.1, .035), "c_eee4cc_50_0", seg=12); lathe([(0, 0), (.005, .008), (0, .03)], (0, -.1, .106), "em_flame", 10, angle=180)
    [tube([(q, -.1, .04), (q, -.24, .035)], .011, "brass") for q in (-.07, .07)]
with group("P_piano", (12.1, 1.0, .712)):
    n = 36
    for i in range(n):
        box((1.28 / n - .0015, .15, .02), (-.64 + (i + .5) * 1.28 / n, 0, 0), "c_efe8d6_25_0", bevel=.002)
        if i % 7 in (0, 1, 3, 4, 5) and i < n - 1: box((.018, .095, .016), (-.64 + (i + 1) * 1.28 / n, .03, .02), "bakelite", bevel=.003)
    box((.5, .02, .03), (0, .2, .17), "mahogany"); [card(.2, .27, (q, .175, .33), "d_musicbook", rot=(76, 0, 0)) for q in (-.105, .105)]
with group("B_pianostool", (12.1, .5, 0)): cyl(.17, .07, (0, 0, .42), "velvet_red", seg=28, bevel=.025); cyl(.025, .4, (0, 0, .04), "mahogany", seg=14); [tube([(0, 0, .12), (.12 * cos(a), .12 * sin(a), .08), (.17 * cos(a), .17 * sin(a), 0)], .014, "mahogany") for a in (0, 2.09, 4.19)]
with group("N_lampcandle", (12.6, 1.36, 1.255)): T.candle()
with group("N_birdonpiano", (11.72, 1.3, 1.255), 20, 1.3): T.bird()
# ---------- sideboard and end wall ----------
with group("B_sideboard", (12.45, -1.38, 0)):
    box((.95, .4, .85), (0, 0, 0), "mahogany", bevel=.012); box((1.02, .46, .035), (0, 0, .85), "walnut", bevel=.012); [box((.4, .02, .6), (s * .23, .2, .12), "mahogany", swap=True, bevel=.012) for s in (-1, 1)]; [sphere(.014, (s * .05, .22, .45), "brass", seg=12) for s in (-1, 1)]
with group("N_urn", (12.25, -1.38, .885)):
    lathe([(0, 0), (.09, 0), (.09, .015), (.05, .03), (.05, .06), (.11, .12), (.125, .22), (.1, .32), (.06, .35), (.02, .37), (.02, .4), (0, .41)], (0, 0, 0), "copper", 36); tube([(0, .11, .13), (0, .17, .125), (0, .18, .1)], .009, "brass"); [tube([(s * .11, 0, .24), (s * .17, 0, .25), (s * .16, 0, .17), (s * .118, 0, .16)], .008, "brass") for s in (-1, 1)]
[dup(cu, (12.55 + .11 * i, -1.42 + .1 * (i % 2), .886), i * 50) for i in range(3)]
with group("P_clock", (L - .045, 1.05, 1.68), -90): lathe([(0, 0), (.2, 0), (.22, .012), (.218, .035), (.195, .045), (.188, .03), (0, .03)], (0, 0, 0), "walnut", 48, rot=(90, 0, 0)); T.disc(.19, (0, -.032, 0), "d_clockface", rot=(90, 0, 0)); P.clock_hands(11, 40, .2)
with group("P_keyhook", (L - .05, -1.0, 1.5), -90):
    box((.2, .02, .12), (0, 0, -.02), "walnut", bevel=.006); tube([(0, -.01, .02), (0, -.04, .01), (0, -.045, .035)], .004, "brass"); tube([(.018 * cos(tau * i / 16), -.036, -.012 + .018 * sin(tau * i / 16)) for i in range(16)], .003, "steel", 8, closed=True); box((.007, .005, .08), (0, -.036, -.11), "steel", bevel=.001); box((.022, .005, .02), (.012, -.036, -.11), "steel", bevel=.001); text("VAN", .035, (0, -.012, .07), "gold", "Limelight-Regular", .001)
with group("P_cat", (9.88, -1.22, .475), 200): P.cat()
T.outside(0, L, -1.1)
export("dining")
