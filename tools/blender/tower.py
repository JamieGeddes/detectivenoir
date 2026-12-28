import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
import island_shared as I
reset()
R, H = 3.3, 4.3
rad = math.radians
at = lambda a, r, z=0: (r * cos(rad(a)), r * sin(rad(a)), z)
with group("S_floor"): cyl(R + .3, .1, (0, 0, -.1), "flagstone", seg=64)
with group("N_flags"):
    for i in range(-5, 6):
        for s in range(2):
            q = i * .62; L = math.sqrt(max(0, 3.2 ** 2 - q * q)); box((2 * L, .012, .003), (0, q, 0), "c_15161a_95_0", bevel=0) if s else None
    [box((.012, .62, .003), (x + (.31 if (j % 2) else 0), j * .62 + .31, 0), "c_15161a_95_0", bevel=0) for j in range(-5, 5) for x in [k * .75 for k in range(-4, 5)] if math.hypot(x + .3, j * .62 + .5) < 3.0]
def wall(a0, a1, z0, z1, n): grid(lambda u, v: at(a0 + (a1 - a0) * (1 - u), R, z0 + (z1 - z0) * v), n, 4, "white_wall", uvscale=(rad(a1 - a0) * R, z1 - z0), angle=60)
g = math.degrees(.47 / R)
with group("S_wall"):
    wall(-90 + g, 270 - g, 0, H, 72); wall(-90 - g, -90 + g, 2.08, H, 6)
with group("S_porch", (0, -R - .02, 0)): [box((.12, .5, 2.12), (s * .53, -.2, 0), "white_wall", bevel=0) for s in (-1, 1)]; box((1.2, .5, .1), (0, -.2, 2.08), "white_wall", bevel=0)
with group("P_exit_door_t", (.45, -R - .12, 0), 180): P.door(.9, 2.07, "painted_blue")
with group("N_doorframe", (.45, -R - .05, 0), 180): P.door_frame(.9, 2.07, "walnut", .14)
with group("S_ceiling"): cyl(R + .2, .12, (0, 0, H), "crate", seg=48)
with group("N_joists"): [box((2 * math.sqrt(R * R - y * y), .13, .2), (0, y, H - .2), "walnut", bevel=.012) for y in (-2.2, -1.1, 0, 1.1, 2.2)]
# ---------- stairs round the wall ----------
A0, A1, N = -38, 215, 26
def step(i):
    a, da, z = A0 + (A1 - A0) * i / N, (A1 - A0) / N, (i + 1) * H / N
    pts = [at(a, 2.3), at(a, R + .02), at(a + da * 1.12, R + .02), at(a + da * 1.12, 2.3)]
    loft([[(x, y, z - .07) for x, y, _ in pts], [(x, y, z) for x, y, _ in pts]], "crate", angle=20)
    if i < 6: loft([[(x, y, 0) for x, y, _ in pts], [(x, y, z - .07) for x, y, _ in pts]], "white_wall", angle=20)
    x, y, _ = at(a + da / 2, 2.34); tube([(x, y, z), (x, y, z + .85)], .012, "iron", 6, smooth_path=False)
rail = lambda i0, i1: tube([at(A0 + (A1 - A0) * (i + .5) / N, 2.34, (i + 1) * H / N + .86) for i in range(i0, i1)], .024, "brass", 10)
with group("P_stairs"): [step(i) for i in range(6)]; rail(0, 7)
with group("N_stairs2"): [step(i) for i in range(6, N)]; rail(6, N)
with group("C_stairs"):
    for i in range(0, 13): a = A0 + (A1 - A0) * (i + .5) / N; x, y, _ = at(a, 2.82); box((1.04, .56, 2.2), (x, y, 0), "iron", rot=(0, 0, a), bevel=0)
# ---------- generator and fuel ----------
with group("B_generator", (-2.25, -.35, 0), 90):
    box((1.35, .7, .16), (0, 0, 0), "flagstone", bevel=.02)
