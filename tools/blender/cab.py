import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
reset()
W = 1.7
with group("S_floor"): box((2 * W + .2, 4.4, .1), (0, 0, -.1), "tread", bevel=0)
with group("S_roof"): grid(lambda u, v: (-W - .1 + (2 * W + .2) * v, -2.1 + 4.3 * u, 2.45 + .3 * (1 - (2 * v - 1) ** 2)), 2, 16, "loco_black", angle=180); grid(lambda u, v: (W + .1 - (2 * W + .2) * v, -2.1 + 4.3 * u, 2.49 + .3 * (1 - (2 * v - 1) ** 2)), 2, 16, "loco_black", angle=180)
with group("S_wall_front", (0, 1.95, 0)):
    box((2 * W + .1, .08, 1.35), (0, .1, 0), "loco_black", bevel=0); box((1.7, .08, 1.5), (0, .1, 1.3), "loco_black", bevel=0)
    for s in (-1, 1): box((.12, .08, 1.2), (s * (W - .03), .1, 1.3), "loco_black", bevel=0); box((.9, .08, .35), (s * 1.3, .1, 2.25), "loco_black", bevel=0)
for s in (-1, 1):
    with group("S_wall_side", (s * W, 0, 0)):
        box((.06, 1.95, 1.15), (0, .95, 0), "comet_blue", bevel=0); box((.06, .5, 2.55), (0, -1.75, 0), "comet_blue", bevel=0); box((.06, .16, 2.55), (0, 1.9, 0), "comet_blue", bevel=0); box((.06, 4, .4), (0, 0, 2.15), "comet_blue", bevel=0); box((.06, .1, 1.1), (0, -.02, 1.1), "comet_blue", bevel=0)
    with group("N_sidetrim", (s * W, 0, 0)): box((.14, 1.9, .05), (0, .95, 1.15), "walnut", bevel=.015); [tube([(s * .03, y, .35), (s * .03, y, 1.9)], .016, "brass", 10, smooth_path=False) for y in (-1.42, -.1)]
with group("C_openings"): [box((.08, 1.6, 2.4), (s * (W + .04), -.75, 0), "iron", bevel=0) for s in (-1, 1)]; [box((.08, 2, 1.4), (s * (W + .04), .9, 1.1), "iron", bevel=0) for s in (-1, 1)]
with group("S_leftgate"): box((.05, 1.4, 1.0), (-W, -.75, 0), "comet_blue", bevel=0)
# ---------- boiler backhead ----------
with group("S_backhead", (0, 1.8, 0)):
    n = 26
    prof = [(-.95, .3)] + [(.95 * -cos(pi * i / n), 1.25 + .85 * sin(pi * i / n)) for i in range(n + 1)] + [(.95, .3)]
    extrude(prof, .3, (0, -.12, 0), "loco_black", bevel=.05); box((1.7, .4, .32), (0, .02, 0), "loco_black", bevel=.02)
    [sphere(.018, (.86 * -cos(pi * i / 18), -.125, 1.25 + .76 * sin(pi * i / 18)), "steel", (1, .6, 1), 10) for i in range(19)]
with group("P_firebox", (0, 1.66, .72)):
    lathe([(.2, .02), (.27, .02), (.28, -.03), (.2, -.03)], (0, 0, 0), "iron", 36, rot=(90, 0, 0), scale=(1.25, 1, 1)); cyl(.21, .02, (0, .03, 0), "em_fire", rot=(90, 0, 0), seg=32)
    for i in range(14): sphere(rnd.uniform(.03, .06), (rnd.uniform(-.17, .17), 0, rnd.uniform(-.15, -.05)), rnd.choice(["em_fire", "c_1a0a06_80_0", "em_fire"]), seg=8)
    box((.3, .03, .42), (-.42, -.1, -.21), "iron", rot=(0, 0, 50), bevel=.01); box((.62, .2, .03), (0, -.12, -.29), "steel", bevel=.006)
with group("N_gauges", (0, 1.64, 0)):
    for i, (x, z, r) in enumerate(((-.42, 1.72, .12), (0, 1.86, .14), (.42, 1.72, .12))):
        lathe([(0, 0), (r + .012, 0), (r + .02, .02), (r, .045), (r - .01, .035), (0, .035)], (x, 0, z), "brass", 40, rot=(90, 0, 0)); T.disc(r * .97, (x, -.038, z), "d_gauge", rot=(90, 0, 0)); a = math.radians((-70, 20, -100)[i]); box((.008, .003, r * .75), (x, -.043, z), "c_141010_40_0", bevel=0, rot=(0, math.degrees(a), 0)); tube([(x, .02, z - r), (x, -.02, z - r - .1), (x * .8, 0, 1.38)], .012, "copper")
    for s in (-1, 1):
        tube([(s * .12, -.03, 1.3), (s * .12, -.03, 1.62)], .011, "glass", 12, smooth_path=False); [box((.05, .06, .05), (s * .12, -.02, z), "brass", bevel=.008) for z in (1.27, 1.6)]
        tube([(s * .75, 0, .45), (s * .78, -.08, .8), (s * .7, -.08, 1.35), (s * .55, -.03, 1.55)], .022, "copper", 14); tube([(s * .88, .0, .3), (s * .92, -.05, 1.1), (s * .6, -.04, 2.0), (0, -.02, 2.06)], .016, "copper", 12)
    tube([(.0, -.05, 2.06), (.35, -.16, 2.1), (.62, -.2, 1.98)], .017, "iron", 12); lathe([(.02, 0), (.026, .06), (.02, .14)], (.6, -.2, 1.99), "c_7a1c1c_30_0", 14, rot=(0, 115, 0))
