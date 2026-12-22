"""Period props, each modelled for this game. Every function builds at the origin, front facing -Y."""
from nb import *

BLACK = "bakelite"


def books(x0, x1, y, z, depth=.2, hmax=.27, fill=.93):
    x = x0
    cols = ["c_5a1f1a_70_0", "c_1f3a2e_70_0", "c_2a2f4a_70_0", "c_6b4a22_70_0", "c_3a2418_70_0", "c_7a6a4a_80_0", "c_401f35_70_0"]
    while x < x0 + (x1 - x0) * fill:
        t, h, d = rnd.uniform(.022, .05), rnd.uniform(.72, 1) * hmax, rnd.uniform(.8, 1) * depth
        c = rnd.choice(cols)
        lean = rnd.choice([0] * 7 + [5])
        box((t * .94, d, h), (x + t / 2 + lean * .002, y - depth / 2 + d / 2, z), c, bevel=.004, rot=(0, lean, 0))
        for b in (.14, .8):
            box((t * .98, d * 1.004, .006), (x + t / 2, y - depth / 2 + d / 2 - .001, z + h * b), "gold", bevel=0, rot=(0, lean, 0))
        x += t + .002 + lean * .003


def bookcase(w=1.1, h=2.1, d=.3, rows=5):
    for x in (-w / 2 + .02, w / 2 - .02):
        box((.04, d, h), (x, 0, 0), "walnut", swap=True)
    box((w, .015, h), (0, d / 2 - .01, 0), "walnut", swap=True, bevel=0)
    box((w + .08, d + .05, .05), (0, -.01, h), "walnut", bevel=.012)
    box((w, d, .1), (0, 0, 0), "walnut")
    sh = (h - .12) / rows
    for i in range(rows):
        z = .1 + i * sh
        box((w - .06, d - .02, .025), (0, 0, z), "walnut")
        books(-w / 2 + .05, w / 2 - .06, .0, z + .026, d * .75, sh - .08, rnd.uniform(.6, .97))


def desk(w=1.75, d=.85, h=.77):
    box((w, d, .045), (0, 0, h - .045), "mahogany", bevel=.014)
    box((w - .3, d - .26, .004), (0, 0, h), "leather_green", bevel=.001)
    for s in (-1, 1):
        x = s * (w / 2 - .24)
        box((.42, d - .08, h - .12), (x, 0, .075), "mahogany", swap=True, bevel=.008)
        box((.44, d - .06, .075), (x, 0, 0), "mahogany", bevel=.012)
        for i in range(3):
            if s == 1 and i == 2:
                continue
            z = .1 + i * .205
            box((.36, .022, .185), (x, d / 2 - .04, z), "mahogany", bevel=.008)
            tube([(x - .05, d / 2 - .028, z + .1), (x - .05, d / 2 + .0, z + .09), (x + .05, d / 2 + .0, z + .09), (x + .05, d / 2 - .028, z + .1)], .005, "brass")
        for zz in (.12,):
            box((.34, .02, .5), (x, -d / 2 + .04, zz), "mahogany", swap=True, bevel=.01)
    box((w - .9, .02, .5), (0, -d / 2 + .12, .2), "mahogany", bevel=.006)
    box((w - .9, d - .2, .1), (0, 0, h - .15), "mahogany", bevel=.004)


def desk_drawer():
    box((.36, .022, .185), (0, 0, 0), "mahogany", bevel=.008)
    box((.32, .4, .012), (0, -.2, .02), "walnut", bevel=0)
    for x in (-.16, .16):
        box((.012, .4, .13), (x, -.2, .02), "walnut", bevel=0)
    box((.13, .018, .055), (0, .016, .065), "brass", bevel=.006)
    for x in (-.035, 0, .035):
        cyl(.015, .02, (x, .017, .0925), "steel", rot=(-90, 0, 0), seg=16, bevel=.002)