with group("P_generator", (-2.25, -.35, .16), 90):
    box((.62, .5, .55), (-.3, 0, .06), "painted_green", bevel=.04); [box((.56, .52, .018), (-.3, 0, .14 + k * .06), "painted_green", bevel=.004) for k in range(7)]; box((1.2, .55, .06), (0, 0, 0), "iron", bevel=.01)
    cyl(.24, .5, (.1, 0, .34), "painted_green", rot=(0, 90, 0), seg=36, bevel=.02); [cyl(.245, .02, (x, 0, .34), "brass", rot=(0, 90, 0), seg=36) for x in (.16, .52)]; lathe([(.05, -.03), (.28, -.03), (.3, 0), (.28, .03), (.05, .03)], (-.68, 0, .34), "iron", 40, rot=(0, 90, 0))
    lathe([(0, 0), (.05, 0), (.05, .12), (.07, .14), (.07, .2), (0, .22)], (-.3, 0, .61), "brass", 20); tube([(-.45, .1, .6), (-.45, .1, .95), (-.45, .3, 1.15), (-.45, .3, 2.2)], .035, "rust", 12); [cyl(.045, .01, (x, -.27, .5), "c_efe6cf_40_0", rot=(90, 0, 0), seg=20) for x in (-.4, -.22)]; [lathe([(.044, 0), (.052, .004), (.046, .012)], (x, -.268, .5), "brass", 22, rot=(90, 0, 0)) for x in (-.4, -.22)]
with group("B_tankstand", at(150, 2.55), 60): [box((.06, .06, .85), (x, y, 0), "crate", bevel=.006) for x in (-.27, .27) for y in (-.2, .2)]; box((.7, .52, .05), (0, 0, .85), "crate", bevel=.006)
with group("P_tap", at(150, 2.55), 60):
    cyl(.23, .6, (-.3, 0, 1.14), "c_7a2018_40_10", rot=(0, 90, 0), seg=36, bevel=.02); [lathe([(.232, -.012), (.24, 0), (.232, .012)], (x, 0, 1.14), "brass", 36, rot=(0, 90, 0)) for x in (-.2, .2)]; cyl(.04, .05, (0, 0, 1.36), "brass", seg=18)
    tube([(0, -.05, .93), (0, -.08, .84), (0, -.2, .82)], .02, "brass", 10); cyl(.022, .06, (0, -.2, .77), "brass", seg=14); box((.12, .02, .02), (0, -.2, .86), "c_8c1414_40_0", bevel=.005); text("PARAFFIN", .07, (0, -.235, 1.14), "c_e8dcc0_60_0", "QuillSans", .004)
with group("N_drain", at(150, 2.05)): lathe([(0, .004), (.13, .004), (.14, .002)], (0, 0, 0), "iron", 28); [box((.2, .012, .004), (0, -.06 + .03 * k, .004), "c_050505_90_0", bevel=0) for k in range(5)]; sphere(.3, (.1, .12, 0), "glass_dark", (1.2, .8, .008), 28)
with group("B_drum", at(212, 2.7)): lathe([(0, 0), (.29, 0), (.3, .02), (.29, .28), (.305, .3), (.29, .32), (.29, .56), (.305, .58), (.29, .6), (.29, .86), (.3, .88), (.27, .88), (.27, .86), (0, .86)], (0, 0, 0), "painted_blue", 36); cyl(.035, .03, (.12, .1, .86), "brass", seg=16)
def can(h, m):
    box((.2, .14, h), (0, 0, 0), m, bevel=.02); cyl(.022, .05, (.055, 0, h), "brass", seg=14); tube([(-.08, 0, h), (-.07, 0, h + .06), (.0, 0, h + .06), (.01, 0, h)], .008, m)
with group("N_can5", at(228, 2.45), 30): can(.34, "lamp_red")
with group("N_can3", at(236, 2.2), 50): can(.22, "lamp_red")
# ---------- where the bell hung ----------
with group("P_hook", (-.55, 1.35, 0)):
    tube([(0, 0, 2.75), (0, 0, 2.42), (.045, 0, 2.36), (.04, 0, 2.28), (-.02, 0, 2.27), (-.05, 0, 2.33)], .013, "gold", 12); lathe([(0, 0), (.07, 0), (.08, .02), (.03, .05), (0, .05)], (0, 0, 2.72), "gold", 24)
with group("N_hookchain", (-.55, 1.35, 0)):
    for i in range(24): tube([((.018 * cos(tau * k / 10)) if i % 2 else 0, 0 if i % 2 else .018 * cos(tau * k / 10), 2.79 + i * .055 + .034 * sin(tau * k / 10)) for k in range(10)], .005, "brass", 6, closed=True)
