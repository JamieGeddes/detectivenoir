import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
from theatre_shared import curtain, footprints
reset()
H = 3.0


def wall(x0, y0, x1, y1, holes=(), up="plaster_cream", low="plaster_green", t=.14, face=1):
    """Two-tone utility wall between points; holes are (start, end, top) along its length."""
    L = math.hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    with group("S_wall", (x0, y0, 0), a):
        cuts = sorted({0, L, *[h[0] for h in holes], *[h[1] for h in holes]})
        for a0, a1 in zip(cuts, cuts[1:]):
            c = (a0 + a1) / 2; hole = next((h for h in holes if h[0] < c < h[1]), None)
            if hole: box((a1 - a0, t, H - hole[2]), (c, 0, hole[2]), up, bevel=0); continue
            box((a1 - a0, t, 1.3), (c, 0, 0), low, bevel=0); box((a1 - a0, t, H - 1.3), (c, 0, 1.3), up, bevel=0)
            box((a1 - a0, t + .03, .05), (c, 0, 1.28), "mahogany", bevel=.01); box((a1 - a0, t + .04, .14), (c, 0, 0), "mahogany", bevel=.012)


with group("S_floor"):
    box((17, 14, .1), (8, .5, -.1), "floorboards", bevel=0)
with group("S_ceiling"): box((17, 14, .1), (8, .5, H), "ceiling", bevel=0)
wall(0, 2.4, 16, 2.4, [(3.6, 4.55, 2.12), (10.6, 11.55, 2.12)])
wall(0, 0, 16, 0, [(6.2, 8.2, 2.5)])
wall(0, -.1, 0, 2.5, [(.75, 1.7, 2.12)])
wall(16, -.1, 16, 2.5, [(.75, 1.7, 2.12)])
for x0, x1, y0, y1, up, low in ((1.6, 7.0, 2.4, 6.6, "plaster_rose", "plaster_cream"), (8.8, 14.8, 2.4, 7.0, "d_wallpaper", "walnut"), (3.6, 11.4, -5.8, 0, "brick_red", "brick_red")):
    if y0 >= 0:
        wall(x0, y0, x0, y1, (), up, low); wall(x1, y0, x1, y1, (), up, low); wall(x0, y1, x1, y1, (), up, low)
    else:
        wall(x0, y0, x0, y1, (), up, low); wall(x1, y0, x1, y1, (), up, low); wall(x0, y0, x1, y0, (), up, low)
for nm, x, y, r, gl in (("P_theatre_door", .06, 1.58, -90, None), ("P_roof_door", 15.94, .68, 90, None)):
    with group(nm, (x, y, 0), r): P.door(.92, 2.1, "painted_green" if "theatre" in nm else "painted_blue")
for x, y, r in ((3.62, 2.4, 0), (10.62, 2.4, 0), (0, 1.62, -90), (16, .7, 90)):
    with group("N_frame", (x, y, 0), r): P.door_frame(.9, 2.1, "mahogany", .22)
with group("N_opening", (6.2, 0, 0)): P.door_frame(2.0, 2.48, "mahogany", .24)
with group("N_door3", (3.64, 2.5, 0), 112): P.door(.88, 2.08, "painted_cream")
with group("P_star_door", (3.3, 2.3, 1.62)):
    extrude([((.19 if i % 2 == 0 else .085) * sin(i * pi / 5), (.19 if i % 2 == 0 else .085) * cos(i * pi / 5)) for i in range(10)], .02, (0, -.0, 0), "gold", bevel=.005)
    text("3", .13, (0, -.004, -.008), "c_1a1208_50_0", "Limelight-Regular", .003); text("MISS VALE", .065, (0, .0, -.27), "gold", "QuillSans", .004)
