import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
import island_shared as I
reset()
rad = math.radians
def edge(x): return 1.7 + .35 * sin(x * .7) + .25 * sin(x * 1.9 + 1) + 5 * max(0, (-x - 13) / 4) ** 2 + 5 * max(0, (x - 16.5) / 4) ** 2
def ground(x, y):
    t = max(0, min(1, (edge(x) - y) / 2.4)); t = t * t * (3 - 2 * t); back = max(0, y - 11.5)
    return -2.6 * t + (.035 * sin(x * 1.7 + y) * sin(y * 1.3 + 1) + .02 * sin(x * 4.1) * sin(y * 3.7)) * (1 - t) + .35 * back - .03 * back * back
with group("S_ground"): grid(lambda u, v: (-20 + 44 * u, -2 + 22 * v, ground(-20 + 44 * u, -2 + 22 * v)), 150, 80, "grass", uvscale=(44, 22), angle=180)
I.sea(170, -.75, 150, at=(2, -10))
with group("C_bounds"):
    box((17, .3, 2), (-5.8, 2.1, -.3), "iron", bevel=0); box((14, .3, 2), (12.2, 2.1, -.3), "iron", bevel=0); box((.3, 10, 2), (-13.6, 6, -.3), "iron", bevel=0); box((.3, 10, 2), (17.8, 6, -.3), "iron", bevel=0); box((34, .3, 2), (2, 9.6, -.3), "iron", bevel=0)
    [box((.12, 11.6, 1.3), (x, -4.0, 0), "iron", bevel=0) for x in (2.75, 5.25)]; box((2.6, .12, 1.3), (4, -9.75, 0), "iron", bevel=0)
# rocks where land meets sea
B = []
for i in range(7):
    with group("N_boulder", (0, 0, -40)) as g: I.boulder(1, i * 1.7)
    B.append(g)
for i in range(120):
    x = rnd.uniform(-19, 22)
    if 1.9 < x < 6.1 or -9.9 < x < -8.1: continue
    y = edge(x) - rnd.uniform(.2, 2.6); k = rnd.uniform(.25, .85); dup(B[i % 7], (x, y, ground(x, y) + .1 * k), rnd.uniform(0, 360), (k * rnd.uniform(.8, 1.5), k, k * rnd.uniform(.7, 1.1)))
for i in range(26):
    a = rnd.uniform(0, tau); d = rnd.uniform(22, 50); k = rnd.uniform(1, 3); dup(B[i % 7], (2 + d * cos(a), -8 + d * sin(a) * .8, -1), rnd.uniform(0, 360), (k * 1.4, k, k))
for i in range(40): x = rnd.uniform(-18, 22); y = rnd.uniform(11.5, 17); k = rnd.uniform(.3, 1.3); dup(B[i % 7], (x, y, ground(x, y)), rnd.uniform(0, 360), k)
def tufts():
    bm = bmesh.new()
    for i in range(2600):
        x, y = rnd.uniform(-14.5, 18.5), rnd.uniform(1.9, 10.5)
        if y < edge(x) + .15 or abs(y - 3.65 - .25 * sin(x * .5)) < .85 or (-9 < x < -1 and 4.5 < y < 10) or (x - 13) ** 2 + (y - 8.5) ** 2 < 14.5 or 1.4 < x < 5.2 and y < 3: continue
        z, h = ground(x, y), rnd.uniform(.05, .17)
        for k in range(6):
            a, w = rnd.uniform(0, tau), rnd.uniform(.006, .012); c, s = cos(a), sin(a); o = rnd.uniform(0, .05); q = rnd.uniform(.02, .09)
            v = [bm.verts.new(p) for p in ((x + o * c - w * s, y + o * s + w * c, z - .01), (x + o * c + w * s, y + o * s - w * c, z - .01), (x + (o + q) * c, y + (o + q) * s, z + h * rnd.uniform(.6, 1)))]; bm.faces.new(v); bm.faces.new([bm.verts.new(p.co) for p in reversed(v)])
    return nb._finish(nb._mesh(bm), "tufts", "c_34462a_95_0", angle=180)
