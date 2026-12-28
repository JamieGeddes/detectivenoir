import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
import island_shared as I
reset()
W, D, H = 3.6, 2.7, 2.65
with group("S_floor"): box((2 * W + .3, 2 * D + .3, .1), (0, 0, -.1), "floorboards", bevel=0)
with group("S_ceiling"): box((2 * W + .3, 2 * D + .3, .1), (0, 0, H), "white_wall", bevel=0)
with group("N_beams"): [box((.16, 2 * D, .17), (x, 0, H - .17), "walnut", swap=True, bevel=.015) for x in (-2.7, -1.2, .3, 1.8, 3.2)]; box((2 * W, .2, .1), (0, .5, H - .27), "walnut", bevel=.015)
WIN = [(1.2, 3.0, .95, 2.05), (4.5, 5.5, 1.05, 2.05)]
walls = (("n", (-W, D, 0), 0, 2 * W, WIN), ("e", (W, D, 0), -90, 2 * D, ()), ("s", (W, -D, 0), 180, 2 * W, [(1.1, 2.0, 0, 2.05)]), ("w", (-W, -D, 0), 90, 2 * D, ()))
for n, at, r, ln, holes in walls:
    with group("S_wall_" + n, at, r): panelled_wall(ln, H, 0, "white_wall", "painted_blue", rail=.9, step=.45, cornice=False, holes=holes)
for x, w, z0, z1 in ((-1.5, 1.8, .95, 2.05), (1.4, 1.0, 1.05, 2.05)):
    with group("N_glass", (x, D + .08, 0)): box((w, .008, z1 - z0), (0, 0, z0), "glass", bevel=0)
    with group("N_window", (x, D, 0)):
        [box((.07, .16, z1 - z0 + .1), (s * w / 2, .02, z0 - .05), "white_paint", swap=True, bevel=.01) for s in (-1, 1)]; [box((w + .14, .18, .06), (0, .01, z), "white_paint", bevel=.01) for z in (z0 - .05, z1)]
        [box((.03, .04, z1 - z0), (-w / 2 + w * k / 4, .07, z0), "white_paint", bevel=0) for k in (1, 2, 3)]; box((w, .04, .03), (0, .07, (z0 + z1) / 2), "white_paint", bevel=0)
        tube([(-w / 2 - .15, -.13, z1 + .12), (w / 2 + .15, -.13, z1 + .12)], .012, "brass", 10, smooth_path=False)
        for s in (-1, 1): grid(lambda u, v, s=s: (s * (w / 2 + .14 - .3 * u * (1 - .4 * math.exp(-((v - .4) / .16) ** 2))), -.13 + .022 * sin(u * 30), z0 - .1 + (z1 - z0 + .2) * v), 28, 12, "c_8a3a2e_95_0", angle=180)
# front door, pegs and boots
with group("N_doorframe", (2.5, -D, 0), 180): P.door_frame(.9, 2.05, "painted_blue")
with group("P_front_door_c", (2.5, -D - .05, 0), 180): P.door(.9, 2.04, "painted_blue", "glass_frosted")
with group("N_mat", (2.05, -2.2, 0)): box((.8, .5, .02), (0, 0, 0), "rope", bevel=.006)
with group("N_pegs", (.55, -D + .02, 1.72), 180):
    box((1.9, .03, .12), (0, 0, -.06), "walnut", bevel=.008); [tube([(x, -.02, 0), (x, -.09, .02), (x, -.1, .05)], .012, "brass", 8) for x in (-.72, -.24, .24, .72)]
with group("P_coat", (1.27, -D + .08, 1.7), 180): P.coat()
with group("N_hat", (1.27, -D + .17, 1.76), 170): P.fedora()
def oilskin(m, L=1.05):
    n = 36
    ring = lambda z, a, b, k=0: [(a * cos(t) * (1 + k * sin(t * 6)), -.03 + b * sin(t) * (1 + k * cos(t * 5)), z) for t in [tau * i / n for i in range(n)]]
    loft([ring(0, .05, .04), ring(-.05, .13, .07), ring(-.12, .19, .085, .02), ring(-.5, .18, .1, .05), ring(-L, .24, .13, .09)], m, angle=180); [tube([(s * .17, -.03, -.12), (s * .22, -.05, -.35), (s * .21, -.08, -.66)], .055, m, 14, radii=[1, 1, .85]) for s in (-1, 1)]; [sphere(.013, (.0, -.135 - .02 * k, -.2 - .16 * k), "c_2a1a10_40_0", (1, .5, 1), 10) for k in range(4)]
