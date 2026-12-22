import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
from theatre_shared import curtain, footprints
reset()
W, H, SZ = 9, 9.0, 1.0


def seat():
    v = "velvet_red"
    loft([ellipse(0, .19 + .09 * t, .4 + .56 * t, .25 - .02 * t ** 3, .055 - .015 * t, 24, 4) for t in (0, .15, .5, .85, 1)], v, subsurf=1)
    box((.46, .44, .1), (0, -.02, .4), v, bevel=.04, seg=3)
    box((.5, .02, .5), (0, .27, .42), "mahogany", rot=(-9, 0, 0), swap=True)
    for s in (-1, 1):
        box((.045, .42, .56), (s * .28, .0, .02), "iron", bevel=.01)
        box((.065, .44, .035), (s * .28, 0, .58), "mahogany", bevel=.012)



# ---------- shell ----------
with group("S_floor_house"): box((2 * W, 16, .2), (0, -4, -.2), "d_carpet_deco", bevel=0)
with group("S_floor_stage"):
    box((2 * W, 8.2, SZ), (0, 8.1, 0), "stage", bevel=0)
    loft([[(x, y, z) for x, y in [(-5.6, 4.02)] + [(-5.6 + 11.2 * i / 16, 3.0 - .5 * sin(pi * i / 16)) for i in range(17)] + [(5.6, 4.02)]] for z in (0, SZ)], "stage", angle=20)
    tube([(-5.6 + 11.2 * i / 16, 2.98 - .5 * sin(pi * i / 16), SZ - .04) for i in range(17)], .05, "gold", 10)
for s in (-1, 1):
    with group("N_steps", (s * 6.2, 3.1, 0)):
        for i in range(5): box((1.1, .3, .2 * (i + 1)), (0, -.75 + i * .3, 0), "stage", bevel=.015); box((.8, .305, .012), (0, -.755 + i * .3, .2 * (i + 1)), "velvet_red", bevel=0)
        for x in (-.55, .55): tube([(x, -.85, 0), (x, -.85, .9), (x, .7, 1.85), (x, .7, 1.0)], .022, "brass", smooth_path=False)
    with group("C_ramp", (s * 6.2, 3.1, 0)): loft([[(-.55, -1.0, -.05), (.55, -1.0, -.05), (.55, .95, 1.0), (-.55, .95, 1.0)], [(-.55, -1.0, -.3), (.55, -1.0, -.3), (.55, .95, .7), (-.55, .95, .7)]], "iron")
with group("S_wall_stage"):
    box((2 * W, .2, H), (0, 12.2, 0), "brick_dark", bevel=0)
    for s in (-1, 1):
        hole = s > 0
        if hole:
            for y0, y1, z0, z1 in ((4, 7.5, 0, H), (8.5, 12.2, 0, H), (7.5, 8.5, 3.15, H), (7.5, 8.5, 0, 1)): box((.2, y1 - y0, z1 - z0), (W + .1, (y0 + y1) / 2, z0), "brick_dark", bevel=0)
        else: box((.2, 8.2, H), (-W - .1, 8.1, 0), "brick_dark", bevel=0)
    box((2 * W, 8.4, .1), (0, 8.1, H), "c_08080a_90_0", bevel=0)
