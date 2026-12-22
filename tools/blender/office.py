import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P

reset()
W, D, H = 3.0, 2.6, 3.1

with group("S_floor"):
    box((2 * W + .2, 2 * D + .2, .1), (0, 0, -.1), "floorboards", bevel=0)
with group("S_ceiling"):
    box((2 * W + .2, 2 * D + .2, .1), (0, 0, H), "ceiling", bevel=0)
with group("S_wall_n", (-W, D, 0)):
    panelled_wall(2 * W, H, 0, "d_wallpaper", holes=[(1.8, 4.2, .85, 2.55)])
    # window casing
    for x in (1.8, 4.2, 3.0):
        box((.09, .16, 1.75), (x, .03, .83), "mahogany", swap=True, bevel=.012)
    for z in (.8, 2.52):
        box((2.62, .2, .07), (3, .01, z), "mahogany", bevel=.014)
    for x in (2.4, 3.6):
        box((.03, .04, 1.66), (x, .08, .87), "mahogany", swap=True)
    box((2.35, .04, .03), (3, .08, 1.7), "mahogany")
with group("N_glass", (0, D + .1, 0)):
    box((2.4, .006, 1.7), (0, 0, .85), "glass_rain", bevel=0)
with group("S_wall_e", (W, D, 0), -90):
    panelled_wall(2 * D, H, 0, "d_wallpaper")
with group("S_wall_s", (W, -D, 0), 180):
    panelled_wall(2 * W, H, 0, "d_wallpaper", holes=[(4.3, 5.25, 0, 2.12)])
with group("S_wall_w", (-W, -D, 0), 90):
    panelled_wall(2 * D, H, 0, "d_wallpaper")
with group("N_doorframe", (-1.32, -D, 0), 180):
    door_frame(.93, 2.1)
with group("P_exit_door", (-1.33, -D - .06, 0), 180):
    door(.92, 2.09, glass="glass_frosted")
    for i, (t, s, z) in enumerate((("A. QUILL", .12, 1.72), ("PRIVATE DETECTIVE", .062, 1.58), ("No mystery too small", .04, 1.48))):
        text(t, s, (.46, 0, z), "c_15100a_50_0", "Limelight-Regular", .009, rot=(90, 0, 180))

# venetian blind
with group("N_blind", (0, D - .07, 0)):
    box((2.35, .06, .05), (0, 0, 2.5), "c_cfc3a4_60_0")
    for i in range(33):
        z = 2.46 - i * .048
        def slat(u, v, z=z):
            return ((u - .5) * 2.32, (v - .5) * .042, z - (v - .5) * .006 + .004 * (1 - (2 * v - 1) ** 2))
        grid(slat, 1, 4, "blind")
    for x in (-1, 0, 1):
        for y in (-.024, .024):
            tube([(x, y, 2.5), (x, y, .92)], .0015, "c_b8a983_90_0", 4, smooth_path=False)

with group("B_desk", (0, .75, 0), 180) as d:
    P.desk()
with group("P_drawer", (-.635, 1.135, .51)):
    P.desk_drawer()
with group("B_chair", (.12, 1.72, 0), 172):
    P.swivel_chair()
with group("B_client_chair", (-.75, -.75, 0), 155) as ch:
    P.armchair()
dup(ch, (.95, -.7, 0), 205)
with group("N_lamp", (.55, .62, .775), 160):
    P.banker_lamp()
with group("P_phone", (-.55, .62, .775), 25):
    P.telephone()
with group("N_typewriter", (.08, .95, .775), 180):
    P.typewriter()
with group("P_telegram", (-.12, .56, .778), 8):
    grid(lambda u, v: ((u - .5) * .24, (v - .5) * .17, .004 * sin(u * 3) + .002), 8, 6, "d_telegram")
with group("P_newspaper", (.32, .5, .776), -14):
    grid(lambda u, v: ((u - .5) * .3, (v - .5) * .4, .008 + .003 * sin(v * 6)), 6, 10, "d_newspaper")
    box((.3, .4, .007), (0, 0, 0), "paper", bevel=.002)
with group("N_deskbits"):
    for i in range(6):
        box((.21, .297, .003), (-.5 + rnd.uniform(-.01, .01), .95, .776 + i * .003), "paper", bevel=0, rot=(0, 0, rnd.uniform(-9, 9)))
with group("N_mug", (.3, .85, .776), 40):
    P.mug()