def armchair():
    m = "leather_brown"
    box((.66, .62, .2), (0, 0, .2), m, bevel=.05, seg=4)
    box((.5, .56, .15), (0, -.04, .38), m, bevel=.055, seg=5)
    def back(u, v):
        x = (u - .5) * .62
        return (x, .22 + .1 * v + .02 * sin(v * 9), .4 + v * .52 - .05 * (2 * u - 1) ** 4)
    loft([ellipse(0, .24 + .11 * t, .36 + .56 * t, .33 - .03 * t ** 4, .09 - .03 * t, 28, 3.5) for t in (0, .2, .4, .6, .8, .93, 1)], m, subsurf=1)
    for i in range(3):
        for j in range(3 - i % 2):
            z = .56 + i * .13
            sphere(.012, ((j - (2 - i % 2) / 2) * .16, .25 + .11 * (z - .36) / .56 - .083 + .03 * (z - .36) / .56, z), m, (1, .5, 1), 12)
    for s in (-1, 1):
        loft([ellipse(s * .35, 0, z, .07 + b, .32, 24, 4) for z, b in ((.18, -.005), (.4, 0), (.52, .006), (.6, .024), (.64, .015), (.655, -.03))], m, subsurf=1)
        for i in range(9):
            sphere(.007, (s * .35, -.325, .22 + i * .042), "brass", (1, .5, 1), 8)
    for x in (-.27, .27):
        for y in (-.24, .24):
            lathe([(.016, 0), (.028, .05), (.032, .14), (.03, .2)], (x, y, 0), "mahogany", 14)


def swivel_chair():
    for i in range(5):
        a = tau * i / 5
        tube([(0, 0, .1), (.14 * cos(a), .14 * sin(a), .1), (.28 * cos(a), .28 * sin(a), .055)], .018, "walnut")
        sphere(.028, (.28 * cos(a), .28 * sin(a), .028), "iron", seg=12)
    cyl(.025, .3, (0, 0, .1), "steel")
    box((.5, .48, .09), (0, 0, .41), "leather_green", bevel=.04, seg=4)
    loft([ellipse(0, -.26 - .05 * t, .56 + .5 * t, .24 - .03 * t ** 3, .035, 24, 4) for t in (0, .1, .5, .9, 1)], "leather_green", subsurf=1)
    for s in (-1, 1):
        tube([(s * .24, -.24, .72), (s * .29, -.1, .7), (s * .29, .12, .68), (s * .26, .16, .55), (s * .22, .1, .44)], .016, "walnut")
        tube([(s * .1, -.2, .43), (s * .1, -.3, .5), (s * .1, -.3, .68)], .012, "steel")


def banker_lamp():
    lathe([(0, 0), (.085, 0), (.085, .012), (.07, .022), (.03, .03), (.012, .05), (.01, .16), (.016, .18), (.01, .2), (.01, .3), (0, .3)], (0, 0, 0), "brass", 32)
    tube([(-.08, 0, .27), (-.05, 0, .31), (0, 0, .315), (.05, 0, .31), (.08, 0, .27)], .005, "brass")
    ring = lambda x, s: [(x, .085 * s * cos(a), .27 + .075 * s * sin(a)) for a in [pi * i / 14 for i in range(15)]]
    loft([ring(-.14, .55), ring(-.135, .85), ring(-.12, 1), ring(.12, 1), ring(.135, .85), ring(.14, .55)], "glass_green", closed=False, caps=False, angle=60)
    cyl(.012, .16, (-.08, 0, .29), "em_warm", rot=(0, 90, 0), seg=12)
    tube([(.03, -.0, .27), (.03, 0, .2)], .0015, "brass", 6)


