"""Les modèles « jouet » du toit : couleurs de sommets (pas de texture), une seule matière côté moteur pour tous (`useToy`), donc un seul
tracé pour toute la terrasse et un seul pour tout le dehors. L'ombre des creux, les arêtes claires et la variation de teinte sont cuites
dans les sommets (`toy`), et les normales sont pondérées par l'aire : un petit chanfrein suffit, les grands plans restent plats.

- `boxes(nom, [(taille, position, couleur, ry?), …], r)` : une série de petites boîtes chanfreinées en un objet (44 triangles chacune).
- `leaves(nom, [(position, direction, longueur, largeur, couleur), …])` : des feuilles pliées, 8 triangles chacune.
- `ROOF_OUT` : dossier d'essai (sinon public/models/roof).
"""
import math, os, random
import bpy, bmesh
from _lib import *
import gummy
from gummy import _mesh_obj, _keep, _rgb, _polish  # noqa
from mathutils import Matrix, Vector

if os.environ.get('ROOF_OUT'):
    OUT = os.environ['ROOF_OUT']
PI, PI2 = math.pi, math.pi / 2

# la palette du toit (src/scene/roof/materials.ts)
STEEL, STEEL_L, STEEL_D = 0x34323c, 0x4d4a58, 0x26242c
BRICK, BRICK_L, BRICK_D, STONE, STONE_L, STONE_D = 0xa85a48, 0xb86a54, 0x94493a, 0xd8c8b0, 0xe6d8c2, 0xc0ae96
TEAK, TEAK_L, TEAK_D, TEAK_DD = 0xa8754a, 0xbf8a5a, 0x8a5c3a, 0x5e3f2a
CREAM, CREAM_D, MUST, RUST, TEAL, TEAL_D, GREEN = 0xefe4cf, 0xdccfb2, 0xd9a441, 0xb4573a, 0x2f6b6b, 0x265a5a, 0x2f5a4c
BRASS, BRASS_D, ZINC, ZINC_L, ZINC_D = 0xd9b25a, 0xb08a3e, 0xaab4bf, 0xc6ced8, 0x858f9c
TERRA, TERRA_L, TERRA_D, SOIL = 0xd98a6e, 0xe6a288, 0xb86a50, 0x5a4030
RED, PLAID, PINK, BLUE = 0xc7503c, 0x8e2f3a, 0xe8a5a0, 0xa8c8e8


def mix(a, b, t):
    f = lambda s: round(((a >> s) & 255) * (1 - t) + ((b >> s) & 255) * t)
    return f(16) << 16 | f(8) << 8 | f(0)


