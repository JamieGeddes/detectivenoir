"""The four suspects. Each exports NAME_body, NAME_head, NAME_lids and NAME_mouth, facing -Y."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from nb import *
import props as P
import nb
reset()
G = lambda d, c, s: math.exp(-sum(((a - b) / k) ** 2 for a, b, k in zip(d, c, s)))
mix = lambda a, b, t: tuple(x + (y - x) * t for x, y in zip(a, b))
hexc = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def head_pos(d, f):
    x, y, z = d
    w = f.get("w", .083) * (1 - f.get("jaw", .3) * max(0, -z) ** 1.6) * (1 - .1 * max(0, z) ** 2)
    ln = f.get("len", .112)
    p = [x * w, y * .094 * (1 - .12 * max(0, -z) ** 2 * (y < 0)), z * ln * (1.04 if z < 0 else 1)]
    p[1] += .018 * max(0, z) * (y > 0) * y
    n = f.get("nose", 1.0)
    fr = 0.0
    fr += .012 * n * G(d, (0, -1, .1), (.1, .5, .22)) + .024 * n * G(d, (0, -1, -.1), (.13, .5, .1)) + .008 * n * (G(d, (.13, -1, -.14), (.06, .5, .06)) + G(d, (-.13, -1, -.14), (.06, .5, .06)))
    for s in (-1, 1):
        fr -= .013 * G(d, (s * .42, -.9, .12), (.17, .5, .13)); fr += .008 * f.get("cheek", 1) * G(d, (s * .52, -.8, -.2), (.2, .5, .18)); fr += .004 * G(d, (s * .4, -.88, .32), (.24, .5, .08))
    lp = f.get("lips", 1.0)
    fr += .008 * lp * G(d, (0, -.92, -.385), (.25, .5, .1)) - .004 * G(d, (0, -.85, -.55), (.25, .5, .06))
    fr += .011 * f.get("chin", 1) * G(d, (0, -.72, -.75), (.22, .5, .14))
    p[1] -= fr
    return p


def dome(f, seg=88, rings=60):
    for j in range(rings + 1):
        th = pi * j / rings
        for i in range(seg):
            a = tau * i / seg
            yield i, j, (sin(th) * sin(a), -sin(th) * cos(a), cos(th))


def shell(f, fn, m, colour=None, seg=88, rings=60):
    """Head surface moved outward by fn(d); faces where fn is None are dropped."""
    bm = bmesh.new(); vs = {}; cols = {}
    for i, j, d in dome(f, seg, rings):
        t = fn(d)
        p = head_pos(d, f)
        if t is not None:
            n = Vector((d[0] / .8, d[1], d[2])).normalized(); q = Vector(p) + n * t; v = bm.verts.new(q); vs[i, j] = v; cols[v] = colour(d) if colour else (1, 1, 1)
    lay = bm.loops.layers.color.new("Col")
    for j in range(rings):
        for i in range(seg):
            k = [vs.get(c) for c in ((i, j), (i, j + 1), ((i + 1) % seg, j + 1), ((i + 1) % seg, j))]
            if None in k: continue
            try: fc = bm.faces.new(k)
            except ValueError: continue
            for l in fc.loops: l[lay] = (*cols[l.vert], 1)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); loose = [v for v in bm.verts if not v.link_faces]; bmesh.ops.delete(bm, geom=loose, context="VERTS")
    me = bpy.data.meshes.new("shell"); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return nb._finish(me, "shell", m, angle=180)


def smooth(e0, e1, x): t = max(0, min(1, (x - e0) / (e1 - e0))); return t * t * (3 - 2 * t)


def face_y(f, x, z):
    """Depth of the front of the face at (x, z), below the eyes."""
    dz = z / (f.get("len", .112) * 1.04)
    dx = x / (f.get("w", .083) * (1 - f.get("jaw", .3) * max(0, -dz) ** 1.6))
    return head_pos((dx, -math.sqrt(max(0, 1 - dx * dx - dz * dz)), dz), f)[1]


def mouth(name, f):
    """Two lips and the dark between them, lying on the face. Shape key "open" drops the lower lip."""
    W, k, cols, rows = f.get("mouth", .019), f.get("lips", 1.0), 24, 6
    line = -.385 * f.get("len", .112) * 1.04
    def point(part, u, v, o):
        full = max(0, 1 - u * u); x = u * W * (1 - .15 * o)
        top = line + .0016 * u * u; low = top - (.0006 + .0125 * o) * full ** .5
        if part == "gap": z, lift = top + (low - top) * v, .0004 + .0016 * full ** .5
        else:
            bow_ = .82 + .36 * math.exp(-((abs(u) - .3) / .17) ** 2)
            z = top + .0052 * k * bow_ * full ** .75 * v if part == "upper" else low - .0062 * k * full ** .6 * v
            lift = .0034 * k * full ** .5 * sin(pi * (.22 + .78 * v)) + .0004 - .0012 * v
        return Vector((x, face_y(f, x, z) - lift, z))
    parts = ("upper", "lower", "gap")
    keys = [(p, i, j) for p in parts for i in range(cols + 1) for j in range(rows + 1)]
    at = {c: n for n, c in enumerate(keys)}
    where = lambda o: [point(p, 2 * i / cols - 1, j / rows, o) for p, i, j in keys]
    faces, slots = [], []
    for p in parts:
        for i in range(cols):
            for j in range(rows):
                q = [at[p, i, j], at[p, i + 1, j], at[p, i + 1, j + 1], at[p, i, j + 1]]
                faces.append(q if p == "upper" else q[::-1]); slots.append(int(p == "gap"))
    me = bpy.data.meshes.new(name + "_mouth"); me.from_pydata(where(0), [], faces)
    me.materials.append(mat("c_" + f.get("lip", "a85a4c") + "_38_0")); me.materials.append(mat("c_2a0a0a_70_0"))
    for poly, s in zip(me.polygons, slots): poly.material_index, poly.use_smooth = s, True
    nb.cube_uv(me)
    ob = bpy.data.objects.new(name + "_mouth", me); bpy.context.scene.collection.objects.link(ob)
    ob.shape_key_add(name="Basis"); key = ob.shape_key_add(name="open")
    for n, p in enumerate(where(1)): key.data[n].co = p
    return ob


ER = .0188


def head(name, f, extra, z):
    sk = hexc(f["skin"])
    def col(d):
        c = sk; bl = sum(G(d, (s * .55, -.8, -.2), (.22, .5, .2)) for s in (-1, 1)); c = mix(c, (sk[0], sk[1] * .72, sk[2] * .68), .45 * bl); c = mix(c, (sk[0], sk[1] * .75, sk[2] * .7), .35 * G(d, (0, -1, -.1), (.14, .5, .1)))
        for s in (-1, 1): c = mix(c, hexc(f.get("shadow", "7a4a3c")), .55 * smooth(.35, 1, G(d, (s * .42, -.88, .2), (.18, .6, .085))))
        return c
    E = [(s * .0345, -.0705, .0145) for s in (-1, 1)]
    with group(name + "_head", (0, f.get("y", 0), z)) as H:
        shell(f, lambda d: 0, "skin", col)
        for s in (-1, 1):
            ex, ey, ez = E[(s + 1) // 2]
            sphere(ER, (ex, ey, ez), "c_e9e4da_12_0", seg=28); sphere(.0102, (ex - s * .001, ey - ER + .0042, ez), "c_" + f["iris"] + "_10_0", (1, .5, 1), 24); sphere(.0056, (ex - s * .001, ey - ER + .0004, ez), "c_050506_5_0", (1, .3, 1), 28); sphere(.0019, (ex + .0032, ey - ER - .0006, ez + .0042), "em_white", (1, .2, 1), 14)
            for a0, a1, m in ((f.get("lidup", 26), 88, "u"), (-88, -42, "l")):   # lids
                def lid(u, v, a0=a0, a1=a1): b, a = math.radians(a0 + (a1 - a0) * v), math.radians(-88 + 176 * u); r = ER + .0012; return (ex + r * sin(a) * cos(b), ey - r * cos(a) * cos(b), ez + r * sin(b))
                ob = grid(lid, 14, 6, "c_" + f.get("lid", f["skin"]) + "_55_0", angle=180)
            tube([(ex + s * (-.0185 + .038 * t), ey - .0202 * cos(math.radians(-68 + 136 * t)) * .92 + .0004, ez + .0065 + .0032 * sin(pi * t) + (.002 * t if f.get("lashes") else 0)) for t in [k / 8 for k in range(9)]], .0013 if f.get("lashes") else .0007, "c_140c08_60_0", 6)
            bh = f.get("brow", .004); tube([(ex + s * (-.017 + .042 * t), -.083 + .02 * t * t - .001, ez + .025 + .008 * sin(pi * (t * .8 + .1)) * f.get("arch", 1) + f.get("tilt", 0) * t) for t in [k / 6 for k in range(7)]], bh, "c_" + f["hair"] + "_80_0", 8, radii=[.7, 1.1, 1.15, 1, .8, .5, .2])
            loft([ellipse(0, 0, q, a, b, 18) for q, a, b in ((0, .008, .014), (.006, .012, .02), (.01, .0125, .021), (.012, .009, .016), (.009, .005, .01))], "c_" + f["skin"] + "_55_0", loc=(s * .073, .004, .002), rot=(0, s * 72, 0), angle=180)
        extra(f)
    with group(name + "_lids", (0, 0, 0)) as LD:
        for s, (ex, ey, ez) in zip((-1, 1), E):
            R = ER + .0021; sphere(R, (ex, ey, ez), "c_" + f.get("lid", f["skin"]) + "_55_0", seg=40)
            def lash(t):   # the open eye's lash line, brought forward to lie on the closed lid
                x, z = -.0185 + .038 * t, .0065 + .0032 * sin(pi * t) + (.002 * t if f.get("lashes") else 0)
                return (ex + s * x, ey - max(math.sqrt(max(0, R * R - x * x - z * z)), .0202 * cos(math.radians(-68 + 136 * t)) * .92 - .0004), ez + z)
            tube([lash(k / 12) for k in range(13)], .0013 if f.get("lashes") else .0007, "c_140c08_60_0", 6)
    LD.ob.parent = H.ob; mouth(name, f).parent = H.ob


def hand(p, dirv, m, side=1, curl=.5, up=(0, 0, 1)):
    """Relaxed hand: palm, four fingers and a thumb along dirv from the wrist p."""
    d = Vector(dirv).normalized(); u = Vector(up); w = d.cross(u).normalized(); u = w.cross(d).normalized(); p = Vector(p)
    at = lambda a, b, c: tuple(p + d * a + w * b + u * c)
    loft([[at(a, r1 * cos(t), r2 * sin(t)) for t in [tau * i / 14 for i in range(14)]] for a, r1, r2 in ((-.015, .024, .02), (.02, .032, .018), (.055, .036, .017), (.08, .034, .013))], m, angle=180, subsurf=1)
    for i in range(4):
        b = (-.026 + i * .0175); L = (.062, .072, .068, .054)[i]; tube([at(.072, b, 0), at(.078 + L * .45, b * 1.05, -curl * .012), at(.078 + L * (1 - curl * .45), b, -curl * L * .75)], .0088, m, 10, radii=[1.05, 1, .8]); sphere(.0072, at(.078 + L * (1 - curl * .45), b, -curl * L * .75), m, seg=12)
    tube([at(.01, side * .025, -.002), at(.045, side * .05, -.01), at(.078, side * .052, -.024)], .0105, m, 10, radii=[1.1, 1, .8]); sphere(.0085, at(.078, side * .052, -.024), m, seg=12)


def torso(m, S, p=2.4, sub=1): return loft([ellipse(0, y, z, a, b, 32, p) for z, y, a, b in S], m, subsurf=sub, angle=180)
def front(S, p=2.4):
    """Front surface of a torso: f(x, z, lift) -> y, so shirts and lapels hug the body."""
    def f(x, z, lift=.004):
        k = next((i for i in range(len(S) - 1) if S[i][0] <= z <= S[i + 1][0]), 0 if z < S[0][0] else len(S) - 2)
        t = max(0, min(1, (z - S[k][0]) / (S[k + 1][0] - S[k][0]))); y, a, b = (S[k][i] + (S[k + 1][i] - S[k][i]) * t for i in (1, 2, 3))
        return y - b * max(0, 1 - min(1, abs(x) / a) ** p) ** (1 / p) - lift
    return f
def panel(F, m, z0, z1, w0, w1, lift=.004, ease=1.0, nv=18):
    return grid(lambda u, v: ((u - .5) * 2 * (w0 + (w1 - w0) * v ** ease), F((u - .5) * 2 * (w0 + (w1 - w0) * v ** ease), z0 + (z1 - z0) * v, lift), z0 + (z1 - z0) * v), 14, nv, m, angle=180)
def arm(m, pts, r=(1.15, 1.05, .95, .85, .8), t=.05): tube(pts, t, m, 18, radii=list(r)[:len(pts)])
def legs(m, z, sp=.1, shoe="c_0b0a0a_12_0", r=.078):
    for s in (-1, 1):
        loft([ellipse(s * x, y, q, a, b, 24) for q, x, y, a, b in ((z, sp - .012, 0, .098, .108), (z * .75, sp, 0, .088, .095), (z * .5, sp, -.005, .072, .078), (z * .25, sp, .006, .068, .076), (.07, sp, .004, .066, .086), (.055, sp, .004, .064, .084))], m, angle=180)
        loft([ellipse(s * (sp + .005), -.035, q, a, b, 24, 2.3) for q, a, b in ((0, .046, .132), (.022, .048, .134), (.03, .045, .13), (.055, .043, .115), (.075, .036, .075))], shoe, subsurf=1)
        box((.09, .05, .02), (s * (sp + .005), .065, 0), shoe, bevel=.006)
def lapels(m, F, z0, z1, w=.07, spread=.01, open_=.055):
    for s in (-1, 1):
        def f(u, v, s=s): z = z0 + (z1 - z0) * v; x = spread + open_ * v + w * u * sin(pi * min(1, v * .78 + .14)) ** .8; return (s * x, F(x, z, .009 + .006 * sin(pi * u)), z)
        grid(f, 8, 16, m, angle=180)
def bow(z, y, m, w=.05):
    for s in (-1, 1): loft([[(s * x, y + r * .45 * cos(a), z + r * sin(a)) for a in [tau * i / 14 for i in range(14)]] for x, r in ((.004, .008), (.02, .014), (w * .8, .024), (w, .022))], m, angle=180)
    sphere(.011, (0, y - .004, z), m, seg=14)
def neck(z0, z1, m, r=.05, y=0): loft([ellipse(0, y + .012 * (1 - k), z0 + (z1 - z0) * k, r + .012 * (1 - k) ** 2, r + .012 * (1 - k) ** 2, 24) for k in (0, .3, .6, 1)], m, angle=180)


# ---------- Augustus Finch ----------
SK = "d8a888"; T = "wool_dark"
with group("finch_body"):
    legs("c_24242a_85_0", .86, .11)
    FS = ((.74, .01, .2, .165), (.8, .005, .215, .19), (.95, -.02, .222, .215), (1.08, -.02, .215, .2), (1.22, 0, .215, .165), (1.34, .005, .212, .135), (1.41, .01, .16, .105), (1.45, .015, .085, .075)); torso(T, FS); F = front(FS)
    panel(F, "c_e6e0d2_75_0", 1.0, 1.44, .02, .085, .005, .8); panel(F, "c_5a1a20_60_0", .84, 1.16, .13, .06, .007); lapels("c_08080a_30_0", F, .9, 1.41, .075, .012, .07)
    for z in (.9, .98, 1.06): sphere(.008, (0, F(0, z, .009), z), "gold", (1, .5, 1), 10)
    tube([(.02, -.243, .97), (.07, -.24, .935), (.115, -.215, .96)], .0022, "gold", 6); [sphere(.006, (0, F(0, 1.22 + k * .08, .007), 1.22 + k * .08), "c_101010_20_0", seg=8) for k in range(3)]
    neck(1.42, 1.505, "c_e6e0d2_75_0", .055, .01); bow(1.455, -.068, "c_5a1a20_50_0", .058)
    arm(T, [(-.2, .01, 1.37), (-.27, 0, 1.22), (-.31, -.06, 1.08), (-.32, -.2, 1.0), (-.31, -.27, .985)]); cyl(.034, .03, (-.31, -.262, .985), "c_e6e0d2_75_0", rot=(90, 0, 0), seg=18); hand((-.31, -.29, .985), (.1, -1, -.12), "c_" + SK + "_55_0", 1, 1.15)
    tube([(-.3, -.36, .0), (-.3, -.36, .93)], .011, "mahogany", 12, smooth_path=False); lathe([(.011, .9), (.016, .91), (.016, .93), (.03, .945), (.036, .97), (.028, .995), (0, 1.005)], (-.3, -.36, 0), "gold", 24); cyl(.014, .035, (-.3, -.36, 0), "rubber", seg=14)
    arm(T, [(.2, .01, 1.37), (.3, .03, 1.23), (.34, .0, 1.1), (.25, -.13, 1.1), (.18, -.19, 1.13)]); cyl(.034, .025, (.195, -.178, 1.125), "c_e6e0d2_75_0", rot=(65, 0, -50), seg=18); hand((.17, -.195, 1.135), (-.9, -.35, .3), "c_" + SK + "_55_0", -1, .5, up=(.2, .9, .3))
    extrude([(-.03, 0), (.03, 0), (.036, .035), (.012, .02), (0, .045), (-.012, .02), (-.036, .035)], .008, (.115, -.168, 1.27), "c_e6e0d2_75_0", bevel=.002)
def finch_x(f):
    hr = "c_c4beb4_90_0"
    def side(d):
        if d[2] > .52 - .25 * max(0, d[1]) or d[2] < -.42 or d[1] < -.32 or (d[1] < .0 and d[2] < -.05): return None
        return .009 + .003 * sin(d[2] * 40 + d[0] * 6) * smooth(-.3, .2, d[1]) + .007 * G(d, (d[0], .1, .1), (1, .4, .3))
    shell(f, side, hr)
    for s in (-1, 1):
        tube([(s * .002, -.112, -.03), (s * .02, -.117, -.037), (s * .042, -.103, -.047), (s * .058, -.083, -.043), (s * .066, -.07, -.03)], .0125, hr, 14, radii=[.85, 1.15, .95, .6, .15])
        tube([(s * .071, -.03, .04), (s * .074, -.035, .005), (s * .067, -.045, -.03)], .011, hr, 12, radii=[.8, 1.1, .4])
    tube([(.0315 + .0225 * cos(tau * i / 28), -.0935 - .004 * cos(tau * i / 28), .0135 + .0225 * sin(tau * i / 28)) for i in range(28)], .0017, "gold", 8, closed=True); tube([(.053, -.088, .008), (.062, -.075, -.05), (.05, -.08, -.13)], .0008, "gold", 5)
head("finch", {"skin": SK, "lid": "c08c70", "iris": "4a6a80", "hair": "b8b2a8", "w": .089, "jaw": .16, "cheek": 1.7, "nose": 1.15, "chin": 1.1, "brow": .0062, "tilt": -.006, "lip": "b06a5c", "y": .0}, finch_x, 1.588)

# ---------- Zoltan ----------
SK = "c99570"
with group("zoltan_body"):
    legs("c_121216_80_0", .92, .1); W = "c_131318_70_0"
    ZS = ((.82, 0, .165, .13), (.92, 0, .178, .14), (1.08, -.005, .168, .128), (1.25, 0, .198, .14), (1.4, .005, .212, .125), (1.48, .01, .16, .1), (1.52, .015, .08, .072)); torso(W, ZS); F = front(ZS)
    panel(F, "c_e8e4da_70_0", 1.06, 1.51, .05, .07, .005)
    torso("c_7a1420_40_0", ((.99, 0, .181, .144), (1.02, 0, .184, .149), (1.09, 0, .176, .138), (1.1, 0, .172, .132)), sub=0); lapels("c_7a1420_30_0", F, 1.07, 1.48, .066, .03, .035); [sphere(.006, (0, F(0, z, .007), z), "c_101010_20_0", seg=8) for z in (1.16, 1.25, 1.34)]
    neck(1.49, 1.61, "c_e8e4da_70_0", .05, .01); bow(1.525, -.062, "c_7a1420_40_0", .052)
    n = 48   # cape
    loft([[(rx * sin(a), .035 + ry * -cos(a) + .012 * sin(a * 9) * k, z) for a in [math.radians(42 + 276 * i / n) for i in range(n + 1)]] for z, rx, ry, k in ((1.57, .1, .09, 0), (1.52, .15, .12, .2), (1.45, .27, .16, .3), (1.25, .31, .2, 1), (.9, .345, .25, 2), (.5, .39, .29, 3), (.16, .43, .32, 4))], "cape", closed=False, caps=False, angle=180)
    for s in (-1, 1): grid(lambda u, v: (s * (.055 + .09 * u + .05 * v), -.02 + .06 * u - .035 * (1 - v) - .015 * sin(pi * v), 1.5 + .15 * v - .035 * u), 8, 8, "cape", angle=180)
    sphere(.02, (0, -.112, 1.485), "gold", seg=18); tube([(-.1, -.06, 1.49), (0, -.125, 1.48), (.1, -.06, 1.49)], .004, "gold", 8)
    arm(W, [(-.2, 0, 1.44), (-.31, -.05, 1.36), (-.37, -.12, 1.3), (-.4, -.22, 1.42), (-.41, -.26, 1.52)]); cyl(.031, .025, (-.41, -.258, 1.515), "c_e8e4da_70_0", seg=18, rot=(20, 0, 0)); hand((-.41, -.268, 1.555), (-.05, -.25, 1), "c_f0ece2_70_0", 1, .28, up=(0, 1, .2))
    arm(W, [(.2, 0, 1.44), (.29, .01, 1.3), (.31, -.03, 1.17), (.24, -.17, 1.13), (.2, -.22, 1.13)]); hand((.19, -.235, 1.13), (-.55, -.8, .05), "c_f0ece2_70_0", -1, 1.1); tube([(.32, -.31, 1.0), (.0, -.31, 1.24)], .007, "c_0a0a0c_15_0", 10, smooth_path=False); tube([(.03, -.31, 1.2175), (0, -.31, 1.24)], .0078, "c_f0ece2_30_0", 10, smooth_path=False)
def zoltan_x(f):
    hr = "c_100c0c_22_0"
    shell(f, lambda d: None if (d[2] < .42 - .55 * smooth(-.55, .3, d[1]) - (.35 if d[1] > .2 else 0) or d[2] < -.5) else .009 + .0012 * sin(d[0] * 60), hr)
    for s in (-1, 1): tube([(s * .002, -.114, -.031), (s * .02, -.114, -.034), (s * .042, -.1, -.036), (s * .058, -.096, -.022), (s * .06, -.1, -.006), (s * .05, -.104, -.003)], .0058, hr, 12, radii=[.8, 1.1, .8, .55, .35, .15])
    lathe([(0, -.045), (.006, -.03), (.014, -.008), (.015, .004), (0, .012)], (0, -.099, -.085), hr, 16, rot=(-8, 0, 0))
    n = 40; R_ = lambda r, z, c=0: [(r * .93 * cos(tau * i / n), .012 + r * 1.08 * sin(tau * i / n), z + c * abs(cos(tau * i / n)) ** 2) for i in range(n)]
    loft([R_(.082, .066), R_(.135, .062, .022), R_(.136, .066, .023), R_(.084, .075), R_(.081, .12), R_(.082, .18), R_(.09, .235), R_(.088, .24), R_(.02, .241)], "c_0b0b0d_35_0", angle=50); loft([R_(.0845, .074), R_(.083, .105)], "c_7a1420_40_0", caps=False)
head("zoltan", {"skin": SK, "lid": "a87550", "iris": "3a2412", "hair": "100c0c", "w": .079, "jaw": .36, "len": .118, "nose": 1.25, "chin": 1.4, "cheek": .8, "brow": .0048, "arch": 1.7, "tilt": .01, "lip": "9a5444", "shadow": "5a3428"}, zoltan_x, 1.672)

# ---------- Vivienne Vale ----------
SK = "e3b496"; DR = "gown"
with group("vivienne_body"):
    n = 56
    def ring(z, a, b, k, y=0): return [(a * cos(t) * (1 + k * sin(t * 9 + 1)), y + b * sin(t) * (1 + k * cos(t * 11)), z) for t in [tau * i / n for i in range(n)]]
    loft([ring(0.005, .33, .34, .07, .06), ring(.12, .275, .27, .06, .04), ring(.3, .21, .19, .035, .015), ring(.5, .172, .15, .015), ring(.7, .165, .142, .005), ring(.88, .17, .145, 0), ring(.98, .15, .125, 0), ring(1.08, .118, .1, 0), ring(1.17, .128, .116, 0, -.006), ring(1.25, .141, .13, 0, -.012), ring(1.31, .143, .112, 0, -.004), ring(1.345, .14, .096, 0)], DR, angle=180)
    tube([(s_ * .145 * cos(t) if False else .142 * cos(t), .098 * sin(t), 1.346) for t in [tau * i / 32 for i in range(32)] for s_ in (1,)], .006, "gold", 8, closed=True)
    C = "c_" + SK + "_50_0"
    loft([ellipse(0, y, z, a, b, 32, p) for z, y, a, b, p in ((1.3, 0, .134, .092, 2), (1.35, .004, .142, .085, 2.1), (1.385, .008, .152, .07, 2.2), (1.412, .01, .142, .056, 2.1), (1.435, .01, .09, .05, 2), (1.46, .01, .048, .045, 2), (1.55, .005, .042, .042, 2))], C, subsurf=1, angle=180)
    tube([(.056 * cos(t), .005 + .058 * sin(t) - .012, 1.456 + .012 * sin(t)) for t in [tau * i / 28 for i in range(28)]], .0045, "crystal", 8, closed=True); lathe([(0, -.022), (.009, -.008), (0, .008)], (0, -.066, 1.435), "crystal", 10)
    gl = "gown"
    for s in (-1, 1): sphere(.04, (s * .146, .009, 1.378), C, (1.05, .95, .95), 24)
    arm(C, [(-.148, .01, 1.385), (-.2, .01, 1.31), (-.225, .02, 1.22)], (1, .95, .85), .036); arm(gl, [(-.215, .015, 1.25), (-.25, .03, 1.13), (-.24, .0, 1.04), (-.18, -.05, .995)], (.95, .9, .85, .75), .036); hand((-.175, -.055, .99), (.75, -.55, -.35), gl, 1, .4, up=(-.4, -.7, .5))
    arm(C, [(.148, .01, 1.385), (.2, 0, 1.31), (.22, -.01, 1.22)], (1, .95, .85), .036); arm(gl, [(.213, -.005, 1.25), (.235, -.04, 1.13), (.2, -.16, 1.12), (.15, -.235, 1.2)], (.95, .9, .82, .72), .036); hand((.143, -.245, 1.213), (-.35, -.35, .85), gl, -1, .5, up=(.2, .9, .4))
    # satin-lined stole over the shoulders
    def stole(u, v):
        t = math.radians(-62 + 304 * u); r = .058 + .006 * sin(u * 70) + .005 * sin(v * tau * 3 + u * 40); e = 1 - .35 * abs(2 * u - 1) ** 6; w = tau * v
        x, y, z = .172 * cos(t), .012 + .098 * sin(t), 1.355 - .05 * max(0, -sin(t)) - .02 * abs(cos(t)); n = Vector((cos(t), sin(t) * .8, 0)).normalized()
        return (x + n.x * r * e * cos(w) * .8, y + n.y * r * e * cos(w) * .8, z + r * e * 1.25 * sin(w))
    grid(stole, 90, 18, "c_e4d8c8_95_0", angle=180)
def viv_x(f):
    hr = "hair_red"
    def sc(d):
        line = .5 - .75 * smooth(-.8, -.05, d[1]) - (.8 if d[1] > .1 else 0) + .12 * d[0] * (d[1] < 0)
        if d[2] < line: return None
        return .014 + .006 * sin(d[0] * 22 + d[2] * 14) * .6 + .006 * max(0, d[2])
    shell(f, sc, hr)
    for s in (-1, 1):
        for k in range(7):
            a = math.radians(38 + k * 23); r = .083; x, y = s * r * sin(a) * .98, .004 - r * cos(a) * .95; L = .17 + .02 * (k % 3) + .02 * k / 6
            tube([(x * .82, y * .85, .06), (x * 1.1, y * 1.05, .01), (x * 1.02, y * 1.06, -.05), (x * 1.22, y * 1.16, -.1), (x * 1.08, y * 1.1, -L + .015), (x * .92, y * .96, -L - .004)], .025, hr, 14, radii=[.8, 1, .95, 1.05, .85, .25])
    tube([(-.03, -.078, .088), (.02, -.092, .078), (.06, -.078, .052), (.083, -.045, .012)], .021, hr, 14, radii=[.5, 1.1, 1.1, .7]); tube([(-.03, -.078, .088), (-.062, -.06, .065), (-.08, -.03, .02)], .018, hr, 14, radii=[.5, 1, .7])
    extrude([((.022 if i % 2 == 0 else .009) * sin(i * pi / 5), (.022 if i % 2 == 0 else .009) * cos(i * pi / 5)) for i in range(10)], .005, (.066, -.082, .062), "crystal", rot=(-12, 0, 38), bevel=.001)
    for s in (-1, 1): lathe([(0, -.03), (.005, -.018), (.002, -.004), (0, 0)], (s * .075, -.012, -.018), "crystal", 8)
head("vivienne", {"skin": SK, "lid": "9a7a8a", "iris": "2f6a52", "hair": "5a2412", "w": .078, "jaw": .36, "nose": .72, "chin": .85, "lips": 1.25, "lip": "a01c28", "brow": .0027, "arch": 1.5, "tilt": -.005, "lidup": 32, "lashes": True, "shadow": "8a6a78", "cheek": .9, "len": .104}, viv_x, 1.6)

# ---------- Dot Pepper ----------
SK = "8a5a3e"
with group("dot_body"):
    D = "c_27405e_90_0"; Y = "c_c49a34_85_0"
    legs(D, .78, .088, "c_3a2416_45_0"); 
    for s in (-1, 1): lathe([(.079, .1), (.081, .1), (.082, .15), (.074, .152)], (s * .088, .004, 0), "c_3d5a7c_90_0", 24)
    torso(D, ((.7, 0, .155, .13), (.78, 0, .165, .138), (.9, 0, .15, .125), (.98, 0, .142, .117), (1.0, 0, .138, .113)), sub=1)
    DS = ((.93, 0, .136, .11), (1.05, 0, .15, .12), (1.18, 0, .165, .122), (1.27, .005, .168, .108), (1.34, .01, .11, .08), (1.37, .01, .06, .06)); torso(Y, DS); F = front(DS)
    panel(F, D, .93, 1.2, .115, .095, .009); box((.11, .012, .09), (0, -.14, 1.06), "c_3d5a7c_90_0", bevel=.004); [tube([(x, -.145, 1.1), (x, -.147, 1.2)], .005, c, 8, smooth_path=False) for x, c in ((-.03, "c_a01818_40_0"), (.0, "steel"), (.03, "c_d8c020_40_0"))]
    for s in (-1, 1): tube([(s * .085, -.128, 1.18), (s * .095, -.1, 1.29), (s * .085, 0, 1.345), (s * .07, .09, 1.25), (s * .04, .118, 1.0)], .013, D, 8); cyl(.013, .008, (s * .085, -.133, 1.18), "brass", rot=(90, 0, 0), seg=14)
    C = "c_" + SK + "_55_0"; neck(1.35, 1.46, C, .04, .008)
    for s in (-1, 1): grid(lambda u, v: (s * (.005 + .06 * u), -.062 - .012 * sin(pi * v) + .075 * u * u, 1.372 - .035 * v - .01 * u), 6, 4, Y, angle=180)
    arm(Y, [(-.15, .01, 1.295), (-.205, .015, 1.21), (-.225, .01, 1.13)], (1.1, 1.05, 1), .046); lathe([(.045, 0), (.052, .0), (.052, .03), (.046, .032)], (-.226, .01, 1.115), "c_a8842c_85_0", 20); arm(C, [(-.225, .01, 1.13), (-.23, -.04, 1.03), (-.21, -.16, 1.02), (-.2, -.2, 1.03)], (1, .95, .8, .72), .034); hand((-.198, -.21, 1.03), (.15, -1, .1), C, 1, 1.1)
    tube([(-.245, -.285, 1.0), (-.12, -.285, 1.09)], .008, "chrome", 10, smooth_path=False); [box((.014, .014, .035), (-.112 + x, -.285, 1.085 + z), "chrome", rot=(0, 52, 0), bevel=.003) for x, z in ((.006, -.012), (-.012, .012))]
    arm(Y, [(.15, .01, 1.295), (.215, .015, 1.21), (.245, .02, 1.13)], (1.1, 1.05, 1), .046); lathe([(.045, 0), (.052, .0), (.052, .03), (.046, .032)], (.246, .02, 1.115), "c_a8842c_85_0", 20); arm(C, [(.245, .02, 1.13), (.27, .03, 1.03), (.2, -.03, .95), (.17, -.045, .93)], (1, .95, .8, .72), .034); hand((.165, -.05, .925), (-.6, -.5, -.4), C, -1, .5, up=(.5, -.6, .4))
def dot_x(f):
    hr = "c_1a100c_90_0"
    shell(f, lambda d: None if (d[2] < .5 - .7 * smooth(-.75, .0, d[1]) - (.55 if d[1] > .15 else 0)) else .016 + .004 * sin(d[0] * 45) * sin(d[1] * 45 + 1) + .004 * sin(d[2] * 50), hr)
    for s in (-1, 1):
        for k in range(26): a, b = rnd.uniform(0, tau), rnd.uniform(-1, 1); r = .036; sphere(.016, (s * .088 + r * .8 * cos(a) * math.sqrt(1 - b * b), .03 + r * sin(a) * math.sqrt(1 - b * b), .0 + r * b), hr, seg=10)
        sphere(.036, (s * .088, .03, 0), hr, seg=16); lathe([(.026, 0), (.03, .006), (.026, .012)], (s * .07, .026, .004), "c_a01818_60_0", 16, rot=(0, s * 90, 0))
    n = 40; cp = "c_6a4a34_95_0"; Q = lambda r, z, y=0, t=0: [(r * cos(tau * i / n), y + .008 + r * 1.12 * sin(tau * i / n), z + t * sin(tau * i / n)) for i in range(n)]
    loft([Q(.082, .058, 0, .008), Q(.086, .062, 0, .008), Q(.106, .082, 0, .012), Q(.108, .096, 0, .014), Q(.085, .122, 0, .012), Q(.04, .134, 0, .006), Q(.005, .136)], cp, angle=180); sphere(.01, (0, .008, .137), cp, (1, 1, .6), 14)
    grid(lambda u, v: ((u - .5) * .15 * (1 - .1 * v), -.076 - (.055 * v + .012) * cos((u - .5) * 2.4) + .03 * abs(u - .5), .06 - .016 * v - .05 * (u - .5) ** 2), 16, 6, cp, angle=180)
    for x, z in ((-.03, -.018), (-.038, -.012), (-.045, -.02), (.03, -.018), (.038, -.012), (.045, -.02)): sphere(.0015, (x, -.0905 + abs(x) * .16, z), "c_5a3424_60_0", seg=6)
head("dot", {"skin": SK, "lid": "6f452e", "iris": "3a2010", "hair": "1a100c", "w": .083, "jaw": .24, "nose": .82, "chin": .8, "cheek": 1.3, "lips": 1.2, "lip": "8a4038", "brow": .0036, "arch": 1.2, "shadow": "5f3a28"}, dot_x, 1.525)
export("characters", morph=True)