with group("P_tullcoat", (.79, -D + .08, 1.7), 180): oilskin("c_4a5230_85_0", 1.0); box((.13, .03, .13), (-.08, -.16, -.72), "c_434a2b_85_0", bevel=.01); box((.09, .004, .06), (-.08, -.165, -.61), "paper", bevel=0, rot=(0, 9, 0))
with group("N_oilskin", (.31, -D + .08, 1.7), 180): oilskin("c_c49a20_35_0", 1.1)
with group("P_bootrack", (-.85, -2.42, 0)):
    [box((1.5, .05, .04), (0, y, z), "crate", bevel=.006) for y, z in ((-.12, .1), (.12, .06))]; [box((.05, .34, .16), (s * .73, 0, 0), "crate", bevel=.006) for s in (-1, 1)]
    for i, c in enumerate(("c_1f2c40_38_0", "c_161a18_30_0", "c_6a2438_38_0", "c_4a4a28_45_0", "c_2a2a2a_38_0")):
        for q in (-.055, .055):
            with group("b", (-.58 + i * .29 + q, .06, .13), 180): I.boot(c)
# range
with group("S_chimney", (W, .6, 0)): box((.5, 1.9, H), (-.05, 0, 0), "brick_red", bevel=0)
with group("B_range", (3.12, .6, 0), -90):
    box((1.3, .4, .22), (0, 0, 0), "iron", bevel=.01); [box((.36, .4, .75), (s * .47, 0, .2), "iron", bevel=.012) for s in (-1, 1)]; box((1.34, .44, .06), (0, 0, .93), "iron", bevel=.012); box((.6, .05, .75), (0, .17, .2), "c_1a0c06_90_0", bevel=0)
    [tube([(-.28, -.19, .3 + k * .07), (.28, -.19, .3 + k * .07)], .009, "iron", 8, smooth_path=False) for k in range(3)]; [box((.2, .015, .24), (s * .47, -.205, .45), "iron", bevel=.01) for s in (-1, 1)]; [sphere(.018, (s * .4, -.23, .57), "brass", seg=12) for s in (-1, 1)]
with group("N_fire", (3.02, .6, .24)):
    for i in range(16): sphere(rnd.uniform(.035, .06), (rnd.uniform(-.1, .08), rnd.uniform(-.24, .24), rnd.uniform(0, .07)), rnd.choice(["em_fire", "c_1a0a06_90_0", "em_fire"]), seg=8)
    [lathe([(0, 0), (.03, .03), (.022, .1), (0, .19 + .05 * sin(i * 3))], (0, -.18 + i * .09, .06), "em_flame", 10, angle=180) for i in range(5)]
with group("N_mantel", (3.2, .6, 1.42), -90):
    box((1.95, .3, .07), (0, 0, 0), "walnut", bevel=.012)
    with group("k", (-.6, -.02, .07)): P.mantel_clock(0); P.clock_hands(9, 50, .06)
with group("N_kettle", (3.08, .88, .99)): lathe([(0, 0), (.1, 0), (.115, .03), (.1, .12), (.05, .16), (.02, .17), (.02, .19), (0, .2)], (0, 0, 0), "copper", 28); tube([(-.09, 0, .06), (-.16, 0, .12), (-.18, 0, .16)], .014, "copper"); tube([(.08, 0, .14), (.05, 0, .25), (-.05, 0, .25), (-.08, 0, .14)], .008, "walnut")
with group("N_lampledge", (3.2, 1.25, 1.49)): I.lantern()
with group("B_armchair", (2.6, -.4, 0), -120): P.armchair()
with group("N_rug"): grid(lambda u, v: (1.75 + (u - .5) * 1.7, .55 + (v - .5) * 2.2, .012 + .002 * sin(v * 40)), 4, 24, "d_rug")
with group("P_cat", (2.15, .5, .015), -60): P.cat()
# writer's corner
with group("B_desk", (3.18, 2.2, 0), -90): box((.8, .6, .04), (0, 0, .7), "walnut", bevel=.01); [box((.05, .05, .7), (x, y, 0), "walnut", bevel=.005) for x in (-.35, .35) for y in (-.25, .25)]; box((.7, .02, .12), (0, -.26, .58), "walnut", bevel=.004)
with group("P_typewriter", (3.18, 2.15, .74), -90): P.typewriter()
with group("N_lampdesk", (3.32, 1.88, .74)): I.lantern()
with group("N_pages", (3.05, 2.5, .742)): [box((.21, .29, .003), (0, 0, i * .003), "paper", bevel=0, rot=(0, 0, rnd.uniform(-12, 12))) for i in range(8)]
# party table
with group("B_table", (-.9, -.3, 0)):
    lathe([(0, 0), (.2, 0), (.2, .03), (.06, .08), (.05, .6), (.1, .7), (0, .7)], (0, 0, 0), "mahogany", 24); lathe([(.7, .44), (.695, .6), (.68, .735), (.66, .745), (0, .746)], (0, 0, 0), "linen", 64, angle=60)