with group("P_backstage_door", (W + .02, 8.46, 1), -90): P.door(.92, 2.1, "painted_green"); 
with group("N_exit_sign", (W - .02, 8.0, 3.35), -90): box((.6, .08, .24), (0, 0, 0), "iron"); box((.55, .02, .19), (0, -.045, .025), "c_e8f0e4_50_0", bevel=0); text("BACKSTAGE", .1, (0, -.06, .12), "em_exit", "QuillSans", .004)
# side walls: marble dado, red plaster panels with gold frames, pilasters
for s in (-1, 1):
    with group("S_wall_side" + str(s), (s * W, -4, 0), -90 if s > 0 else 90):
        box((16, .2, 1.1), (0, .1, 0), "marble", bevel=0); box((16, .2, H - 1.1), (0, .1, 1.1), "plaster_red", bevel=0)
        box((16, .1, .1), (0, -.02, 1.08), "gold", bevel=.02); box((16, .08, .2), (0, -.01, 0), "marble", bevel=.02)
        for i in range(5):
            x = -7.4 + i * 3.7
            box((.55, .22, H - 1.2), (x, -.02, .55), "plaster_cream", bevel=.02)
            for k in range(4): box((.05, .03, H - 3), (x - .165 + k * .11, -.14, 1.5), "gold", bevel=.01)
            box((.75, .34, .55), (x, -.04, 0), "marble", bevel=.03)
            lathe([(.2, 0), (.24, .12), (.34, .35), (.36, .42)], (x, -.03, H - 1.15), "gold", 4, rot=(0, 0, 45), angle=20)
        for i in range(4):
            x = -5.55 + i * 3.7
            for zz, hh in ((1.4, 1.5),):
                for q in (-1, 1): box((.05, .04, hh), (x + q * 1.2, -.01, zz), "gold", bevel=.012); box((2.45, .04, .05), (x, -.01, zz if q < 0 else zz + hh), "gold", bevel=.012)
        box((16, .3, .25), (0, -.05, H - .7), "gold", bevel=.05); box((16, .45, .2), (0, -.1, H - .45), "plaster_cream", bevel=.05)
with group("S_wall_back"):
    for x0, x1, z0 in ((-W, -1.3, 0), (1.3, W, 0), (-1.3, 1.3, 2.7)): box((x1 - x0, .2, H - z0), ((x0 + x1) / 2, -12.1, z0), "plaster_red", bevel=0)
    box((2 * W, .06, 1.1), (-0, -12.0, 0) if False else (-5.2, -11.98, 0), "marble", bevel=0) if False else None
with group("P_lobby_door", (0, -12.0, 0), 180):
    for s in (0, 1):
        with group("d", (-1.25 + 2.5 * s, 0, 0)):
            box((1.23, .07, 2.6), (.62 if not s else -.62, 0, 0), "mahogany", swap=True); box((.7, .08, 1.5), (.62 if not s else -.62, 0, .8), "glass_frosted_warm", bevel=.02); box((.06, .16, .4), (1.12 if not s else -1.12, 0, .95), "brass")
with group("N_lobby_frame", (0, -11.95, 0), 180):
    for x in (-1.4, 1.4): box((.22, .24, 2.8), (x, 0, 0), "gold", bevel=.03)
    box((3.3, .28, .3), (0, 0, 2.65), "gold", bevel=.04)

# ---------- ceiling ----------
with group("N_ceiling"):
    n = 48
    R0 = 4.6
    ring = [(R0 * cos(tau * i / n), -3.5 + R0 * sin(tau * i / n), H) for i in range(n)]
    def sq(i):
        a = tau * i / n; c, s = cos(a), sin(a); k = 1 / max(abs(c) / W, abs(s) / 8.5)
        return (c * k, -3.5 + s * k, H)
    loft([[sq(i) for i in range(n)], ring], "plaster_cream", caps=False)
    dome = [ring] + [[(R0 * cos(b) * cos(tau * i / n), -3.5 + R0 * cos(b) * sin(tau * i / n), H + .15 + 1.6 * sin(b)) for i in range(n)] for b in [pi / 2 * k / 10 for k in range(10)]]
    loft(dome, "plaster_navy", caps=True, angle=80)
    for r, z, t in ((R0, H - .02, .12), (R0 + .5, H - .02, .05), (R0 * .62, H + 1.42, .04)): tube([(r * cos(tau * i / 48), -3.5 + r * sin(tau * i / 48), z) for i in range(48)], t, "gold", 10, closed=True)
    for i in range(12):
        a = tau * i / 12
        tube([(R0 * cos(b) * cos(a), -3.5 + R0 * cos(b) * sin(a), H + .13 + 1.6 * sin(b)) for b in [.05, .35, .65, .95, 1.25]], .03, "gold", 6)
    for i in range(60):
        a, b = rnd.uniform(0, tau), rnd.uniform(.15, 1.4)
        sphere(.018, (R0 * cos(b) * cos(a) * .99, -3.5 + R0 * cos(b) * sin(a) * .99, H + .12 + 1.6 * sin(b)), "em_white", seg=6)
