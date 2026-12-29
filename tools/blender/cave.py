import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
import island_shared as I
reset()
L = 15.0
def half(x): return 2.75 + .35 * sin(x * .8) - .5 * max(0, 1 - x / 2.0) - .9 * max(0, (x - 12) / 3)
def top(x): return 2.95 + .3 * sin(x * 1.1 + 1) - .5 * max(0, 1 - x / 1.8) - 1.3 * max(0, (x - 11.5) / 3.5)
def rock(u, v):
    x = L * u; a = pi * v; c, s = cos(a), sin(a)
    y = half(x) * math.copysign(abs(c) ** .75, c); z = -1.5 + (top(x) + 1.5) * abs(s) ** .55
    k = .3 * I.rough(x * 1.3, y * 1.2, z * 1.4) + .06 * sin(x * 9 + z * 5) * sin(y * 7 + z * 9)
    return (x, y - k * (1 if y > 0 else -1) * .9, z - .5 * k * s)
with group("S_rock"): grid(rock, 130, 64, "rock", uvscale=(L, 10), angle=48)
def end(u, v):
    y, z = (u - .5) * 6, -1.5 + 5 * v; return (.12 + .3 * I.rough(3, y * 1.2, z * 1.3), y, z)
with group("S_endrock"): grid(end, 30, 26, "rock", uvscale=(6, 5), angle=48)
def sand(x, y):
    dry = .035 * sin(x * 2.1 + y) * sin(y * 2.3) + .012 * sin(x * 11 + sin(y * 3) * 2)
    t = max(0, min(1, (x - 9.5 - .25 * sin(y * 2)) / 1.6)); return dry - 1.5 * t * t * (3 - 2 * t)
with group("S_floor"): grid(lambda u, v: (L * u, -3.4 + 6.8 * v, sand(L * u, -3.4 + 6.8 * v)), 150, 60, "sand", uvscale=(L, 6.8), angle=180)
with group("N_pool", (11.9, 0, -.3)): grid(lambda u, v: (-2.4 + 6 * u, -3.4 + 6.8 * v, 0), 60, 60, "pool", angle=180)
with group("C_pool"): box((.3, 7, 2.5), (9.75, 0, -.3), "iron", bevel=0)
bpy.data.objects["C_pool"].data.transform(Matrix.Translation((.35, 0, -1.85)))   # knee high: stops feet, not the view
with group("N_mouth"): box((.1, 7, 5), (15.4, 0, -1.6), "em_moonwin", bevel=0)
for i, (x, y, r) in enumerate(((13.4, 1.6, .8), (13.9, -1.5, .9), (12.2, 2.3, .6), (11.2, -2.6, .7), (10.6, 2.5, .55))):
    with group("N_poolrock", (x, y, -.5)): I.boulder(r, i + 3)
for i, (x, y, r) in enumerate(((4.7, -2.3, .5), (8.2, 2.3, .55), (1.0, -1.9, .45), (4.9, 2.4, .42))):
    with group("B_rock", (x, y, .05)): I.boulder(r, i + 11)
with group("N_stalactites"):
    for i in range(34):
        x, y = rnd.uniform(1, 13.5), rnd.uniform(-1.7, 1.7); h = rnd.uniform(.12, .55); z = top(x) - .05 - .28 * (y / 1.7) ** 2
        lathe([(0, -h), (.018, -h * .7), (.045 + h * .06, -.05), (.1 + h * .1, .16)], (x, y, z), "rock", 9, angle=60)
# ladders up
with group("P_up_tower", (.62, .0, 0), 90):
    with group("l", (0, 0, 0)): I.ladder(2.9)
    box((.32, .02, .13), (0, -.05, 1.75), "crate", bevel=.004); text("LIGHT", .08, (0, -.063, 1.815), "c_e8dcc0_60_0", "SpecialElite-Regular", .002)
with group("P_up_cottage", (3.4, 2.12, 0), 0):
    I.ladder(2.9); box((.44, .02, .13), (0, -.05, 1.75), "crate", bevel=.004); text("COTTAGE", .075, (0, -.063, 1.815), "c_e8dcc0_60_0", "SpecialElite-Regular", .002)
# prints in the sand
def bootmark():
    dark = "c_3a2c18_95_0"
    loft([ellipse(0, .06, z, .055, .1, 22, 2.3) for z in (-.01, .006)], dark, angle=60); loft([ellipse(0, -.105, z, .043, .045, 22, 2.6) for z in (-.01, .006)], dark, angle=60)
    loft([ellipse(0, .0, z, a, b, 26, 2.3) for z, a, b in ((-.01, .09, .2), (.014, .076, .178), (.016, .066, .168), (.0, .054, .154))], "sand", caps=False, angle=180)
