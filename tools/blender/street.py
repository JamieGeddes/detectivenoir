import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
reset()


def car(paint="c_0f1a24_18_35"):
    """1940s saloon, nose towards +X."""
    def sec(x, hw, z0, z1, p=3.0, n=28):
        return [(x, y, z) for (y, z, _) in [(q[0], q[1], 0) for q in ellipse(0, (z0 + z1) / 2, 0, hw, (z1 - z0) / 2, n, p)]]
    loft([sec(x, w, a, b, p) for x, w, a, b, p in (
        (-2.42, .3, .55, .72, 2), (-2.34, .55, .45, .85, 2.3), (-2.05, .72, .36, .98, 2.6), (-1.5, .82, .3, 1.04, 3.2), (-.6, .85, .28, 1.05, 3.6),
        (.4, .84, .28, 1.05, 3.6), (.85, .74, .3, 1.06, 3.2), (1.4, .56, .32, 1.07, 2.8), (2.0, .43, .34, 1.02, 2.6), (2.25, .34, .38, .94, 2.4), (2.34, .2, .5, .82, 2))], paint, subsurf=1, angle=180)
    cab = lambda g=0: [ellipse(cx, 0, z, rx + g, ry + g, 36, p) for z, cx, rx, ry, p in ((.98, -.62, 1.5, .8, 2.7), (1.12, -.64, 1.36, .775, 2.8), (1.3, -.68, 1.16, .72, 2.8), (1.45, -.72, .96, .65, 2.7), (1.56, -.74, .72, .52, 2.5), (1.62, -.75, .4, .3, 2.2), (1.635, -.75, .08, .06, 2))]
    loft(cab(), paint, subsurf=1, angle=180)
    g = cab(.007)[1:4]
    loft(g, "glass_black", caps=False, angle=180)
    for x, w in ((.42, .06), (-.42, .07), (-1.42, .1)):
        for s in (-1, 1):
            tube([(x + .04, s * .79, 1.08), (x - .02, s * .745, 1.28), (x - .1, s * .665, 1.47)], w * .45, paint, 8)
    tube([(.69, 0, 1.1), (.43, 0, 1.31), (.2, 0, 1.47)], .02, paint, 8)
    for x in (-1.5, 1.52):
        for s in (-1, 1):
            loft([ellipse(x + dx, s * .74, z, rx, ry, 28, 2.3) for z, dx, rx, ry in ((.3, -.05, .66, .15), (.45, -.04, .64, .19), (.6, -.02, .56, .195), (.72, 0, .43, .17), (.8, .02, .26, .11), (.825, .03, .08, .04))], paint, subsurf=1, angle=180)
            wy = s * .8
            lathe([(.2, -.09), (.31, -.1), (.345, -.06), (.35, 0), (.345, .06), (.31, .1), (.2, .09)], (x, wy, .35), "rubber", 36, rot=(90, 0, 0))
            lathe([(0, .1), (.05, .115), (.09, .1), (.15, .085), (.2, .1), (.21, .08)][::-1] if s < 0 else [(.21, -.08), (.2, -.1), (.15, -.085), (.09, -.1), (.05, -.115), (0, -.1)], (x, wy, .35), "chrome", 32, rot=(90, 0, 0))
            lathe([(.215, s * -.101), (.285, s * -.103)], (x, wy, .35), "c_cfc8b8_50_0", 36, rot=(90, 0, 0))
    for s in (-1, 1):
        box((1.75, .2, .05), (0, s * .84, .3), "rubber", bevel=.015)
        for x in (.36, -.44, -1.1):
            tube([(x, s * .856, .42), (x, s * .857, .7), (x, s * .835, .98)], .004, "c_020203_60_0", 4)
        for x in (.12, -.62):
            tube([(x, s * .862, .92), (x + .03, s * .885, .93), (x + .15, s * .885, .93)], .011, "chrome", 8)
        tube([(-2.0, s * .75, .87), (-.6, s * .865, .87), (.8, s * .77, .87), (2.0, s * .45, .87)], .008, "chrome", 6)
        lathe([(0, 0), (.06, .0), (.1, .05), (.115, .12), (.112, .135), (.1, .137)], (1.9, s * .6, .78), "chrome", 28, rot=(0, 90, 0))
        lathe([(0, .02), (.07, .015), (.1, 0)][::-1], (2.035, s * .6, .78), "em_headlamp", 24, rot=(0, 90, 0))
        sphere(.05, (-2.12, s * .72, .72), "em_red", (.7, 1, 1), 16)
    for i in range(11):
        y = (i - 5) * .052
        zt = .93 - abs(i - 5) * .022
        tube([(2.32 - abs(y) * .35, y, .47), (2.36 - abs(y) * .35, y, .7), (2.27 - abs(y) * .35, y, zt)], .011, "chrome", 8)
    for x, s in ((2.5, 1), (-2.55, -1)):
        tube([(x - s * .22, -.86, .42), (x - s * .05, -.62, .42), (x, 0, .42), (x - s * .05, .62, .42), (x - s * .22, .86, .42)], .045, "chrome", 14)
        for y in (-.35, .35):
            box((.07, .06, .2), (x - s * .01, y, .33), "chrome", bevel=.025)
    box((.01, .42, .11), (2.56, 0, .37), "c_0a0a0a_40_0", bevel=.004)
    text("QUILL 9", .085, (2.567, 0, .425), "c_e8e8e0_50_0", "QuillSans", .001, rot=(90, 0, 90))