with group("N_office_door", (10.64, 2.5, 0), 100): P.door(.88, 2.08, "mahogany", "glass_frosted")
with group("N_office_sign", (10.15, 2.3, 1.7)): box((.5, .02, .16), (0, 0, -.08), "brass", bevel=.006); text("A. FINCH", .085, (0, -.012, .025), "c_1a1208_50_0", "Limelight-Regular", .002); text("MANAGER", .045, (0, -.012, -.04), "c_1a1208_50_0", "QuillSans", .002)
with group("N_roof_sign", (15.9, 1.95, 1.7), -90): box((.4, .02, .16), (0, 0, -.08), "c_7a100e_50_0", bevel=.004); text("ROOF", .09, (0, -.012, 0), "c_e8e0d0_50_0", "QuillSans", .002)
with group("N_pipes"):
    for y, z, r in ((.25, 2.8, .05), (.42, 2.86, .035), (2.1, 2.82, .06)):
        tube([(0, y, z), (16, y, z)], r, "rust" if r > .04 else "iron", 10, smooth_path=False)
        for i in range(8): cyl(r + .012, .05, (1 + i * 2, y, z), "iron", rot=(0, 90, 0), seg=14)
for i in range(4):
    with group("N_cagelamp", (2 + i * 4, 1.2, H)):
        lathe([(0, 0), (.07, 0), (.07, -.04), (.035, -.06), (0, -.06)][::-1], (0, 0, 0), "iron", 18); sphere(.045, (0, 0, -.13), "em_warm", (1, 1, 1.3), 14)
        for k in range(6): a = tau * k / 6; tube([(.05 * cos(a), .05 * sin(a), -.05), (.085 * cos(a), .085 * sin(a), -.13), (.03 * cos(a), .03 * sin(a), -.23)], .003, "iron", 4)
with group("P_poster_zoltan", (5.2, .075, 1.65), 180): P.picture(.72, 1.08, "d_poster_zoltan", "c_15100a_40_0", .03)
with group("P_poster_show", (2.1, 2.325, 1.65)): P.picture(.72, 1.08, "d_poster_show", "c_15100a_40_0", .03)
with group("N_board", (8.6, 2.32, 1.6)):
    P.picture(1.5, .9, "d_corkboard", "walnut", .04)
def costume(m, m2, w=.24, L=1.05, flare=1.5):
    n = 30
    def ring(z, rx, ry, k): return [(ry * sin(a) * (1 + k * cos(a * 6)), rx * cos(a) * (1 + k * sin(a * 5)), z) for a in [tau * i / n for i in range(n)]]
    loft([ring(0, .04, .03, 0), ring(-.05, w * .85, .05, .02), ring(-.2, w * .8, .08, .03), ring(-.45, w * .62, .07, .04), ring(-.7, w * .85 * flare * .8, .1, .1), ring(-L, w * flare, .13, .16)], m, angle=180); loft([ring(-.43, w * .64, .075, .04), ring(-.48, w * .65, .076, .04)], m2, caps=False, angle=180)
    tube([(0, 0, 0), (0, 0, .06), (.02, 0, .09), (0, 0, .11)], .005, "steel", 5)
def rail(cols, L=1.7):
    for x in (-L / 2, L / 2): tube([(x, 0, .05), (x, 0, 1.6)], .016, "chrome", smooth_path=False); tube([(x, -.25, .05), (x, .25, .05)], .016, "chrome", smooth_path=False)
    tube([(-L / 2, 0, 1.6), (L / 2, 0, 1.6)], .016, "chrome", smooth_path=False)
    for i, c in enumerate(cols):
        with group("c", (-L / 2 + .16 + i * (L - .3) / (len(cols) - 1), 0, 1.5), rnd.uniform(-14, 14)): costume(c, "gold", rnd.uniform(.2, .25), rnd.uniform(.9, 1.2), rnd.uniform(1.1, 1.7))
with group("B_rail1", (13.4, .5, 0)): rail(["velvet_red", "silk_blue", "c_c9a24b_50_30", "c_1f5a4a_60_0", "wool_dark", "c_8a4a6a_60_0"])
with group("B_fire", (9.3, .3, 0)):
    lathe([(0, 0), (.11, 0), (.15, .3), (.155, .31), (.145, .31), (.1, .02)], (0, 0, .0), "c_8c1414_40_0", 26); tube([(-.15, 0, .3), (-.1, 0, .44), (.1, 0, .44), (.15, 0, .3)], .006, "steel")
with group("B_trunk1", (1.0, .45, 0)):
    box((.9, .5, .5), (0, 0, 0), "leather_brown", bevel=.02); box((.94, .54, .05), (0, 0, .33), "brass", bevel=.01)
    for x in (-.3, .3): box((.06, .53, .52), (x, 0, 0), "mahogany", bevel=.01)