with group("N_mints", (-.3, .46, .776)):
    lathe([(0, 0), (.04, 0), (.07, .035), (.066, .036), (.04, .008), (0, .008)], (0, 0, 0), "glass_green", 24)
    for i in range(12):
        sphere(.012, (rnd.uniform(-.035, .035), rnd.uniform(-.035, .035), .02 + rnd.uniform(0, .012)), rnd.choice(["c_f5f0e6_30_0", "c_b02a2a_30_0"]), (1, 1, .7), 10)

with group("B_bookcase", (2.8, .9, 0), -90) as bc:
    P.bookcase()
with group("B_bookcase2", (2.8, -.25, 0), -90):
    P.bookcase()
with group("B_cabinet", (-2.67, 1.9, 0), 90) as fc:
    P.filing_cabinet()
dup(fc, (-2.67, 1.42, 0), 90)
with group("N_radio", (-2.7, 1.42, 1.38), 80):
    P.radio()
with group("N_globe", (-2.68, 1.92, 1.38)):
    P.globe()
with group("B_hatstand", (-2.55, -2.1, 0)):
    P.hatstand()
with group("N_coat", (-2.38, -2.02, 1.66), 100):
    P.coat()
with group("N_hat", (-2.55, -2.1, 1.8), 40):
    P.fedora()
with group("B_radiator", (2.0, 2.46, 0)):
    P.radiator()
with group("B_plant", (-1.75, 2.2, 0)):
    P.plant()
with group("N_fan", (0, -.3, H)):
    P.ceiling_fan()
with group("P_wall_clock", (-2.985, .35, 2.05), 90):
    P.clock_wall()
    P.clock_hands(3, 45)
with group("N_rug"):
    grid(lambda u, v: ((u - .5) * 3.2, -.55 + (v - .5) * 2.3, .012 + .002 * sin(u * 40)), 24, 2, "d_rug")
with group("N_corkboard", (-2.985, -1.0, 1.72), 90):
    card(1.3, .85, (0, -.012, 0), "d_corkboard", rot=(90, 0, 0))
    for s in (-1, 1):
        box((1.4, .03, .05), (0, -.015, s * .45 - .025), "walnut")
        box((.05, .03, .95), (s * .675, -.015, -.475), "walnut", swap=True)
with group("N_certs", (2.985, -1.45, 1.75), -90):
    P.picture(.42, .3, "d_certificate", "c_15100a_40_0", .025)
with group("N_pic2", (1.2, -2.585, 1.75), 180):
    P.picture(.7, .5, "d_citymap", "gold", .045)
with group("B_sidetable", (2.6, -2.15, 0)):
    lathe([(0, 0), (.18, 0), (.16, .03), (.03, .08), (.025, .55), (.05, .6), (.26, .62), (.26, .645), (0, .645)], (0, 0, 0), "mahogany", 36)
with group("P_cat", (2.6, -2.15, .645), -35):
    P.cat()
with group("N_umbrellas", (-.95, -2.35, 0)):
    lathe([(0, 0), (.11, 0), (.12, .02), (.125, .5), (.135, .51), (.12, .51), (.11, .02)], (0, 0, 0), "brass", 28)
    for a, c in ((12, "c_161616_80_0"), (-10, "c_4a1518_80_0")):
        with group("u"):
            lathe([(.004, 0), (.02, .06), (.035, .5), (.022, .62), (.006, .64), (.006, .8)], (0, 0, .04), c, 10, rot=(a, a * .6, 0))
            t = math.radians(a)
            tube([(0, -.84 * sin(t), .86), (0, -.87 * sin(t), .93), (.03, -.87 * sin(t), .96), (.06, -.86 * sin(t), .92)], .009, "mahogany")
# city beyond the glass
with group("N_city", (0, 14, -14)):
    for i in range(26):
        x = -34 + i * 2.8 + rnd.uniform(-.8, .8)
        w, h, y = rnd.uniform(3, 6), rnd.uniform(11, 27), rnd.choice([0, 8, 17, 26])
        box((w, 5, h), (x, y, 0), "building", bevel=0)
        if rnd.random() < .5:
            box((w * .6, 3, h * .12), (x, y, h), "building", bevel=0)
            cyl(.05, 3, (x, y, h * 1.12), "iron", seg=5)
with group("N_neon", (2.9, 8.2, 1.2), 8):
    box((1.5, .25, 3.4), (0, .2, -.2), "c_140c0c_60_0")
    for i, c in enumerate("DINER"):
        text(c, .62, (0, 0, 2.75 - i * .62), "em_neon_red", "Limelight-Regular", .03)
export("office")