import nb
with group("N_glass_tufts"): tufts()
# ---------- path ----------
with group("N_path"):
    def slab(x, y): k = rnd.uniform(.3, .42); loft([[(x + k * q * cos(a) * (1 + .12 * sin(a * 3 + x)), y + k * .8 * q * sin(a) * (1 + .12 * cos(a * 2 + y)), ground(x, y) + z) for a in [tau * i / 9 for i in range(9)]] for q, z in ((1, -.02), (1, .03), (.92, .042))], "flagstone", angle=30)
    for i in range(48): t = i / 47; x = -12 + 26.5 * t; [slab(x + rnd.uniform(-.08, .08), 3.35 + .25 * sin(x * .5) + q * .62 + rnd.uniform(-.06, .06)) for q in (0, 1)]
    [slab(4 + q * .7, 2.7 - .1 * abs(q)) for q in (-1, 0, 1)]
# ---------- cottage ----------
with group("S_cottage", (-5, 7.3, 0)):
    box((7.4, 5.2, 2.75), (0, 0, -.2), "white_wall", bevel=0); extrude([(-2.95, 0), (2.95, 0), (0, 2.1)], 7.9, (-3.95, 0, 2.5), "slate", rot=(0, 0, -90)); [box((.7, .7, 1.8), (s * 3.2, 0, 3.6), "brick_red", bevel=0) for s in (-1, 1)]
with group("N_cottagetrim", (-5, 7.3, 0)):
    [box((.8, .8, .1), (s * 3.2, 0, 5.4), "limestone", bevel=.02) for s in (-1, 1)]; [lathe([(.12, 0), (.14, .05), (.11, .3), (.13, .34)], (s * 3.2 + q, 0, 5.5), "c_7a3b22_80_0", 18) for s in (-1, 1) for q in (-.17, .17)]
    for k in range(9): f = k / 9; box((7.95, .04, .04), (0, -2.95 * (1 - f) - .02, 2.5 + 2.1 * f), "slate", bevel=.008, rot=(35, 0, 0))
    box((7.9, .1, .1), (0, -2.98, 2.42), "white_paint", bevel=.01)
for x in (-7.3, -4.6):
    with group("N_litwin", (x, 4.68, 1.0)): box((1.0, .02, .95), (0, 0, 0), "em_window", bevel=0)
    with group("N_winframe", (x, 4.66, .95)): [box((.07, .06, 1.05), (s * .52, 0, 0), "painted_blue", bevel=.008) for s in (-1, 1)]; [box((1.12, .06, .06), (0, 0, z), "painted_blue", bevel=.008) for z in (-.03, 1.0)]; box((.04, .04, .95), (0, 0, .05), "painted_blue"); box((1.0, .04, .04), (0, 0, .52), "painted_blue"); box((1.2, .3, .22), (0, -.12, -.3), "crate", bevel=.01); [sphere(.045, (-.5 + .1 * k, -.14, -.03 + .02 * (k % 3)), ("c_b0402a_80_0", "c_d8c078_80_0", "leaf")[k % 3], seg=8) for k in range(11)]