with group("N_chandelier", (0, -3.5, 6.0)):
    cyl(.02, 4.4, (0, 0, .5), "gold", seg=8)
    lathe([(0, -.55), (.05, -.5), (.12, -.35), (.06, -.2), (.16, -.05), (.1, .1), (.05, .3), (.1, .5), (.04, .7)], (0, 0, 0), "gold", 28)
    for r, z, k in ((1.15, -.1, 14), (.7, .42, 8)):
        tube([(r * cos(tau * i / 40), r * sin(tau * i / 40), z) for i in range(40)], .025, "gold", 8, closed=True)
        for i in range(k):
            a = tau * i / k; c, s = cos(a), sin(a)
            tube([(.06 * c, .06 * s, z - .05), (r * .5 * c, r * .5 * s, z - .22), (r * c, r * s, z)], .014, "gold", 6)
            lathe([(.0, 0), (.05, .01), (.055, .025), (.018, .03), (.018, .12)], (r * c, r * s, z), "gold", 14)
            lathe([(0, 0), (.022, .03), (.02, .06), (0, .12)], (r * c, r * s, z + .12), "em_bulb", 10)
            for q in range(3): lathe([(0, -.07), (.013, -.03), (0, 0)], (r * c * .98, r * s * .98, z - .03 - q * .07), "crystal", 6, angle=10)
        for i in range(k * 5):
            a = tau * i / (k * 5); t = (i % 5) / 5; lathe([(0, -.05), (.01, -.02), (0, 0)], (r * cos(a), r * sin(a), z - .04 - .14 * sin(pi * t)), "crystal", 6, angle=10)

# ---------- proscenium ----------
with group("S_wall_pros"):
    for s in (-1, 1): box((W - 5.5 - 1.4, .4, H), (s * (W + 6.9) / 2, 4, 0), "plaster_red", bevel=0); box((1.4, .4, H - 3.4), (s * 6.2, 4, 3.4), "plaster_red", bevel=0)
    box((11, .4, H - 6.6), (0, 4, 6.6), "plaster_red", bevel=0)
with group("N_pros_frame", (0, 3.8, 0)):
    for k, (g, d, t) in enumerate(((0, .3, .22), (.24, .22, .16), (.42, .14, .1))):
        for s in (-1, 1): box((t, d, 6.6 - SZ + g), (s * (5.5 + g * .0 + t / 2 - .6 + g + .5), -d / 2, SZ), "gold", bevel=.03)
        box((11.2 + 2 * g, d, t), (0, -d / 2, 6.55 + g), "gold", bevel=.03)
    for i in range(13):
        a = math.radians(-84 + i * 14); box((.1, .1, 1.15 - abs(i - 6) * .05), (.35 * sin(a), -.12, 7.1 + .35 * cos(a)), "gold", rot=(0, math.degrees(a), 0), bevel=.02)
    star = [((.5 if i % 2 == 0 else .21) * sin(i * pi / 5), (.5 if i % 2 == 0 else .21) * cos(i * pi / 5)) for i in range(10)]
    extrude(star, .14, (0, -.32, 7.1), "gold", bevel=.02)
for s in (-1, 1):
    with group("N_curtain" + str(s)):
        ob = curtain(2.5, 6.2, 9, .13, gather=.42)
        ob.data.transform(Matrix.Translation((-5.75, 4.5, 1)) if s < 0 else Matrix.Translation((5.75, 4.5, 1)) @ Matrix.Diagonal((-1, 1, 1, 1)))
        if s > 0: ob.data.flip_normals()
        tube([(s * 5.75, 4.3, 3.36), (s * 5.0, 4.22, 3.2), (s * 4.3, 4.35, 3.3), (s * 5.0, 4.7, 3.3)], .045, "gold", 10)
        for y in range(3): lathe([(0, -.35), (.06, -.33), (.045, -.12), (.03, -.05), (.05, 0), (0, .03)], (s * (5.3 + y * .1), 4.25, 3.2), "gold", 12)
with group("N_pelmet", (0, 4.25, 6.7)):
    for i in range(5):
        x0 = -5.6 + i * 2.24
        grid(lambda u, v, x0=x0: (x0 + 2.24 * u, -.08 - .16 * sin(pi * u) * v - .05 * sin(v * 26), -(.35 + 1.0 * sin(pi * u) ** .8) * v), 20, 40, "curtain_red", (3, 1), 180)
        tube([(x0 + 2.24 * t, -.1 - .16 * sin(pi * t), -(.35 + 1.0 * sin(pi * t) ** .8)) for t in [k / 14 for k in range(15)]], .03, "gold", 8)

