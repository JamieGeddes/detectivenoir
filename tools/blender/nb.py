"""Modelling toolkit for The Midnight Star. Units are metres, Z up, UVs in metres.

Object name prefixes drive behaviour in scripts/level.gd:
  S_ static with collision   N_ static, no collision   P_ prop looked up by name
Materials carry only a name; scripts/materials.gd builds the real surface.
  c_RRGGBB_rough_metal -> plain colour    d_name -> assets/decals/name.png
"""
# B_ is static with a simple box collider, C_ is an invisible collider.
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = {}
_bag = [[]]
rnd = random.Random(7)
pi, sin, cos, tau = math.pi, math.sin, math.cos, math.tau


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    FONTS.clear()
    _bag[:] = [[]]


def mat(name):
    m = bpy.data.materials.get(name)
    if not m:
        m = bpy.data.materials.new(name)
        if name.startswith("c_"):
            h = name.split("_")[1]
            m.diffuse_color = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)] + [1]
    return m


def cube_uv(me, swap=False):
    uv = me.uv_layers.new(name="UVMap") if not me.uv_layers else me.uv_layers[0]
    for p in me.polygons:
        n = p.normal
        ax = max(range(3), key=lambda i: abs(n[i]))
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co
            u, v = ((c.y, c.z), (c.x, c.z), (c.x, c.y))[ax]
            uv.data[li].uv = (v, u) if swap else (u, v)


def _finish(me, name, m, angle=40, uv=True, swap=False, bevel=0, seg=2, smooth=True, subsurf=0):
    """Bake modifiers so linked duplicates stay instanced after export."""
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    if m is not None and not me.materials:
        me.materials.append(mat(m))
    if bevel or subsurf:
        if bevel:
            b = ob.modifiers.new("b", "BEVEL")
            b.width, b.segments, b.limit_method, b.angle_limit = bevel, seg, "ANGLE", math.radians(35)
        if subsurf:
            s = ob.modifiers.new("s", "SUBSURF")
            s.levels = s.render_levels = subsurf
        for p in me.polygons:
            p.use_smooth = True
        if bevel and not subsurf:
            w = ob.modifiers.new("w", "WEIGHTED_NORMAL")
            w.keep_sharp = False
        dg = bpy.context.evaluated_depsgraph_get()
        ob.data = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        ob.modifiers.clear()
    elif smooth:
        for p in me.polygons:
            p.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(angle))
    if uv:
        cube_uv(ob.data, swap)
    _bag[-1].append(ob)
    return ob


def _xf(bm, loc, rot):
    M = Matrix.Translation(loc) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()
    bm.transform(M)


def _mesh(bm, name="m"):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return me


