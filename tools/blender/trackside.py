import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
reset()
def ground(x, y):
    near = min(1, max(0, (-y - 6.6) / 3)); z = .03 * sin(x * 1.3 + y) * sin(y * 1.7) + near * (1.0 + .35 * sin(x * .5) + .2 * sin(x * 1.3 + 2))
    if y < -10 or y > 6: z += T.hill(x, y) * min(1, (abs(y) - 6) / 6)
    return z + 1.9 * math.exp(-((x - 29.5) / 2.2) ** 2 - (y / 3.6) ** 2)
with group("S_ground"): grid(lambda u, v: (-9 + 41 * u, -9.5 + 12.5 * v, ground(-9 + 41 * u, -9.5 + 12.5 * v)), 120, 44, "snow", uvscale=(41, 12.5), angle=180)
def far(x, y, edge):
    """Distant snow tucks under the edge of the finer ground near the line."""
    return (x, y, ground(x, y) - .03 - .35 * max(0, 1 - edge / 2.5))
with group("N_farground"):
    grid(lambda u, v: far(-60 + 170 * u, -8.3 - 76 * (1 - v) ** 1.6, 76 * (1 - v) ** 1.6), 80, 26, "snow", uvscale=(80, 30), angle=180); grid(lambda u, v: far(-60 + 170 * u, 2 + 76 * v ** 1.6, 76 * v ** 1.6), 80, 26, "snow", uvscale=(80, 30), angle=180)
    grid(lambda u, v: far(-60 + 52.5 * u, -9.5 + 12.5 * v, 52.5 * (1 - u)), 40, 14, "snow", uvscale=(50, 12), angle=180); grid(lambda u, v: far(30.8 + 79 * u, -9.5 + 12.5 * v, 79 * u), 50, 14, "snow", uvscale=(78, 12), angle=180)
with group("C_bounds"): box((36, .3, 3), (9, -6.9, -.2), "iron", bevel=0); box((.3, 8, 3), (-6, -4, -.2), "iron", bevel=0); box((.3, 8, 3), (25.4, -4, -.2), "iron", bevel=0)
# ---------- coaches ----------
Z = .85
def coach(L, wins, name):
    with group("S_coach"):
        box((L, 3.3, 2.35), (0, 0, Z), "comet_blue", bevel=0)
        loft([[(x, 1.75 * cos(a), Z + 2.33 + .52 * abs(sin(a)) ** .7) for a in [pi * i / 20 for i in range(21)]] for x in (-L / 2 - .1, L / 2 + .1)], "loco_black", angle=60); box((L - .3, 2.6, .35), (0, 0, Z - .35), "loco_black", bevel=0)
    with group("N_coachtrim"):
        for z in (Z + .06, Z + .95, Z + 2.1): box((L, .03, .035), (0, -1.655, z), "gold", bevel=.005)
        loft([[(x, 1.5 * cos(a), Z + 2.4 + .6 * abs(sin(a)) ** .6 + .03 * sin(x * 3 + a * 4)) for a in [pi * i / 20 for i in range(21)]] for x in [-L / 2 + L * k / 24 for k in range(25)]], "snow", angle=180)
        text(name, .26, (0, -1.665, Z + 2.22), "gold", "Limelight-Regular", .008)
        for x in (-L / 2 + 1.5, L / 2 - 1.5):
            for q in (-.7, .7): lathe([(0, -.05), (.12, -.05), (.14, -.02), (.4, -.02), (.42, .03), (.45, .03), (.45, .06), (0, .06)], (x + q, -1.2, .38), "iron", 32, rot=(90, 0, 0))
    for x in wins:
        with group("N_pw_win", (x, -1.66, Z + 1.05)): box((1.1, .012, .85), (0, 0, 0), "em_window", bevel=0)
        with group("N_winframe", (x, -1.67, Z + 1.05)):
            for s in (-1, 1): box((.06, .05, .97), (s * .58, 0, -.06), "brass", bevel=.008); box((.2, .02, .85), (s * .44, .0, 0), "velvet_blue", bevel=.004); box((1.22, .05, .06), (0, 0, -.06 if s < 0 else .85), "brass", bevel=.008)
def at(x, fn):
    """Build at the origin, then move every new object along the line."""
    before = set(bpy.data.objects); fn()
    for o in set(bpy.data.objects) - before: o.location.x += x