walk = [(1.5 + .44 * i, -.15 + .45 * sin(i * .36)) for i in range(18)]
def place(i):
    (x, y), (x2, y2) = walk[i], walk[min(i + 1, 17)] if i < 17 else (walk[i][0] + .44, walk[i][1]); a = math.atan2(y2 - y, x2 - x); s = .11 * (-1) ** i
    px, py = x - s * sin(a), y + s * cos(a); return (px, py, sand(px, py) + .004), math.degrees(a) - 90
with group("P_bootprint"):
    for i in (8, 9):
        l, r = place(i)
        with group("b", l, r): bootmark()
first = None
for i in range(18):
    if i in (8, 9): continue
    l, r = place(i)
    if first is None:
        with group("N_print", l, r) as first: bootmark()
    else: dup(first, l, r)
# posts and rings at the pool's edge
RC = ("c_a02a20_45_0", "c_2a56a0_45_0", "c_2a7a3e_45_0", "c_c09a28_45_0")
with group("P_ropes", (9.35, 0, 0)):
    [cyl(.07, 1.15, (0, s * 1.05, -.08), "crate", seg=12, swap=True) for s in (-1, 1)]; cyl(.06, 2.35, (0, 1.17, .95), "crate", rot=(90, 0, 0), seg=12)
    for i, y in enumerate((.72, .24, -.24, -.72)):
        tube([(.075, y + .055 * cos(tau * k / 20), .87 + .055 * sin(tau * k / 20)) for k in range(20)], .011, RC[i], 8, closed=True); sphere(.028, (.07, y, .815), "rope", (1.1, 1, 1), 12)
with group("N_ropes2", (9.35, 0, 0)):
    for i, y in enumerate((.72, .24, -.24, -.72)): e = (-.5, .9, -.95, .3)[i]; tube([(.075, y, .81), (.3, y + (e - y) * .1, .3), (.75, y + (e - y) * .5, -.12), (1.5, e, -.55), (2.0, e * 1.1, -1.1)], .013, "rope", 8)
# smugglers' leavings
with group("B_barrel", (6.9, 2.1, .0)) as b: I.barrel(.33, .85)
dup(b, (7.5, 2.2, .0), 60, .9); dup(b, (8.4, -2.05, .0), 20)
with group("B_barrel_side", (2.0, -2.0, 0)): I.barrel(.33, .8)
with group("N_lantern", (2.0, -2.0, .8)) as ln: I.lantern()
dup(ln, (6.9, 2.1, .86)); dup(ln, (9.2, -2.15, .5))
with group("B_lampcrate", (9.15, -2.2, 0), 12): P.crate(.48)
with group("P_cat", (8.38, -1.98, .84), 200): P.cat()
with group("P_chest", (5.95, 1.95, .0), 8): T.trunk(.85, .5, .5, "c_4a2c18_70_0")
with group("B_crate", (3.4, -2.05, 0), 8) as c: P.crate(.6)
dup(c, (4.05, -2.2, 0), -14, .8); dup(c, (3.45, -2.1, .63), 30, .62)
with group("N_coil", (7.4, -1.7, .02)): I.coil(.24, 5, .02)
with group("N_net", (.9, 1.35, .02)): [tube([(.55 * cos(a + k * .6) * (.6 + .1 * k), .4 * sin(a + k * .6), .04 + .05 * k + .02 * sin(a * 5)) for a in [tau * i / 24 for i in range(24)]], .008, "rope", 6, closed=True) for k in range(7)]
with group("N_starfish", (5.3, .95, sand(5.3, .95) + .01), 20): extrude([((.09 if i % 2 == 0 else .035) * sin(i * pi / 5), (.09 if i % 2 == 0 else .035) * cos(i * pi / 5)) for i in range(10)], .015, (0, 0, .015), "c_c0602a_80_0", rot=(-90, 0, 0), bevel=.005)
with group("N_shells"): [sphere(rnd.uniform(.012, .028), (x, y, sand(x, y) + .006), rnd.choice(["c_e8dcc8_50_0", "c_c8a890_50_0", "c_8a7a90_50_0"]), (1.2, .8, .45), 10) for x, y in [(rnd.uniform(1, 9.3), rnd.uniform(-1.9, 1.9)) for _ in range(70)]]
export("cave")
