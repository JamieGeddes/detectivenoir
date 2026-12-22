import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
reset()
with group("timer"): P.timer()
with group("watch"):
    lathe([(0, -.008), (.04, -.008), (.046, -.003), (.046, .003), (.04, .008), (0, .0085)], (0, 0, 0), "gold", 56, rot=(90, 0, 0)); card(.076, .076, (0, -.0092, 0), "d_clockface", rot=(90, 0, 0)); lathe([(.04, .008), (.044, .0095), (.0385, .011)], (0, 0, 0), "gold", 56, rot=(90, 0, 0))
    lathe([(.006, .045), (.009, .05), (.009, .056), (.005, .058)], (0, 0, 0), "gold", 18); tube([(.011 * sin(tau * i / 16), 0, .067 + .011 * cos(tau * i / 16)) for i in range(16)], .002, "gold", 8, closed=True)
    for i in range(16): tube([((.006) * cos(tau * k / 10) + .012 + i * .0085, (.004 * sin(tau * k / 10) if i % 2 else 0), .078 + (0 if i % 2 else .004 * sin(tau * k / 10)) - i * i * .0004) for k in range(10)], .0011, "gold", 6, closed=True)
    text("A.F.", .034, (0, .0088, -.002), "c_2a1a06_60_0", "Limelight-Regular", .0006, rot=(90, 0, 180)); [tube([(r * cos(tau * i / 40), .0088, r * sin(tau * i / 40)) for i in range(40)], .0006, "c_2a1a06_60_0", 4, closed=True) for r in (.031, .034)]
with group("cushion"):
    loft([ellipse(0, 0, z, r, r, 40, 4) for z, r in ((-.05, .2), (-.02, .225), (.02, .215), (.045, .16), (.04, .06), (.035, .01))], "velvet_red", subsurf=1)
    tube([(.226 * (abs(cos(a)) ** .5) * math.copysign(1, cos(a)), .226 * (abs(sin(a)) ** .5) * math.copysign(1, sin(a)), -.012) for a in [tau * i / 48 for i in range(48)]], .008, "gold", 8, closed=True)
    for i in range(170): a, r = rnd.uniform(0, tau), abs(rnd.gauss(.0, .075)); sphere(rnd.uniform(.0012, .003), (r * cos(a), r * sin(a), .047 - max(0, r - .14) * .3 - (.008 if r < .05 else 0)), "em_moondust", seg=6)
with group("key"):
    tube([(-.05 + .022 * cos(tau * i / 18), 0, .022 * sin(tau * i / 18)) for i in range(18)], .0045, "gold", 10, closed=True); cyl(.005, .1, (-.03, 0, 0), "gold", rot=(0, 90, 0), seg=14); [box((.009, .005, h), (x, 0, -h), "gold", bevel=.001) for x, h in ((.045, .022), (.058, .018), (.066, .024))]
    grid(lambda u, v: (-.072 - .1 * u, .004 * sin(u * 9) + (v - .5) * .002, (v - .5) * .02 - .05 * u * u), 18, 2, "silk_blue"); grid(lambda u, v: (-.07 - .07 * u, .006 * cos(u * 8), (v - .5) * .02 - .11 * u), 18, 2, "silk_blue")
    lathe([(0, 0), (.021, 0), (.023, .003), (.019, .006), (0, .006)], (.0, .004, 0), "c_8c1414_35_0", 24, rot=(-90, 0, 0)); text("12 NOV", .0085, (0, .0102, .003), "gold", "QuillSans", .0005, rot=(90, 0, 180)); text("BLOOMS", .007, (0, .0102, -.006), "gold", "QuillSans", .0005, rot=(90, 0, 180))
with group("gem"):
    def ring(r, z, n, o=0): return [(r * cos(tau * (i + o) / n), r * .84 * sin(tau * (i + o) / n), z) for i in range(n)]
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in ring(.028, .03, 8, .5) + ring(.043, .02, 16) + ring(.052, .004, 16, .5) + ring(.05, -.004, 16, .5) + ring(.03, -.026, 8) + [(0, 0, -.042)]]; bmesh.ops.convex_hull(bm, input=vs); _m = bpy.data.meshes.new("g"); bm.to_mesh(_m); bm.free()
    import nb; nb._finish(_m, "g", "sapphire", angle=5)
    lathe([(.051, -.006), (.058, -.002), (.058, .004), (.0515, .006)], (0, 0, 0), "gold", 40, scale=(1, .85, 1)); [sphere(.0045, (.056 * cos(tau * i / 28), .056 * .85 * sin(tau * i / 28), .006), "crystal", seg=10) for i in range(28)]
    for i in range(6): a = tau * i / 6; tube([(0, 0, .0302), (.025 * cos(a), .021 * sin(a), .0302)], .0006, "em_white", 4, smooth_path=False, radii=[1.4, .1])
export("items")
