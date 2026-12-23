"""Heads, hands, clothes and mouths shared by every suspect in every case."""
from nb import *
import props as P
import nb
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