def lamp():
    lathe([(0, 0), (.2, 0), (.2, .1), (.15, .14), (.13, .5), (.15, .54), (.09, .62), (.06, .8), (.05, 2.0), (.065, 2.04), (.05, 2.08), (.042, 3.6), (.07, 3.65), (.04, 3.72), (.09, 3.8), (.1, 3.83)], (0, 0, 0), "iron", 20)
    for s in (-1, 1):
        tube([(0, 0, 3.4), (s * .28, 0, 3.42), (s * .33, 0, 3.5)], .018, "iron", 8)
    lathe([(.1, 3.83), (.17, 4.25)], (0, 0, 0), "glass_frosted_warm", 6, angle=10)
    lathe([(.2, 4.25), (.2, 4.28), (.1, 4.42), (.04, 4.46), (.05, 4.5), (0, 4.58)], (0, 0, 0), "iron", 6, angle=10)
    sphere(.075, (0, 0, 4.05), "em_warm", (1, 1, 1.4), 14)


def window(w=1.0, h=1.6, lit="glass_dark"):
    box((w + .3, .16, .12), (0, -.04, -.12), "limestone", bevel=.015)
    box((w + .3, .12, .2), (0, -.02, h), "limestone", bevel=.015)
    for s in (-1, 1):
        box((.07, .1, h), (s * (w / 2 - .035), .04, 0), "white_paint", bevel=.008)
    for z in (0, h / 2 - .03, h - .07):
        box((w, .08, .07), (0, .05, z), "white_paint", bevel=.008)
    box((.03, .05, h), (0, .06, 0), "white_paint", bevel=0)
    box((w, .02, h), (0, .12, 0), lit, bevel=0)


with group("N_win_dark") as WD:
    window()
with group("N_win_lit") as WL:
    window(lit="em_window")
WD.ob.location = WL.ob.location = (0, 0, -30)


def facade(name, x0, x1, y, floors, brick, sgn=-1, z0=4.0, shop=None):
    """Brick block whose front is at y, facing sgn*Y. Ground floor is a shopfront or plain."""
    w = x1 - x0
    h = z0 + floors * 3.0 + .7
    cx = (x0 + x1) / 2
    with group("S_wall_" + name):
        box((w, 6, h - z0), (cx, y - sgn * 3, z0), brick, bevel=0)
        if not shop:
            box((w, 6, z0), (cx, y - sgn * 3, 0), brick, bevel=0)
            box((w, .12, .9), (cx, y + sgn * .03, 0), "limestone", bevel=.02)
        box((w + .1, .5, .3), (cx, y + sgn * .1, h - .3), "limestone", bevel=.04)
        box((w + .2, .75, .14), (cx, y + sgn * .15, h), "limestone", bevel=.03)
        box((w, .2, .22), (cx, y + sgn * .06, z0 - .1), "limestone", bevel=.03)
        for i in range(int(w / .5)):
            box((.14, .3, .2), (x0 + .25 + i * .5, y + sgn * .22, h - .5), "limestone", bevel=.02)
    n = max(1, int(w / 2.1))
    for f in range(floors):
        for i in range(n):
            x = x0 + (i + .5) * w / n
            dup(WL if rnd.random() < .33 else WD, (x, y + sgn * .02, z0 + .85 + f * 3), 0 if sgn < 0 else 180)
    if shop:
        with group("S_wall_shop" + name, (cx, y, 0), 0 if sgn < 0 else 180):
            shopfront(w, *shop)


