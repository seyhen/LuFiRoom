"""Briques en plus pour l'avion (reprises de la plage) : tube le long d'une courbe, barre entre deux points, coussin dodu (superellipsoïde, rayures
par bandes de sommets), recoloration par position. S'appuie sur gummy.py (qu'on ne change pas). Repère de three.js comme partout."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import bpy
import bmesh
from mathutils import Vector
from gummy import *
import gummy as _g
from gummy import _mesh_obj, _place, _keep, T2B

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/airplane')
PI = math.pi
PI2 = math.pi / 2


def check_normals():
    """Écrit les objets dont le volume signé est négatif (faces à l'envers : l'occlusion cuite les noircit)."""
    for o in _g._objs:
        me = o.data
        v = sum(f.area * f.center.dot(f.normal) for f in me.polygons) / 3
        if v < -1e-9 and len(me.polygons) > 30 and not o.get('open'):
            print('normales à l\'envers, retournées :', o.name, round(v, 6))
            me.flip_normals()


def save(name, **kw):
    check_normals()
    if os.environ.get('NOBAKE'):
        kw.pop('bake', None)
    elif os.environ.get('BAKE') and kw.get('bake'):
        kw['bake'] = int(os.environ['BAKE'])
    if os.environ.get('AO') is not None:
        kw['bake_ao'] = float(os.environ['AO'])
    n = export(os.path.join(OUT, name + '.glb'), **kw)
    print(name, n, 'faces')
    return n


def tube(name, pts, r, color, seg=8, closed=False, r_end=None, caps=True, steps=6, kind=None):
    """Tube de rayon `r` (puis `r_end` au bout) le long de points (x, y, z) en repère three, passant en douceur par chaque point."""
    P = [Vector(p) for p in pts]
    dense = []
    n = len(P)
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = P[(i - 1) % n] if (closed or i > 0) else P[0]
        p1 = P[i]
        p2 = P[(i + 1) % n]
        p3 = P[(i + 2) % n] if (closed or i + 2 < n) else P[-1]
        for s in range(steps):
            t = s / steps
            dense.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    if not closed:
        dense.append(P[-1])
    m = len(dense)
    bm = bmesh.new()
    rings = []
    up = Vector((0, 1, 0))
    for i, c in enumerate(dense):
        tg = (dense[(i + 1) % m] - dense[(i - 1) % m]) if closed else (dense[min(i + 1, m - 1)] - dense[max(i - 1, 0)])
        tg = tg.normalized()
        ref = up if abs(tg.dot(up)) < 0.95 else Vector((1, 0, 0))
        nx = tg.cross(ref).normalized()
        ny = tg.cross(nx).normalized()
        k = i / max(1, m - 1)
        rr = r if r_end is None else r + (r_end - r) * k
        ring = []
        for j in range(seg):
            a = math.tau * j / seg
            ring.append(bm.verts.new(T2B @ (c + (nx * math.cos(a) + ny * math.sin(a)) * rr)))
        rings.append(ring)
    last = m if closed else m - 1
    for i in range(last):
        a, b = rings[i], rings[(i + 1) % m]
        for j in range(seg):
            bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    if not closed and caps:
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    return _keep(obj, color, 0, 1, kind)


def bar(name, a, b, r, color, seg=10, kind=None, r_end=None):
    """Barre ronde de a à b (repère three), bouts arrondis par une boule."""
    A, B = Vector(a), Vector(b)
    d = B - A
    L = d.length
    q = Vector((0, 1, 0)).rotation_difference(d.normalized())
    o = cyl(name, r, L, tuple((A + B) / 2), color, rot=tuple(q.to_euler('XYZ')), seg=seg, r_top=r_end, kind=kind)
    return o


def arc(c, R, a0, a1, plane='xy', n=10, off=(0, 0, 0)):
    out = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        u, v = R * math.cos(a), R * math.sin(a)
        if plane == 'xy':
            out.append((c[0] + u, c[1] + v, c[2]))
        elif plane == 'xz':
            out.append((c[0] + u, c[1], c[2] + v))
        else:
            out.append((c[0], c[1] + u, c[2] + v))
    return out


def recolor(obj, fn):
    """Recolore chaque coin de maillage : fn((x, y, z) local en repère three) -> hex."""
    me = obj.data
    attr = me.color_attributes['Col']
    for lp in me.loops:
        co = me.vertices[lp.vertex_index].co
        attr.data[lp.index].color = _g._rgb(fn((co.x, co.z, -co.y)))
    return obj


def pillow(name, size, pos, color, rot=(0, 0, 0), p=3.0, seg=36, stripe=None, dimple=0.0, kind='fabric', puff=0.0):
    """Coussin dodu : superellipsoïde de `size` (largeur x, hauteur y, profondeur z), pôles sur x (les rayures sont des bandes
    perpendiculaires à x : `stripe=(a, b, n)` alterne les couleurs a et b sur n bandes). `dimple` creuse le milieu des deux faces."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1.0)
    hx, hy, hz = size[0] / 2, size[1] / 2, size[2] / 2
    for v in bm.verts:
        x, y, z = v.co.x, v.co.y, v.co.z  # pôle sur Z (Blender)
        L2 = math.sqrt(x * x + y * y + z * z) or 1
        Lp = (abs(x) ** p + abs(y) ** p + abs(z) ** p) ** (1 / p) or 1
        k = L2 / Lp
        a, b, c = z * k, x * k, y * k  # a: axe des pôles (three x), b: three y (hauteur), c: three z
        X, Y, Z = a * hx, b * hy, c * hz
        if dimple:
            r2 = min(1, (a * a + c * c))
            Y -= math.copysign(dimple * (1 - r2) ** 1.5, Y) * (1 if abs(b) > 0.2 else 0)
        if puff:
            Y *= 1 + puff * (1 - (a * a + c * c))
        v.co = Vector((X, -Z, Y))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    # le coussin est centré à l'origine : une face dont la normale va vers le centre est à l'envers (l'occlusion cuite la noircirait)
    if sum(f.normal.dot(f.calc_center_median()) for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    _keep(obj, color, 0, 1, kind)
    if stripe:
        ca, cb, n = stripe
        def f(q):
            t = (q[0] / hx * 0.5 + 0.5)
            return ca if int(t * n * 1.0001) % 2 == 0 else cb
        recolor(obj, f)
    return obj


def extrude(name, pts, depth, pos, color, r=0.03, seg=4, rot=(0, 0, 0), kind=None):
    """Contour 2D (x, y en repère three, sens anti-horaire vu de +z) extrudé en z sur `depth`, centré sur `pos`."""
    bm = bmesh.new()
    front = [bm.verts.new(Vector((x, 0, y)) + Vector((0, depth / 2, 0)) * -1) for x, y in pts]
    back = [bm.verts.new(Vector((x, 0, y)) + Vector((0, depth / 2, 0))) for x, y in pts]
    bm.faces.new(front)
    bm.faces.new(back[::-1])
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[i], front[j], back[j], back[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    return _keep(obj, color, r, seg, kind)


def shell_sphere(name, radii, pos, color, open_half=1.0, open_dir=(0, 0, 1), cut_below=None, thick=0.03, rot=(0, 0, 0), seg=40, kind=None):
    """Calotte creuse (sphère épaissie) ouverte du côté `open_dir` (demi-angle `open_half` rad), coupée sous `cut_below` (y relatif, de -1 à 1)."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1.0)
    od = Vector(open_dir).normalized()
    od_b = T2B @ od
    kill = []
    for f in bm.faces:
        c = f.calc_center_median().normalized()
        three_y = c.z
        if c.dot(od_b) > math.cos(open_half) or (cut_below is not None and three_y < cut_below):
            kill.append(f)
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    for v in bm.verts:
        v.co = Vector((v.co.x * radii[0], v.co.y * radii[2], v.co.z * radii[1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    m = obj.modifiers.new('sol', 'SOLIDIFY')
    m.thickness = thick
    m.offset = 0
    return _keep(obj, color, 0, 1, kind)


def sector(name, R_in, R_out, h, a0, a1, pos, color, r=0.02, seg=4, n=24, kind=None):
    """Bandeau courbe (portion d'anneau en plan) de hauteur h, sur les angles a0..a1 (x = R sin a, z = R cos a, comme CylinderGeometry),
    le bas à `pos`.y - h/2, épaisseur R_out - R_in."""
    bm = bmesh.new()
    rings = []
    for k in range(n + 1):
        a = a0 + (a1 - a0) * k / n
        s, c = math.sin(a), math.cos(a)
        ring = []
        for R, y in ((R_out, -h / 2), (R_out, h / 2), (R_in, h / 2), (R_in, -h / 2)):
            ring.append(bm.verts.new(T2B @ Vector((R * s, y, R * c))))
        rings.append(ring)
    for k in range(n):
        for j in range(4):
            bm.faces.new((rings[k][j], rings[k + 1][j], rings[k + 1][(j + 1) % 4], rings[k][(j + 1) % 4]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, (0, 0, 0))
    return _keep(obj, color, r, seg, kind)


def smooth_closed(pts, steps=6):
    """Densifie un contour fermé (x, y) par Catmull-Rom : un contour peu pointé devient lisse."""
    n = len(pts)
    out = []
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        for s in range(steps):
            t = s / steps
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t * t + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t ** 3) for k in (0, 1)))
    return out


def place_group(start, pos, ry=0.0):
    """Pose les objets créés depuis `start` (index dans gummy._objs) comme un groupe three : tournés de `ry` autour de y puis déplacés à `pos`."""
    from mathutils import Matrix
    G = Matrix.Translation(T2B @ Vector(pos)) @ Matrix.Rotation(ry, 4, 'Z')
    for o in _g._objs[start:]:
        o.matrix_basis = G @ o.matrix_basis


def mark():
    return len(_g._objs)


def recolor_faces(obj, fn):
    """Recolore par face : fn((x, y, z) centre local en repère three) -> hex (arêtes de couleur nettes sur le maillage)."""
    me = obj.data
    attr = me.color_attributes['Col']
    for f in me.polygons:
        c = f.center
        col = _g._rgb(fn((c.x, c.z, -c.y)))
        for li in f.loop_indices:
            attr.data[li].color = col
    return obj


def dome(name, R, H, pos, color, gores=8, seg=4, rings=7, sweep=1.15, scallop=0.07, thick=0.016, rot=(0, 0, 0), kind=None):
    """Dôme de parasol : `gores` fuseaux, bord festonné, épaissi vers l'intérieur. Le haut est en +y, le centre sur `pos`."""
    bm = bmesh.new()
    grid = []
    for k in range(rings + 1):
        ph = (k / rings) * sweep
        row = []
        for i in range(gores * seg):
            th = i / (gores * seg) * math.tau
            sc = scallop * abs(math.sin(i / seg * math.pi)) ** 0.6 if k == rings else 0.0
            if k == rings:
                sc = scallop * abs(math.sin((i / seg) * math.pi)) ** 0.6
            x, z = math.cos(th) * R * math.sin(ph), math.sin(th) * R * math.sin(ph)
            y = H * math.cos(ph) - (sc if k == rings else 0)
            row.append(bm.verts.new(T2B @ Vector((x, y, z))))
        grid.append(row)
    n = gores * seg
    for k in range(rings):
        for i in range(n):
            bm.faces.new((grid[k][i], grid[k + 1][i], grid[k + 1][(i + 1) % n], grid[k][(i + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    m = obj.modifiers.new('sol', 'SOLIDIFY')
    m.thickness = thick
    m.offset = -1
    return _keep(obj, color, 0, 1, kind)


def group(start, M):
    """Applique la matrice 4x4 `M` (repère three) aux objets créés depuis `start` (voir `mark`)."""
    from mathutils import Matrix
    T4 = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
    Mb = T4 @ M @ T4.inverted()
    for o in _g._objs[start:]:
        o.matrix_basis = Mb @ o.matrix_basis


def T(x, y, z):
    from mathutils import Matrix
    return Matrix.Translation(Vector((x, y, z)))


def Ry(a):
    from mathutils import Matrix
    return Matrix.Rotation(a, 4, 'Y')


def Rx(a):
    from mathutils import Matrix
    return Matrix.Rotation(a, 4, 'X')


def Rz(a):
    from mathutils import Matrix
    return Matrix.Rotation(a, 4, 'Z')


def S(k):
    from mathutils import Matrix
    return Matrix.Scale(k, 4)