with group("P_cottage_door", (-3.4, 4.66, 0)): P.door(.9, 2.05, "painted_blue", "glass_frosted_warm")
with group("N_cottageframe", (-3.4, 4.7, 0)): P.door_frame(.9, 2.05, "white_paint", .14); box((1.2, .55, .08), (.45, -.3, -.05), "flagstone", bevel=.01)
with group("N_doorlamp", (-2.05, 4.6, 2.05)): tube([(0, .1, .3), (0, -.25, .42), (0, -.3, .3)], .014, "iron")
with group("N_doorlantern", (-2.05, 4.3, 2.0)): I.lantern()
# ---------- lighthouse ----------
TX, TY = 13, 8.5
with group("S_tower", (TX, TY, 0)): lathe([(3.75, -.3), (3.7, .5), (3.55, .6), (3.4, 3), (2.75, 10), (2.55, 13.3), (3.3, 13.7), (3.5, 13.75), (3.5, 13.95), (0, 13.95)], (0, 0, 0), "white_wall", 56, angle=30)
with group("N_bands", (TX, TY, 0)):
    r = lambda z: 3.4 - .65 * (z - 3) / 7 if z < 10 else 2.75 - .2 * (z - 10) / 3.3
    for z0, z1 in ((3.4, 5.9), (8.4, 10.9)): lathe([(r(z0) + .015, z0), (r((z0 + z1) / 2) + .015, (z0 + z1) / 2), (r(z1) + .015, z1)], (0, 0, 0), "lamp_red", 56, angle=80)
    for a, z in ((-100, 7), (-72, 11.6)):
        q = r(z); box((.5, .2, .9), (q * cos(rad(a)), q * sin(rad(a)), z), "c_20242a_40_0", rot=(0, 0, a + 90), bevel=.02)
with group("N_lantern_house", (TX, TY, 13.95)):
    ring = lambda q, z, n=12: [(q * cos(tau * i / n), q * sin(tau * i / n), z) for i in range(n)]
    loft([ring(2.0, 0), ring(2.0, .6)], "white_wall", caps=False, angle=20); loft([ring(2.0, .6), ring(2.0, 3)], "glass", caps=False, angle=20); [tube([(*p[:2], .6), (*p[:2], 3)], .04, "lamp_red", 6, smooth_path=False) for p in ring(2.0, 0)]
    loft([ring(2.3, 2.95), ring(2.3, 3.1), ring(1.5, 3.9), ring(.4, 4.4), ring(.12, 4.6)], "lamp_red", angle=25); sphere(.2, (0, 0, 4.75), "gold", seg=16); tube([(0, 0, 4.8), (0, 0, 6.2)], .025, "iron", smooth_path=False)
    [tube(ring(3.35, z, 40), .025, "iron", 6, closed=True) for z in (.5, .95)]; [tube([(*p[:2], 0), (*p[:2], .95)], .018, "iron", 5, smooth_path=False) for p in ring(3.35, 0, 30)]; lathe([(.3, 1), (.75, 1.5), (.75, 2.2), (.3, 2.7)], (0, 0, 0), "crystal_glass", 24)
with group("N_lensglow", (TX, TY, 15.8)): sphere(.62, (0, 0, 0), "em_beam", (1, 1, 1.4), 24)
with group("S_towerporch", (TX, 4.95, 0)): [box((.3, .7, 2.3), (s * .68, 0, -.1), "white_wall", bevel=0) for s in (-1, 1)]; box((1.7, .8, .3), (0, 0, 2.15), "slate", bevel=.02)
with group("P_tower_door", (TX - .48, 4.8, 0)): P.door(.96, 2.1, "lamp_red")
with group("N_towerback", (TX, 4.95, 0)): box((1.1, .06, 2.2), (0, .02, 0), "c_0c0c10_80_0", bevel=0)
with group("N_towerlantern", (TX, 4.42, 2.35)): I.lantern(); tube([(0, 0, .34), (0, .0, .42), (0, .25, .42)], .012, "iron")
with group("N_towerstep", (TX, 4.35, 0)): box((1.5, .7, .07), (0, 0, -.02), "flagstone", bevel=.012)
# ---------- jetty ----------
with group("S_jetty"): box((2.5, 11.8, .1), (4, -3.75, -.07), "crate", bevel=0, swap=True)
with group("N_planks"): [box((2.6, .2, .03), (4 + rnd.uniform(-.03, .03), 2.0 - i * .222, .02), "crate", bevel=.006, rot=(0, 0, rnd.uniform(-.8, .8))) for i in range(53)]
with group("N_piles"):
    for y in (1.0, -1.4, -3.8, -6.2, -8.6, -9.6):
        for x in (2.72, 5.28): cyl(.11, 4.0, (x, y, -3), "crate", seg=12, swap=True); lathe([(.112, 0), (.12, .02), (.112, .1)], (x, y, .82), "iron", 14)
    for x in (2.72, 5.28):
        for a, b in ((1.0, -1.4), (-1.4, -3.8), (-6.2, -8.6)) if x > 5 else ((1.0, -1.4), (-1.4, -3.8), (-3.8, -6.2), (-6.2, -8.6)): tube([(x, a, .92), (x, (a + b) / 2, .74), (x, b, .92)], .02, "rope", 8)