def goods(title, x0, x1):
    """Window display and back shelves to suit the shop."""
    for z in (1.35, 2.0, 2.65):
        box((x1 - x0, .22, .03), ((x0 + x1) / 2, 1.16, z), "walnut", bevel=0)
    def at(fn, x, y, z, r=0, k=1):
        with group("g", (x, y, z), r, k): fn()
    n = int((x1 - x0) / .62)
    for i in range(n):
        x = x0 + .4 + i * (x1 - x0 - .7) / max(1, n - 1)
        if title == "BOOKS":
            for z in (1.37, 2.02, 2.67): P.books(x - .28, x + .28, 1.15, z, .18, .3, .95)
            box((.24, .2, .32), (x, .55, .64), rnd.choice(["c_5a1f1a_70_0", "c_1f3a2e_70_0", "c_2a2f4a_70_0"]), rot=(-14, 0, rnd.uniform(-10, 10)))
        elif title == "HATS":
            for z in (1.37, 2.02, 2.67): at(lambda: P.fedora(rnd.choice(["c_3b332c_90_0", "c_1c1c22_90_0", "c_5a2a1a_90_0", "c_5a5a4a_90_0"])), x, 1.1, z, rnd.uniform(-30, 30), .8)
            cyl(.02, .25 + .2 * (i % 2), (x, .55, .64), "brass", seg=10); at(lambda: P.fedora(rnd.choice(["c_7a6a52_90_0", "c_2a3040_90_0", "c_4a1a1e_90_0"])), x, .55, .89 + .2 * (i % 2), 20)
        elif title.startswith("THE BEAN"):
            for z in (1.37, 2.02, 2.67):
                for q in (-.15, .1): at(lambda: P.mug(rnd.choice(["c_e6dcc6_30_0", "c_6a2020_30_0", "c_2a4a5a_30_0"])), x + q, 1.12, z, rnd.uniform(0, 360), 1.3)
            lathe([(0, 0), (.09, 0), (.03, .03), (.025, .16), (.16, .18), (.16, .195), (0, .195)], (x, .5, .64), "c_dfe6ea_15_0", 24)
            for q in range(6): a = tau * q / 6; sphere(.05, (x + .09 * cos(a), .5 + .09 * sin(a), .865), "c_9a5f2a_70_0", (1, 1, .7), 12)
        elif title.startswith("MUSIC"):
            for z in (1.37, 2.02, 2.67): P.books(x - .25, x + .25, 1.15, z, .18, .3, .7)
            lathe([(0, 0), (.2, 0), (.2, .02), (0, .02)], (x, .6, .64), "walnut", 24); lathe([(.02, .0), (.03, .2), (.08, .35), (.22, .5), (.23, .51)], (x, .6, .66), "brass", 24, rot=(-22, 0, 0))
        else:
            at([lambda: P.mantel_clock(0), P.radio, P.globe][i % 3], x, 1.12, 1.37); at([P.globe, lambda: P.mantel_clock(0), P.radio][i % 3], x, 1.12, 2.02, 0, .9); at([P.radio, P.globe, lambda: P.mantel_clock(0)][i % 3], x, 1.12, 2.67, 0, .9)