def telephone():
    loft([ellipse(0, 0, z, a, b, 32, 3.2) for z, a, b in ((0, .1, .09), (.012, .102, .092), (.03, .095, .085), (.07, .066, .06), (.1, .05, .042), (.108, .045, .036))], BLACK, angle=50)
    M = (0, -.052, .062)
    cyl(.047, .008, M, "chrome", rot=(58, 0, 0), seg=32, bevel=.002)
    cyl(.044, .003, (0, -.0585, .0665), BLACK, rot=(58, 0, 0), seg=32)
    for i in range(10):
        a = math.radians(60 + i * 28)
        x, y = .032 * cos(a), .032 * sin(a)
        t = math.radians(58)
        cyl(.0065, .002, (x, -.0612 + y * cos(t), .068 + y * sin(t)), "c_e8e0d0_60_0", rot=(58, 0, 0), seg=12)
    for x in (-.045, .045):
        for y in (-.022, .022):
            tube([(x, y, .1), (x, y * 1.1, .128)], .006, BLACK)
    tube([(-.085, 0, .135), (-.06, 0, .153), (0, 0, .158), (.06, 0, .153), (.085, 0, .135)], .012, BLACK, 16)
    for s in (-1, 1):
        lathe([(0, 0), (.026, 0), (.031, .01), (.027, .028), (.012, .038), (0, .04)], (s * .094, 0, .108), BLACK, 24, rot=(0, s * -14, 0))
    pts = [(-.1 - .012 * i + .009 * cos(i * 2.2), .02 + .03 * sin(i * .35) + .009 * sin(i * 2.2), .008 + .0 * i) for i in range(30)]
    tube(pts, .0025, BLACK, 6)


def typewriter():
    m = "c_1b2420_35_20"
    loft([[(x, y, z) for x, y in ((-.17, -.17), (.17, -.17), (.17, .15), (-.17, .15))] for z in (0, .05)], m)
    extrude([(-.17, .05), (-.05, .06), (-.02, .13), (.13, .13), (.15, .05)], .34, (-.17, 0, 0), m, rot=(0, 0, -90), bevel=.012)
    for r in range(4):
        for c in range(10):
            x, y, z = (c - 4.5) * .0285 + (r % 2) * .008, -.145 + r * .027, .06 + r * .014
            cyl(.0105, .005, (x, y, z), "chrome", seg=14)
            cyl(.009, .0065, (x, y, z), "c_efe6cf_50_0", seg=14)
            cyl(.0015, .03, (x, y, z - .03), "steel", seg=5)
    box((.15, .016, .008), (0, -.17, .052), BLACK, bevel=.003)
    cyl(.022, .37, (-.185, .1, .15), "rubber", rot=(0, 90, 0), seg=24)
    for s in (-1, 1):
        cyl(.018, .03, (s * .2 - .015, .1, .15), BLACK, rot=(0, 90, 0), seg=16, bevel=.003)
    tube([(-.19, .08, .16), (-.225, .05, .19), (-.24, .0, .2)], .004, "chrome")
    grid(lambda u, v: ((u - .5) * .21, .115 + .05 * v ** 2, .155 + .2 * v), 1, 10, "d_letter")
    for i in range(20):
        a = math.radians(-60 + i * 6)
        tube([(0, .02, .105), (.06 * sin(a), .02 + .05 * cos(a), .12)], .001, "steel", 5, smooth_path=False)
    for s in (-1, 1):
        lathe([(.0, 0), (.034, 0), (.034, .006), (.0, .006)], (s * .07, .05, .133), "steel", 20)


def fedora(m="c_3b332c_90_0", band="c_15120f_60_0"):
    n = 48
    def ring(rx, ry, z, dent=0, curl=0):
        o = []
        for i in range(n):
            a = tau * i / n
            x, y = rx * cos(a), ry * sin(a)
            zz = z + curl * cos(a) ** 2 - curl * .7 * max(0, -sin(a)) ** 2
            o.append((x * (1 - dent * max(0, -sin(a)) ** 3), y, zz))
        return o
    S = [ring(.15, .17, .012, 0, .035), ring(.148, .168, .016, 0, .037), ring(.12, .14, .008, 0, .018), ring(.088, .108, .004), ring(.086, .106, .03), ring(.084, .103, .07, .08), ring(.078, .098, .105, .28), ring(.066, .09, .118, .45), ring(.04, .07, .112, .5), ring(.012, .04, .098, .5)]
    loft(S, m, caps=True, angle=180)
    loft([ring(.0885, .1085, .006), ring(.0875, .1075, .03), ring(.086, .106, .031)], band, caps=False, angle=60)
    box((.012, .03, .022), (.088, .01, .006), band, bevel=.004)