# ---------- primitives ----------
def box(size, loc, m, bevel=0.006, rot=(0, 0, 0), swap=False, taper=None, seg=2):
    """loc is the centre of the base."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        top = v.co.z > 0
        v.co = Vector((v.co.x * size[0], v.co.y * size[1], (v.co.z + .5) * size[2]))
        if taper and top:
            v.co.x *= taper
            v.co.y *= taper
    _xf(bm, loc, rot)
    return _finish(_mesh(bm), "box", m, bevel=min(bevel, min(size) * .45), swap=swap, seg=seg)


def cyl(r, h, loc, m, seg=24, r2=None, rot=(0, 0, 0), bevel=0, swap=False, caps=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, h / 2))
    _xf(bm, loc, rot)
    return _finish(_mesh(bm), "cyl", m, bevel=bevel, swap=swap)


def lathe(prof, loc, m, seg=32, rot=(0, 0, 0), scale=(1, 1, 1), angle=40, swap=False):
    """prof: [(radius, z)] from bottom to top."""
    bm = bmesh.new()
    rings = []
    for r, z in prof:
        if r < 1e-5:
            rings.append([bm.verts.new((0, 0, z * scale[2]))])
        else:
            rings.append([bm.verts.new((r * cos(tau * i / seg) * scale[0], r * sin(tau * i / seg) * scale[1], z * scale[2])) for i in range(seg)])
    _skin(bm, rings)
    _xf(bm, loc, rot)
    return _finish(_mesh(bm), "lathe", m, angle=angle, swap=swap)


def _skin(bm, rings, closed=True):
    for a, b in zip(rings, rings[1:]):
        n = max(len(a), len(b))
        for i in range(n if closed else n - 1):
            j = (i + 1) % n
            f = [a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]]
            f = list(dict.fromkeys(f))
            if len(f) > 2:
                try:
                    bm.faces.new(f)
                except ValueError:
                    pass


def loft(sections, m, loc=(0, 0, 0), rot=(0, 0, 0), caps=True, subsurf=0, angle=60, closed=True, swap=False):
    """sections: list of point rings with equal counts."""
    bm = bmesh.new()
    rings = [[bm.verts.new(p) for p in s] for s in sections]
    _skin(bm, rings, closed)
    if caps and closed:
        for r in (rings[0], rings[-1]):
            try:
                bm.faces.new(r)
            except ValueError:
                pass
    _xf(bm, loc, rot)
    return _finish(_mesh(bm), "loft", m, angle=angle, subsurf=subsurf, swap=swap)


def ellipse(cx, cy, z, rx, ry, n=24, power=2.0):
    out = []
    for i in range(n):
        a = tau * i / n
        c, s = cos(a), sin(a)
        out.append((cx + rx * math.copysign(abs(c) ** (2 / power), c), cy + ry * math.copysign(abs(s) ** (2 / power), s), z))
    return out


def tube(pts, r, m, seg=10, closed=False, smooth_path=True, radii=None):
    cu = bpy.data.curves.new("t", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth, cu.bevel_resolution = r, max(1, seg // 4)
    cu.use_fill_caps = True
    if smooth_path and len(pts) > 2:
        sp = cu.splines.new("NURBS")
        sp.order_u = 3
        sp.use_endpoint_u = not closed
        cu.resolution_u = 5
    else:
        sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        sp.points[i].co = (*p, 1)
        if radii:
            sp.points[i].radius = radii[i]
    sp.use_cyclic_u = closed
    return _curve(cu, m)


def _curve(cu, m, angle=50):
    ob = bpy.data.objects.new("cu", cu)
    bpy.context.scene.collection.objects.link(ob)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    bpy.data.objects.remove(ob)
    me.materials.clear()
    return _finish(me, "tube", m, angle=angle)


def text(s, size, loc, m, font="Limelight-Regular", depth=0.01, rot=(90, 0, 0), align="CENTER", bevel=0.0):
    f = FONTS.get(font)
    if not f:
        f = FONTS[font] = bpy.data.fonts.load(f"{ROOT}/assets/fonts/{font}.ttf")
    cu = bpy.data.curves.new("x", "FONT")
    cu.body, cu.size, cu.extrude, cu.font = s, size, depth, f
    cu.align_x, cu.align_y = align, "CENTER"
    cu.bevel_depth, cu.resolution_u = bevel, 4
    ob = _curve(cu, m, 30)
    ob.data.transform(Matrix.Translation(loc) @ Euler([math.radians(a) for a in rot]).to_matrix().to_4x4())
    return ob


def card(w, h, loc, m, rot=(0, 0, 0), tile=None, thick=0):
    """Quad facing +Z before rotation. UVs 0-1, or repeated by tile=(u,v)."""
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UVMap")
    vs = [bm.verts.new((x * w / 2, y * h / 2, 0)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    f = bm.faces.new(vs)
    tu, tv = tile or (1, 1)
    for l, uv in zip(f.loops, ((0, 0), (tu, 0), (tu, tv), (0, tv))):
        l[uvl].uv = uv
    _xf(bm, loc, rot)
    me = bpy.data.meshes.new("card")
    bm.to_mesh(me)
    bm.free()
    return _finish(me, "card", m, uv=False, smooth=False)


def grid(fn, nu, nv, m, uvscale=(1, 1), angle=80, thick=0):
    """Surface from fn(u, v) -> (x, y, z), u and v in 0-1."""
    bm = bmesh.new()
    uvl = bm.loops.layers.uv.new("UVMap")
    vs = [[bm.verts.new(fn(i / nu, j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]
    for i in range(nu):
        for j in range(nv):
            f = bm.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
            for l, (a, b) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                l[uvl].uv = (a / nu * uvscale[0], b / nv * uvscale[1])
    me = bpy.data.meshes.new("grid")
    bm.to_mesh(me)
    bm.free()
    return _finish(me, "grid", m, uv=False, angle=angle)


def sphere(r, loc, m, scale=(1, 1, 1), seg=24, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(6, seg // 2), radius=r)
    for v in bm.verts:
        v.co = Vector((v.co.x * scale[0], v.co.y * scale[1], v.co.z * scale[2]))
    _xf(bm, loc, rot)
    return _finish(_mesh(bm), "sph", m, angle=180)


def extrude(poly, depth, loc, m, rot=(0, 0, 0), bevel=0, swap=False):
    """Extrude a 2D outline (x, z) along +Y."""
    bm = bmesh.new()
    a = [bm.verts.new((x, 0, z)) for x, z in poly]
    b = [bm.verts.new((x, depth, z)) for x, z in poly]
    bm.faces.new(a)
    bm.faces.new(list(reversed(b)))
    for i in range(len(poly)):
        j = (i + 1) % len(poly)
        bm.faces.new((a[i], b[i], b[j], a[j]))
    _xf(bm, loc, rot)
    return _finish(_mesh(bm), "ext", m, bevel=bevel, swap=swap, angle=30)


# ---------- grouping ----------
class group:
    """Join everything built inside into one object. Origin stays at the local origin."""
    def __init__(self, name, loc=(0, 0, 0), rot=0, scale=1, pivot=None):
        self.name, self.loc, self.rot, self.scale, self.pivot = name, loc, rot, scale, pivot

    def __enter__(self):
        _bag.append([])
        return self

    def __exit__(self, *e):
        obs = _bag.pop()
        if e[0]:
            return
        self.ob = join(obs, self.name)
        if self.pivot:
            self.ob.data.transform(Matrix.Translation([-c for c in self.pivot]))
            self.loc = [a + b for a, b in zip(self.loc, self.pivot)]
        self.ob.location = self.loc
        self.ob.rotation_euler = (0, 0, math.radians(self.rot))
        self.ob.scale = (self.scale,) * 3
        _bag[-1].append(self.ob)


def join(obs, name):
    bpy.ops.object.select_all(action="DESELECT")
    for o in obs:
        for u in o.data.uv_layers:
            u.name = "UVMap"
        if o.data.users > 1:
            o.data = o.data.copy()
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1:
        bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    ob.name = ob.data.name = name
    ca = ob.data.color_attributes
    if "Col" in ca:
        ca.active_color_name = "Col"
        ca.render_color_index = ca.find("Col")
    return ob


def dup(g, loc, rot=0, scale=1, name=None):
    src = g.ob if isinstance(g, group) else g
    o = src.copy()
    o.name = name or src.name
    o.location = loc
    o.rotation_euler = (0, 0, math.radians(rot))
    o.scale = scale if isinstance(scale, tuple) else (scale,) * 3
    bpy.context.scene.collection.objects.link(o)
    _bag[-1].append(o)
    return o


def export(name, morph=False):
    path = f"{ROOT}/assets/models/{name}.glb"
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", export_yup=True, export_apply=False,
                              export_materials="EXPORT", export_animations=False, export_morph=morph,
                              export_morph_normal=morph, export_vertex_color="ACTIVE")
    tris = sum(len(p.vertices) - 2 for o in bpy.data.objects if o.type == "MESH" for p in o.data.polygons)
    print(f"EXPORTED {name}: {len(bpy.data.objects)} objects, {tris} tris, {os.path.getsize(path) // 1024} KB")


# ---------- shared architecture ----------
def panelled_wall(length, height, base, paper, wood="walnut", rail=1.05, step=.8, cornice=True, holes=()):
    """Wall along +X facing -Y (room side), wainscot plus paper. holes: (x0, x1, z0, z1)."""
    xs = sorted({0, length, *[h[0] for h in holes], *[h[1] for h in holes]})
    zs = sorted({0, rail, height, *[h[2] for h in holes], *[h[3] for h in holes]})
    for x0, x1 in zip(xs, xs[1:]):
        for z0, z1 in zip(zs, zs[1:]):
            cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
            if any(h[0] < cx < h[1] and h[2] < cz < h[3] for h in holes):
                continue
            m = wood if cz < rail else paper
            box((x1 - x0, .12, z1 - z0), (cx, .06, z0), m, bevel=0)
    def runs(z):
        cut = sorted((h[0], h[1]) for h in holes if h[2] <= z <= h[3])
        a = 0
        for c0, c1 in cut:
            if c0 > a + .01:
                yield a, c0
            a = c1
        if a < length - .01:
            yield a, length
    for a, b in runs(.05):
        w = b - a
        box((w, .035, .16), (a + w / 2, -.012, 0), wood, bevel=.012)
        box((w, .02, .025), (a + w / 2, -.03, 0), wood, bevel=.008)
    for a, b in runs(rail):
        w = b - a
        box((w, .07, .035), (a + w / 2, -.022, rail - .01), wood, bevel=.012)
        box((w, .03, .07), (a + w / 2, -.012, rail - .085), wood, bevel=.012)
        n = max(1, round(w / step))
        for i in range(n):
            pw = w / n
            cx = a + (i + .5) * pw
            iw, z0, z1 = pw - .16, .25, rail - .16
            if iw < .12:
                continue
            for s in (-1, 1):
                box((.028, .03, z1 - z0), (cx + s * iw / 2, -.008, z0), wood, bevel=.01, swap=True)
                box((iw, .03, .028), (cx, -.008, z0 if s < 0 else z1), wood, bevel=.01)
            box((iw - .09, .02, z1 - z0 - .09), (cx, -.004, z0 + .055), wood, bevel=.009, swap=True)
    if cornice:
        extrude([(0, 0), (.14, 0), (.14, -.02), (.1, -.035), (.08, -.07), (.04, -.1), (.02, -.14), (0, -.14)], length, (0, 0, height), "ceiling", rot=(0, 0, -90))


def door(w=.9, h=2.1, m="mahogany", glass=None, knob="brass"):
    """Panelled door, hinge at x=0, front faces -Y."""
    t = .045
    gz = 1.05 if glass else None
    for x in (.06, w - .06):
        box((.12, t, h), (x, 0, 0), m, swap=True, bevel=.004)
    for z, hh in ((0, .22), (.95, .14), (h - .14, .14)):
        box((w - .24, t, hh), (w / 2, 0, z), m, bevel=.004)
    if not glass:
        box((w - .24, .02, h), (w / 2, 0, 0), m, swap=True, bevel=0)
        for z0, z1 in ((.24, .93), (1.11, h - .16)):
            box((w - .34, .036, z1 - z0 - .08), (w / 2, 0, z0 + .04), m, swap=True, bevel=.012)
    else:
        box((w - .24, .02, .8), (w / 2, 0, .2), m, bevel=0)
        box((w - .34, .036, .65), (w / 2, 0, .26), m, swap=True, bevel=.012)
        box((w - .24, .012, h - 1.23), (w / 2, 0, 1.09), glass, bevel=0)
    for s in (-1, 1):
        cyl(.028, .012, (w - .06, s * t / 2, 1.0), knob, rot=(s * -90, 0, 0))
        lathe([(0, .07), (.022, .066), (.03, .05), (.026, .035), (.012, .025), (.012, 0)][::-1], (w - .06, s * t / 2, 1.0), knob, rot=(s * -90, 0, 0), seg=20)
        box((.05, .006, .2), (w - .06, s * (t / 2 + .002), .88), knob, bevel=.002)


def door_frame(w, h, m="mahogany", depth=.16):
    for x in (-.05, w + .05):
        box((.1, depth, h + .1), (x, 0, 0), m, swap=True, bevel=.012)
    box((w + .24, depth + .03, .13), (w / 2, 0, h + .01), m, bevel=.014)
