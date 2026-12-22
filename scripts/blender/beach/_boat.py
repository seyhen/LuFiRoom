"""Une barque de bois : coque en deux peaux (bordé à clins, intérieur en bois clair), liston, étrave, quille, membrures, deux bancs, deux rames,
dames de nage, un seau et un cordage lové. Même forme que `hullGeo` (scene/beach/shapes.ts) : longueur 1,9, largeur 0,8, hauteur 0,32 ;
proue vers +x. Origine : le centre de la coque, la quille à y = 0."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *
from _lib import _mesh_obj, _keep, T2B

L, W, H = 1.9, 0.8, 0.32
INNER, TRIM, WOOD_L, ROPE = 0xe8c896, 0xb98a5e, 0xd9b27c, 0xe2cfa4


def half(u):
    return (W / 2) * max(0.0, 1 - abs(u) ** (2.1 if u > 0 else 3.4)) ** 0.62


def keel(u):
    return 0.07 * abs(u) ** 2.6 * (1.4 if u > 0 else 0.7)


def gun(u):
    return H * (1 + (0.42 if u > 0 else 0.12) * u * u)


def at(u, s, th, bump=0.0):
    t = abs(s)
    sg = 1 if s > 0 else -1
    lat = sg * max(0.0, half(u) * math.sin(t * math.pi / 2) - th)
    if bump:
        lat += sg * bump * (0.5 + 0.5 * math.cos(2 * math.pi * 4 * t)) * (1 - u * u) ** 0.5 * (1 if t < 0.97 else 0.3)
    k, g = keel(u), gun(u)
    return (u * L / 2, k + (g - k) * (1 - math.cos(t * math.pi / 2)) + th * (1 if t < 0.999 else 0), lat)


def surface(name, th, color, inward, NU=48, NT=30, bump=0.0, kind=None):
    bm = bmesh.new()
    grid = []
    for i in range(NU + 1):
        u = -1 + 2 * i / NU
        row = [bm.verts.new(T2B @ Vector(at(u, j / NT, th, bump))) for j in range(-NT, NT + 1)]
        grid.append(row)
    ref = T2B @ Vector((0, H * 0.5, 0))
    for i in range(NU):
        for j in range(2 * NT):
            try:
                f = bm.faces.new((grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1]))
            except ValueError:
                continue
            f.normal_update()
            c = f.calc_center_median()
            out = (c - T2B @ Vector((c.x if False else 0, 0, 0)))
            d = (c - Vector((c.x, ref.y, ref.z)))
            toward = f.normal.dot(d)
            if (toward < 0) != inward:
                f.normal_flip()
    obj = _mesh_obj(name, bm)
    obj['open'] = 1
    return _keep(obj, color, 0, 1, kind)


def rim(name, th0, th1, color, NU=40):
    bm = bmesh.new()
    rows = []
    for i in range(NU + 1):
        u = -1 + 2 * i / NU
        pts = []
        for s in (-1, 1):
            for th in (th0, th1):
                p = at(u, s, th)
                pts.append(bm.verts.new(T2B @ Vector((p[0], p[1] + 0.004, p[2]))))
        rows.append(pts)
    for i in range(NU):
        a, b = rows[i], rows[i + 1]
        for s in (0, 1):
            k = s * 2
            try:
                f = bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
            except ValueError:
                continue
            f.normal_update()
            if f.normal.z < 0:  # Blender z = three y : le dessus du liston regarde vers le haut
                f.normal_flip()
    obj = _mesh_obj(name, bm)
    obj['open'] = 1
    return _keep(obj, color, 0, 1)


def build(hull_color, stripe_color, name):
    reset()
    out = surface('bord', 0.0, hull_color, inward=False, bump=0.011, kind='wood_v')
    # le bandeau clair sous le plat-bord : recoloré par face (t > 0,8)
    def paint(c):
        x, y, z = c
        u = x / (L / 2)
        g = gun(max(-1, min(1, u)))
        return stripe_color if y > g * 0.72 else hull_color
    recolor_faces(out, paint)
    surface('dedans', 0.05, INNER, inward=True, kind='wood_v')
    rim('liston', 0.0, 0.05, TRIM)
    # liston roulé par-dessus : un tube de chaque bord
    for s in (-1, 1):
        tube('plat_bord', [(at(u, s, 0.025)[0], at(u, s, 0.025)[1] + 0.006, at(u, s, 0.025)[2]) for u in [(-0.98 + k * 1.96 / 24) for k in range(25)]], 0.017, TRIM, seg=8, steps=2, kind='wood_v')
    # étrave et étambot : un fût de bois qui monte à l'avant, un bouton de proue
    tube('etrave', [(at(u, 0, 0.0)[0] + 0.0, at(u, 0, 0.0)[1] - 0.004, 0.0) for u in [(0.55 + k * 0.45 / 8) for k in range(9)]], 0.02, TRIM, seg=8, steps=2, kind='wood_v')
    ell('bouton_proue', (0.04, 0.04, 0.04), (at(1.0, 0, 0)[0] + 0.0, at(1.0, 0, 0)[1] + 0.02, 0.0), TRIM, seg=12, kind='wood_v')
    tube('quille', [(at(u, 0, 0.0)[0], at(u, 0, 0.0)[1] - 0.012, 0.0) for u in [(-0.95 + k * 1.9 / 20) for k in range(21)]], 0.02, TRIM, seg=8, steps=2, kind='wood_v')
    # membrures : cinq arceaux dans le fond
    for u in (-0.6, -0.3, 0.0, 0.3, 0.6):
        tube('membrure', [at(u, s, 0.056) for s in (-0.92, -0.7, -0.4, 0.0, 0.4, 0.7, 0.92)], 0.011, WOOD_L, seg=6, steps=3, kind='wood_v')
    # les bancs (x = -0,3 et 0,35, hauteur 0,18 sous le dessus des bords), coins arrondis, tenons d'appui
    for x in (-0.3, 0.35):
        rbox('banc', (0.11, 0.035, W * 0.84), (x, 0.18, 0), WOOD_L, r=0.012, seg=3, kind='wood_v')
        for s in (-1, 1):
            rbox('taquet', (0.07, 0.06, 0.03), (x, 0.145, s * W * 0.37), TRIM, r=0.01, seg=2, kind='wood_v')
    # les dames de nage : deux fourches de métal sur les bords, deux rames posées en travers, pelles dehors
    for i, o in enumerate((0.1, -0.1)):
        ry = 0.12 * (-1 if i else 1)
        # rame : un manche rond, deux pelles aux bouts
        bar('rame', (0.05 + o - math.sin(ry) * W * 0.6, 0.24, -math.cos(ry) * W * 0.6 * 1.0), (0.05 + o + math.sin(ry) * W * 0.6, 0.24, math.cos(ry) * W * 0.6), 0.016, WOOD_L, seg=8, kind='wood_v')
        for sg in (-1, 1):
            rbox('pelle', (0.1, 0.014, 0.2), (0.05 + o + sg * math.sin(ry) * W * 0.66, 0.24, sg * math.cos(ry) * W * 0.66), WOOD_L, r=0.006, seg=2, rot=(0, ry, 0), kind='wood_v')
    for s in (-1, 1):
        torus('dame', 0.022, 0.006, (0.05, 0.255, s * (W * 0.46)), 0x7c7c86, rot=(PI2, 0, 0), seg=10, minor=5, kind='metal')
    # un seau corail à l'arrière, cordage lové à l'avant
    lathe('seau', [(0.0001, 0.0), (0.055, 0.0), (0.075, 0.11), (0.08, 0.115), (0.07, 0.115), (0.0001, 0.0)], (-0.62, 0.06, 0.08), 0xf08a76, seg=16)
    for k in range(3):
        torus('cordage', 0.065 - k * 0.006, 0.012, (0.72, 0.06 + k * 0.02, -0.1), ROPE, seg=18, minor=6, rot=(0, 0, 0))
    tube('bout', [(0.72 + 0.06, 0.1, -0.1), (0.9, 0.14, -0.08), (0.95, 0.2, 0.0)], 0.011, ROPE, seg=6, steps=3)
    save(name, bake=256, normal=0.5, pattern=0.25, bake_ao=0.45, decimate=0.6)
