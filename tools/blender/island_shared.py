"""Parts of Gull Rock used in more than one location."""
from nb import *
import props as P
import nb


def rough(x, y, z, k=1.0):
    """Lumpy noise for rock."""
    return k * (.5 * sin(x * 1.7 + z * 1.1) * sin(y * 1.9 + 1) + .3 * sin(x * 3.9 + y * 2.7 + z * 3.1) + .16 * sin(x * 8.3 - y * 6.1 + z * 7.7))


def boulder(r=.6, seed=0, m="rock", flat=.7):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
    for v in bm.verts:
        d = v.co.normalized()
        q = 1 + .2 * rough(d.x * 1.6 + seed, d.y * 1.6 - seed, d.z * 1.6 + seed * 2)
        # flat faces, like split stone
        for a in range(5):
            n = Vector((sin(seed + a * 2.1), cos(seed * 1.3 + a * 1.7), sin(a * 1.1 + seed) * .8)).normalized()
            q = min(q, .86 / max(.2, d.dot(n))) if d.dot(n) > .6 else q
        v.co = d * q * r
        v.co.z *= flat
    return nb._finish(nb._mesh(bm), "rock", m, angle=38)


def sea(size, z, seg=120, m="sea", at=(0, 0)):
    with group("N_sea", (at[0], at[1], z)):
        grid(lambda u, v: ((u - .5) * size, (v - .5) * size, 0), seg, seg, m, angle=180)


def lantern():
    """Storm lantern, origin under its base."""
    lathe([(0, 0), (.075, 0), (.08, .01), (.08, .05), (.05, .065), (.03, .07)], (0, 0, 0), "painted_green", 28)
    lathe([(.03, .07), (.05, .1), (.052, .15), (.034, .2)], (0, 0, 0), "glass", 24)
    sphere(.014, (0, 0, .115), "em_flame", (1, 1, 1.9), 12)
    lathe([(.04, .2), (.05, .21), (.035, .24), (.02, .26), (0, .262)], (0, 0, 0), "painted_green", 24)
    for s in (-1, 1):
        tube([(s * .066, 0, .05), (s * .072, 0, .13), (s * .04, 0, .225)], .005, "painted_green", 8)
    tube([(-.05, 0, .23), (-.055, 0, .3), (0, 0, .345), (.055, 0, .3), (.05, 0, .23)], .003, "steel", 6)


def barrel(r=.32, h=.85):
    S = [(r * (.8 + .2 * sin(pi * t)), h * t) for t in [i / 10 for i in range(11)]]
    lathe([(0, 0)] + S + [(r * .76, h), (r * .76, h - .03), (0, h - .03)], (0, 0, 0), "crate", 28, swap=True)
    for t in (.1, .3, .7, .9):
        q = r * (.8 + .2 * sin(pi * t))
        lathe([(q + .004, -.02), (q + .01, -.018), (q + .01, .018), (q + .004, .02)], (0, 0, h * t), "iron", 28)


def coil(r=.2, turns=5, t=.018):
    pts = [((r + .025 * sin(a * .37)) * cos(a), (r + .025 * sin(a * .37)) * sin(a), t + t * 1.5 * a / tau) for a in [tau * turns * i / (turns * 22) for i in range(turns * 22)]]
    tube(pts, t, "rope", 8)


def ladder(h, w=.46):
    for s in (-1, 1):
        box((.05, .06, h), (s * w / 2, 0, 0), "crate", swap=True)
    for i in range(int(h / .28)):
        cyl(.018, w, (-w / 2, 0, .22 + i * .28), "crate", rot=(0, 90, 0), seg=10)


def boot(m="c_1c2a22_38_0", s=1.0):
    """One sea boot, toe towards -Y."""
    loft([ellipse(0, y, z, a, b, 24, 2.4) for z, y, a, b in ((0, -.05, .046, .14), (.025, -.05, .05, .145), (.06, -.045, .048, .135), (.095, -.02, .046, .1), (.13, .025, .046, .062), (.2, .04, .05, .056), (.32, .042, .056, .06), (.36, .042, .058, .062), (.362, .042, .05, .054), (.3, .042, .048, .052))], m, angle=60)
    loft([ellipse(0, -.05, z, a, b, 24, 2.4) for z, a, b in ((-.012, .05, .146), (.008, .052, .148))], "rubber")


def bell(gold="gold"):
    """The Marigold's bell, about 32 cm tall. The origin is at its loop."""
    out = [(.165, -.32), (.17, -.31), (.15, -.27), (.125, -.21), (.108, -.14), (.1, -.09), (.082, -.055), (.045, -.035), (.02, -.03)]
    inn = [(.0, -.055), (.07, -.07), (.086, -.1), (.094, -.15), (.11, -.215), (.135, -.275), (.155, -.318), (.165, -.32)]
    lathe(out + [(0, -.03)], (0, 0, 0), gold, 56, angle=30)
    lathe(inn, (0, 0, 0), "brass", 56, angle=50)
    for z, r in ((-.285, .157), (-.2, .123), (-.1, .104)):
        lathe([(r, -.005), (r + .006, 0), (r, .005)], (0, 0, z), gold, 56)
    tube([(.03 * cos(tau * k / 24), 0, -.004 + .03 * sin(tau * k / 24)) for k in range(24)], .009, gold, 12, closed=True)
    tube([(0, 0, -.06), (0, 0, -.27)], .006, "iron", 8, smooth_path=False)
    sphere(.026, (0, 0, -.285), "iron", seg=18)
    for k, ch in enumerate("MARIGOLD"):   # one letter at a time, round the curve
        t = math.radians((k - 3.5) * 15); text(ch, .042, (.1405 * sin(t), -.1405 * cos(t), -.243), "c_2a1a06_60_0", "Limelight-Regular", .003, rot=(65, 0, math.degrees(t)))
