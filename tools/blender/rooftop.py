import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
reset()
W, D = 9, 7
with group("S_floor"): box((2 * W, 2 * D, .3), (0, 0, -.3), "roof_wet", bevel=0)
with group("S_wall_parapet"):
    for x, y, a, b in ((0, D, 2 * W + .4, .3), (0, -D, 2 * W + .4, .3), (W, 0, .3, 2 * D), (-W, 0, .3, 2 * D)): box((a, b, 1.05), (x, y, -.1), "brick_red", bevel=0); box((a + .14, b + .14, .12), (x, y, .95), "limestone", bevel=.025)
with group("S_wall_body"): box((2 * W + .3, 2 * D + .3, 30), (0, 0, -30.4), "building", bevel=0)
with group("S_wall_hut", (6.9, -5.2, 0)):
    box((2.6, 2.4, 2.7), (0, 0, 0), "brick_dark", bevel=0); box((2.9, 2.7, .16), (0, 0, 2.7), "limestone", bevel=.03)
with group("P_down_door", (5.56, -4.75, 0), -90): P.door(.92, 2.08, "painted_blue")
with group("N_hutframe", (5.58, -4.73, 0), -90): P.door_frame(.92, 2.1, "iron", .12)
with group("N_hutlamp", (5.45, -5.2, 2.45), -90): lathe([(.03, .1), (.05, .06), (.18, -.03), (.19, -.05), (.17, -.05), (.04, .05)], (0, -.12, 0), "painted_green", 28); sphere(.05, (0, -.12, -.05), "em_warm", seg=14); tube([(0, .1, .1), (0, -.12, .12)], .015, "iron")
# water tower
with group("B_tower", (-6.2, 3.6, 0)):
    for a in range(4):
        c, s = cos(a * pi / 2 + pi / 4), sin(a * pi / 2 + pi / 4); tube([(1.25 * c, 1.25 * s, 0), (1.05 * c, 1.05 * s, 2.6)], .07, "iron", smooth_path=False)
        c2, s2 = cos((a + 1) * pi / 2 + pi / 4), sin((a + 1) * pi / 2 + pi / 4)
        for p, q in (((1.25, .1), (1.05, 2.5)), ((1.05, 2.5), (1.25, .1))): tube([(p[0] * c, p[0] * s, p[1]), (q[0] * c2, q[0] * s2, q[1])], .02, "iron", smooth_path=False)
    cyl(1.45, .12, (0, 0, 2.6), "crate", seg=32); n = 30
    for i in range(n): a = tau * i / n; box((.29, .05, 2.4), (1.38 * cos(a), 1.38 * sin(a), 2.72), "crate", rot=(0, 0, math.degrees(a) + 90), bevel=.012, swap=True)
    for z in (2.95, 3.5, 4.1, 4.8): lathe([(1.41, 0), (1.44, .02), (1.44, .06), (1.41, .08)], (0, 0, z), "rust", 40)
    lathe([(1.55, 5.1), (1.5, 5.14), (.1, 6.0), (0, 6.02)], (0, 0, 0), "corrugated", 24, angle=8)
    for x in (-.18, .18): tube([(x, -1.5, 0), (x, -1.5, 5)], .018, "iron", smooth_path=False)
    for i in range(16): tube([(-.18, -1.5, .3 + i * .3), (.18, -1.5, .3 + i * .3)], .012, "iron", 5, smooth_path=False)
# ---------- the star sign ----------
CZ, R = 4.1, 2.7
def pt(i, r): a = pi / 5 * i; return (r * sin(a), r * cos(a))
def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
with group("N_scaffold", (0, 6.1, 0)):
    for x in (-2.2, -.75, .75, 2.2):
        tube([(x, .35, 0), (x, .35, 6)], .045, "rust", 10, smooth_path=False); tube([(x, .35, 3), (x, .75, 0)], .03, "rust", smooth_path=False)
    for z in (1.2, 2.4, 3.6, 4.8, 5.9): tube([(-2.6, .35, z), (2.6, .35, z)], .035, "rust", smooth_path=False)
    for i in range(3): x = -2.2 + i * 1.47; tube([(x, .37, 1.2), (x + 1.47, .37, 2.4)], .018, "rust", smooth_path=False); tube([(x + 1.47, .37, 1.2), (x, .37, 2.4)], .018, "rust", smooth_path=False)
    out = [pt(i, R if i % 2 == 0 else R * .45) for i in range(10)]
    extrude([(x, z + CZ) for x, z in out], .16, (0, .08, 0), "c_141a34_40_20", bevel=.02)
    for g in (0, .0):
        tube([(x * 1.03, .04, z * 1.03 + CZ) for x, z in out] + [(out[0][0] * 1.03, .04, out[0][1] * 1.03 + CZ)], .06, "gold", 8, smooth_path=False)
