import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
reset()
L, W = 12.0, 1.6
T.shell(L, "floorboards", north=[7.4], south=[2.0, 5.6], wall="painted_cream", wood="crate", w=.8, win=(1.15, 1.8), step=.5)
T.end_door("P_dining_door", 0, facing=1, glass=None, label="DINING CAR")
T.ceiling_lamps([2.6, 6.2, 10.0])
with group("N_slidingdoor", (8.6, -W + .05, 0), 180):
    box((1.5, .05, 2.0), (0, 0, .02), "crate", swap=True); [box((1.5, .03, .1), (0, -.035, z), "crate") for z in (.15, 1.0, 1.85)]; box((1.4, .025, .1), (0, -.035, .98), "crate", rot=(0, -32, 0)); tube([(-1.2, -.02, 2.08), (1.2, -.02, 2.08)], .02, "iron", smooth_path=False); box((.05, .06, .2), (.62, -.05, 1.0), "iron")
with group("N_netting"):
    for x0 in (4.2, 9.0):
        [tube([(x0, W - .1, z), (x0 + 1.9, W - .1, z)], .012, "walnut", 8, smooth_path=False) for z in (1.35, 1.95)]
# guard's desk and bell recorder
with group("B_desk", (3.3, 1.3, 0)):
    box((1.2, .55, .04), (0, 0, .72), "walnut", bevel=.01); [box((.05, .05, .72), (x, y, 0), "walnut", bevel=.005) for x in (-.55, .55) for y in (-.22, .22)]; box((1.1, .5, .12), (0, 0, .6), "walnut", bevel=.006)
with group("B_deskstool", (2.75, .72, 0)): cyl(.16, .04, (0, 0, .46), "walnut", seg=24, bevel=.01); [tube([(.1 * cos(a), .1 * sin(a), .46), (.16 * cos(a), .16 * sin(a), 0)], .014, "walnut", smooth_path=False) for a in (.8, 2.4, 3.9, 5.5)]
with group("P_recorder", (3.3, 1.28, .76)):
    box((.42, .26, .03), (0, 0, 0), "walnut", bevel=.008); box((.2, .16, .16), (-.08, .02, .03), "brass", bevel=.012); cyl(.05, .004, (-.08, -.062, .11), "c_efe6cf_50_0", rot=(90, 0, 0), seg=24); lathe([(.048, 0), (.056, .004), (.05, .01)], (-.08, -.06, .11), "gold", 24, rot=(90, 0, 0))
    [lathe([(0, .055), (.02, .05), (.04, .02), (.046, 0), (.04, 0)], (x, .06, .2), "chrome", 20) for x in (-.13, -.03)]; lathe([(.012, -.012), (.055, -.012), (.055, .012), (.012, .012)], (.11, .03, .1), "paper", 28, rot=(90, 0, 0)); box((.02, .02, .1), (.11, .06, .03), "brass")
    grid(lambda u, v: (.02 + (v - .5) * .05, -.07 - .3 * u, .1 - .09 * min(1, u * 2.2) + .006 * sin(u * 14)), 22, 2, "paper", angle=180); grid(lambda u, v: (.1 + (v - .5) * .02, .03 - .1 * u, .155 - .03 * u), 6, 2, "paper", angle=180)
with group("N_desklamp", (3.72, 1.42, .76)): lathe([(0, 0), (.05, 0), (.055, .03), (.03, .05), (0, .05)], (0, 0, 0), "brass", 24); lathe([(.03, .05), (.045, .1), (.028, .2)], (0, 0, 0), "glass", 20); sphere(.016, (0, 0, .09), "em_flame", (1, 1, 1.8), 12)
with group("P_routemap", (1.5, W - .03, 1.55)): P.picture(.95, .32, "d_routemap", "brass", .025)
with group("N_notices", (2.75, W - .02, 1.75)): card(.28, .4, (0, 0, 0), "d_poster_bird", rot=(90, 0, 0))
# luggage along the walls
def pile(items):
    for i, (kind, x, y, z, r, a) in enumerate(items):
        with group(f"B_{kind}" if z < .05 else f"N_{kind}", (x, y, z), r): {"case": T.suitcase, "trunk": T.trunk, "hatbox": T.hatbox, "crate": P.crate}[kind](*a)