def shopfront(w, title, paint, awning=None):
    """Front faces -Y with a recessed door on the right."""
    dw = 1.3
    gx0, gx1 = -w / 2 + .35, w / 2 - dw - .35
    for x in (-w / 2 + .15, gx1 + .1, w / 2 - .15):
        box((.3, .3, 3.3), (x, .1, 0), paint, bevel=.02)
        box((.36, .36, .3), (x, .1, 0), paint, bevel=.03)
        box((.36, .36, .14), (x, .1, 3.12), paint, bevel=.03)
    box((w, .35, .7), (0, .08, 3.25), paint, bevel=.03)
    text(title, .42, (0, -.1, 3.6), "gold", "Limelight-Regular", .012)
    box((gx1 - gx0, .25, .6), ((gx0 + gx1) / 2, .1, 0), paint, bevel=.02)
    box((gx1 - gx0 - .3, .02, .36), ((gx0 + gx1) / 2, -.03, .12), paint, bevel=.012)
    box((gx1 - gx0, .01, 2.65), ((gx0 + gx1) / 2, .1, .6), "glass", bevel=0)
    for i in range(1, 3):
        box((.04, .06, 2.65), (gx0 + (gx1 - gx0) * i / 3, .1, .6), paint, bevel=.006)
    box((gx1 - gx0, .06, .05), ((gx0 + gx1) / 2, .1, 2.6), paint, bevel=.006)
    box((gx1 - gx0, 1.1, .04), ((gx0 + gx1) / 2, .7, .6), "walnut", bevel=0)
    box((w, .05, 3.3), (0, 1.3, 0), "em_shop", bevel=0)
    for x in (-w / 2 + .05, w / 2 - .05, gx1 + .1):
        box((.06, 1.2, 3.3), (x, .7, 0), "plaster_cream", bevel=0)
    box((w, 1.3, .05), (0, .7, 3.28), "plaster_cream", bevel=0)
    goods(title, gx0, gx1)
    with group("d", (w / 2 - dw + .02, .35, 0)):
        P.door(dw - .35, 2.5, paint, "glass_frosted_warm")
    box((dw - .3, .06, .7), (w / 2 - dw / 2 - .15, .36, 2.52), "glass_frosted_warm", bevel=0)
    if awning:
        n = 14
        for i in range(n):
            x0 = -w / 2 + .2 + (w - .4) * i / n
            ww = (w - .4) / n
            c = awning if i % 2 else "c_cfc4a8_90_0"
            grid(lambda u, v, x0=x0: (x0 + ww * u, -.08 - 1.25 * min(v / .85, 1), 3.2 - .75 * min(v / .85, 1) - .22 * max(0, v - .85) / .15 - .03 * sin(pi * u) * (v > .85)), 6, 8, c, angle=30)


# ---------- ground ----------
with group("S_floor_road"):
    box((60, 8, .2), (0, 0, -.2), "asphalt_wet", bevel=0)
with group("S_floor_pave"):
    for s in (-1, 1):
        box((60, 3.2, .3), (0, s * 5.6, -.2), "paving_wet", bevel=0)
        for i in range(40):
            box((1.48, .25, .32), (-29.6 + i * 1.5, s * 3.95, -.2), "concrete_wet", bevel=.025)
with group("S_floor_alley"):
    box((4, 12, .3), (8.75, 13, -.2), "cobble_wet", bevel=0)
with group("N_manhole", (-3, -1, .0)):
    cyl(.38, .012, (0, 0, 0), "iron", seg=36, bevel=.004)
    for i in range(5):
        for j in range(5):
            if (i - 2) ** 2 + (j - 2) ** 2 < 7:
                box((.08, .08, .008), ((i - 2) * .13, (j - 2) * .13, .01), "iron", bevel=.003)
with group("N_tram"):
    for y in (-.72, .72):
        for dy in (-.03, .03):
            box((60, .025, .012), (0, y + dy, 0), "steel", bevel=0)

# ---------- buildings ----------
facade("n1", -26, -18.5, 7, 3, "brick_brown", shop=("BOOKS", "painted_green", "c_244033_90_0"))
facade("n2", -18.4, -7.2, 7, 4, "brick_red", shop=("THE BEAN & BUN CAFE", "c_3d1512_40_0", "c_6b1a1a_90_0"))
facade("n4", 10.6, 17, 7, 4, "brick_dark", shop=("HATS", "c_14202e_40_0", "c_1f3450_90_0"))
facade("n5", 17.1, 26, 7, 3, "brick_red")
facade("s1", -26, -16, -7, 4, "brick_dark", 1)
facade("s2", -15.9, -7, -7, 3, "brick_red", 1, shop=("PAWNBROKER", "c_1c1712_40_0", "c_3b2a4a_90_0"))
facade("s3", -6.9, 3, -7, 5, "brick_brown", 1)
facade("s4", 3.1, 12, -7, 3, "brick_red", 1, shop=("MUSIC & PIANOS", "painted_green", None))
facade("s5", 12.1, 26, -7, 4, "brick_dark", 1)
with group("S_wall_alley"):
    box((.3, 12, 13), (10.75, 13, 0), "brick_dark", bevel=0)
    box((4.2, .3, 6), (8.75, 18.6, 0), "brick_brown", bevel=0)
    for x in (-28, 28):
        box((3, 18, 14), (x, 0, 0), "building", bevel=0)
    box((.2, 9, .2), (10.55, 13, 3.4), "limestone")