with group("P_cake", (-.9, -.3, .748)):
    lathe([(0, 0), (.2, 0), (.21, .012), (0, .012)], (0, 0, 0), "c_c8d0d8_15_0", 40); lathe([(0, .012), (.165, .012), (.168, .02), (.168, .12), (.16, .13), (0, .13)], (0, 0, 0), "c_efe4d0_60_0", 48); lathe([(0, .13), (.105, .13), (.107, .14), (.107, .21), (.1, .22), (0, .22)], (0, 0, 0), "c_efe4d0_60_0", 40)
    [sphere(.011, (.168 * cos(a), .168 * sin(a), .025), "c_c06a7a_60_0", seg=8) for a in [tau * i / 30 for i in range(30)]]; [sphere(.009, (.108 * cos(a), .108 * sin(a), .142), "c_c06a7a_60_0", seg=8) for a in [tau * i / 22 for i in range(22)]]
    for r, z, n in ((.14, .13, 30), (.085, .22, 18), (.045, .22, 9)): [cyl(.0028, .04, (r * cos(tau * i / n), r * sin(tau * i / n), z), ("c_4a7aa0_50_0", "c_c04a4a_50_0", "c_e0c060_50_0")[i % 3], seg=6) for i in range(n)]
    text("100", .06, (0, -.171, .072), "c_8c1f1c_50_0", "Limelight-Regular", .002)
for i, a in enumerate((30, 100, 205, 290)):
    x, y = -.9 + .47 * cos(math.radians(a)), -.3 + .47 * sin(math.radians(a))
    with group("N_setting", (x, y, .747), a): lathe([(0, 0), (.05, 0), (.085, .01), (.083, .013), (.05, .004), (0, .004)], (0, 0, 0), "c_efe8da_20_0", 28)
for i, a in enumerate((60, 250)):
    with group("N_candle", (-.9 + .36 * cos(math.radians(a)), -.3 + .36 * sin(math.radians(a)), .747)): T.candle()
def chair():
    [box((.04, .04, .45 if y < 0 else .95), (x, y, 0), "walnut", bevel=.006) for x in (-.18, .18) for y in (-.18, .18)]; box((.44, .44, .04), (0, 0, .43), "walnut", bevel=.01); [box((.34, .02, .07), (0, .18, z), "walnut", bevel=.005) for z in (.6, .74, .87)]
with group("B_chair", (-.9, .72, 0), 0) as ch: chair()
dup(ch, (-1.92, -.25, 0), 90); dup(ch, (.1, -.35, 0), -95)
# window seat
with group("B_windowseat", (-1.55, 2.38, 0)): box((1.9, .55, .42), (0, 0, 0), "painted_blue", bevel=.012); box((1.88, .53, .1), (0, 0, .42), "c_8a3a2e_95_0", bevel=.035, seg=4); [box((.4, .015, .28), (x, -.28, .07), "painted_blue", bevel=.01) for x in (-.65, -.2, .25, .7)]
with group("P_birdbook", (-1.1, 2.3, .522), 14): box((.2, .27, .035), (0, 0, 0), "c_2f5a3a_70_0", bevel=.004); box((.19, .262, .026), (.006, 0, .0045), "paper", bevel=0); text("BIRDS", .05, (0, .05, .036), "gold", "Limelight-Regular", .001, rot=(0, 0, 0)); text("OF THE COAST", .02, (0, .0, .036), "gold", "QuillSans", .001, rot=(0, 0, 0))
def binoculars():
    for s in (-1, 1): lathe([(.02, .075), (.024, .07), (.024, .045), (.019, .04), (.022, .0), (.031, -.03), (.033, -.07), (.03, -.072)], (s * .036, 0, 0), "bakelite", 28, rot=(-90, 0, 0)); lathe([(.031, -.066), (.0345, -.066), (.0345, -.06), (.031, -.06)], (s * .036, 0, 0), "brass", 28, rot=(-90, 0, 0))
    box((.05, .05, .012), (0, 0, -.006), "bakelite", bevel=.004); cyl(.011, .03, (0, .01, 0), "brass", rot=(-90, 0, 0), seg=18)