at(-7.5, lambda: coach(15, [-5.3, -3.2, -1.1, 1.1, 3.1], "NORTHERN COMET"))
at(6.2, lambda: coach(11.6, [-3.8], "LUGGAGE"))
with group("P_side_door", (-1.5, -1.67, Z)): P.door(.84, 1.98, "comet_blue", "glass_frosted_warm")
with group("N_steps", (-1.08, -1.95, 0)): [box((.95, .3, .05), (0, .1 - .16 * (1 - k), .3 + .28 * k), "iron", bevel=.008) for k in range(2)]; [tube([(s * .56, .22, .95), (s * .56, .2, 2.3)], .016, "brass", 10, smooth_path=False) for s in (-1, 1)]
with group("N_doorlamp", (-1.08, -1.68, Z + 2.12)): lathe([(.03, .1), (.05, .06), (.15, -.02), (.16, -.04), (.14, -.04), (.04, .05)], (0, -.14, 0), "brass", 28); sphere(.045, (0, -.14, -.04), "em_warm", seg=14)
with group("N_vandoor", (8.4, -1.68, Z)): box((1.7, .05, 2.05), (0, 0, .02), "comet_blue", bevel=.01); [box((1.7, .03, .07), (0, -.03, z), "gold", bevel=.006) for z in (.12, 1.0, 1.9)]; tube([(-1.8, -.03, 2.12), (.95, -.03, 2.12)], .02, "iron", smooth_path=False)
# ---------- tender and engine ----------
with group("S_tender", (14.4, 0, 0)):
    box((3.6, 3.0, 1.75), (0, 0, .85), "comet_blue", bevel=.03); box((3.5, 2.5, .5), (0, 0, .35), "loco_black", bevel=0); [sphere(rnd.uniform(.2, .36), (rnd.uniform(-1.4, 1.4), rnd.uniform(-1.1, 1.1), 2.6 + rnd.uniform(0, .2)), "c_101012_28_0", (1, 1, .7), 8) for _ in range(34)]
with group("S_cab", (17.5, 0, 0)):
    box((2.3, 3.0, .1), (0, 0, 1.15), "loco_black", bevel=0); box((.08, 3.0, 2.3), (1.1, 0, 1.15), "comet_blue", bevel=0)
    for s in (-1, 1): box((1.1, .06, 1.1), (.55, s * 1.48, 1.2), "comet_blue", bevel=0); box((2.3, .06, .35), (0, s * 1.48, 3.1), "comet_blue", bevel=0); box((.12, .06, 2.2), (-1.08, s * 1.48, 1.2), "comet_blue", bevel=0); box((.12, .06, 2.2), (1.05, s * 1.48, 1.2), "comet_blue", bevel=0)
    loft([[(x, 1.62 * cos(a), 3.42 + .35 * abs(sin(a)) ** .8) for a in [pi * i / 16 for i in range(17)]] for x in (-1.3, 1.3)], "loco_black", angle=60)
with group("N_cabglow", (17.5, 0, 0)): box((.02, 1.3, 1.1), (.98, 0, 1.5), "loco_black"); cyl(.24, .02, (1.04, 0, 1.85), "em_fire", rot=(0, -90, 0), seg=28); loft([[(x, 1.4 * cos(a), 3.52 + .4 * abs(sin(a)) ** .6) for a in [pi * i / 16 for i in range(17)]] for x in (-1.25, 0, 1.25)], "snow", angle=180); [tube([(-.98 if s < 0 else -.05, -1.55, 1.2), (-.98 if s < 0 else -.05, -1.55, 2.6)], .018, "brass", 10, smooth_path=False) for s in (-1, 1)]
with group("P_ladder", (17.0, -1.6, 0)): [tube([(s * .36, 0, 0), (s * .36, .05, 1.25)], .02, "iron", 8, smooth_path=False) for s in (-1, 1)]; [box((.74, .14, .03), (0, .02, z), "steel", bevel=.005) for z in (.25, .55, .85, 1.13)]
with group("S_engine", (0, 0, 0)):
    cyl(.86, 8.0, (18.6, 0, 2.05), "loco_black", rot=(0, 90, 0), seg=40); lathe([(0, 0), (.6, .0), (.88, -.06), (.9, -.12), (.9, -1.0), (.86, -1.0)][::-1], (27.1, 0, 2.05), "loco_black", 40, rot=(0, 90, 0)); box((8.6, 2.7, .1), (22.6, 0, 1.18), "loco_black", bevel=.01); box((8.4, 1.6, .5), (22.6, 0, .6), "loco_black", bevel=0); box((.3, 2.9, .5), (27.1, 0, .6), "c_7a1c1c_35_10", bevel=.02)
    for s in (-1, 1): box((4.6, .3, .32), (21.3, s * 1.2, 1.25), "comet_blue", bevel=.06)