pile([("trunk", 5.0, 1.28, 0, 0, (.95, .5, .52, "painted_blue")), ("case", 5.0, 1.3, .53, 6, (.6, .4, .17)), ("trunk", 6.1, 1.3, 0, 180, (.8, .48, .45, "leather_brown")), ("hatbox", 6.2, 1.3, .46, 0, ()), ("crate", 6.95, 1.27, 0, 4, (.55,)), ("crate", 6.95, 1.27, .58, -8, (.42,)),
      ("trunk", 4.2, -1.3, 0, 180, (.9, .5, .5, "painted_green")), ("case", 4.2, -1.3, .51, 184, (.62, .4, .16, "leather_green")), ("case", 4.18, -1.31, .675, 172, (.5, .34, .14, "c_6a4a2a_70_0")), ("crate", 3.3, -1.28, 0, 3, (.55,)), ("trunk", 5.5, -1.3, 0, 180, (.85, .5, .46, "c_4a2028_60_0")), ("crate", 6.6, -1.25, 0, 0, (.6,)), ("hatbox", 6.6, -1.25, .63, 0, (.2, .22, "c_3a5a5a_80_0"))])
with group("B_mailbags", (8.2, 1.2, 0)):
    for x, y, r, h in ((-.25, .05, .27, .62), (.28, .08, .25, .55), (0, -.12, .24, .4)):
        loft([ellipse(x + .02 * sin(z * 9), y, z * h, r * k * (1 + .05 * sin(z * 20)), r * k * .9, 26, 2.4) for z, k in ((0, .8), (.1, 1), (.4, 1.04), (.7, .9), (.86, .5), (.92, .34), (1, .5))], "c_8a7a58_95_0", subsurf=1, angle=180); tube([(x + .1 * cos(a) * r / .27, y + .09 * sin(a) * r / .27, h * .92) for a in [tau * i / 14 for i in range(14)]], .008, "c_4a3a22_90_0", 6, closed=True)
with group("P_cat", (8.2, 1.02, .4), -20): P.cat()
with group("P_parrot", (6.1, -1.28, .02), 200, .9):
    box((.4, .4, .3), (0, 0, 0), "crate", bevel=.006); cyl(.19, .03, (0, 0, .3), "brass", seg=28)
    for i in range(18): a = tau * i / 18; tube([(.18 * cos(a), .18 * sin(a), .32), (.18 * cos(a), .18 * sin(a), .62), (.11 * cos(a), .11 * sin(a), .74), (0, 0, .79)], .0035, "brass", 5)
    tube([(.022 * cos(tau * i / 14), 0, .812 + .022 * sin(tau * i / 14)) for i in range(14)], .004, "brass", 6, closed=True); tube([(-.17, 0, .42), (.17, 0, .42)], .006, "walnut", 8, smooth_path=False)
    sphere(.045, (0, 0, .49), "c_2a7a3a_80_0", (.9, 1, 1.5), 18, (14, 0, 0)); sphere(.032, (0, -.025, .565), "c_2a7a3a_80_0", seg=16); lathe([(.014, 0), (0, .03)], (0, -.05, .565), "c_d0a020_50_0", 10, rot=(115, 0, 0)); [sphere(.006, (s * .024, -.043, .575), "c_08080a_5_0", seg=10) for s in (-1, 1)]; box((.03, .012, .16), (0, .05, .3), "c_b03020_80_0", rot=(-14, 0, 0))
