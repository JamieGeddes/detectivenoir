import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
import island_shared as I
reset()
R, N = 3.3, 12
rad = math.radians
at = lambda a, r, z=0: (r * cos(rad(a)), r * sin(rad(a)), z)
ring = lambda r, z, n=N, o=.5: [(r * cos(tau * (i + o) / n), r * sin(tau * (i + o) / n), z) for i in range(n)]
with group("S_floor"): cyl(R + .15, .1, (0, 0, -.1), "floorboards", seg=48)
with group("S_wall"):
    loft([ring(R + .1, 0), ring(R + .1, .85)], "white_wall", caps=False, angle=20); loft([ring(R, .85), ring(R, 0)], "white_wall", caps=False, angle=20); loft([ring(R - .06, .85), ring(R - .06, .9), ring(R + .16, .9), ring(R + .16, .85)], "lamp_red", caps=False, angle=20)
with group("C_glass"): loft([ring(R, .85), ring(R, 2.8)], "iron", caps=False)
with group("N_glass"): loft([ring(R + .04, .9), ring(R + .04, 2.7)], "glass", caps=False, angle=20)
with group("N_bars"):
    for i in range(N):
        a, b = ring(R + .04, 0)[i], ring(R + .04, 0)[(i + 1) % N]
        tube([(a[0], a[1], .85), (a[0], a[1], 2.75)], .035, "lamp_red", 8, smooth_path=False); [tube([(a[0], a[1], z), (b[0], b[1], z)], .018, "lamp_red", 8, smooth_path=False) for z in (1.5, 2.1)]
with group("S_roof"):
    loft([ring(R + .3, 2.7), ring(R + .3, 2.8), ring(R * .8, 3.45), ring(R * .4, 3.85), ring(.2, 4.0)], "lamp_red", angle=25); loft([ring(.2, 3.9), ring(R * .4, 3.75), ring(R * .8, 3.36), ring(R + .05, 2.74)], "white_wall", angle=25)
with group("N_ribs"): [tube([(ring(R, 0)[i][0], ring(R, 0)[i][1], 2.74), (ring(R * .8, 0)[i][0], ring(R * .8, 0)[i][1], 3.34), (ring(R * .4, 0)[i][0], ring(R * .4, 0)[i][1], 3.73), (0, 0, 3.88)], .025, "lamp_red", 8, smooth_path=False) for i in range(N)]
# ---------- the great lens ----------
with group("B_pedestal"):
    lathe([(0, 0), (.95, 0), (.97, .04), (.8, .1), (.74, .16), (.74, .42), (.86, .5), (.9, .56), (0, .56)], (0, 0, 0), "painted_green", 48); [lathe([(r, -.012), (r + .014, 0), (r, .012)], (0, 0, z), "brass", 48) for r, z in ((.745, .2), (.745, .38), (.9, .53))]
with group("P_lens", (0, 0, 1.75)):
    M = 8
    prof = lambda r, z, h, k: [(r - .03, z - h / 2), (r + .012 * k, z - h / 2), (r + .05, z), (r + .012 * (2 - k), z + h / 2), (r - .03, z + h / 2)]
    for j in range(-9, 10):
        z = j * .112; r = .78 * math.sqrt(max(.1, 1 - (z / 1.28) ** 2))
        lathe(prof(r, z, .094, 1 + (1 if j > 0 else -1 if j < 0 else 0) * .8), (0, 0, 0), "crystal_glass", 48, angle=24)
    for i in range(M):
        a = tau * i / M; tube([(.86 * math.sqrt(max(.1, 1 - (z / 1.34) ** 2)) * cos(a), .86 * math.sqrt(max(.1, 1 - (z / 1.34) ** 2)) * sin(a), z) for z in [-1.09 + 2.18 * k / 14 for k in range(15)]], .016, "brass", 8)
    for z, r in ((-1.1, .5), (1.1, .5)): lathe([(r - .08, z - .03), (r + .06, z - .03), (r + .06, z + .03), (r - .08, z + .03), (r - .08, z - .03)], (0, 0, 0), "brass", 48)
    for s in (0, 180):   # the two bull's eyes
        for k, q in enumerate((.09, .15, .21, .27, .33)): lathe([(q - .024, 0), (q + .022, 0), (q + .012, .035), (q - .016, .05), (q - .024, 0)], at(s - 90, .84), "crystal_glass", 40, rot=(90, 0, s), angle=24)
        sphere(.062, at(s - 90, .86), "crystal_glass", (1, .45, 1), 24); lathe([(.355, 0), (.385, 0), (.385, .06), (.355, .06), (.355, 0)], at(s - 90, .83), "brass", 48, rot=(90, 0, s))