with group("N_enginebits"):
    [lathe([(.88, 0), (.885, 0), (.885, .07), (.88, .07)], (x, 0, 2.05), "gold", 48, rot=(0, 90, 0)) for x in (19.6, 21.3, 23.0, 24.7, 26.0)]
    lathe([(.24, 0), (.2, .12), (.2, .55), (.27, .62), (.29, .7), (.2, .72)], (26.2, 0, 2.85), "loco_black", 32); lathe([(.36, 0), (.33, .15), (.26, .36), (.12, .5), (0, .54)], (22.4, 0, 2.82), "brass", 36); lathe([(.2, 0), (.2, .3), (.1, .4), (0, .42)], (24.4, 0, 2.85), "copper", 28); [lathe([(.03, 0), (.045, .1), (.03, .22), (.055, .26), (0, .27)], (19.4, y, 2.9), "brass", 16) for y in (-.14, .14)]
    for x in (19.7, 21.4, 23.1):
        lathe([(.62, -.03), (.74, -.03), (.74, .07), (.62, .07), (.62, -.03)], (x, -1.02, .62), "c_7a1c1c_35_10", 48, rot=(90, 0, 0)); cyl(.15, .14, (x, -1.0, .62), "c_7a1c1c_35_10", rot=(90, 0, 0), seg=28)
        [tube([(x + .1 * cos(a), -1.04, .62 + .1 * sin(a)), (x + .64 * cos(a), -1.04, .62 + .64 * sin(a))], .028, "c_7a1c1c_35_10", 8, smooth_path=False) for a in [tau * i / 12 for i in range(12)]]
    tube([(19.7, -1.2, .4), (23.1, -1.2, .4)], .055, "steel", 10, smooth_path=False); tube([(21.4, -1.27, .4), (25.2, -1.27, .78)], .045, "steel", 10, smooth_path=False); cyl(.3, 1.0, (24.9, -1.2, .78), "loco_black", rot=(0, 90, 0), seg=28)
    tube([(18.7, -.95, 2.35), (26.0, -.95, 2.35)], .016, "brass", 10, smooth_path=False); lathe([(0, 0), (.15, 0), (.17, .1), (.15, .16), (0, .17)], (27.1, 0, 3.05), "brass", 28, rot=(0, 90, 0))
    def drift(u, v):
        """Snow lying along the top of the boiler, thinning to nothing at its edges."""
        k = min(1, 5 * u * (1 - u)) ** .5; a = pi / 2 + (v - .5) * 1.9 * k * (1 + .12 * sin(u * 17 + v * 3)); r = .85 + .1 * k * (1 - (2 * v - 1) ** 4)
        return 18.75 + 3.2 * u, -r * cos(a), 2.05 + r * sin(a)
    grid(drift, 40, 18, "snow", angle=180)
with group("N_pw_headlamp", (27.28, 0, 3.05)): cyl(.12, .01, (0, 0, 0), "em_white", rot=(0, 90, 0), seg=28)
with group("P_plate", (21.35, -1.36, 1.41)): box((1.9, .025, .24), (0, 0, -.12), "c_7a1c1c_35_10", bevel=.012); text("NORTHERN COMET", .16, (0, -.016, 0), "gold", "Limelight-Regular", .005); [box((1.86, .012, .012), (0, -.014, z), "gold", bevel=0) for z in (-.108, .095)]
with group("N_rails"): [box((60, .07, .1), (60, y, .02), "steel", bevel=0) for y in (-.72, .72)]
# ---------- the driver's tracks ----------
def boot():
    """A dark sole with a low rim of pushed-up snow around it."""
    loft([ellipse(0, y, z, a, b, 20, 2.3) for y, z, a, b in ((0, -.01, .095, .195), (0, .012, .08, .178), (0, .016, .07, .168), (0, .004, .056, .152))], "snow", caps=False, angle=180)
    loft([ellipse(0, .05, z, .054, .096, 20, 2.3) for z in (-.01, .007)], "c_36415a_95_0", angle=60); loft([ellipse(0, -.105, z, .044, .042, 20, 2.3) for z in (-.01, .007)], "c_36415a_95_0", angle=60)
path = lambda t: (18.2 + 26 * t, -2.9 - 8.5 * t ** 1.4)
pts = [(path(i / 38), path((i + .5) / 38), i) for i in range(38)]
def step(p, q, i):
    a = math.atan2(q[1] - p[1], q[0] - p[0]); s = .11 * (-1) ** i; x, y = p[0] - s * sin(a), p[1] + s * cos(a); return (x, y, ground(x, y) + .006), math.degrees(a) - 90
near = [k for k in pts if 20.2 < k[0][0] < 21.6]
with group("P_tracks"):
    for p, q, i in near:
        l, r = step(p, q, i)
        with group("b", l, r): boot()