# ---------- theatre front ----------
with group("S_wall_theatre", (0, 7, 0)):
    L = "limestone"
    for s in (-1, 1):
        box((3.3, 11, 13), (s * 5.35, 5.5, 0), L, bevel=0)
        for i, x in enumerate((3.95, 5.35, 6.75)):
            box((.5, .3, 12.4), (s * x, -.08, 0), L, bevel=.03)
            box((.3, .2, 12.9), (s * x, -.18, 0), L, bevel=.03)
            for k in range(3):
                box((.62 - k * .1, .42 + k * .02, .16), (s * x, -.1, 12.3 + k * .22), L, bevel=.02)
        box((3.5, .5, 1.0), (s * 5.35, -.12, 0), "marble", bevel=.03)
    box((7.5, 11, 9.4), (0, 5.5, 3.6), L, bevel=0)
    box((14.2, .7, .5), (0, -.1, 13), L, bevel=.05)
    for i in range(5):
        box((5 - i * .9, .8, .45), (0, .1, 13.5 + i * .45), L, bevel=.04)
    for i in range(11):
        a = math.radians(-75 + i * 15)
        box((.14, .1, 2.6 - abs(i - 5) * .13), (.3 * sin(a), -.06, 8.6), "gold", bevel=.02, rot=(0, math.degrees(a), 0))
    lathe([(0, 0), (.6, 0), (.6, .1), (.5, .16), (0, .18)], (0, -.05, 8.6), "gold", 40, rot=(90, 0, 0))
    box((7.5, .2, 3.7), (0, 1.8, 0), "plaster_red", bevel=0)
    box((7.4, 2, .05), (0, .9, -.02), "marble", bevel=0)
    box((7.4, 1.8, .06), (0, .9, 3.56), "ceiling", bevel=0)
with group("N_pw_starwin", (0, 6.75, 8.6)):
    star = [((.42 if i % 2 == 0 else .18) * sin(i * pi / 5), (.42 if i % 2 == 0 else .18) * cos(i * pi / 5)) for i in range(10)]
    extrude(star, .08, (0, -.06, 0), "em_neon_blue", bevel=.01)
with group("N_front_doors", (0, 8.6, 0)):
    for i in range(3):
        for s in (0, 1):
            with group("d", (-2.85 + i * 2 + (0 if s == 0 else 1.7), 0, 0), 0):
                box((.84, .05, 2.5), ((.42 if s == 0 else -.42), 0, 0), "mahogany", bevel=.01, swap=True)
                box((.56, .06, 1.7), ((.42 if s == 0 else -.42), 0, .6), "glass_frosted_warm", bevel=.01)
                x = .74 if s == 0 else -.74
                tube([(x, -.02, .9), (x, -.09, .95), (x, -.09, 1.4), (x, -.02, 1.45)], .016, "brass")
                for k in range(5):
                    a = math.radians(-60 + 30 * k)
                    box((.02, .02, .5), ((.42 if s == 0 else -.42) + .02 * sin(a), -.03, .75), "brass", rot=(0, math.degrees(a), 0), bevel=0)
        box((1.86, .1, .14), (-2 + i * 2, 0, 2.5), "brass", bevel=.02)
with group("P_front_door", (0, 8.35, 0)):
    box((1.7, .02, 2.4), (0, .2, .05), "mahogany", bevel=0)
with group("S_marquee", (0, 7, 3.75)):
    prof = [(-4.0, 0), (-4.0, -1.8), (-3.0, -2.9), (3.0, -2.9), (4.0, -1.8), (4.0, 0)]
    def slab(z0, z1, g, m):
        loft([[(x * (1 + g / 4), y * (1 + g / 3), z) for x, y in prof] for z in (z0, z1)], m, angle=20)
    slab(0, .95, 0, "white_paint"); slab(-.1, 0, .06, "gold"); slab(.95, 1.07, .08, "gold"); slab(1.07, 1.15, -.1, "iron")
    for x in (-3, 3):
        tube([(x, -2.2, 1.1), (x, 0, 3.2)], .025, "iron", smooth_path=False)