with group("H_prints"): footprints([(.35, 1.2), (5, 1.0), (10.0, 1.3), (11.05, 2.2), (11.1, 3.0)], .003)

# ---------- dressing room 3 ----------
with group("N_rug3", (4.3, 4.4, 0)): grid(lambda u, v: ((u - .5) * 2.9, (v - .5) * 2, .012), 1, 1, "d_rug")
with group("B_vanity", (4.6, 6.2, 0)):
    box((1.5, .5, .05), (0, 0, .72), "painted_cream", bevel=.015)
    for s in (-1, 1): box((.4, .46, .66), (s * .53, 0, .06), "painted_cream", bevel=.012); [box((.34, .02, .18), (s * .53, -.235, .1 + i * .205), "painted_cream", bevel=.008) for i in range(3)]; [sphere(.014, (s * .53, -.255, .19 + i * .205), "gold", seg=12) for i in range(3)]
with group("N_mirror", (4.6, 6.44, .8)):
    box((1.3, .05, 1.0), (0, 0, 0), "gold", bevel=.02); box((1.05, .06, .78), (0, -.005, .11), "mirror", bevel=.004)
    for i in range(5):
        for s in (-1, 1): sphere(.035, (s * .59, -.05, .12 + i * .19), "em_bulb", seg=14)
    for i in range(6): sphere(.035, (-.45 + i * .18, -.05, .945), "em_bulb", seg=14)
with group("N_vanity_bits", (4.6, 6.15, .77)):
    for x, y, r, h, c in ((-.5, .1, .03, .1, "glass_green"), (-.42, .05, .022, .07, "crystal"), (-.35, .12, .025, .12, "c_8a4a6a_20_10"), (.42, .1, .035, .05, "gold")): lathe([(0, 0), (r, 0), (r, h * .6), (r * .4, h * .75), (r * .4, h), (0, h)], (x, y, 0), c, 20); sphere(r * .5, (x, y, h * 1.05), "gold", seg=12)
    box((.16, .05, .012), (.2, -.1, 0), "gold", rot=(0, 0, 30))
with group("P_vivkey", (4.72, 6.05, .775), 15):
    box((.17, .12, .02), (0, 0, 0), "silk_blue", bevel=.008); cyl(.02, .006, (-.05, 0, .022), "gold", seg=20); box((.07, .01, .006), (0, 0, .022), "gold", bevel=.002)
def bouquet(c1, c2):
    lathe([(0, 0), (.06, 0), (.085, .12), (.05, .2), (.065, .26)], (0, 0, 0), "c_dfe6ea_15_0", 24)
    for i in range(22):
        a, r = i * 2.4, .025 * math.sqrt(i) + .01; z = .42 - r * .9 + rnd.uniform(-.02, .02); tube([(r * .3 * cos(a), r * .3 * sin(a), .22), (r * cos(a), r * sin(a), z)], .003, "leaf", 4, smooth_path=False)
        for k in range(3): lathe([(0, -.01), (.014 + k * .009, 0), (.018 + k * .011, .022 - k * .005)], (r * cos(a), r * sin(a), z), c1 if i % 3 else c2, 9, angle=180)
with group("N_flowers", (5.15, 6.25, .77)): bouquet("c_a8202c_70_0", "c_e8dcd0_70_0")
with group("B_flowers2", (6.5, 5.9, 0)):
    lathe([(0, 0), (.2, 0), (.2, .02), (.03, .05), (.03, .6), (.2, .62), (.2, .65), (0, .65)], (0, 0, 0), "gold", 28)
    with group("b", (0, 0, .65)): bouquet("c_d8a0b0_70_0", "c_e8dcd0_70_0")
with group("B_stool", (4.6, 5.45, 0)):
    lathe([(.2, .34), (.23, .37), (.23, .42), (.2, .46), (0, .47)], (0, 0, 0), "velvet_red", 32); [lathe([(.014, 0), (.025, .2), (.02, .35)], (.14 * cos(a), .14 * sin(a), 0), "gold", 12) for a in (.8, 2.4, 3.9, 5.5)]
with group("B_screen", (2.35, 5.6, 0), 35):
    for i, x in enumerate((-.55, 0, .55)):
        with group("p", (x, .08 if i == 1 else 0, 0), (12, 0, -12)[i]): box((.54, .03, 1.7), (0, 0, .05), "mahogany", swap=True, bevel=.01); card(.46, 1.5, (0, -.018, .9), "d_carpet_deco", rot=(90, 0, 0)); 