with group("N_frame", (-.55, 1.35, 0)): [lathe([(r, 0), (r + .012, 0), (r + .012, .004), (r, .004)], (0, 0, .001), "brass", 48) for r in (.42, .47)]
with group("N_toolbox", (-.5, 1.3, 0), 24): box((.62, .34, .3), (0, 0, 0), "lamp_red", bevel=.012); box((.64, .36, .03), (0, 0, .3), "lamp_red", bevel=.008); [sphere(rnd.uniform(.012, .035), (rnd.uniform(-.2, .2), rnd.uniform(-.1, .1), .331), "sand", (1.6, 1.2, .2), 10) for _ in range(26)]; [box((.05, .02, .06), (x, -.18, .25), "brass", bevel=.004) for x in (-.2, .2)]
with group("C_toolbox", (-.5, 1.3, 0), 24): box((.64, .36, .5), (0, 0, 0), "iron", bevel=0)
with group("P_plaque", (*at(118, R - .04)[:2], 1.5), 28): box((.5, .02, .26), (0, 0, -.13), "brass", bevel=.006); text("MARIGOLD", .075, (0, -.012, .05), "c_1a1208_50_0", "Limelight-Regular", .002); text("1848", .06, (0, -.012, -.05), "c_1a1208_50_0", "Limelight-Regular", .002)
# ---------- barrel and hatch ----------
B = (.95, .75)
with group("P_barrel", (*B, 0)):
    I.barrel(.36, .9)
    with group("c", (0, 0, .87)): I.coil(.22, 4, .02)
with group("N_barrel_moved", (.95, 1.85, 0)):
    I.barrel(.36, .9)
    with group("c", (0, 0, .87)): I.coil(.22, 4, .02)
with group("P_hatch", (*B, 0)):
    box((.8, .8, .012), (0, 0, 0), "c_020203_95_0", bevel=0); [box((.9, .07, .03), (0, s * .42, 0), "iron", bevel=.004) for s in (-1, 1)]; [box((.07, .9, .03), (s * .42, 0, 0), "iron", bevel=.004) for s in (-1, 1)]
    [box((.05, .05, .5), (s * .18, -.3, 0), "crate", rot=(-8, 0, 0)) for s in (-1, 1)]; cyl(.018, .36, (-.18, -.28, .22), "crate", rot=(0, 90, 0), seg=10); cyl(.018, .36, (-.18, -.24, .42), "crate", rot=(0, 90, 0), seg=10)
    box((.8, .06, .8), (0, .46, .02), "flagstone", rot=(-14, 0, 0), bevel=.012); tube([(.06 * cos(a), .38, .55 + .06 * sin(a)) for a in [tau * i / 16 for i in range(16)]], .01, "iron", 8, closed=True)
# ---------- odds and ends ----------
with group("B_crate", (1.05, -2.45, 0), 24): P.crate(.55)
with group("N_lantern", (.92, -2.6, .575)): I.lantern()
with group("P_cat", (1.18, -2.38, .575), 20): P.cat()
with group("P_poster", (*at(-121, R - .05)[:2], 1.55), 149): P.picture(.5, .72, "d_poster_marigold", "walnut", .025)
with group("N_window", at(163, R - .02), 73): box((.62, .12, .95), (0, .02, 2.95), "walnut", bevel=.012); box((.5, .02, .82), (0, -.05, 3.01), "em_moonwin", bevel=0); [box(s, p, "walnut", bevel=.004) for s, p in (((.03, .05, .82), (0, -.06, 3.01)), ((.5, .05, .03), (0, -.06, 3.4)))]
with group("N_shelf", at(196, R - .14), 106): box((.9, .24, .03), (0, 0, 1.75), "crate", bevel=.005); [cyl(.045, .13 + .03 * (i % 2), (-.36 + i * .12, 0, 1.78), ("brass", "painted_green", "c_7a5a2a_50_0")[i % 3], seg=16) for i in range(7)]
with group("N_ropes", (*at(-68, R - .06)[:2], 1.55), 202): tube([(0, 0, .25), (0, -.07, .27)], .012, "iron"); [tube([(.12 * cos(a) + .01 * k, -.05 - .012 * k, .1 + .2 * sin(a)) for a in [tau * i / 20 for i in range(20)]], .012, "rope", 8, closed=True) for k in range(4)]
T.ceiling_lamps([0], -.3, H - .22)
with group("N_pw_wall", (*at(130, R - .08)[:2], 2.4)): sphere(.06, (0, 0, 0), "em_bulb", seg=16)
export("tower")