# ---------- set ----------
with group("N_backdrop", (0, 11.6, 1)): card(15, 7.5, (0, 0, 3.6), "d_backdrop", rot=(90, 0, 0))
for s in (-1, 1):
    for y, h in ((6.0, 5.5), (8.9, 5.5)):
        with group("N_leg", (s * 7.6 - .9, y, 1)): curtain(1.8, 6.6, 5, .1, "c_0c0c12_95_0")
with group("N_moon", (-2.8, 10.6, 4.7)):
    n = 40
    pts = [(1.1 * cos(a), 1.1 * sin(a)) for a in [math.radians(50 + 260 * i / n) for i in range(n + 1)]] + [(.42 + .86 * cos(a), .86 * sin(a)) for a in [math.radians(282 - 204 * i / n) for i in range(n + 1)]]
    extrude(pts, .1, (0, 0, 0), "em_moon"); 
    for x in (-.4, -.1): tube([(x, .05, 1), (x, .05, 5)], .008, "iron", 4, smooth_path=False)
with group("N_stars", (0, 10.4, 0)):
    for x, z, r in ((-4.9, 5.7, .25), (-.6, 5.9, .2), (1.4, 5.0, .3), (3.2, 5.9, .22), (4.7, 4.9, .26), (2.4, 6.4, .16)):
        extrude([((r if i % 2 == 0 else r * .42) * sin(i * pi / 5) + x, (r if i % 2 == 0 else r * .42) * cos(i * pi / 5) + z) for i in range(10)], .06, (0, 0, 0), "gold", bevel=.008); tube([(x, .03, z + r), (x, .03, 9)], .004, "iron", 4, smooth_path=False)
with group("N_clouds", (0, 9.6, 1)):
    for x, sc in ((-5, 1.2), (4.6, 1.4)):
        pts = [(-1.6 * sc, 0)]
        for cx, cz, r in ((-1.1, .25, .5), (-.4, .6, .6), (.45, .5, .6), (1.15, .22, .45)): pts += [((cx - r * cos(a)) * sc, max(0, (cz + r * sin(a)) * sc)) for a in [pi * k / 9 for k in range(10)]]
        extrude([(px + x, pz) for px, pz in pts] + [(x + 1.6 * sc, 0)], .05, (0, 0, 0), "c_6f7fb0_90_0")
with group("B_case", (0, 6.5, 1)):
    box((.8, .8, .12), (0, 0, 0), "mahogany", bevel=.02); box((.62, .62, .85), (0, 0, .12), "mahogany", swap=True, bevel=.012); box((.76, .76, .06), (0, 0, .95), "gold", bevel=.015)
    for a in range(4):
        with group("s", (0, 0, 0), a * 90): box((.42, .02, .6), (0, -.315, .24), "mahogany", bevel=.01)
    for x in (-.31, .31):
        for y in (-.31, .31): box((.022, .022, .5), (x, y, 1.01), "gold", bevel=.004)
    for x, y, w, d in ((0, .31, .6, .006), (-.31, 0, .006, .6), (.31, 0, .006, .6)): box((w, d, .48), (x, y, 1.01), "glass", bevel=0)
    for x, y, w, d in ((0, .31, .64, .022), (0, -.31, .64, .022), (-.31, 0, .022, .64), (.31, 0, .022, .64)): box((w, d, .022), (x, y, 1.5), "gold", bevel=.004)
    with group("g", (-.31, -.31, 1.01), -112): box((.62, .008, .48), (.31, 0, 0), "glass", bevel=0); box((.05, .03, .07), (.58, 0, .2), "gold")
with group("P_case", (0, 6.5, 2.01)):
    loft([ellipse(0, 0, z, r, r, 32, 4) for z, r in ((0, .2), (.03, .225), (.07, .215), (.095, .16), (.09, .06), (.085, .01))], "velvet_red", subsurf=1)