with group("N_shawl", (2.35, 5.52, 1.72), 35): grid(lambda u, v: (-.5 + .8 * u, .07 * cos(pi * min(1, v * 6)) - .0 + .02 * sin(u * 22) * v, -.0 - max(0, v - .12) * .75), 24, 12, "silk_blue", angle=180)
with group("B_chaise", (6.35, 3.9, 0), -90):
    box((1.7, .65, .2), (0, 0, .2), "velvet_red", bevel=.07, seg=4); loft([ellipse(-.72 - .12 * t, 0, .3 + .5 * t, .1 - .03 * t, .32, 24, 3.5) for t in (0, .3, .7, .95, 1)], "velvet_red", subsurf=1)
    tube([(-.8, .3, .4), (-.2, .32, .62), (.6, .3, .4)], .035, "gold"); [lathe([(.012, 0), (.03, .1), (.035, .2)], (x, y, 0), "gold", 12) for x in (-.7, .7) for y in (-.24, .24)]; box((.36, .36, .12), (-.5, -.02, .4), "silk_blue", rot=(0, -28, 12), bevel=.05, seg=4)
with group("N_vivpic", (1.68, 4.2, 1.7), 90): P.picture(.6, .75, "d_portrait_vivienne")
with group("B_rail3", (3.0, 6.25, 0)): rail(["silk_blue", "c_c9a24b_50_30", "velvet_red", "c_d8a0b0_50_0"], 1.1)

# ---------- manager's office ----------
with group("N_rugf", (11.9, 4.6, 0)): grid(lambda u, v: ((u - .5) * 3, (v - .5) * 2.2, .012), 1, 1, "d_rug")
with group("B_fdesk", (12.4, 5.2, 0), 180): P.desk(1.6, .8)
with group("B_fchair", (12.4, 6.05, 0), 180): P.swivel_chair()
with group("B_guest", (11.6, 3.7, 0), 170): P.armchair()
with group("N_flamp", (12.95, 5.15, .775), 180): P.banker_lamp()
with group("N_fphone", (11.85, 5.1, .775), 10): P.telephone()
with group("P_safenote", (12.4, 5.0, .778), -8): card(.24, .18, (0, 0, .002), "d_safenote")
with group("N_fpapers"): [box((.21, .297, .003), (12.68, 5.35, .776 + i * .003), "paper", bevel=0, rot=(0, 0, rnd.uniform(-8, 8))) for i in range(8)]
with group("B_fcase", (9.05, 5.7, 0), 90): P.bookcase()
with group("N_fpic", (12.4, 6.92, 1.95)): P.picture(.62, .78, "d_portrait_finch", "gold", .07)
with group("N_fmap", (14.72, 4.3, 1.75), -90): P.picture(.9, .64, "d_citymap", "walnut", .04)
with group("B_shelfunit", (10.4, 6.72, 0)): box((1.5, .34, .95), (0, 0, 0), "walnut", bevel=.012); [box((.66, .02, .8), (s * .36, -.17, .08), "walnut", bevel=.01, swap=True) for s in (-1, 1)]; [sphere(.016, (s * .06, -.195, .5), "brass", seg=12) for s in (-1, 1)]
with group("P_clocks", (10.4, 6.7, .95)):
    for n, x in ((5, -.56), (6, -.28), (8, .28), (9, .56)):
        with group("c", (x, 0, 0)): P.mantel_clock(n)
    box((.18, .1, .001), (0, 0, 0), "c_8a6a4a_40_0", bevel=0)
with group("N_shelf_low", (10.4, 6.8, 1.5)):
    box((1.5, .2, .03), (0, 0, 0), "walnut")
    for i, x in enumerate((-.55, -.2, .2, .55)):
        with group("c", (x, .0, .03)): P.mantel_clock(i + 1)
with group("B_safe", (14.35, 6.5, 0), 0):
    box((.66, .6, 1.0), (0, 0, 0), "painted_green", bevel=.025); box((.52, .02, .82), (0, -.3, .09), "iron", bevel=.004)