def coat():
    """Trench coat on a peg, hanging at z=0 downward."""
    m = "c_8a7350_95_0"
    n = 40
    def ring(z, rx, ry, w, ph):
        return [(rx * cos(a) * (1 + w * sin(a * 7 + ph)), -.02 + ry * sin(a) * (1 + w * 1.6 * cos(a * 5 + ph)), z) for a in [tau * i / n for i in range(n)]]
    loft([ring(-.02, .045, .04, 0, 0), ring(-.05, .1, .06, .02, 0), ring(-.1, .19, .08, .03, .2), ring(-.3, .185, .1, .05, .5), ring(-.5, .16, .095, .06, .7), ring(-.54, .16, .095, .06, .7), ring(-.8, .2, .12, .1, 1), ring(-1.1, .235, .14, .13, 1.2)], m, angle=180)
    loft([ring(-.49, .168, .103, .05, .7), ring(-.545, .168, .103, .05, .7)], "c_6d5a3c_80_0", caps=False)
    box((.05, .012, .05), (0, -.128, -.545), "brass", bevel=.005)
    for s in (-1, 1):
        tube([(s * .16, -.02, -.1), (s * .215, -.03, -.25), (s * .23, -.05, -.45), (s * .215, -.07, -.64)], .052, m, 16, radii=[1.1, 1.05, .95, .85])
        extrude([(0, 0), (s * .1, -.02), (s * .12, -.1), (s * .07, -.13), (s * .08, -.18), (.0, -.3)], .012, (0, -.115, -.04), m, bevel=.004)
        for z in (-.36, -.62, -.72):
            cyl(.011, .008, (s * .045, -.125, z), "c_3a2a1a_40_0", rot=(90, 0, 0), seg=14)


def hatstand():
    lathe([(.0, 0), (.2, 0), (.2, .02), (.17, .035), (.04, .06), (.024, .1), (.03, .2), (.02, .25), (.019, 1.0), (.028, 1.03), (.019, 1.06), (.018, 1.72), (.03, 1.76), (.02, 1.8), (.0, 1.84)], (0, 0, 0), "mahogany", 24)
    for i in range(6):
        a = tau * i / 6
        c, s = cos(a), sin(a)
        tube([(0, 0, 1.62), (.09 * c, .09 * s, 1.6), (.17 * c, .17 * s, 1.66), (.19 * c, .19 * s, 1.74)], .01, "mahogany")
        sphere(.016, (.19 * c, .19 * s, 1.745), "mahogany", seg=12)


def filing_cabinet(n=4):
    m = "painted_green"
    h = n * .33 + .06
    box((.46, .62, h), (0, 0, 0), m, bevel=.008)
    for i in range(n):
        z = .045 + i * .33
        box((.42, .02, .305), (0, -.315, z), m, bevel=.007)
        box((.09, .006, .045), (0, -.327, z + .2), "brass", bevel=.002)
        box((.076, .004, .032), (0, -.3295, z + .2065), "paper", bevel=0)
        tube([(-.05, -.325, z + .12), (-.045, -.352, z + .115), (.045, -.352, z + .115), (.05, -.325, z + .12)], .006, "brass")