with group("N_jettylamp", (5.0, -9.3, 0)): cyl(.05, 2.3, (0, 0, 0), "iron", seg=12); tube([(0, 0, 2.3), (0, .3, 2.45), (0, .6, 2.4)], .02, "iron")
with group("N_jettylantern", (5.0, -8.7, 2.05)): I.lantern()
with group("P_bill", (3.25, -5.35, 0), 20):
    P.crate(.5); box((.19, .27, .003), (0, 0, .522), "paper", bevel=0); card(.19, .27, (0, 0, .527), "d_bill"); sphere(.05, (.07, .15, .535), "rock", (1.2, 1, .7), 12)
with group("C_bill", (3.25, -5.35, 0), 20): box((.44, .44, .42), (0, 0, 0), "iron", bevel=0)
# ---------- the ferry ----------
with group("P_boat", (6.95, -5.6, -.62), 90):
    def hull(t):   # one section, bow at +x
        x = -3.1 + 6.4 * t; w = 1.12 * (1 - max(0, (t - .55) / .45) ** 2.4) * (.86 + .14 * min(1, t * 4)); s = .72 + .5 * max(0, t - .5) ** 1.5 + .1 * max(0, .3 - t); pts = []
        for k in range(17): a = pi * k / 16; c = cos(a); pts.append((x + .25 * max(0, t - .8) * abs(c), max(.02, w) * math.copysign(abs(c) ** .55, c), s - (s + .35) * sin(a) ** .8))
        return pts
    loft([hull(i / 22) for i in range(23)], "painted_blue", closed=False, caps=False, angle=50); [tube([hull(i / 22)[k] for i in range(23)], .04, "white_paint", 10) for k in (0, 16)]
    grid(lambda u, v: (-3.0 + 6.0 * u, (2 * v - 1) * 1.05 * (1 - max(0, (u - .52) / .48) ** 2.4), .3), 20, 4, "crate"); box((.05, 2.0, .95), (-3.08, 0, -.2), "painted_blue", bevel=.01)
    box((1.5, 1.35, 1.0), (-.5, 0, .3), "white_paint", bevel=.03); box((1.5, 1.35, .62), (-.5, 0, 1.3), "glass_dark", bevel=0); [box((.07, .07, .64), (-.5 + x * .73, y * .65, 1.3), "white_paint", bevel=.008) for x in (-1, 0, 1) for y in (-1, 1)]; box((1.8, 1.6, .08), (-.5, 0, 1.94), "lamp_red", bevel=.02)
    cyl(.09, .7, (-1.0, .3, 2.0), "loco_black", seg=18); tube([(.6, 0, .3), (.6, 0, 3.0)], .035, "walnut", smooth_path=False); [tube([(.6, 0, 2.9), p], .008, "iron", 5, smooth_path=False) for p in ((3.1, 0, 1.0), (-3.0, .9, .8), (-3.0, -.9, .8))]
    [lathe([(.17, -.05), (.24, -.05), (.24, .05), (.17, .05), (.17, -.05)], (x, 1.13, .35), "rubber", 20, rot=(90, 0, 0)) for x in (-1.8, .2)]; text("SAUCY HADDOCK", .2, (1.0, 1.115, .42), "white_paint", "Limelight-Regular", .006, rot=(90, 0, 180))
    with group("lifebelt", (.27, 0, .85)): [tube([(0, .22 * cos(tau * i / 24), .22 * sin(tau * i / 24)) for i in range(24)], .045, "lamp_red", 10, closed=True)]