with group("N_lampstand"): cyl(.05, .95, (0, 0, .56), "brass", seg=18); cyl(.1, .06, (0, 0, 1.5), "brass", seg=20)
with group("N_lampbulb"): sphere(.13, (0, 0, 1.72), "glass_frosted", (1, 1, 1.2), 24)
with group("N_lampglow"): sphere(.2, (0, 0, 1.74), "em_beam", (1, 1, 1.3), 24)
# ---------- radio desk ----------
with group("B_desk", (.25, 2.78, 0)): box((1.5, .55, .04), (0, 0, .74), "walnut", bevel=.01); [box((.05, .05, .74), (x, y, 0), "walnut", bevel=.005) for x in (-.7, .7) for y in (-.2, .2)]; box((1.4, .02, .12), (0, -.24, .62), "walnut", bevel=.004)
with group("P_radio", (-.12, 2.86, .78)):
    box((.62, .3, .36), (0, 0, 0), "painted_green", bevel=.015); box((.58, .01, .32), (0, -.15, .02), "c_20262a_50_30", bevel=.004); [cyl(.06, .012, (x, -.155, .25), "c_efe6cf_40_0", rot=(90, 0, 0), seg=28) for x in (-.18, .0)]; [box((.004, .004, .045), (x, -.169, .25), "c_a02018_50_0", bevel=0, rot=(0, r, 0)) for x, r in ((-.18, -40), (0, 25))]
    [cyl(.024, .025, (x, -.155, .1), "bakelite", rot=(90, 0, 0), seg=18, bevel=.004) for x in (-.22, -.12, -.02, .08)]; sphere(.012, (.12, -.158, .25), "em_red", seg=10); [box((.1, .012, .008), (.2, -.155, .06 + k * .022), "chrome", bevel=0) for k in range(9)]
    tube([(.33, -.08, .1), (.4, -.12, .02), (.42, -.18, .02)], .006, "bakelite", 8); lathe([(0, 0), (.035, 0), (.035, .012), (.012, .02), (.012, .14), (0, .14)], (.42, -.2, 0), "bakelite", 20); sphere(.035, (.42, -.2, .17), "chrome", (1, .7, 1.2), 18)
