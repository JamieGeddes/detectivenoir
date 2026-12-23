"""Parts of the Northern Comet used in more than one location."""
from nb import *
import props as P
import nb

W = 1.6   # half the inside width of a coach


def shell(L, floor, north=(), south=(), wall="mahogany", wood="mahogany", win=(.95, 1.85), w=1.15, step=.62):
    """Inside of a coach from x=0 to L. north and south list the window centres."""
    with group("S_floor"):
        box((L + .3, 2 * W + .3, .1), (L / 2, 0, -.1), floor, bevel=0)
    with group("S_roof"):
        box((L + .3, 2 * W + .5, .08), (L / 2, 0, 2.72), "loco_black", bevel=0)
    holes = lambda xs: [(x - w / 2, x + w / 2, *win) for x in xs]
    with group("S_wall_n", (0, W, 0)):
        panelled_wall(L, 2.7, 0, wall, wood, rail=.86, step=step, cornice=False, holes=holes(north))
    with group("S_wall_s", (L, -W, 0), 180):
        panelled_wall(L, 2.7, 0, wall, wood, rail=.86, step=step, cornice=False, holes=holes([L - x for x in south]))
    with group("S_wall_w", (0, -W, 0), 90):
        panelled_wall(2 * W, 2.7, 0, wall, wood, rail=.86, step=step, cornice=False)
    with group("S_wall_e", (L, W, 0), -90):
        panelled_wall(2 * W, 2.7, 0, wall, wood, rail=.86, step=step, cornice=False)
    with group("N_ceiling"):
        grid(lambda u, v: (L * v, -W + 2 * W * u, 2.16 + .44 * (1 - abs(2 * u - 1) ** 3.2)), 28, 2, "ceiling", uvscale=(3, L), angle=180)
        for s in (-1, 1):
            box((L, .05, .07), (L / 2, s * (W - .025), 2.12), wood, bevel=.015)
            tube([(0, s * (W - .06), 2.2), (L, s * (W - .06), 2.2)], .008, "gold", 6, smooth_path=False)
        for i in range(int(L // 2.2) + 1):
            x = .02 + i * 2.2
            grid(lambda u, v, x=x: (x + .06 * v, -W + 2 * W * u, 2.145 + .44 * (1 - abs(2 * u - 1) ** 3.2)), 24, 1, wood, angle=180)
    for side, xs in ((1, north), (-1, south)):
        for x in xs:
            window(x, side, w, win)


def window(x, side, w, win):
    z0, z1 = win
    rot = 0 if side > 0 else 180
    with group("N_glass", (x, side * (W + .06), 0)):
        box((w, .008, z1 - z0), (0, 0, z0), "glass", bevel=0)
    with group("N_window", (x, side * W, 0), rot):
        for s in (-1, 1):
            box((.07, .1, z1 - z0 + .14), (s * (w / 2 + .01), .02, z0 - .07), "walnut", swap=True, bevel=.012)
        for z in (z0 - .07, z1):
            box((w + .14, .12, .07), (0, .015, z), "walnut", bevel=.012)
        box((w, .03, .035), (0, .06, z1 - .24), "walnut", bevel=.006)
        # frost gathered in the corners of the glass
        for s in (-1, 1):
            grid(lambda u, v, s=s: (s * (w / 2 - .03 - .3 * u), .05, z0 + .01 + .2 * v * (1 - u) ** 1.6), 10, 2, "snow", angle=180)
        tube([(-w / 2 - .12, -.06, z1 + .1), (w / 2 + .12, -.06, z1 + .1)], .011, "brass", 10, smooth_path=False)
        for s in (-1, 1):
            def curtain(u, v, s=s):
                pinch = 1 - .45 * math.exp(-((v - .42) / .16) ** 2)
                return (s * (w / 2 + .12 - .24 * u * pinch), -.055 + .022 * sin(u * 26), z0 - .16 + (z1 - z0 + .25) * v)
            grid(curtain, 26, 14, "velvet_blue", uvscale=(.4, 1.1), angle=180)


def end_door(name, x, y=0, facing=-1, glass="glass_frosted", label=None):
    """A door in an end wall. facing -1 looks west (east wall), 1 looks east (west wall)."""
    rot = -90 if facing < 0 else 90
    with group(name, (x + facing * .06, y - facing * .45, 0), rot):
        P.door(.9, 2.03, "mahogany", glass)
        if label:
            text(label, .075, (.45, -.013, 1.62), "c_15100a_50_0", "QuillSans", .004)
    with group("N_doorframe", (x + facing * .03, y - facing * .45, 0), rot):
        P.door_frame(.9, 2.03, "walnut", .12)


def disc(r, loc, m, rot=(0, 0, 0), n=48):
    """Round card facing +Z before rotation, with the picture filling its square."""
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UVMap")
    f = bm.faces.new([bm.verts.new((r * cos(tau * i / n), r * sin(tau * i / n), 0)) for i in range(n)])
    for l in f.loops:
        l[uvl].uv = (l.vert.co.x / r / 2 + .5, l.vert.co.y / r / 2 + .5)
    nb._xf(bm, loc, rot)
    me = bpy.data.meshes.new("disc")
    bm.to_mesh(me)
    bm.free()
    return nb._finish(me, "disc", m, uv=False, smooth=False)


def ceiling_lamps(xs, y=0, z=2.56):
    for x in xs:
        with group("N_lampbase", (x, y, z)):
            lathe([(0, -.04), (.05, -.035), (.13, -.012), (.14, 0), (0, 0)], (0, 0, 0), "brass", 28)
        with group("N_pw_lamp", (x, y, z - .035)):
            lathe([(0, -.085), (.045, -.075), (.075, -.045), (.082, -.01), (.07, 0)], (0, 0, 0), "em_bulb", 24, angle=180)


def pine(h=6.0, seg=11):
    cyl(h * .025, h * .25, (0, 0, 0), "walnut", seg=8)
    n = 7
    for i in range(n):
        t = i / n
        r, z = h * .21 * (1 - t) ** .85 + .06, h * (.14 + .8 * t)
        k = h * .2 * (1 - .45 * t)
        jag = lambda q, d: [((r * q * (1 + .16 * (-1) ** j)) * cos(tau * j / (2 * seg)), (r * q * (1 + .16 * (-1) ** j)) * sin(tau * j / (2 * seg)), z + d) for j in range(2 * seg)]
        tip = lambda d: [(.02 * cos(tau * j / (2 * seg)), .02 * sin(tau * j / (2 * seg)), z + d) for j in range(2 * seg)]
        loft([jag(1, 0), jag(.55, k * .42), tip(k)], "leaf", angle=20)
        loft([jag(.9, .05 + .02 * h * .1), jag(.5, k * .47 + .03), tip(k + .05)], "snow", angle=40)


def forest(spots, h=(5, 10)):
    """spots: [(x, y, z)]"""
    with group("N_pine", spots[0], 0, rnd.uniform(*h) / 6) as p:
        pine()
    for s in spots[1:]:
        k = rnd.uniform(*h) / 6
        dup(p, s, rnd.uniform(0, 360), (k * rnd.uniform(.85, 1.1), k * rnd.uniform(.85, 1.1), k))


def hill(x, y):
    """Height of the snow away from the line."""
    d = max(0, abs(y) - 9)
    return .16 * d * (.55 + .45 * sin(x * .045 + (1.7 if y > 0 else .2))) * min(1, d / 30) + .22 * sin(x * .31 + y * .4) * min(1, d / 5) - .012 * d


def outside(x0, x1, z):
    """What the coach windows look out on."""
    for s in (-1, 1):
        with group("N_snowfield"):
            grid(lambda u, v, s=s: ((x0 - 45 + (x1 - x0 + 90) * (u if s > 0 else 1 - u)), s * (2 + 78 * v ** 1.8), z + hill(x0 - 45 + (x1 - x0 + 90) * (u if s > 0 else 1 - u), 78 * v ** 1.8 * s)), 50, 26, "snow", uvscale=(40, 26), angle=180)
    spots = []
    for i in range(64):
        x, y = rnd.uniform(x0 - 38, x1 + 38), rnd.choice([-1, 1]) * rnd.uniform(9, 52)
        spots.append((x, y, z + hill(x, y) - .2))
    forest(spots, (5, 9))
    with group("N_moon", (26, -92, 58)):
        sphere(4.5, (0, 0, 0), "em_moon", seg=32)


def suitcase(w=.6, d=.4, h=.18, m="leather_brown", label=None):
    box((w, d, h), (0, 0, 0), m, bevel=.025, seg=3)
    box((w + .004, d + .004, .008), (0, 0, h * .56), "brass", bevel=.002)
    for x in (-w * .3, w * .3):
        box((.035, d + .01, h + .008), (x, 0, -.002), "c_3a2114_60_0", bevel=.004)
        box((.045, .012, .03), (x, -d / 2 - .006, h * .5), "brass", bevel=.004)
    for x in (-1, 1):
        for y in (-1, 1):
            sphere(.03, (x * (w / 2 - .02), y * (d / 2 - .02), h - .02), "c_3a2114_60_0", seg=10)
    tube([(-.07, -d / 2 - .005, h * .5), (-.055, -d / 2 - .045, h * .5), (.055, -d / 2 - .045, h * .5), (.07, -d / 2 - .005, h * .5)], .009, "c_3a2114_60_0", 10)
    if label:
        card(.13, .08, (w * .06, .02, h + .002), label, rot=(0, 0, 12))


def trunk(w=.9, d=.5, h=.5, m="painted_green"):
    box((w, d, h * .7), (0, 0, 0), m, bevel=.012)
    n = 9
    prof = [(d / 2 * -cos(pi * i / n), h * .7 + h * .3 * sin(pi * i / n) ** .8) for i in range(n + 1)]
    loft([[(x, y, z) for y, z in prof] for x in (-w / 2, w / 2)], m, angle=30)
    for x in (-w * .32, 0, w * .32):
        loft([[(x + q, y * 1.02, z + .006) for y, z in prof] for q in (-.025, .025)], "walnut", angle=30)
        box((.05, d + .02, h * .7), (x, 0, 0), "walnut", bevel=.004, swap=True)
    box((w + .015, d + .015, .035), (0, 0, h * .66), "brass", bevel=.004)
    box((.09, .02, .1), (0, -d / 2 - .012, h * .6), "brass", bevel=.006)
    for s in (-1, 1):
        tube([(s * (w / 2 + .005), -.07, h * .42), (s * (w / 2 + .04), -.05, h * .36), (s * (w / 2 + .04), .05, h * .36), (s * (w / 2 + .005), .07, h * .42)], .011, "c_3a2114_60_0")


def hatbox(r=.19, h=.2, m="c_7a5a72_80_0", band="c_e0d4bc_70_0"):
    cyl(r, h, (0, 0, 0), m, seg=36, bevel=.004)
    cyl(r + .008, .05, (0, 0, h - .045), band, seg=36, bevel=.004)
    tube([(-r, 0, h - .02), (-r * .5, 0, h + .07), (r * .5, 0, h + .07), (r, 0, h - .02)], .006, band)


def bird():
    """The Clockwork Nightingale, about 14 cm long. Faces -Y."""
    S = [(.006, .066, .055), (.022, .058, .052), (.034, .036, .047), (.038, .01, .045), (.035, -.016, .05), (.027, -.036, .062), (.019, -.046, .075)]
    loft([[(r * cos(a), y + r * .35 * sin(a), z + r * sin(a)) for a in [tau * i / 28 for i in range(28)]] for r, y, z in S], "brass", subsurf=1, angle=180)
    sphere(.0255, (0, -.052, .089), "brass", (1, 1.08, 1), 28)
    lathe([(.008, 0), (.004, .014), (0, .027)], (0, -.076, .088), "gold", 14, rot=(96, 0, 0))
    for s in (-1, 1):
        lathe([(0, 0), (.0068, 0), (.0068, .002), (.004, .004), (0, .0045)], (s * .0215, -.062, .096), "gold", 18, rot=(0, s * 90, 0))
        sphere(.0044, (s * .0245, -.0625, .096), "c_08080a_5_0", seg=14)
        for r in range(4):   # overlapping wing feathers
            for k in range(6 - r):
                t = k / 5
                sphere(.0125, (s * (.0355 + .0022 * r - .008 * t), -.016 + .017 * k + .008 * r, .06 - .0085 * r + .002 * k), "copper" if r % 2 else "gold", (.22, 1.15, .62), 12, (-14, 0, s * -9))
        tube([(s * .012, .005, .022), (s * .013, .002, .006), (s * .013, -.006, .003)], .0022, "gold", 8)
        for q in (-.008, 0, .008):
            tube([(s * .013, -.002, .004), (s * .013 + q, -.02, .0025)], .0016, "gold", 6, smooth_path=False)
        tube([(s * .013, 0, .004), (s * .013, .014, .0025)], .0016, "gold", 6, smooth_path=False)
    for k in range(-2, 3):
        sphere(.012, (k * .007, .1, .058 + .002 * abs(k)), "copper" if k % 2 else "gold", (.42, 2.7, .2), 12, (-6, 0, k * -7))
    for z, r in ((.03, .02), (.036, .026)):
        tube([(r * cos(tau * i / 24), .012 + r * 1.3 * sin(tau * i / 24), z - .009) for i in range(24)], .0011, "gold", 6, closed=True)
    # winding key on the back
    cyl(.003, .022, (0, .024, .086), "steel", seg=10)
    for s in (-1, 1):
        lathe([(.004, -.0015), (.0095, -.0015), (.0095, .0015), (.004, .0015)], (s * .0085, .024, .113), "steel", 18, rot=(90, 0, 0))


def candle(z=0, h=.13):
    lathe([(0, 0), (.05, 0), (.052, .006), (.02, .012), (.012, .03), (.016, .045), (.02, .05), (0, .05)], (0, 0, z), "brass", 24)
    cyl(.0105, h, (0, 0, z + .045), "c_eee4cc_50_0", seg=14)
    lathe([(0, 0), (.006, .008), (.0045, .02), (0, .036)], (0, 0, z + h + .05), "em_flame", 12, angle=180)