def radio():
    n = 20
    arch = [(-.15, 0)] + [(.15 * -cos(pi * i / n), .2 + .17 * sin(pi * i / n) ** .9) for i in range(n + 1)] + [(.15, 0)]
    extrude(arch, .22, (0, -.11, .012), "walnut", bevel=.008)
    box((.34, .25, .02), (0, 0, 0), "walnut", bevel=.006)
    extrude([(x * .78, .13 + (z - .1) * .75 if z > .1 else .13) for x, z in arch], .006, (0, -.114, .01), "c_a07b45_95_0", bevel=.001)
    for x in (-.05, 0, .05):
        tube([(x, -.12, .15), (x, -.12, .33 - abs(x) * .4)], .006, "walnut", smooth_path=False)
    card(.09, .04, (0, -.1125, .1), "em_dial", rot=(90, 0, 0))
    for x in (-.08, .0, .08):
        cyl(.014, .018, (x, -.108, .055), "walnut", rot=(90, 0, 0), seg=16, bevel=.003)


def clock_wall(r=.17):
    lathe([(0, 0), (r, 0), (r + .02, .012), (r + .018, .035), (r - .005, .045), (r - .012, .03), (0, .03)], (0, 0, 0), "mahogany", 48, rot=(90, 0, 0))
    card(r * 1.93, r * 1.93, (0, -.032, 0), "d_clockface", rot=(90, 0, 0))


def clock_hands(hh, mm, r=.17):
    for ang, ln, w in (((hh % 12 + mm / 60) * 30, r * .5, .012), (mm * 6, r * .78, .008)):
        a = math.radians(ang)
        extrude([(-w * .6, -ln * .15), (w * .6, -ln * .15), (w * .5, ln * .8), (0, ln), (-w * .5, ln * .8)], .002, (0, -.04, 0), "c_101010_40_0", rot=(0, ang, 0))
    cyl(.008, .006, (0, -.037, 0), "brass", rot=(90, 0, 0), seg=12)


def mantel_clock(num):
    """Numbered clocks: the set in the manager's office has one missing."""
    n = 16
    arch = [(-.07, 0)] + [(-.07 * cos(pi * i / n), .1 + .07 * sin(pi * i / n)) for i in range(n + 1)] + [(.07, 0)]
    extrude(arch, .07, (0, -.035, .015), "mahogany", bevel=.006)
    box((.18, .1, .018), (0, 0, 0), "mahogany", bevel=.005)
    cyl(.05, .006, (0, -.034, .11), "brass", rot=(90, 0, 0), seg=32, bevel=.002)
    card(.09, .09, (0, -.0415, .11), "d_clockface", rot=(90, 0, 0))
    if num:
        cyl(.013, .004, (0, -.036, .037), "brass", rot=(90, 0, 0), seg=20)
        text(str(num), .018, (0, -.0405, .037), "c_1a1208_50_0", "QuillSans", .0008)


def timer():
    """Clockwork timer switch: matches the mantel clock set, number 7."""
    mantel_clock(0)
    for ang, ln in ((270, .022), (0, .034)):
        extrude([(-.0025, 0), (.0025, 0), (0, ln)], .001, (0, -.043, .11), "c_101010_40_0", rot=(0, ang, 0))
    for s in (-1, 1):
        cyl(.007, .02, (s * .05, .035, .06), "brass", rot=(-90, 0, 0), seg=12)
        tube([(s * .05, .05, .06), (s * .06, .09, .04), (s * .09, .1, .0), (s * .13, .08, -.02)], .004, "c_8a1a12_50_0" if s > 0 else "bakelite", 8)
    cyl(.022, .003, (0, .035, .11), "brass", rot=(-90, 0, 0), seg=24)
    text("BELL & HOLLIS", .011, (0, .0362, .145), "gold", "QuillSans", .0006, rot=(90, 0, 180))
    text("No. 7", .024, (0, .0385, .11), "c_1a1208_50_0", "Limelight-Regular", .0006, rot=(90, 0, 180))
    tube([(0, .036, .06), (0, .055, .06)], .003, "brass")
    for s in (-1, 1):
        lathe([(0, 0), (.009, .001), (.009, .004), (0, .005)], (s * .009, .055, .06), "brass", 14, rot=(-90, 0, 0))