with group("N_marquee_text", (0, 4.1, 4.2)):
    text("MOONLIGHT REVUE", .44, (0, -.03, .2), "c_8c1414_50_0", "Limelight-Regular", .02)
    text("VIVIENNE VALE  -  ZOLTAN", .27, (0, -.03, -.2), "c_14141c_50_0", "QuillSans", .015)
with group("N_pw_marquee", (0, 7, 3.75)):
    for i in range(15):
        for j in range(5):
            if j == 4 and abs(i - 7) > 5: continue
            sphere(.045, (-3.5 + i * .5, -.45 - j * .55, -.13), "em_bulb", seg=8)
    def edge(a, b, n):
        for i in range(n):
            t = (i + .5) / n
            for z in (-.05, 1.01):
                sphere(.04, (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z), "em_bulb", seg=8)
    edge((-3.07, -2.98), (3.07, -2.98), 26); edge((-4.1, -1.85), (-3.08, -2.97), 7); edge((4.1, -1.85), (3.08, -2.97), 7); edge((-4.1, 0), (-4.1, -1.8), 7); edge((4.1, 0), (4.1, -1.8), 7)
    for s, r in ((1, 0),):
        box((5.7, .02, .8), (0, -2.905, .08), "em_marquee", bevel=0)
with group("N_blade", (-5.35, 6.2, 5.6)):
    extrude([(-.75, 0), (-.55, -.5), (.55, -.5), (.75, 0), (.75, 6.6), (.4, 7.1), (.4, 7.5), (-.4, 7.5), (-.4, 7.1), (-.75, 6.6)], .4, (.2, -.0, 0), "c_0c1230_40_0", rot=(0, 0, 90), bevel=.03)
with group("N_pw_blade", (-5.35, 6.2, 5.6)):
    for s in (-1, 1):
        for i, c in enumerate("MERIDIAN"):
            text(c, .74, (s * .23, 0, 6.25 - i * .8), "em_neon_gold", "Limelight-Regular", .025, rot=(90, 0, s * 90))
        for z0, z1 in ((-.1, 6.6),):
            for y in (-.66, .66):
                tube([(s * .23, y, z0), (s * .23, y, z1)], .022, "em_neon_red", 8, smooth_path=False)
for i, (x, im) in enumerate(((-5.35, "d_poster_show"), (5.35, "d_poster_zoltan"))):
    with group(f"P_poster{i}", (x, 6.68, 2.15)):
        P.picture(.95, 1.43, im, "brass", .07)
with group("P_number", (3.96, 6.66, 2.3)):
    cyl(.2, .03, (0, 0, 0), "brass", rot=(90, 0, 0), seg=36, bevel=.008)
    text("24", .22, (0, -.035, 0), "c_0a0a10_40_0", "Limelight-Regular", .004)

# ---------- alley ----------
with group("N_fusebox", (7.16, 12, 1.0), 90):
    box((.7, .12, .95), (0, -.02, 0), "painted_blue", bevel=.012)
    box((.62, .02, .86), (0, -.08, .045), "c_0a0b0d_60_30", bevel=.004)
    for i in range(2):
        for j in range(4):
            box((.09, .05, .1), (-.2 + j * .13, -.1, .1 + i * .14), "c_e8e0d0_40_0", bevel=.01)
    for x in (-.25, .0, .2):
        tube([(x, 0, .95), (x, 0, 1.8), (x + .04, 0, 3.4)], .022, "iron", smooth_path=False)
    with group("d", (-.37, -.1, 0), -100):
        box((.68, .02, .93), (.34, 0, .01), "painted_blue", bevel=.006)
        text("DANGER", .1, (.34, .012, .65), "c_d8c020_50_0", "QuillSans", .001, rot=(90, 0, 180))
        text("HIGH VOLTAGE", .06, (.34, .012, .52), "c_d8c020_50_0", "QuillSans", .001, rot=(90, 0, 180))
with group("P_fusebox", (7.25, 12, 1.0), 90):
    box((.5, .02, .4), (0, -.0, .42), "c_14161a_50_20", bevel=.004)
    for i in range(5):
        sphere(.012, (-.18 + i * .09, -.015, .75), "em_red", seg=8)
with group("P_timer", (7.31, 12.0, 1.44), 90):
    P.timer()