with group("N_boatlantern", (6.7, -4.6, 1.2)): I.lantern()
with group("N_mooring"): [tube([(5.3, y0, .7), (5.55, (y0 + y1) / 2, .3), (5.95, y1, .12)], .018, "rope", 8) for y0, y1 in ((-3.8, -4.0), (-8.6, -7.8))]
# ---------- things along the shore ----------
with group("P_tideboard", (2.15, 2.75, 0), 0):
    [box((.08, .08, 2.1), (s * .5, 0, 0), "crate", bevel=.008, swap=True) for s in (-1, 1)]; box((1.02, .04, 1.2), (0, -.03, .85), "painted_green", bevel=.01); card(.76, 1.04, (0, -.053, 1.45), "d_tidetable", rot=(90, 0, 0)); extrude([(-.7, 0), (.7, 0), (0, .24)], .3, (0, -.17, 2.08), "slate")
with group("C_tideboard", (2.15, 2.75, 0)): box((1.1, .1, 1.9), (0, .06, 0), "iron", bevel=0)
with group("N_lamppost", (3.0, 2.35, 0)): cyl(.05, 2.5, (0, 0, 0), "iron", seg=12); tube([(0, 0, 2.5), (0, -.35, 2.65), (0, -.62, 2.55)], .02, "iron")
with group("N_lamppostlantern", (3.0, 1.73, 2.18)): I.lantern()
with group("P_beachsign", (-8.0, 2.75, 0), 8): cyl(.05, 1.75, (0, 0, 0), "crate", seg=12); box((.95, .04, .24), (.1, -.06, 1.35), "white_paint", bevel=.008); text("TO THE BEACH", .1, (.06, -.085, 1.47), "c_1a2a4a_60_0", "QuillSans", .003); extrude([(0, -.12), (.15, 0), (0, .12)], .04, (.57, -.08, 1.47), "white_paint")
with group("N_beachsteps", (-9.0, 0, 0)): [box((1.5, .36, .14), (0, 1.85 - k * .33, -.1 - k * .19), "limestone", bevel=.02) for k in range(9)]; [tube([(s * .85, 2.0, .9), (s * .85, -.8, -.65)], .025, "iron", smooth_path=False) for s in (-1, 1)]; [tube([(s * .85, 2.0 - k * .93, .9 - k * .52), (s * .85, 2.0 - k * .93, -.15 - k * .52)], .025, "iron", smooth_path=False) for s in (-1, 1) for k in range(4)]
with group("P_memorial", (8.0, 5.0, 0)): box((1.1, .5, .2), (0, 0, -.03), "limestone", bevel=.02); box((.9, .26, 1.15), (0, 0, .15), "limestone", bevel=.04, taper=.93); text("MARIGOLD", .12, (0, -.127, 1.05), "c_1a1a1e_70_0", "QuillSans", .002); text("20 MARCH 1848", .068, (0, -.13, .88), "c_1a1a1e_70_0", "QuillSans", .002); text("EVERY SOUL", .06, (0, -.132, .72), "c_1a1a1e_70_0", "QuillSans", .002); text("BROUGHT ASHORE", .06, (0, -.133, .63), "c_1a1a1e_70_0", "QuillSans", .002)
with group("C_memorial", (8.0, 5.0, 0)): box((.9, .2, 1.2), (0, .02, 0), "iron", bevel=0)
with group("N_anchor", (9.3, 5.4, .0), 20):
    with group("a", (0, 0, .15)): tube([(0, 0, .1), (0, .35, 1.5)], .05, "rust", 12, smooth_path=False); tube([(-.5, .3, 1.3), (.5, .3, 1.3)], .035, "rust", 10, smooth_path=False); tube([(-.6, .1, .5), (-.35, .0, .12), (0, -.02, .02), (.35, 0, .12), (.6, .1, .5)], .05, "rust", 12); tube([(.09 * cos(a), .37, 1.6 + .09 * sin(a)) for a in [tau * i / 16 for i in range(16)]], .02, "rust", 8, closed=True)