def radiator(n=10):
    for i in range(n):
        x = (i - (n - 1) / 2) * .065
        for y in (-.045, .045):
            tube([(x, y, .1), (x, y, .62)], .02, "painted_cream", 12, smooth_path=False)
        for z in (.1, .36, .62):
            tube([(x, -.05, z), (x, .05, z)], .024, "painted_cream", 12, smooth_path=False)
    for z in (.1, .62):
        tube([(-n * .0325, 0, z), (n * .0325, 0, z)], .016, "painted_cream", smooth_path=False)
    for s in (-1, 1):
        box((.03, .1, .1), (s * n * .026, 0, 0), "painted_cream")


def cat():
    """Biscuit, the theatre cat, sitting. Faces -Y."""
    m = "cat_fur"
    S = [(0, .02, .0, .075, .1), (0, .02, .03, .092, .118), (0, .03, .08, .09, .11), (0, .02, .14, .074, .09), (0, .0, .2, .062, .073), (0, -.018, .245, .053, .06), (0, -.03, .28, .042, .046), (0, -.034, .3, .034, .036)]
    loft([ellipse(x, y, z, a, b, 28) for x, y, z, a, b in S], m, subsurf=1, angle=180)
    sphere(.056, (0, -.05, .335), m, (1.05, .95, .88), 28)
    sphere(.026, (0, -.098, .318), m, (1.15, .8, .75), 18)
    sphere(.006, (0, -.119, .325), "c_8a4a4a_50_0", (1.3, .7, .8), 10)
    for s in (-1, 1):
        lathe([(.026, 0), (.021, .02), (.011, .04), (0, .052)], (s * .034, -.045, .368), m, 14, rot=(0, s * 14, 0), scale=(1, .5, 1), angle=180)
        lathe([(.017, 0), (.012, .018), (0, .036)], (s * .035, -.053, .371), "c_a06a62_80_0", 10, rot=(0, s * 14, 0), scale=(1, .4, 1), angle=180)
        sphere(.0145, (s * .024, -.09, .343), "em_cat", (1, .7, 1), 16)
        sphere(.008, (s * .0245, -.0965, .343), "c_050505_10_0", (.42, .6, 1.1), 12)
        tube([(s * .035, -.05, .17), (s * .036, -.075, .09), (s * .034, -.085, .02)], .021, m, 14, radii=[1.1, .85, .8])
        sphere(.024, (s * .034, -.1, .014), "c_e8dcc8_90_0", (.9, 1.25, .6), 14)
        sphere(.055, (s * .068, .03, .05), m, (.6, 1.2, .95), 18)
        for k in (-1, 0, 1):
            tube([(s * .018, -.115, .318), (s * .05, -.118, .32 + k * .008), (s * .075, -.108, .316 + k * .014)], .0006, "c_e8dcc8_60_0", 4)
    tube([(0, .11, .03), (.06, .14, .025), (.13, .08, .022), (.14, -.02, .022), (.09, -.09, .024), (.03, -.13, .024)], .019, m, 14, radii=[1, 1, 1, .95, .85, .5])
    lathe([(.044, 0), (.0465, .004), (.0465, .012), (.044, .016)], (0, -.034, .275), "c_8a1a1a_60_0", 24)
    sphere(.009, (0, -.082, .272), "gold", seg=12)


def crate(s=.6):
    for x in (-1, 1):
        for y in (-1, 1):
            box((.06, .06, s), (x * (s / 2 - .03), y * (s / 2 - .03), 0), "crate", swap=True)
    for a in range(4):
        for i in range(4):
            z = .01 + i * (s / 4)
            p = (0, -s / 2, z) if a == 0 else (0, s / 2, z) if a == 1 else (-s / 2, 0, z) if a == 2 else (s / 2, 0, z)
            box((s, .02, s / 4 - .015) if a < 2 else (.02, s, s / 4 - .015), p, "crate", bevel=.004)
    for i in range(4):
        box((s / 4 - .01, s, .02), ((i - 1.5) * s / 4, 0, s), "crate", bevel=.004, swap=True)