with group("P_radiolog", (.52, 2.66, .782), -6): box((.25, .34, .012), (0, 0, 0), "c_24485a_70_0", bevel=.003); card(.22, .3, (0, 0, .0135), "d_radiolog")
with group("N_lampdesk", (.88, 2.88, .78)): I.lantern()
with group("P_boardletter", (-1.02, 2.9, 1.5), 20): box((.34, .02, .46), (0, .01, -.23), "crate", bevel=.004); card(.25, .34, (0, -.006, 0), "d_boardletter", rot=(90, 0, 0)); sphere(.009, (0, -.01, .155), "c_c03028_40_0", seg=10); [box((.03, .03, .75), (s * .13, .02, -.98), "walnut", bevel=.004) for s in (-1, 1)]
with group("B_stool", (.2, 2.15, 0)): cyl(.17, .05, (0, 0, .44), "walnut", seg=24, bevel=.012); [tube([(.11 * cos(a), .11 * sin(a), .44), (.17 * cos(a), .17 * sin(a), 0)], .015, "walnut", smooth_path=False) for a in (.8, 2.4, 3.9, 5.5)]
# ---------- hatch, telescope, stove ----------
with group("P_down", (0, -2.72, 0)): box((.95, .8, .012), (0, 0, 0), "c_050608_95_0", bevel=0); [box((.8, .22, .04), (0, .26 - .24 * k, .012 - .0 * k), "crate", bevel=.005, rot=(0, 0, 0)) for k in range(1)]; [box((.07, .84, .05), (s * .47, 0, 0), "walnut", bevel=.006) for s in (-1, 1)]; box((1.0, .07, .05), (0, -.4, 0), "walnut", bevel=.006)
with group("N_downrail", (0, -2.72, 0)): [tube([(s * .52, .36, 0), (s * .52, .36, .95), (s * .52, -.36, .95), (s * .52, -.36, 0)], .02, "brass", 10, smooth_path=False) for s in (-1, 1)]
with group("C_down", (0, -2.26, 0)): box((1.0, .06, .4), (0, 0, 0), "iron", bevel=0)
with group("C_downfence", (0, -2.72, 0)): [box((.06, .8, 1.0), (s * .53, 0, 0), "iron", bevel=0) for s in (-1, 1)]
with group("P_telescope", at(200, 2.55), 110):
    lathe([(0, .0), (.03, 0), (.03, .22), (.036, .22), (.036, .55), (.042, .56), (.042, .8), (.036, .82), (0, .82)][::1], (0, .32, 1.28), "brass", 28, rot=(82, 0, 0)); [tube([(0, 0, 1.24), (.34 * cos(a), .34 * sin(a), 0)], .018, "walnut", 8, smooth_path=False) for a in (.6, 2.7, 4.75)]; cyl(.045, .06, (0, 0, 1.22), "brass", seg=18)
with group("C_telescope", at(200, 2.55)): cyl(.3, 1.2, (0, 0, 0), "iron", seg=12)
with group("B_heater", at(148, 2.72), 58): box((.6, .34, .5), (0, 0, 0), "painted_green", bevel=.02); [box((.46, .01, .022), (0, -.172, .12 + k * .06), "em_shop", bevel=0) for k in range(5)]; box((.64, .38, .03), (0, 0, .5), "iron", bevel=.008)
with group("P_cat", at(148, 2.68, .53), 60): P.cat()
with group("N_oilcan", at(40, 2.85)): lathe([(0, 0), (.09, 0), (.095, .02), (.07, .1), (.02, .14), (.012, .26), (0, .26)], (0, 0, 0), "copper", 24); tube([(-.08, 0, .06), (-.14, 0, .09), (-.05, 0, .14)], .006, "copper")
with group("N_mop", at(62, 3.0)): tube([(0, 0, .1), (.12, .12, 1.45)], .013, "crate", smooth_path=False); [tube([(0, 0, .14), (.09 * cos(a), .09 * sin(a), .02)], .012, "linen", 6) for a in [tau * k / 12 for k in range(12)]]
T.ceiling_lamps([], 0)
for a in (225, -29):
    with group("N_pw_wall", at(a, R * .8, 3.12)): sphere(.07, (0, 0, 0), "em_bulb", seg=16)
# outside: gallery rail, sea and far rocks
with group("N_gallery"):
    lathe([(R + .15, -.12), (R + 1.0, -.12), (R + 1.0, 0), (R + .15, 0)], (0, 0, 0), "iron", 48); [tube([ring(R + .95, z, 48)[i] for i in range(48)], .016, "white_paint", 8, closed=True) for z in (.5, .95)]; [tube([(*p[:2], -.1), (*p[:2], .95)], .014, "white_paint", 6, smooth_path=False) for p in ring(R + .95, 0, 24)]
I.sea(260, -17, 90)
with group("N_farrocks"):
    for i in range(16):
        a, d = rnd.uniform(0, tau), rnd.uniform(14, 40)
        with group("r", (d * cos(a), d * sin(a), -17.3)): I.boulder(rnd.uniform(1, 3.4), i)
with group("N_glass_moon", (-34, -80, 40)): sphere(4, (0, 0, 0), "em_moon", seg=32)
export("lamproom")
