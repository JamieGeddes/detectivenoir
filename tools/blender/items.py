import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import train_shared as T
import island_shared as I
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
# ---------- The Clockwork Nightingale ----------
with group("bird"):
    T.bird()
    box((.036, .03, .0015), (0, .032, .0085), "gold", bevel=.0004); text("E. LARK", .0088, (0, .0265, .0078), "c_2a1a06_60_0", "Limelight-Regular", .0003, rot=(180, 0, 0)); text("MADE ME", .0072, (0, .0375, .0078), "c_2a1a06_60_0", "Limelight-Regular", .0003, rot=(180, 0, 0))
with group("birdcase") as BC:
    box((.4, .3, .02), (0, 0, 0), "comet_blue", bevel=.004); [box(s, p, "comet_blue", bevel=.008) for s, p in (((.4, .02, .17), (0, -.14, 0)), ((.4, .02, .17), (0, .14, 0)), ((.02, .3, .17), (-.19, 0, 0)), ((.02, .3, .17), (.19, 0, 0)))]
    box((.36, .26, .09), (0, 0, .02), "velvet_red", bevel=.02); sphere(.05, (0, .0, .112), "c_1a0608_95_0", (.95, 1.5, .16), 24); sphere(.03, (0, -.075, .112), "c_1a0608_95_0", (.9, 1, .16), 18)
    tube([(-.19, .15, .17), (-.19, .15, .17), (.19, .15, .17)], .006, "brass"); box((.4, .3, .05), (0, .17, .18), "comet_blue", rot=(-78, 0, 0), bevel=.012)
    box((.1, .012, .075), (0, -.156, .06), "brass", bevel=.004); cyl(.009, .004, (0, -.161, .105), "c_0a0806_60_0", rot=(90, 0, 0), seg=16); box((.007, .004, .024), (0, -.163, .076), "c_0a0806_60_0", bevel=0)
    tube([(0, -.158, .09), (.004, -.19, .088), (.02, -.215, .07), (.06, -.235, .045), (.1, -.24, .02)], .0022, "chrome", 8); sphere(.011, (.104, -.2405, .018), "crystal", seg=14)
BC.ob.data.transform(Matrix.Rotation(pi, 4, "Z"))   # the lock starts on the far side
with group("photo"):
    P.picture(.24, .3, "d_photo", "walnut", .024); box((.27, .006, .33), (0, .006, -.165), "c_8a7350_90_0", bevel=.002)
    for i, l in enumerate(("Grandpa Elias Lark", "and the Nightingale", "he made, 1898")): text(l, .024, (0, .0102, .05 - i * .045), "c_1a1a3a_60_0", "SpecialElite-Regular", .0004, rot=(90, 0, 180))
# ---------- The Phantom of Gull Rock ----------
with group("record"):
    lathe([(.004, -.002), (.146, -.002), (.15, 0), (.146, .002), (.004, .002)], (0, 0, 0), "bakelite", 80, rot=(90, 0, 0))
    for s in (-1, 1):
        for k in range(9): lathe([(.058 + k * .0095, .0021), (.0595 + k * .0095, .0029), (.061 + k * .0095, .0021)], (0, 0, 0), "c_16161a_22_0", 72, rot=(s * 90, 0, 0))
        T.disc(.049, (0, -s * .0032, 0), "d_recordlabel" if s < 0 else "c_a03028_60_0", rot=(90, 0, 0 if s > 0 else 180))
    text("THE MERRY", .013, (0, -.0036, .014), "c_e8d8a8_60_0", "Limelight-Regular", .0003); text("SAILORS", .013, (0, -.0036, -.002), "c_e8d8a8_60_0", "Limelight-Regular", .0003); text("SIDE A", .008, (0, -.0036, -.024), "c_e8d8a8_60_0", "QuillSans", .0003)
with group("binoculars"):
    for s in (-1, 1):
        lathe([(.02, .075), (.024, .07), (.024, .045), (.019, .04), (.022, .0), (.031, -.03), (.033, -.07), (.0, -.071)], (s * .036, 0, 0), "bakelite", 40, rot=(-90, 0, 0)); lathe([(.031, -.066), (.0345, -.066), (.0345, -.06), (.031, -.06)], (s * .036, 0, 0), "brass", 40, rot=(-90, 0, 0)); lathe([(0, .074), (.0195, .074), (.0195, .0755), (0, .0755)], (s * .036, 0, 0), "glass_black", 32, rot=(-90, 0, 0))
        cyl(.029, .0012, (s * .036, -.0712, 0), "c_e8dcb0_90_0", rot=(90, 0, 0), seg=40); text("NEW!", .017, (s * .036, -.0726, .004), "c_a02018_60_0", "Limelight-Regular", .0002); text("PEEL OFF", .0075, (s * .036, -.0726, -.011), "c_2a1a10_60_0", "QuillSans", .0002)
    box((.05, .05, .012), (0, 0, -.006), "bakelite", bevel=.004); box((.045, .012, .01), (0, .05, -.005), "bakelite", bevel=.003); cyl(.011, .034, (0, .008, 0), "brass", rot=(-90, 0, 0), seg=24)
with group("bell"):
    I.bell()
    for l, a in (("REAL GOLD SOLD 1849", 0), ("NELL CRANE", 180)):   # scratched round the inside of the rim, to be read from below
        for k, ch in enumerate(l):
            t = math.radians(a + (k - (len(l) - 1) / 2) * 11.5)
            if ch != " ": text(ch, .029, (.108 * sin(t), -.108 * cos(t), -.262), "c_f6e6ba_60_0", "SpecialElite-Regular", .0006, rot=(205, 0, math.degrees(t)))
bpy.data.objects["binoculars"].data.transform(Matrix.Rotation(pi / 2, 4, "X"))   # standing up, with the big ends hidden underneath
export("items")