with group("N_mic", (1.4, 4.6, 1)):
    lathe([(0, 0), (.16, 0), (.16, .02), (.03, .04), (.012, .06), (.011, 1.42)], (0, 0, 0), "chrome", 24); box((.075, .055, .13), (0, 0, 1.42), "chrome", bevel=.025, seg=4)
    for i in range(5): box((.055, .06, .008), (0, 0, 1.445 + i * .02), "bakelite", bevel=.002)
with group("B_piano", (-3.9, 6.8, 1), 25):
    def outline(z, g=0): return [(x * (1 + g), y * (1 + g), z) for x, y in [(-.75, -.8), (.75, -.8), (.75, -.1), (.68, .25), (.4, .55), (.25, .85), (.05, 1.15), (-.25, 1.3), (-.55, 1.25), (-.75, 1.0)]]
    B = "c_060607_8_0"
    loft([outline(.62), outline(.95)], B, angle=30); box((1.5, .3, .08), (0, -.92, .66), B, bevel=.01); box((.1, .3, .2), (-.7, -.92, .7), B); box((.1, .3, .2), (.7, -.92, .7), B)
    box((1.26, .14, .02), (0, -.96, .74), "c_ece4d0_25_0", bevel=0)
    for i in range(36):
        if i % 7 not in (2, 6): box((.018, .09, .014), (-.6 + i * .035 + .017, -.935, .757), B, bevel=.003)
    bm_lid = loft([outline(0, .01), outline(.025, .01)], B, angle=30); bm_lid.data.transform(Matrix.Translation((-.75, 0, .97)) @ Matrix.Rotation(math.radians(-32), 4, "Y") @ Matrix.Translation((.75, 0, 0)))
    box((1.35, 1.6, .01), (-.05, .05, .9), "gold", bevel=0) if False else None
    tube([(.55, .1, .95), (.5, .1, 1.72)], .012, "gold", smooth_path=False); box((.6, .02, .22), (0, -.6, 1.02), B, rot=(-14, 0, 0))
    for x, y in ((-.6, -.6), (.6, -.6), (-.3, .95)): lathe([(.03, 0), (.045, .05), (.05, .3), (.075, .55), (.08, .64)], (x, y, 0), B, 18)
    box((.75, .34, .06), (0, -1.55, .44), "leather_green", bevel=.02)
    for x in (-.32, .32):
        for y in (-1.68, -1.42): cyl(.02, .44, (x, y, 0), B, seg=10)
with group("N_footlights"):
    for i in range(13):
        x = -4.8 + i * .8; y = 3.12 - .5 * sin(pi * (x + 5.6) / 11.2)
        lathe([(.12, 0), (.12, .05), (.1, .11), (.05, .15), (0, .16)], (x, y, SZ + .0), "gold", 16, rot=(-50, 0, 0), scale=(1, .8, 1)); sphere(.035, (x, y + .05, SZ + .07), "em_bulb", seg=10)
# floor prints: a sole, a heel and the tip of a stick
with group("H_prints"): footprints([(.55, 6.1), (2.5, 6.0), (5, 7.2), (8.7, 8.0)], SZ + .002)
with group("P_print", (1.2, 6.05, SZ)): box((.9, .7, .02), (0, 0, -.01), "stage", bevel=0)

# ---------- house ----------
with group("B_seat", (0, 0, -50)) as ST: seat()
for r in range(8):
    y = -6.0 + r * .98
    for s in (-1, 1):
        for i in range(8 if r < 7 else 7): dup(ST, (s * (1.15 + i * .6 + .02 * (7 - r)), y, 0), 180 + s * i * .9 * .6)
bpy.data.objects.remove(ST.ob)
with group("S_wall_balcony"):
    box((2 * W, 3.7, .35), (0, -10.15, 3.5), "plaster_cream", bevel=.02); 
    grid(lambda u, v: (-W + 2 * W * u, -8.3 + .55 * sin(pi * u) + .1 * sin(v * pi), 3.45 + .95 * v), 40, 8, "plaster_cream", angle=80)
    for z in (3.45, 4.4): tube([(-W + 2 * W * u, -8.26 + .55 * sin(pi * u), z) for u in [k / 20 for k in range(21)]], .07, "gold", 10)
    for i in range(17):
        u = (i + .5) / 17; lathe([(0, 0), (.16, 0), (.12, .05), (0, .08)], (-W + 2 * W * u, -8.2 + .55 * sin(pi * u), 3.95), "gold", 12, rot=(-90, 0, 0), scale=(1, 1.4, 1))