with group("P_valves", (0, 1.58, 1.18)):
    for x in (-.5, 0, .5):
        tube([(x, .1, 0), (x, -.02, 0)], .016, "brass", 12, smooth_path=False); tube([(x + .085 * cos(tau * i / 28), -.03, .085 * sin(tau * i / 28)) for i in range(28)], .011, "brass", 10, closed=True); [tube([(x, -.03, 0), (x + .085 * cos(a), -.03, .085 * sin(a))], .007, "brass", 8, smooth_path=False) for a in (.3, 1.87, 3.44, 5.0)]; sphere(.02, (x, -.035, 0), "c_7a1c1c_30_0", seg=14)
# ---------- driver's side ----------
with group("B_seat", (-1.3, .25, 0)): box((.42, .42, .06), (0, 0, .58), "leather_brown", bevel=.025); cyl(.03, .56, (0, 0, .02), "iron", seg=14); cyl(.14, .02, (0, 0, 0), "iron", seg=24)
with group("B_shelf", (-1.35, 1.2, 0)): box((.55, .5, .04), (0, 0, .95), "walnut", bevel=.008); box((.45, .4, .95), (-.04, .04, 0), "comet_blue", bevel=.01)
with group("P_log", (-1.32, 1.13, .99), 16):
    for s in (-1, 1): grid(lambda u, v, s=s: (s * .15 * u, (v - .5) * .29, .008 + .022 * sin(pi * min(1, u * 1.1)) * (1 - u * .5)), 8, 2, "d_driverlog" if s > 0 else "paper", angle=180)
    box((.33, .31, .008), (0, 0, 0), "c_2a1a12_70_0", bevel=.002)
with group("N_cablamp", (-.9, 1.55, 2.02)): lathe([(0, 0), (.05, 0), (.055, .03), (.03, .05)], (0, 0, 0), "brass", 24); lathe([(.03, .05), (.045, .1), (.028, .18)], (0, 0, 0), "glass", 20); sphere(.017, (0, 0, .09), "em_flame", (1, 1, 1.8), 12); tube([(0, .1, .02), (0, 0, .02)], .01, "brass")
with group("N_teacan", (-1.12, 1.34, .99)): lathe([(0, 0), (.055, 0), (.058, .01), (.058, .15), (.05, .16), (0, .165)], (0, 0, 0), "c_35506a_30_20", 26); tube([(-.055, 0, .14), (0, 0, .22), (.055, 0, .14)], .004, "steel", 6)
with group("P_note", (W - .04, .75, 1.45 - .55), -90): card(.2, .15, (0, -.006, 0), "paper", rot=(90, 0, 3)); [box((.13 - .02 * (i % 2), .002, .006), (0, -.008, .04 - i * .022), "c_2a2a3a_80_0", bevel=0) for i in range(4)]
with group("P_ladder", (W - .06, -.72, .02)):
    box((.1, .95, .03), (0, 0, 0), "steel", bevel=.006); [tube([(.08, y, -1), (.08, y, .95)], .018, "brass", 10, smooth_path=False) for y in (-.42, .42)]
# ---------- tender ----------
with group("S_wall_tender", (0, -2.05, 0)): box((2 * W + .1, .1, .75), (0, 0, 0), "loco_black", bevel=0); [box((.5, .1, 2.55), (s * 1.5, 0, 0), "comet_blue", bevel=0) for s in (-1, 1)]
with group("B_coal", (0, -1.8, 0)):
    for i in range(210):
        x, y, z = rnd.uniform(-1.2, 1.2), rnd.uniform(-1.6, .28), 0
        z = max(0, .95 - .75 * (y + .1) - .25 * abs(x)) * rnd.uniform(.8, 1) if y > -.25 else rnd.uniform(1.0, 1.35) - .2 * abs(x)
        if z > .02: box((rnd.uniform(.12, .24),) * 3, (x, y, z - .1), "c_101012_28_0", bevel=.03, rot=(rnd.uniform(0, 90), rnd.uniform(0, 90), rnd.uniform(0, 90)), seg=1)
with group("N_shovel", (.95, -1.2, .0)): tube([(0, 0, .3), (.1, -.1, 1.25)], .016, "walnut", 10, smooth_path=False); box((.24, .03, .34), (0, 0, 0), "steel", bevel=.008, rot=(8, 0, 0))
with group("P_cat", (-1.3, .25, .64), 60): P.cat()
# ---------- night outside ----------
for s in (-1, 1):
    with group("N_snowfield"): grid(lambda u, v, s=s: (s * (2.2 + 70 * v ** 1.8), -60 + 120 * (1 - u if s > 0 else u), -1.4 + T.hill(-60 + 120 * u, 70 * v ** 1.8)), 40, 24, "snow", uvscale=(40, 24), angle=180)
T.forest([(rnd.choice([-1, 1]) * rnd.uniform(9, 46), rnd.uniform(-34, 40), -1.6) for _ in range(46)], (5, 10))
with group("N_boiler", (0, 6.5, .55)): cyl(.95, 8, (0, -4.3, 0), "loco_black", rot=(-90, 0, 0), seg=36); lathe([(.16, 0), (.2, .5), (.24, .55), (.17, .55)], (0, 2.6, .85), "loco_black", 24); sphere(.3, (0, -1.5, .95), "brass", seg=24)
with group("N_moon", (88, -30, 58)): sphere(4.5, (0, 0, 0), "em_moon", seg=32)
export("cab")