def boxes(name, items, r=0.01, seg=1):
    # un barreau ou une moulure de moins de 3,4 cm d'épaisseur : son chanfrein ne se verrait pas (12 triangles au lieu de 44)
    if r:
        fine = [it for it in items if sorted(it[0])[1] < 0.034]
        if fine:
            boxes(name + '_fin', fine, r=0)
            items = [it for it in items if sorted(it[0])[1] >= 0.034]
            if not items:
                return
    bm = bmesh.new()
    cl = bm.loops.layers.float_color.new('Col')
    for it in items:
        (w, h, d), pos, col = it[:3]
        R = it[3] if len(it) > 3 else None
        if R is None:
            R = Matrix.Identity(3)
        elif isinstance(R, (int, float)):
            R = eul(0, R, 0)
        vs = [bm.verts.new(T2B @ (Vector(pos) + R @ Vector((sx * w / 2, sy * h / 2, sz * d / 2)))) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        c = _rgb(col)
        for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            fc = bm.faces.new([vs[i] for i in f])
            for l in fc.loops:
                l[cl] = c
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    if r:
        m = obj.modifiers.new('bevel', 'BEVEL')
        m.width, m.segments, m.limit_method = r, seg, 'NONE'
    obj['gummy_kind'] = 0
    gummy._objs.append(obj)
    return obj


def leaves(name, items, fold=0.25):
    """Des feuilles : losange plié (nervure en creux), deux faces. `dir` va du pied à la pointe."""
    bm = bmesh.new()
    cl = bm.loops.layers.float_color.new('Col')
    for it in items:
        pos, d, L, W, col = it[:5]
        d = Vector(d).normalized()
        up = Vector(it[5]) if len(it) > 5 else Vector((0, 1, 0))
        s = d.cross(up)
        if s.length < 0.05:
            s = d.cross(Vector((1, 0, 0)))
        s.normalize()
        n = s.cross(d).normalized()
        p = Vector(pos)
        pts = [p, p + d * L * 0.45 + s * W / 2 + n * W * fold, p + d * L, p + d * L * 0.45 - s * W / 2 + n * W * fold, p + d * L * 0.5 + n * W * 0.12, p + d * L * 0.5 - n * W * 0.12]
        v = [bm.verts.new(T2B @ q) for q in pts]
        c, c2 = _rgb(col), _rgb(mix(col, 0xffffff, 0.14))
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
            for tri, cc in (((a, b, 4), c2 if a in (0, 1) else c), ((b, a, 5), c)):
                f = bm.faces.new([v[i] for i in tri])
                for l in f.loops:
                    l[cl] = cc
    obj = _mesh_obj(name, bm)
    obj['gummy_kind'] = 0
    gummy._objs.append(obj)
    return obj


def slab(name, nu, nv, fn, colfn, th=0.012):
    """Une étoffe : une nappe de (nu+1)×(nv+1) points `fn(u, v)` épaissie de `th` le long de x, couleur par case `colfn(u, v)`."""
    bm = bmesh.new()
    cl = bm.loops.layers.float_color.new('Col')
    g = [[[bm.verts.new(T2B @ (Vector(fn(i / nu, j / nv)) + Vector((s * th / 2 * (0.35 if i in (0, nu) or j in (0, nv) else 1), 0, 0)))) for j in range(nv + 1)] for i in range(nu + 1)] for s in (-1, 1)]

    def quad(vs, c):
        f = bm.faces.new(vs)
        for l in f.loops:
            l[cl] = _rgb(c)
    for i in range(nu):
        for j in range(nv):
            c = colfn((i + 0.5) / nu, (j + 0.5) / nv)
            quad([g[1][i][j], g[1][i + 1][j], g[1][i + 1][j + 1], g[1][i][j + 1]], c)
            quad([g[0][i][j + 1], g[0][i + 1][j + 1], g[0][i + 1][j], g[0][i][j]], c)
    ring = [(i, 0) for i in range(nu)] + [(nu, j) for j in range(nv)] + [(i, nv) for i in range(nu, 0, -1)] + [(0, j) for j in range(nv, 0, -1)]
    for a, b in zip(ring, ring[1:] + ring[:1]):
        c = colfn(min(0.99, max(0.01, a[0] / nu)), min(0.99, max(0.01, a[1] / nv)))
        quad([g[0][a[0]][a[1]], g[0][b[0]][b[1]], g[1][b[0]][b[1]], g[1][a[0]][a[1]]], c)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    obj['gummy_kind'] = 0
    gummy._objs.append(obj)
    return obj


def pot(p, r, h, col=TERRA, soil=SOIL, seg=18):
    """Un pot de terre cuite galbé, ouvert, sa collerette, sa terre et un filet clair."""
    rb, lip = r * 0.72, min(h * 0.2, 0.06)
    lathe('pot', [(0.001, 0), (rb, 0), (rb * 1.03, 0.012), (r * 0.9, h * 0.55), (r * 0.96, h - lip), (r * 1.08, h - lip * 0.9), (r * 1.1, h - lip * 0.35), (r * 1.04, h), (r * 0.9, h), (r * 0.86, h - lip), (r * 0.84, h - lip * 1.1)], p, col, seg=seg)
    cyl('terre', r * 0.88, 0.02, (p[0], p[1] + h - lip * 0.75, p[2]), soil, seg=seg)
    torus('filet', r * 0.9, 0.006, (p[0], p[1] + h * 0.52, p[2]), mix(col, 0xffffff, 0.3), seg=seg, minor=5)


def shell_leaves(rng, c, rad, n, L, W, cols, droop=0.0, out=0.75):
    """n feuilles réparties sur un ellipsoïde (centre c, rayons rad), tournées vers l'extérieur, un peu au hasard."""
    res = []
    for i in range(n):
        y = 1 - (i + 0.5) * 2 / n
        if y < -0.75:
            continue
        a, q = i * 2.39996 + rng.random() * 0.5, math.sqrt(1 - y * y)
        o = Vector((math.cos(a) * q, y, math.sin(a) * q))
        p = Vector(c) + Vector((o.x * rad[0], o.y * rad[1], o.z * rad[2])) * (0.86 + rng.random() * 0.12)
        d = o * out + Vector((rng.uniform(-0.6, 0.6), rng.uniform(-0.1, 0.8) - droop, rng.uniform(-0.6, 0.6)))
        col = cols[rng.randrange(len(cols))]
        col = mix(col, 0xfff6c8, 0.16 * max(0, y) * rng.random())
        k = 0.8 + rng.random() * 0.45
        res.append((p, d, L * k, W * k, col, o))
    return res


def toy(name, ao=0.5, ao_dist=0.2, edge=0.3, vary=0.05, foot=0.0, maxlen=0, cap=30000, smooth=True, rays=20, weighted=True):
    """Joint tout, cuit l'ombre dans les sommets, pondère les normales par l'aire et écrit <name>.glb (couleurs de sommets)."""
    objs = gummy._objs
    for o in objs:
        bpy.context.view_layer.objects.active = o
        for m in list(o.modifiers):
            bpy.ops.object.modifier_apply(modifier=m.name)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    obj = bpy.context.active_object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    _polish(obj, ao=ao, ao_rays=rays, ao_dist=ao_dist, edge=edge, vary=vary, foot=foot, maxlen=maxlen, cap=cap)
    bpy.ops.object.shade_smooth()
    if weighted:
        m = obj.modifiers.new('wn', 'WEIGHTED_NORMAL')
        m.mode, m.weight, m.keep_sharp = 'FACE_AREA', 50, False
        bpy.ops.object.modifier_apply(modifier=m.name)
    me = obj.data
    me.color_attributes.active_color = me.color_attributes['Col']
    me.color_attributes.render_color_index = me.color_attributes.active_color_index
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, name + '.glb'), export_format='GLB', use_selection=True, export_apply=True, export_yup=True,
                              export_materials='NONE', export_vertex_color='ACTIVE', export_active_vertex_color_when_no_material=True, export_normals=True,
                              export_texcoords=False, export_cameras=False, export_lights=False)
    me.calc_loop_triangles()
    print(name, len(me.loop_triangles), 'triangles')