with group("N_safe_inside", (14.35, 6.2, 0)): box((.4, .01, .5), (0, -.012, .25), "c_050505_90_0", bevel=0)
with group("P_safe", (14.35, 6.17, 0), pivot=(-.25, 0, 0)):
    box((.5, .06, .8), (0, 0, .1), "painted_green", bevel=.014); box((.44, .01, .74), (0, -.031, .13), "gold", bevel=.003); box((.42, .014, .72), (0, -.031, .14), "painted_green", bevel=.003)
    lathe([(0, 0), (.075, 0), (.075, .012), (.05, .018), (.045, .04), (0, .042)], (.02, -.035, .62), "steel", 40, rot=(90, 0, 0)); [box((.003, .004, .012), (.02 + .066 * sin(tau * i / 30), -.049, .62 + .066 * cos(tau * i / 30) - .006), "c_e8e0d0_50_0", bevel=0, rot=(0, 0, 0)) for i in range(30)]
    for k in range(3): a = tau * k / 3 + .5; tube([(.02, -.05, .36), (.02 + .07 * sin(a), -.06, .36 + .07 * cos(a))], .009, "brass"); sphere(.014, (.02 + .075 * sin(a), -.06, .36 + .075 * cos(a)), "brass", seg=12)
    cyl(.03, .035, (.02, -.03, .36), "brass", rot=(90, 0, 0), seg=20)
with group("N_fwin", (14.72, 5.6, 1.0), -90): box((.95, .03, 1.4), (0, .02, 0), "em_moonwin", bevel=0); [box((.05, .07, 1.5), (x, 0, -.05), "mahogany", swap=True) for x in (-.5, 0, .5)]; [box((1.05, .07, .05), (0, 0, z), "mahogany") for z in (-.05, .68, 1.4)]

# ---------- prop store ----------
def star_pts(r, k=.42): return [((r if i % 2 == 0 else r * k) * sin(i * pi / 5), (r if i % 2 == 0 else r * k) * cos(i * pi / 5)) for i in range(10)]
NAVY = "c_101a40_35_0"
with group("B_cabinet", (6.3, -5.0, 0), 180):
    box((1.1, .9, .2), (0, 0, 0), "gold", bevel=.03); [box((.05, .8, 2.0), (s * .47, 0, .2), NAVY, bevel=.008) for s in (-1, 1)]; box((.98, .04, 2.0), (0, .4, .2), NAVY, bevel=0) 
    box((1.1, .92, .14), (0, 0, 2.2), "gold", bevel=.03); loft([ellipse(0, 0, z, a, b, 28, 5) for z, a, b in ((2.34, .5, .42), (2.46, .38, .32), (2.6, .12, .1), (2.66, .02, .02))], NAVY, angle=80); sphere(.06, (0, 0, 2.7), "gold", seg=18)
with group("P_cabinet_door", (6.3, -5.0, 0), 180, pivot=(-.44, -.42, 0)):
    box((.88, .05, 1.98), (0, -.42, .21), NAVY, bevel=.01); extrude(star_pts(.3), .02, (0, -.465, 1.6), "gold", bevel=.004)
    for x, z, r in ((-.3, 1.95, .05), (.3, 1.98, .06), (-.32, 1.2, .05), (.33, 1.3, .045), (-.28, .5, .07), (.26, .42, .05), (0, .55, .05)): extrude(star_pts(r), .012, (x, -.455, z), "gold", bevel=0)
    box((.6, .05, .17), (0, -.46, .9), "brass", bevel=.01); [cyl(.055, .06, (-.21 + i * .14, -.5, .985), "c_e8dcc0_40_0", rot=(0, 90, 0), seg=24).data.transform(Matrix.Translation((-.03, 0, 0))) for i in range(4)]