g = None
for p, q, i in pts:
    if (p, q, i) in near: continue
    l, r = step(p, q, i)
    if g is None:
        with group("N_bootprint", l, r) as g: boot()
    else: dup(g, l, r)
# ---------- signal lamp ----------
with group("B_signalpost", (6.0, -5.6, 0)): box((.12, .12, 1.15), (0, 0, 0), "crate", bevel=.01, swap=True); box((.5, .4, .04), (0, 0, 1.15), "crate", bevel=.006); tube([(.0, .0, 1.7), (.0, .0, 1.2)], .004, "iron", 5); sphere(.25, (0, 0, .02), "snow", (1.4, 1.2, .5), 18)
with group("P_lantern", (6.0, -5.6, 1.19), 12):
    box((.22, .22, .3), (0, 0, 0), "painted_green", bevel=.012); lathe([(.12, 0), (.03, .09), (.03, .13), (0, .13)], (0, 0, .3), "painted_green", 24); tube([(-.07, 0, .42), (-.06, 0, .52), (.06, 0, .52), (.07, 0, .42)], .008, "brass"); lathe([(.06, 0), (.09, .0), (.095, .06), (.08, .06)], (.11, 0, .16), "brass", 28, rot=(0, 90, 0)); cyl(.075, .012, (.13, 0, .16), "em_warm", rot=(0, 90, 0), seg=24); cyl(.06, .012, (0, -.12, .16), "em_warm", rot=(90, 0, 0), seg=24); cyl(.06, .012, (0, .108, .16), "em_warm", rot=(-90, 0, 0), seg=24)
    box((.3, .012, .36), (-.32, .0, -.02), "walnut", bevel=.004, rot=(0, 0, 0)); [box((.09 if (i + k) % 2 else .03, .004, .02), (-.4 + .14 * k, .009, .04 + i * .055), "c_efe6cf_60_0", bevel=0) for i in range(5) for k in range(2)]
with group("N_signalbox", (46, -15, 0)):
    z = ground(46, -15); box((5, 3.4, 2.6), (0, 0, z - .5), "brick_dark", bevel=0); box((5.4, 3.8, 2.0), (0, 0, z + 2.1), "white_paint", bevel=0); [box((.9, .04, 1.1), (x, s * 1.91, z + 2.6), "em_window", bevel=0) for x in (-1.9, -.7, .5, 1.7) for s in (-1, 1)]; [box((.04, 1.2, 1.1), (-2.71, y, z + 2.6), "em_window", bevel=0) for y in (-.8, .8)]
    extrude([(-3.1, 0), (3.1, 0), (0, 1.3)], 5.0, (0, -2.5, z + 4.1), "loco_black"); extrude([(-3.15, .1), (0, 1.42), (3.15, .1), (0, 1.62)], 5.1, (0, -2.55, z + 4.1), "snow"); sphere(.35, (-2.2, 2.1, z + 4.4), "em_flame", seg=16)
# ---------- wayside ----------
with group("B_logpile", (12.2, -6.1, 0), 4): [cyl(.13, 1.5, (-.75, -.28 + .28 * i + .14 * r, .13 + .23 * r), "crate", rot=(0, 90, 0), seg=14) for r in range(3) for i in range(3 - r)]; sphere(.5, (0, 0, .6), "snow", (1.5, .6, .3), 20)
with group("P_cat", (12.2, -6.02, .73), 170): P.cat()
with group("N_pole", (-3.5, -7.6, .3)) as pl:
    tube([(0, 0, 0), (0, 0, 7)], .11, "crate", smooth_path=False); [box((.1, 1.6, .1), (0, 0, z), "crate") for z in (6.2, 6.6)]; [lathe([(.03, 0), (.045, .05), (.02, .1)], (0, y, z), "c_c8d8d8_20_0", 10) for y in (-.7, -.35, .35, .7) for z in (6.3, 6.7)]; sphere(.2, (0, 0, 7), "snow", (1, 1, .6), 12)
[dup(pl, (x, -7.6 - (max(0, x - 20) * .1), .3)) for x in (-24, 17, 38, 58)]
with group("N_wires"): [tube([(x0, y - 7.6, 6.75 + dz), ((x0 + x1) / 2, y - 7.6, 6.2 + dz), (x1, y - 7.6, 6.75 + dz)], .012, "iron", 5) for x0, x1 in ((-24, -3.5), (-3.5, 17)) for y in (-.7, .7) for dz in (.3, .7)]
T.forest([(x, y, ground(x, y) - .25) for x, y in [(rnd.uniform(-45, 80), rnd.choice([rnd.uniform(-46, -12), rnd.uniform(9, 46)])) for _ in range(110)] if not (32 < x < 60 and -26 < y < 0)], (5, 11))
export("trackside")