for k in range(5):
    with group(f"N_arm_{k}", (0, 6.1, CZ)):
        i = 2 * k; tip, l, r = pt(i, R), pt(i - 1, R * .45), pt(i + 1, R * .45)
        for a, b in ((l, tip), (tip, r)):
            for t in range(9):
                p = lerp(a, b, (t + .5) / 9); sphere(.055, (p[0] * .93, .02, p[1] * .93), "em_bulb", seg=10); 
        for f in (.68, .42):
            for t in range(4 if f > .5 else 2):
                for a, b in ((l, tip), (tip, r)): p = lerp(a, b, (t + .7) / (4.3 if f > .5 else 2.3)); sphere(.045, (p[0] * f, .02, p[1] * f), "em_bulb", seg=10)
        c = pt(i, .5); 
with group("N_reflector", (0, 6.1, CZ)): lathe([(0, 0), (.1, .0), (.28, .08), (.34, .16), (.36, .16)], (0, .12, 0), "gold", 36, rot=(90, 0, 0))
with group("P_gemlamp", (0, 5.95, CZ)):
    lathe([(0, -.11), (.07, -.05), (.115, 0), (.1, .035), (.06, .055), (0, .06)], (0, 0, 0), "em_sapphire", 12, rot=(90, 0, 0), angle=10)
    lathe([(.115, -.01), (.13, 0), (.115, .015)], (0, 0, 0), "gold", 28, rot=(90, 0, 0))
with group("B_signpanel", (0, 4.3, 0)):
    box((.9, .4, .9), (0, 0, 0), "painted_blue", bevel=.02); box((1.0, .5, .06), (0, 0, .92), "iron", rot=(14, 0, 0), bevel=.01); tube([(.3, .15, .1), (.5, .6, .05), (.7, 1.6, .05)], .03, "bakelite")
with group("P_signpanel", (0, 4.25, 0)):
    for k in range(5):
        a = tau * k / 5; x, y = .27 * sin(a), .15 * cos(a); z = .985 + y * math.tan(math.radians(14))
        cyl(.05, .012, (x, y, z), "brass", rot=(14, 0, 0), seg=20); tube([(x, y, z), (x, y - .015, z + .07)], .012, "chrome"); 
    star = [((.09 if i % 2 == 0 else .04) * sin(i * pi / 5), (.09 if i % 2 == 0 else .04) * cos(i * pi / 5)) for i in range(10)]
    extrude(star, .01, (0, 0, .99), "gold", rot=(-76, 0, 0))
# ---------- roof clutter ----------
with group("B_vent", (3.6, 1.2, 0)) as V:
    box((.8, .8, .7), (0, 0, 0), "corrugated", bevel=.02); lathe([(.24, .7), (.24, 1.2), (.4, 1.3), (.42, 1.4), (.3, 1.6), (.05, 1.7), (0, 1.7)], (0, 0, 0), "corrugated", 28); [box((.7, .02, .05), (0, -.41, .12 + i * .1), "iron", rot=(25, 0, 0), bevel=0) for i in range(5)]
dup(V, (-3.4, -4.6, 0), 40, .8)
with group("B_chimney", (7.2, 4.6, 0)):
    box((1.6, .8, 2.0), (0, 0, 0), "brick_brown", bevel=0); box((1.75, .95, .14), (0, 0, 2.0), "limestone", bevel=.03); [lathe([(.13, 0), (.15, .1), (.11, .2), (.11, .5), (.14, .55), (.1, .56)], (-.5 + i * .5, 0, 2.14), "c_7a3b22_80_0", 20) for i in range(3)]
with group("B_skylight", (-1.8, -1.2, 0)):
    box((2.4, 1.6, .35), (0, 0, 0), "painted_green", bevel=.015)
    for s in (-1, 1):
        with group("p", (0, 0, 0)):
            box((2.3, .95, .02), (0, s * .4, .52), "glass_frosted_warm", rot=(-s * 26, 0, 0), bevel=0); [box((.04, .97, .04), (x, s * .4, .52), "painted_green", rot=(-s * 26, 0, 0), bevel=.006) for x in (-1.13, -.57, 0, .57, 1.13)]
    box((2.4, .08, .08), (0, 0, .7), "painted_green")