with group("B_crate1", (10.1, 9.2, .1), 8) as C: P.crate(.65)
dup(C, (10.05, 10.0, .1), -5); dup(C, (10.1, 9.55, .77), 20, .8)
with group("B_bin", (10.15, 14.6, .1)) as BN: P.bin_can()
dup(BN, (10.1, 15.3, .1), 40); dup(BN, (-7.6, 6.6, .1), 70)
with group("N_fire_escape", (10.55, 13, 0)):
    for f in range(3):
        z = 3.9 + f * 3
        for i in range(12): box((.95, .05, .03), (-.5, -1.4 + i * .255, z), "iron", bevel=0)
        for y in (-1.5, 1.5): box((1, .05, .08), (-.5, y, z - .04), "iron", bevel=0)
        for zz in (.45, .95): tube([(0, -1.5, z + zz), (-1, -1.5, z + zz), (-1, 1.5, z + zz), (0, 1.5, z + zz)], .015, "iron", smooth_path=False)
        for i in range(13): tube([(-1, -1.5 + i * .25, z), (-1, -1.5 + i * .25, z + .95)], .008, "iron", 4, smooth_path=False)
        if f < 2:
            for i in range(11): box((.4, .2, .02), (-.7, -1.1 + i * .22, z + .15 + i * .262), "iron", bevel=0)
            for x in (-.5, -.9): tube([(x, -1.2, z), (x, 1.3, z + 3)], .02, "iron", smooth_path=False)
with group("N_pipes"):
    for x, y in ((7.12, 9.6), (7.12, 15.2), (10.5, 11)):
        tube([(x, y, .1), (x, y, 9)], .05, "rust", 10, smooth_path=False)
        for z in (1, 3, 5, 7): cyl(.066, .06, (x, y, z), "iron", seg=14)
with group("N_alley_lamp", (7.05, 11.0, 3.0), 90):
    tube([(0, 0, 0), (0, -.35, .12), (0, -.5, 0)], .018, "iron")
    lathe([(.03, .1), (.05, .06), (.2, -.03), (.21, -.05), (.19, -.05), (.04, .05)], (0, -.5, -.06), "painted_green", 28)
    sphere(.05, (0, -.5, -.1), "em_warm", seg=14)

# ---------- street furniture ----------
with group("B_lamp", (-11, 4.6, .1)) as SL: lamp()
for x, y in ((9, 4.6), (-3.5, -4.6), (13, -4.6), (-19, -4.6), (19.5, 4.6)): dup(SL, (x, y, .1))
with group("B_car", (-12.6, 2.5, 0), 0) as CR: car()
with group("B_car2", (8.5, -2.6, 0), 180): car("c_3a0e10_18_30")
with group("B_phonebox", (-8.3, 5.9, .1)):
    R_ = "c_7a100e_35_0"
    box((.95, .95, .12), (0, 0, 0), R_); box((1.0, 1.0, .1), (0, 0, 2.2), R_); box((.92, .92, .2), (0, 0, 2.1), R_)
    loft([ellipse(0, 0, z, r, r, 32, 6) for z, r in ((2.3, .48), (2.4, .45), (2.48, .33), (2.52, .1))], R_)
    for x in (-.42, .42):
        for y in (-.42, .42): box((.1, .1, 2.1), (x, y, .1), R_, bevel=.012)
    for a in range(4):
        with group("s", (0, 0, 0), a * 90):
            for i in range(9): box((.74, .03, .025), (0, -.43, .32 + i * .215), R_, bevel=.004)
            for x in (-.22, .22): box((.022, .03, 1.75), (x, -.43, .32), R_, bevel=.004)
            box((.74, .05, .25), (0, -.43, .1), R_, bevel=.01); box((.74, .008, 1.78), (0, -.425, .33), "glass", bevel=0)
            box((.7, .03, .13), (0, -.47, 2.14), "em_sign", bevel=.004); text("TELEPHONE", .095, (0, -.488, 2.2), "c_0c0c0c_50_0", "QuillSans", .001)
with group("B_postbox", (10.4, 5.0, .1)):
    lathe([(0, 0), (.25, 0), (.25, .16), (.22, .2), (.22, 1.3), (.27, 1.34), (.27, 1.4), (.2, 1.47), (0, 1.52)], (0, 0, 0), "c_7a100e_35_0", 40)
    box((.24, .04, .035), (0, -.215, 1.15), "c_050505_50_0", bevel=.008); text("POST", .08, (0, -.223, 1.23), "gold", "QuillSans", .003); box((.16, .01, .2), (0, -.217, .82), "c_e8e0d0_70_0", bevel=.003)