for x in (-6, -2.6, 2.6, 6):
    with group("B_column", (x, -8.6, 0)): lathe([(.24, 0), (.24, .1), (.17, .2), (.15, .3), (.14, 3.0), (.18, 3.1), (.26, 3.35), (.28, 3.5)], (0, 0, 0), "marble", 28)
for s in (-1, 1):
    for y in (-1.0, 1.9):
        with group("N_box", (s * W, y, 3.0), -90 if s > 0 else 90):
            loft([[(x, yy, z) for x, yy in [(-1.15, 0)] + [(-1.15 + 2.3 * i / 14, -.45 - .6 * sin(pi * i / 14)) for i in range(15)] + [(1.15, 0)]] for z in (0, .25)], "gold", angle=25)
            grid(lambda u, v: (-1.12 + 2.24 * u, -.43 - .6 * sin(pi * u) - .06 * sin(v * pi), .2 + .75 * v), 20, 6, "plaster_cream"); tube([(-1.12 + 2.24 * u, -.43 - .6 * sin(pi * u), .97) for u in [k / 14 for k in range(15)]], .05, "velvet_red", 10)
            lathe([(0, -.7), (.05, -.6), (.12, -.4), (.5, -.1), (.8, 0)], (0, -.3, 0), "gold", 24, scale=(1.2, .7, 1))
            box((2.1, .05, 2.6), (0, -.02, .25), "c_10060a_95_0", bevel=0)
            for q in (-1, 1): ob = curtain(.85, 2.7, 4, .06, gather=.5); ob.data.transform(Matrix.Translation((q * 1.12, -.1, .3)) @ Matrix.Diagonal((-q, 1, 1, 1)))
            box((2.5, .25, .22), (0, -.1, 2.95), "gold", bevel=.04)
for s in (-1, 1):
    for y in (-9.7, -5.5, -3.2):
        with group("N_sconce", (s * (W - .02), y, 2.3 if y > -9 else 1.9), -90 if s > 0 else 90): P.sconce()
with group("N_rig", (0, -8.0, 4.7)):
    cyl(.03, 9, (-4.5, 0, 0), "iron", rot=(0, 90, 0), seg=10)
    for x in (-2.4, 0, 2.4):
        tube([(x, 0, 0), (x, .02, .16)], .015, "iron"); lathe([(0, 0), (.12, .0), (.15, .08), (.15, .34), (.18, .36), (.18, .46), (.14, .46), (.13, .3)], (x, -.1, .24), "iron", 24, rot=(-104, 0, 0)); cyl(.13, .004, (x, .32, .13), "em_white", rot=(-104, 0, 0), seg=24)
with group("B_lightdesk", (4.0, -8.3 + .9, 0), 180):
    box((1.5, .65, .82), (0, 0, 0), "painted_green", bevel=.015); box((1.44, .55, .05), (0, .0, .84), "iron", rot=(12, 0, 0))
with group("P_lightdesk", (4.0, -7.4, 0), 180):
    for x, c in ((-.4, "em_red"), (0, "em_green"), (.4, "em_neon_blue")):
        box((.16, .4, .012), (x, 0, .9), "steel", rot=(12, 0, 0)); box((.03, .3, .014), (x, 0, .904), "bakelite", rot=(12, 0, 0)); tube([(x, .05, .9), (x, .0, 1.02)], .008, "chrome"); sphere(.028, (x, 0, 1.03), c, seg=16)
with group("P_lightplot", (5.2, -7.5, 0), 195):
    for x in (-.25, .25): tube([(x, -.1, 0), (x * .3, .1, 1.7)], .016, "walnut", smooth_path=False)
    tube([(0, .5, 0), (0, .1, 1.6)], .016, "walnut", smooth_path=False); box((.7, .05, .03), (0, -.02, .82), "walnut"); box((.62, .02, .62), (0, .02, .85), "walnut", rot=(-8, 0, 0)); card(.56, .56, (0, .05, 1.16), "d_lightplot", rot=(82, 0, 0))
with group("P_cat", (-1.75, -1.1, .5), 180): P.cat()
export("theatre")