with group("B_coop", (-7.0, -3.6, 0), 90):
    box((2.2, 1.0, .3), (0, 0, .5), "crate"); box((2.2, .05, 1.3), (0, .48, .5), "crate"); [box((.05, 1, 1.3), (x, 0, .5), "crate") for x in (-1.08, 0, 1.08)]; box((2.5, 1.4, .06), (0, -.05, 1.8), "corrugated", rot=(8, 0, 0))
    [box((.07, .07, .5), (x, y, 0), "crate") for x in (-1, 1) for y in (-.4, .4)]; [tube([(-1.05 + i * .13, -.48, .8), (-1.05 + i * .13, -.48, 1.75)], .005, "steel", 4, smooth_path=False) for i in range(17)]
def pigeon():
    m = "c_5a6270_70_0"; loft([ellipse(0, y, z, a, b, 18) for y, z, a, b in ()], m) if False else None
    sphere(.075, (0, 0, .11), m, (.8, 1.35, .85), 20, (18, 0, 0)); sphere(.035, (0, -.095, .2), "c_2f4a48_40_20", (.9, 1, 1), 16); tube([(0, -.07, .14), (0, -.09, .19)], .03, "c_3a5a52_40_20", 12); lathe([(.008, 0), (0, .025)], (0, -.125, .197), "c_c0a890_60_0", 8, rot=(95, 0, 0)); box((.06, .13, .012), (0, .13, .09), "c_3a4250_70_0", rot=(14, 0, 0), bevel=.004)
    for s in (-1, 1): sphere(.055, (s * .05, .02, .115), "c_7a8290_70_0", (.35, 1.5, .75), 16, (18, 0, 0)); sphere(.006, (s * .028, -.112, .207), "c_e07020_30_0", seg=8); tube([(s * .025, 0, .05), (s * .028, -.01, 0)], .005, "c_b04a3a_60_0", 5)
with group("N_pigeon", (-6.6, -3.2, .81), 100) as PG: pigeon()
for p in ((-6.65, -4.1, .81, 70), (-8.95, -1.2, 1.07, 120), (-8.9, -.7, 1.07, 60), (2.4, 6.98, 1.07, 10), (-4.2, -6.95, 1.07, 170)): dup(PG, p[:3], p[3])
with group("N_line"):
    for x in (-5.4, -.6): tube([(x, -5.6, 0), (x, -5.6, 2.1)], .035, "crate", smooth_path=False); box((.5, .05, .05), (x, -5.6, 2.05), "crate")
    tube([(-5.4, -5.6, 2.08), (-3, -5.6, 1.98), (-.6, -5.6, 2.08)], .006, "c_d0c8b0_90_0", 5)
    for x, w, h, c in ((-4.9, .7, .9, "c_d8d0c0_95_0"), (-4.0, .5, .6, "c_8a3a3a_95_0"), (-3.2, .9, 1.0, "c_c8c8d0_95_0"), (-2.0, .5, .65, "c_3a5a7a_95_0")): grid(lambda u, v, x=x, w=w, h=h: (x + w * u, -5.6 + .06 * sin(u * 7 + v * 2) * v, 2.02 - h * v - .02 * sin(pi * u)), 12, 10, c, angle=180)
with group("P_cat", (-1.0, 5.2, 0), 205): P.cat()
with group("B_crate", (2.6, -5.9, 0), 12) as K: P.crate(.7)
dup(K, (3.4, -6.0, 0), -8, .85); dup(K, (2.8, -5.95, .73), 30, .7)
with group("N_wires"): [tube([(6.9, -5.2, 2.9), (0, 0, 3.6 - k * .1), (-6.2, 3.6, 5.2)], .01, "iron", 5) for k in range(2)]
with group("N_skyline"):
    for i in range(70):
        a = tau * i / 70 + rnd.uniform(-.03, .03); d = rnd.choice([26, 38, 52, 68]); w, h = rnd.uniform(6, 12), rnd.uniform(16, 44) * (1 + d / 120); x, y = d * cos(a), d * sin(a)
        box((w, w, h), (x, y, -30), "building", bevel=0, rot=(0, 0, rnd.choice([0, 0, 90])))
        if rnd.random() < .4: box((w * .6, w * .6, h * .15), (x, y, h - 30), "building", bevel=0); cyl(.12, 6, (x, y, h * 1.15 - 30), "iron", seg=6); sphere(.25, (x, y, h * 1.15 - 24), "em_red", seg=8) if rnd.random() < .6 else None
with group("N_moon", (-46, 95, 48)): sphere(5.5, (0, 0, 0), "em_moon", seg=40)
export("rooftop")