with group("B_bench", (14.2, 5.9, .1)):
    for s in (-1, 1): tube([(s * .7, -.25, 0), (s * .7, -.22, .42), (s * .7, .2, .42), (s * .7, .3, .85)], .025, "iron"); tube([(s * .7, .22, .42), (s * .7, .28, 0)], .025, "iron")
    for i in range(5): box((1.6, .075, .03), (0, -.2 + i * .1, .43), "crate", bevel=.008)
    for i in range(3): box((1.6, .025, .08), (0, .225 + i * .03, .53 + i * .12), "crate", bevel=.008)
with group("B_kiosk", (-1.2, -6.1, .1), 180):
    m = "painted_green"
    box((2.2, 1.0, 1.0), (0, 0, 0), m, bevel=.02); box((2.3, .35, .06), (0, -.62, .95), m); box((2.2, .06, 2.3), (0, .47, 0), m)
    for s in (-1, 1): box((.08, 1.0, 2.3), (s * 1.06, 0, 0), m)
    box((2.6, 1.7, .1), (0, -.25, 2.3), m, bevel=.03); box((2.3, .06, .34), (0, -1.0, 2.42), m); text("NEWS", .3, (0, -1.045, 2.6), "gold", "Limelight-Regular", .01)
    for i in range(6): card(.3, .4, (-.8 + i * .32, -.6, 1.02), "d_newspaper", rot=(12, 0, rnd.uniform(-4, 4)))
    for i in range(6): card(.26, .36, (-.8 + i * .32, .42, 1.75), rnd.choice(["d_newspaper", "d_poster_show", "d_poster_zoltan"]), rot=(90, 0, 0))
with group("P_newsstand", (-1.2, -5.45, 1.12), 180):
    box((.3, .4, .04), (0, 0, 0), "paper", bevel=.003); card(.3, .4, (0, 0, .043), "d_newspaper")
# pawn window display
with group("N_pawn", (-12.0, -7.6, .64), 180):
    for i, x in enumerate((-1.6, -.95, .75, 1.55)):
        with group("s", (x, .1, 0)):
            [P.radio, P.telephone, lambda: P.mantel_clock(0), P.globe][i]()
    lathe([(0, 0), (.13, 0), (.12, .02), (.02, .05), (.02, .5)], (0, 0, 0), "mahogany", 28); box((.36, .02, .3), (0, .02, .42), "velvet_red", rot=(-12, 0, 0), bevel=.008)
with group("N_pawnballs", (-15.2, -5.9, 3.9)):
    tube([(0, -1.1, .6), (0, -.3, .7), (0, 0, .5)], .02, "iron")
    for x, z in ((-.2, .3), (.2, .3), (0, -.02)): sphere(.15, (x, 0, z), "gold", seg=24); tube([(0, 0, .55), (x, 0, z + .14)], .008, "iron", 5)
with group("P_watch", (-12.0, -7.55, 1.2), 180):
    cyl(.045, .014, (0, 0, 0), "gold", rot=(90, 0, 0), seg=36, bevel=.005); card(.076, .076, (0, -.0155, 0), "d_clockface", rot=(90, 0, 0)); lathe([(.008, .045), (.01, .06), (0, .066)], (0, -.007, 0), "gold", 14)
    tube([(0, -.007, .066), (.05, -.01, .09), (.09, -.012, .04), (.12, -.012, .07)], .003, "gold", 6); card(.13, .05, (0, -.02, -.09), "d_watchtag", rot=(80, 0, 0))
with group("P_cat", (-14.4, -5.6, .1), 150): P.cat()
with group("N_wires"):
    for x in (-17, -6, 6, 15):
        tube([(x, 7, 8), (x + .3, 0, 6.9), (x + .5, -7, 8.2)], .012, "iron", 5)
with group("N_skyline"):
    for i in range(18):
        for s in (-1, 1):
            box((rnd.uniform(4, 8), 6, rnd.uniform(18, 38)), (-42 + i * 5, s * rnd.uniform(19, 34), 0), "building", bevel=0)
bpy.data.objects.remove(WD.ob); bpy.data.objects.remove(WL.ob)
export("street")