def mark():
    return len(gummy._objs)


def move(start, pos=(0, 0, 0), ry=0.0, s=1.0, rx=0.0):
    """Déplace d'un bloc tout ce qui a été créé depuis `start = mark()` : échelle, rotation (autour de x puis y), position."""
    M = Matrix.Translation(T2B @ Vector(pos)) @ (T2B @ eul(0, ry, 0) @ eul(rx, 0, 0) @ T2B.inverted()).to_4x4() @ Matrix.Scale(s, 4)
    for o in gummy._objs[start:]:
        o.matrix_basis = M @ o.matrix_basis


def bar(a, b, r, col):
    """Un barreau de fer carré de `a` à `b` (à mettre dans `boxes`)."""
    a, b = Vector(a), Vector(b)
    return ((r * 2, (b - a).length, r * 2), (a + b) / 2, col, rot_to(b - a))


WOODS = (0xb07e4e, 0xc39360, 0x9c6c42, 0xb98a58)


def tank(n=18, detail=True):
    """Un château d'eau de bois de New York, léger (pied à y = 0, environ 2,9 de haut) : douelles, cerceaux, toit de bardeaux, pieds croisés, échelle."""
    its = []
    L = [(math.cos(PI / 4 + i * PI2), math.sin(PI / 4 + i * PI2)) for i in range(4)]
    for i, (c, s) in enumerate(L):
        its.append(bar((c * 0.56, 0, s * 0.56), (c * 0.48, 0.78, s * 0.48), 0.045, STEEL))
        c2, s2 = L[(i + 1) % 4]
        if detail:
            its.append(((0.18, 0.04, 0.18), (c * 0.56, 0.02, s * 0.56), STEEL_L))
            its += [bar((c * 0.54, 0.1, s * 0.54), (c2 * 0.49, 0.7, s2 * 0.49), 0.016, STEEL_L), bar((c2 * 0.54, 0.1, s2 * 0.54), (c * 0.49, 0.7, s * 0.49), 0.016, STEEL_L)]
    boxes('pieds', its, r=0.01)
    cyl('plancher', 0.68, 0.08, (0, 0.79, 0), STEEL, seg=20)
    w = math.tau * 0.6 / n
    boxes('douelles', [((0.09, 1.24, w * 0.97), (math.cos(k / n * math.tau) * 0.575, 1.45, math.sin(k / n * math.tau) * 0.575), WOODS[(k * 3) % 4], -k / n * math.tau) for k in range(n)], r=0.022)
    for y in (0.96, 1.3, 1.62, 1.95) if detail else (1.0, 1.45, 1.9):
        torus('cerceau', 0.625, 0.024, (0, y, 0), STEEL, seg=20 if detail else 12, minor=5)
    R = 5 if detail else 3
    for k in range(R):
        y0, y1 = 2.04 + k * 0.62 / R, 2.04 + (k + 1) * 0.62 / R
        r0, r1 = 0.78 * (1 - k / R) ** 0.85, 0.78 * (1 - (k + 1) / R) ** 0.85 + 0.03
        lathe('toit', [(0.001, y0), (r0, y0), (r0 + 0.012, y0 + 0.02), (r0 - 0.01, y0 + 0.045), (r1 * 0.95, y1 + 0.01), (0.001, y1 + 0.012)], (0, 0, 0), (0x86604c, 0x74503e)[k % 2], seg=20 if detail else 10)
    ell('boule', (0.05, 0.06, 0.05), (0, 2.7, 0), STEEL_L, seg=8)
    if detail:
        its = [bar((0.7, 0.1, z), (0.7, 2.05, z), 0.018, STEEL) for z in (0.12, 0.38)] + [bar((0.7, 0.25 + j * 0.2, 0.12), (0.7, 0.25 + j * 0.2, 0.38), 0.012, STEEL_L) for j in range(9)]
        boxes('echelle', its, r=0.006)