def bin_can():
    lathe([(0, 0), (.21, 0), (.215, .02), (.24, .6), (.25, .61), (.25, .63), (.235, .63), (.23, .6)], (0, 0, 0), "corrugated", 32)
    lathe([(.255, .6), (.262, .64), (.24, .66), (.1, .71), (0, .715)], (0, 0, .015), "corrugated", 32)
    tube([(-.07, 0, .725), (-.05, 0, .77), (.05, 0, .77), (.07, 0, .725)], .008, "iron")


def sconce():
    lathe([(0, 0), (.05, .0), (.055, .015), (.03, .03), (0, .035)], (0, 0, 0), "gold", 24, rot=(90, 0, 0), scale=(1, 1.7, 1))
    tube([(0, -.02, -.02), (0, -.1, -.05), (0, -.13, 0), (0, -.13, .03)], .008, "gold")
    for i in range(5):
        a = math.radians(-60 + i * 30)
        extrude([(-.018, 0), (.018, 0), (.045, .16 - abs(i - 2) * .02), (0, .2 - abs(i - 2) * .025), (-.045, .16 - abs(i - 2) * .02)], .004, (.06 * sin(a), -.1 - .07 * cos(a), .03), "glass_frosted_warm", rot=(-8, 0, math.degrees(a)))
    sphere(.025, (0, -.12, .08), "em_warm", seg=14)


def ceiling_fan():
    cyl(.015, .35, (0, 0, -.35), "brass")
    lathe([(0, 0), (.06, .01), (.09, .05), (.09, .1), (.05, .13), (0, .14)], (0, 0, -.45), "brass", 28)
    for i in range(4):
        a = i * 90
        box((.55, .13, .012), (.38 * cos(math.radians(a)), .38 * sin(math.radians(a)), -.4), "walnut", rot=(9, 0, a), bevel=.004)


def mug(m="c_e6dcc6_30_0"):
    lathe([(0, 0), (.034, 0), (.038, .005), (.039, .09), (.0365, .092), (.034, .085), (.033, .008), (0, .008)], (0, 0, 0), m, 28)
    cyl(.0338, .001, (0, 0, .07), "c_1c0f07_10_0", seg=24)
    tube([(.037, 0, .075), (.062, 0, .07), (.064, 0, .035), (.037, 0, .02)], .005, m)


def picture(w, h, img, frame="gold", bw=.05):
    card(w, h, (0, -.012, 0), img, rot=(90, 0, 0))
    for s in (-1, 1):
        box((w + 2 * bw, .035, bw), (0, -.015, s * (h + bw) / 2 - bw / 2), frame, bevel=.012)
        box((bw, .035, h + 2 * bw), (s * (w + bw) / 2, -.015, -h / 2 - bw), frame, bevel=.012, swap=True)


def globe():
    lathe([(0, 0), (.1, 0), (.1, .015), (.03, .03), (.012, .06), (.012, .1)], (0, 0, 0), "mahogany", 24)
    sphere(.13, (0, 0, .25), "d_globe", seg=36)
    tube([(.0, 0, .1), (.13, 0, .15), (.155, 0, .25), (.11, 0, .36), (.03, 0, .395)], .006, "brass")


def plant():
    lathe([(0, 0), (.11, 0), (.15, .25), (.165, .26), (.165, .29), (.145, .29), (.14, .24), (0, .24)], (0, 0, 0), "c_7a3b22_80_0", 28)
    for i in range(16):
        a = i * 2.4
        L = rnd.uniform(.45, .85)
        up = rnd.uniform(.5, 1.0)
        w = .045
        def leaf(u, v, a=a, L=L, up=up):
            r = .03 + L * .75 * u
            z = .25 + up * L * u * 1.6 - L * 1.0 * u ** 2.4
            o = (v - .5) * 2 * w * sin(pi * min(1, u * .95 + .05)) ** .7
            return (r * cos(a) - o * sin(a), r * sin(a) + o * cos(a), z - abs(o) * .4)
        grid(leaf, 9, 2, "leaf")