with group("N_pot", (6.9, 3.0, 0)) as pot:
    [tube([(x, .24 * -cos(pi * k / 8), .03 + .36 * sin(pi * k / 8)) for k in range(9)], .014, "crate", 6) for x in (-.33, -.11, .11, .33)]; [tube([(-.33, .24 * -cos(pi * k / 10), .03 + .36 * sin(pi * k / 10)), (.33, .24 * -cos(pi * k / 10), .03 + .36 * sin(pi * k / 10))], .007, "rope", 5, smooth_path=False) for k in range(11)]; box((.72, .5, .03), (0, 0, 0), "crate", bevel=.005)
dup(pot, (7.65, 2.95, 0), 12); dup(pot, (7.2, 2.98, .38), -8)
with group("P_cat", (6.3, 3.05, .02), 150): P.cat()
# hidden among the rocks behind the cottage
gx, gy = -12.35, 3.95; gz = ground(gx, gy)
with group("P_gramophone", (gx, gy, gz + .34), 15):
    box((.4, .4, .2), (0, 0, 0), "mahogany", bevel=.012); lathe([(0, 0), (.16, 0), (.165, .008), (.16, .014), (0, .014)], (0, 0, .2), "bakelite", 40); lathe([(0, 0), (.045, 0), (0, .001)], (0, 0, .2145), "c_a03028_60_0", 24); tube([(.2, .0, .1), (.27, 0, .1), (.27, 0, .02), (.32, 0, .02)], .009, "steel", 8, smooth_path=False)
    lathe([(.02, 0), (.03, .12), (.06, .28), (.14, .42), (.27, .5), (.285, .5)], (0, .16, .3), "brass", 40, rot=(62, 0, 0), angle=180); tube([(0, .16, .3), (0, .19, .24), (.06, .1, .235)], .014, "brass", 10)
for dx, dy, k, i in ((-.75, .1, .55, 0), (.62, .35, .42, 2), (.05, .75, .6, 4), (-.35, -.55, .34, 5), (.1, 0, .38, 6)): dup(B[i], (gx + dx, gy + dy, gz + (.0 if i == 6 else .1)), i * 60, (k * 1.2, k, k * (.9 if i != 6 else .8)))
with group("C_gramrocks", (gx, gy + .25, gz)): box((1.7, 1.2, .3), (0, 0, 0), "iron", bevel=0)
# gulls
def gull(): sphere(.09, (0, 0, .16), "white_paint", (.8, 1.7, .8), 18); sphere(.05, (0, -.15, .26), "white_paint", seg=16); tube([(0, -.1, .18), (0, -.14, .24)], .04, "white_paint", 12); lathe([(.012, 0), (0, .05)], (0, -.19, .255), "c_e0a020_50_0", 8, rot=(95, 0, 0)); [sphere(.075, (s * .06, .03, .175), "c_8a929a_70_0", (.3, 1.9, .7), 16) for s in (-1, 1)]; [tube([(s * .03, 0, .1), (s * .03, 0, 0)], .006, "c_e0a020_50_0", 5, smooth_path=False) for s in (-1, 1)]; [sphere(.007, (s * .038, -.175, .275), "c_08080a_5_0", seg=8) for s in (-1, 1)]
with group("N_gull", (2.72, -1.4, 1.0), 60) as G: gull()
for p in ((5.28, -6.2, 1.0, 200), (-2.0, 7.3, 4.62, 20), (15.4, 3.0, .05, 120)): dup(G, p[:3], p[3])
with group("N_glass_moon", (-46, -95, 60)): sphere(6, (0, 0, 0), "em_moon", seg=32)
export("shore")