with group("P_binoculars", (-1.75, 2.28, .556), -25): binoculars(); tube([(-.06, .05, -.02), (-.13, .0, -.03), (-.1, -.12, -.03), (.02, -.15, -.03), (.12, -.08, -.03), (.06, .05, -.02)], .004, "c_3a2114_60_0", 6)
with group("N_cushion", (-2.25, 2.45, .52), 10): box((.38, .14, .34), (0, 0, 0), "c_c49a20_90_0", bevel=.06, seg=4, rot=(-14, 0, 0))
# west wall: chart, sideboard, bookcase, settle
with group("P_chart", (-W + .03, -.75, 1.62), 90): P.picture(1.0, .72, "d_chart", "walnut", .04)
with group("B_sideboard", (-3.32, -.75, 0), 90): box((1.25, .46, .86), (0, 0, 0), "walnut", bevel=.012); box((1.32, .5, .035), (0, 0, .86), "walnut", bevel=.01); [box((.55, .02, .62), (s * .31, -.23, .12), "walnut", swap=True, bevel=.012) for s in (-1, 1)]; [sphere(.015, (s * .07, -.25, .46), "brass", seg=12) for s in (-1, 1)]
with group("N_lampside", (-3.3, -1.2, .895)): I.lantern()
with group("N_teapot", (-3.28, -.5, .895), 60): lathe([(0, 0), (.05, 0), (.085, .05), (.075, .1), (.035, .125), (.014, .13), (.014, .145), (0, .15)], (0, 0, 0), "c_3a5a7a_25_0", 28); tube([(.07, 0, .05), (.12, 0, .07), (.14, 0, .115)], .012, "c_3a5a7a_25_0"); tube([(-.07, 0, .09), (-.13, 0, .09), (-.12, 0, .03), (-.075, 0, .035)], .008, "c_3a5a7a_25_0")
with group("N_cups", (-3.25, -.2, .895)):
    for i in range(3):
        with group("c", (.03 * (i % 2), -.02 + .1 * i - .1, 0), i * 50): P.mug(("c_5a7a8a_30_0", "c_e6dcc6_30_0", "c_a86a4a_30_0")[i])
with group("B_bookcase", (-3.42, 1.0, 0), 90): P.bookcase(1.1, 1.95, .3, 5)
with group("B_settle", (-3.0, -2.2, 0)): box((1.1, .7, .3), (0, 0, .06), "walnut", bevel=.01); box((1.06, .66, .14), (0, 0, .34), "leather_green", bevel=.05, seg=4); box((.08, .72, .85), (-.55, 0, 0), "walnut", bevel=.012)
with group("N_blanket", (-2.85, -2.2, .48)): grid(lambda u, v: (-.32 + .75 * u, -.38 + .76 * v, .03 + .025 * sin(u * 9 + v * 4) - .32 * max(0, .1 - v) / .1), 24, 24, "c_7a3a3a_95_0", angle=180)
with group("N_pillow", (-3.32, -2.2, .54)): sphere(.2, (0, 0, .03), "linen", (.7, 1.3, .4), 24)
# log store door, low and planked
with group("P_logdoor", (W - .03, -1.6, 0), -90): [box((.158, .04, 1.45), (-.32 + .16 * i, 0, 0), "crate", bevel=.006, swap=True) for i in range(5)]; [box((.78, .03, .1), (0, -.03, z), "crate") for z in (.2, 1.15)]; tube([(.27, -.05, .7), (.27, -.09, .72), (.27, -.09, .8), (.27, -.05, .82)], .008, "iron"); text("LOGS", .09, (0, -.05, 1.33), "c_15100a_60_0", "SpecialElite-Regular", .002)
with group("N_logdoorframe", (W - .02, -1.6, 0), -90): [box((.08, .08, 1.53), (s * .45, 0, 0), "walnut", bevel=.01) for s in (-1, 1)]; box((.98, .08, .09), (0, 0, 1.47), "walnut", bevel=.01)
# bunting
flags = ("c_a8322a_90_0", "c_d8c078_90_0", "c_2a4a7a_90_0", "c_e8e0cc_90_0")
with group("N_bunting"):
    for (x0, y0), (x1, y1) in (((-3.4, 2.4), (.4, -2.5)), ((.4, -2.5), (3.0, 2.5))):
        z = lambda t: 2.36 - .5 * t * (1 - t)
        tube([(x0 + (x1 - x0) * k / 16, y0 + (y1 - y0) * k / 16, z(k / 16)) for k in range(17)], .004, "rope", 5)
        L = math.hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
        for k in range(1, 18): t = k / 18; extrude([(-.07, 0), (.07, 0), (0, -.17)], .003, (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z(t)), flags[k % 4], rot=(0, 0, a))
T.ceiling_lamps([.9], .5, 2.42); T.ceiling_lamps([-2.2], .7, 2.6)
with group("N_poster", (0.12, D - .03, 1.55)): P.picture(.42, .58, "d_poster_marigold", "walnut", .025)
with group("N_ground"): grid(lambda u, v: (-30 + 60 * u, 2.9 + 14 * v, -.4 - 1.2 * v * v), 12, 8, "grass", angle=180)
I.sea(140, -1.1, 60, at=(0, 60))
export("cottage")