with group("P_callsheet", (6.3, -5.0, 1.35), 0): card(.3, .41, (0, .372 - .0, 0), "d_callsheet", rot=(90, 0, 180)) if False else card(.3, .41, (0, -.372, 0), "d_callsheet", rot=(90, 0, 180))
for (x, y, r) in ((4.0, -3.6, 90), (4.0, -1.9, 90), (11.0, -4.2, -90)):
    with group("B_shelf", (x, y, 0), r):
        for a in (-.75, .75):
            for b in (-.2, .2): box((.05, .05, 2.2), (a, b, 0), "crate", swap=True)
        for z in (.15, .8, 1.45, 2.1): box((1.6, .5, .03), (0, 0, z), "crate")
        with group("a", (-.4, 0, .18)): P.crate(.42)
        with group("g", (.4, 0, .83)): P.globe()
        with group("h", (-.45, 0, .83)): P.fedora(rnd.choice(["c_5a1a1a_90_0", "c_1c1c22_90_0"]))
        with group("k", (0, 0, .83)): P.mantel_clock(0)
        with group("r", (-.35, .0, 1.48)): P.radio()
        lathe([(0, 0), (.08, 0), (.11, .15), (.05, .3), (.07, .36)], (.25, 0, 1.48), "c_2a5a6a_20_0", 24); lathe([(0, 0), (.05, 0), (.06, .02), (.015, .05), (.015, .13), (.05, .17), (.055, .26)], (.55, 0, 1.48), "gold", 20)
        books(-.1, .6, 0, .18, .2, .28, .8) if False else P.books(-.1, .6, 0, .18, .2, .28, .8)
with group("N_bigmoon", (9.2, -5.45, 1.6)):
    n = 36; extrude([(1.0 * cos(a), 1.0 * sin(a)) for a in [math.radians(50 + 260 * i / n) for i in range(n + 1)]] + [(.38 + .78 * cos(a), .78 * sin(a)) for a in [math.radians(282 - 204 * i / n) for i in range(n + 1)]], .1, (0, 0, 0), "c_c9b05a_60_20", rot=(-8, 12, 0), bevel=.01)
with group("B_cards", (10.6, -2.2, 0), -70):
    for i, (c, m) in enumerate((("A", "c_16161a_60_0"), ("K", "c_a01818_60_0"))): 
        with group("c", (i * .5, i * .12, 0), 14 * i): box((.8, .03, 1.25), (0, 0, 0), "c_e8e0cc_50_0", rot=(-10, 0, 0), bevel=.012); text(c, .6, (0, .1, .68), m, "Limelight-Regular", .004, rot=(80, 0, 0))
with group("B_tree", (8.3, -5.2, 0)):
    lathe([(0, 0), (.25, 0), (.25, .05), (.06, .08), (.05, .8)], (0, 0, 0), "crate", 18); [lathe([(.42 - k * .09, .6 + k * .4), (.05, 1.15 + k * .42)], (0, 0, 0), "leaf", 14, angle=20) for k in range(4)]
with group("B_trunk2", (9.6, -1.0, 0), 15):
    box((1.0, .55, .45), (0, 0, 0), "leather_brown", bevel=.02); loft([[(x, .275 * cos(a), .45 + .16 * sin(a)) for a in [pi * i / 12 for i in range(13)]] for x in (-.5, .5)], "leather_brown", angle=50); [box((.06, .58, .47), (x, 0, 0), "brass", bevel=.01) for x in (-.35, .35)]
with group("P_cat", (9.6, -1.0, .6), 30): P.cat()
with group("B_mannequin", (5.0, -4.9, 0), 160):
    lathe([(0, 0), (.18, 0), (.18, .02), (.02, .05), (.015, .85)], (0, 0, 0), "mahogany", 24); loft([ellipse(0, y, z, a, b, 28, 2.2) for z, y, a, b in ((.85, 0, .14, .11), (.95, 0, .165, .13), (1.1, 0, .12, .095), (1.3, -.01, .165, .125), (1.42, 0, .17, .1), (1.5, 0, .1, .06), (1.58, 0, .045, .045))], "c_b59a72_90_0", angle=180); sphere(.05, (0, 0, 1.62), "mahogany", seg=18)
    with group("t", (0, 0, 1.5)): loft([[(1.0 * r * sin(a), .72 * r * cos(a), z) for a in [math.radians(28 + 304 * i / 30) for i in range(31)]] for z, r in ((.05, .09), (0, .17), (-.4, .27), (-1.0, .36))], "velvet_red", closed=False, caps=False, angle=180)
with group("N_ropes", (11.25, -2.0, 1.4), -90):
    for x in (-.6, 0, .6): tube([(x, 0, .3), (x, -.1, .3)], .02, "mahogany"); [tube([(x + (.1 + k * .008) * sin(a), -.05 - k * .012, .12 + (.24) * cos(a)) for a in [tau * i / 16 for i in range(16)]], .012, "c_a08a5a_95_0", 6, closed=True) for k in range(4)]
export("backstage")