with group("N_bicycle", (9.55, 1.36, 0), 4):
    for x in (-.52, .52): tube([(x + .33 * cos(tau * i / 32), 0, .34 + .33 * sin(tau * i / 32)) for i in range(32)], .014, "rubber", 8, closed=True); [tube([(x, 0, .34), (x + .32 * cos(tau * i / 14), 0, .34 + .32 * sin(tau * i / 14))], .0018, "chrome", 4, smooth_path=False) for i in range(14)]
    [tube(p, .014, "c_7a1c1c_30_20", 10, smooth_path=False) for p in ([(-.52, 0, .34), (-.05, 0, .3), (.38, 0, .8), (-.18, 0, .82), (-.05, 0, .3)], [(-.52, 0, .34), (-.18, 0, .82)], [(.52, 0, .34), (.36, 0, .92)])]; tube([(-.18, 0, .82), (-.2, 0, .93)], .012, "chrome"); sphere(.09, (-.22, 0, .95), "leather_brown", (1.4, .75, .4), 18); tube([(.24, -.2, .95), (.36, -.12, .98), (.36, .12, .98), (.24, .2, .95)], .011, "chrome")
# the bird's case, and what fell on it
with group("B_plinth", (10.95, .75, 0)): box((.7, .6, .55), (0, 0, 0), "crate", bevel=.01); [box((.72, .62, .05), (0, 0, z), "walnut", bevel=.006) for z in (.0, .5)]
with group("P_case", (10.95, .75, .55), -60):
    box((.4, .3, .02), (0, 0, 0), "velvet_blue", bevel=.006); [box(s, p, "comet_blue", bevel=.008) for s, p in (((.4, .02, .17), (0, -.14, .0)), ((.4, .02, .17), (0, .14, 0)), ((.02, .3, .17), (-.19, 0, 0)), ((.02, .3, .17), (.19, 0, 0)))]
    box((.36, .26, .07), (0, 0, .02), "velvet_red", bevel=.02); sphere(.05, (0, 0, .1), "c_1a0608_95_0", (1, 1.5, .4), 20); box((.4, .3, .1), (0, .2, .2), "comet_blue", rot=(-72, 0, 0), bevel=.012); [box((.05, .012, .04), (x, -.153, .12), "brass", bevel=.003) for x in (-.12, .12)]
with group("P_ticket", (10.1, -.2, .008), 35): card(.13, .07, (0, 0, .002), "d_ticket", rot=(0, 3, 0))
with group("P_fallen", (10.35, .1, 0)):
    for f, x, y, z, r in ((lambda: T.trunk(.95, .5, .5, "painted_blue"), .1, .55, 0, 20), (lambda: T.trunk(.85, .5, .46, "painted_green"), -.35, -.45, 0, -35), (lambda: T.suitcase(.65, .42, .2), .35, -.55, 0, 60), (lambda: T.suitcase(.6, .4, .18, "leather_green"), -.1, .1, .47, 12), (lambda: T.trunk(.7, .42, .4, "c_4a2028_60_0"), .45, .35, .5, -15), (lambda: T.hatbox(), -.5, .45, 0, 0), (lambda: T.suitcase(.5, .34, .15, "c_6a4a2a_70_0"), -.3, -.45, .47, -60), (lambda: T.hatbox(.16, .17, "c_3a5a5a_80_0"), .1, -.1, .65, 0), (lambda: T.suitcase(.55, .36, .16, "c_2a3a4a_60_0"), .3, .55, .92, 30)):
        with group("i", (x, y, z), r): f()
with group("N_tidy"):
    for f, x, y, z, r in ((lambda: T.trunk(.9, .42, .46, "painted_blue"), 10.1, -1.36, 0, 180), (lambda: T.trunk(.85, .42, .44, "painted_green"), 11.2, -1.36, 0, 180), (lambda: T.suitcase(.65, .38, .2), 10.1, -1.36, .47, 180), (lambda: T.suitcase(.6, .38, .18, "leather_green"), 10.1, -1.37, .675, 176), (lambda: T.suitcase(.5, .34, .15, "c_6a4a2a_70_0"), 11.2, -1.36, .45, 184), (lambda: T.hatbox(), 11.2, -1.37, .605, 0)):
        with group("i", (x, y, z), r): f()
T.outside(0, L, -1.1)
export("van")
