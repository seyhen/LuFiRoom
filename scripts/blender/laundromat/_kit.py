"""Briques de la laverie (seconde passe, 2026-12-15) : les objets qu'on retrouve dans plusieurs modèles « zone » (bidon de lessive, serviette
pliée, bac ouvert, chaussettes roulées, cintre, vêtement suspendu, parapluie…). Tout est dans le repère three (y haut, +z vers la caméra).
Les couleurs sont celles de src/scene/laundromat/materials.ts."""
import math, os
import bpy
from _lib import *

PI, PI2 = math.pi, math.pi / 2
BAKE = int(os.environ.get('BAKE', '256'))

# la palette de la pièce (materials.ts)
ENAMEL, STEEL, STEEL_D, CHROME, RUBBER, PLASTIC = 0xf3f6f4, 0xc3ced4, 0x6f7d85, 0xeef3f6, 0x2b3237, 0xd9e0e3
CORAL, BUTTER, SKY, LILAC, MINT_C, PINK_C, WHITE = 0xf28a78, 0xf6d77a, 0x8cc6ee, 0xc4a8ea, 0x9fe0c4, 0xf4a6c6, 0xf7f7f2
FRAME, FRAME_D, LAMINATE, WOOD, WOOD_D, MINT_P = 0xf2f5f3, 0x3d4a52, 0xf4efe4, 0xc9935e, 0x8a5a36, 0x8fd6bd
BLUE_D, CAP_BLUE, CAP_PINK, BOT_BLUE, BOT_PINK, BOT_GREEN = 0x2a63b8, 0x2a63b8, 0xb8466a, 0x3f8ad8, 0xf08aa8, 0x6fcf9f
YELLOW, BASKET, CANVAS, PAPER, INK, GOLD, SILVER = 0xf5c935, 0x7fc6e8, 0x4f78b0, 0xf7f4ea, 0x2b3a44, 0xf2c24a, 0xdfe4e8
BENCH_Y, BRASS, LAMP_B = 0xe9b54a, 0xd8aa4a, 0x4fa88a


def R(rx=0.0, ry=0.0, rz=0.0):
    return eul(rx, ry, rz)


class Frame:
    """Un repère local (position + rotation autour de y) : les pièces d'un objet se placent dans son repère, puis vont dans le monde."""

    def __init__(self, pos=(0, 0, 0), ry=0.0, parent=None):
        self.p = Vector(pos)
        self.M = Matrix.Rotation(ry, 3, 'Y') if not isinstance(ry, Matrix) else ry
        if parent is not None:
            self.p = Vector(parent.w(pos))
            self.M = parent.M @ self.M

    def w(self, p):
        return tuple(self.p + self.M @ Vector(p))

    def put(self, o, p, R3=None):
        """Place l'objet `o` (créé à l'origine) en `p` du repère, tourné de R3 (dans le repère)."""
        return place(o, self.w(p), self.M @ (R3 if R3 is not None else Matrix.Identity(3)))

    # raccourcis : chaque brique est créée à l'origine puis posée dans le repère
    def box(self, name, size, p, color, r=0.02, R3=None, seg=4, kind=None):
        return self.put(rbox(name, size, (0, 0, 0), color, r=r, seg=seg, kind=kind), p, R3)

    def ell(self, name, radii, p, color, R3=None, seg=18, kind=None):
        return self.put(ell(name, radii, (0, 0, 0), color, seg=seg, kind=kind), p, R3)

    def cyl(self, name, r, h, p, color, R3=None, seg=20, bevel=0.0, r_top=None, kind=None):
        return self.put(cyl(name, r, h, (0, 0, 0), color, seg=seg, bevel=bevel, r_top=r_top, kind=kind), p, R3)

    def lathe(self, name, prof, p, color, R3=None, seg=24, bevel=0.0, kind=None):
        return self.put(lathe(name, prof, (0, 0, 0), color, seg=seg, bevel=bevel, kind=kind), p, R3)

    def torus(self, name, Rr, r, p, color, R3=None, seg=28, minor=8, kind=None):
        return self.put(torus(name, Rr, r, (0, 0, 0), color, seg=seg, minor=minor, kind=kind), p, R3)

    def tube(self, name, a, b, r, color, r1=None, seg=10):
        return link(name, self.w(a), self.w(b), r, color, r1=r1, seg=seg)

    def sweep(self, name, pts, r, color, r1=None, seg=8, sub=6, kind=None):
        return sweep(name, [self.w(p) for p in pts], r, color, r1=r1, seg=seg, sub=sub, kind=kind)


def tub(F, name, p, rb, rt, h, t, color, inner=None, seg=28, floor=None):
    """Un récipient ouvert tourné (seau, bassine, pot) : paroi, lèvre roulée, paroi intérieure, fond. `p` = le pied."""
    prof = [(0.0001, 0), (rb - 0.01, 0), (rb, 0.012), (rt, h - 0.012), (rt + 0.006, h), (rt - t * 0.5, h + 0.008), (rt - t, h - 0.01), (rb - t, t + 0.01), (0.0001, t)]
    F.lathe(name, prof, p, color, seg=seg)
    if inner is not None:
        # le dedans plus sombre : une fine coque juste à l'intérieur de la paroi (décalée de 3 mm)
        F.lathe(name + '_in', [(rb - t - 0.003, t + 0.012), (rt - t - 0.003, h - 0.012), (rt - t - 0.006, h - 0.012), (rb - t - 0.006, t + 0.012)], p, inner, seg=seg)
    if floor is not None:
        F.cyl(name + '_fond', rb - t - 0.006, 0.006, (p[0], p[1] + t + 0.004, p[2]), floor, seg=seg)


def jug(F, name, p, body, cap, w=0.12, h=0.2, d=0.15, ry=0.0):
    """Un bidon de lessive : corps aux angles ronds, épaule bombée, goulot, bouchon cranté, poignée moulée à l'arrière ; une bande
    plus claire où se pose l'étiquette (le TSX garde l'étiquette peinte, sur un plan)."""
    J = Frame(p, ry, F)
    J.box(name, (w, h * 0.86, d), (0, h * 0.43, 0), body, r=min(0.035, w * 0.3))
    J.ell(name + '_epaule', (w * 0.5, h * 0.12, d * 0.5), (0, h * 0.84, 0), body, seg=18)
    J.cyl(name + '_col', 0.02, 0.03, (w * 0.15, h * 0.97, d * 0.2), body, seg=14)
    J.cyl(name + '_bouchon', 0.026, 0.035, (w * 0.15, h + 0.02, d * 0.2), cap, seg=16, bevel=0.006)
    for k in range(6):
        a = k / 6 * math.tau
        J.box(name + '_cran', (0.006, 0.03, 0.006), (w * 0.15 + 0.027 * math.cos(a), h + 0.018, d * 0.2 + 0.027 * math.sin(a)), cap, r=0.002, seg=1)
    J.sweep(name + '_anse', [(-w * 0.12, h * 0.78, -d * 0.42), (-w * 0.12, h * 0.98, -d * 0.36), (-w * 0.12, h * 1.0, -d * 0.1), (-w * 0.12, h * 0.86, 0.0)], 0.013, body, seg=8)
    # la coulure séchée sous le bouchon : une trace d'usage
    J.ell(name + '_coulure', (0.012, 0.03, 0.006), (w * 0.15 + 0.01, h * 0.86, d * 0.5 + 0.002), cap, seg=10)
    return J


def towel(F, name, p, w, d, base, band, ry=0.0, t=0.044):
    """Une serviette pliée : le coussin d'éponge, le pli roulé côté +x, la bande tissée qui suit le pli, un ourlet."""
    T = Frame(p, ry, F)
    T.box(name, (w, t, d), (0, t / 2, 0), base, r=t * 0.45, seg=4, kind='fabric')
    T.cyl(name + '_pli', t * 0.5, d - 0.01, (w / 2 - t * 0.3, t / 2, 0), base, R3=R(PI2, 0, 0), seg=14, kind='fabric')
    T.box(name + '_bande', (0.05, t + 0.01, d + 0.008), (w * 0.22, t / 2, 0), band, r=t * 0.4, seg=3, kind='fabric')
    T.box(name + '_ourlet', (0.012, t + 0.012, d + 0.01), (-w / 2 + 0.03, t / 2, 0), base, r=0.005, seg=2, kind='fabric')
    return T


def socks(F, name, p, color, stripe, ry=0.0, s=1.0):
    """Une paire de chaussettes roulées : la boule de laine, le talon, le revers rayé."""
    S = Frame(p, ry, F)
    S.ell(name, (0.052 * s, 0.034 * s, 0.044 * s), (0, 0.032 * s, 0), color, seg=16, kind='knit')
    S.ell(name + '_talon', (0.026 * s, 0.022 * s, 0.024 * s), (0.032 * s, 0.022 * s, 0.026 * s), color, seg=12, kind='knit')
    S.torus(name + '_revers', 0.03 * s, 0.012 * s, (-0.02 * s, 0.05 * s, 0), stripe, R3=R(0, 0, 0.5), seg=18, minor=8)


def coin(F, name, p, color, tilt=0.0):
    F.cyl(name, 0.024, 0.006, p, color, R3=R(tilt, 0, 0), seg=18, bevel=0.0015)


def hanger(F, name, p, color, ry=0.0, s=1.0):
    """Un cintre (repère : le crochet en haut, la barre en bas) : le crochet, les épaules, la barre ; vu de face dans le plan x-y."""
    H = Frame(p, ry, F)
    H.sweep(name + '_crochet', [(0, -0.02, 0), (0, 0.03, 0), (0.025, 0.055, 0), (0.045, 0.03, 0)], 0.006 * s, color, seg=6)
    H.sweep(name, [(-0.2 * s, -0.12 * s, 0), (-0.1 * s, -0.07 * s, 0), (0, -0.02, 0), (0.1 * s, -0.07 * s, 0), (0.2 * s, -0.12 * s, 0)], 0.009 * s, color, seg=8)
    H.tube(name + '_barre', (-0.2 * s, -0.125 * s, 0), (0.2 * s, -0.125 * s, 0), 0.006 * s, color, seg=6)
    return H


HALF = {
    'coat': [(0.055, 0.0), (0.17, -0.05), (0.205, -0.12), (0.215, -0.62), (0.15, -0.65), (0.14, -0.24), (0.15, -0.3), (0.2, -0.9), (0.1, -0.915)],
    'shirt': [(0.05, 0.0), (0.16, -0.04), (0.2, -0.1), (0.215, -0.42), (0.15, -0.44), (0.135, -0.2), (0.14, -0.26), (0.15, -0.62), (0.07, -0.64)],
    'dress': [(0.045, 0.0), (0.11, -0.03), (0.125, -0.14), (0.1, -0.3), (0.13, -0.42), (0.22, -0.86), (0.1, -0.88)],
}


def outline(name, pts, depth, color, bevel=0.02, kind=None):
    """Un contour plat (x, y du repère three) extrudé sur `depth` en z, centré, aux arêtes arrondies."""
    import bmesh
    from gummy import _mesh_obj, _keep
    bm = bmesh.new()
    vs = [bm.verts.new(T2B @ Vector((x, y, -depth / 2))) for x, y in pts]
    f = bm.faces.new(vs)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]:
        v.co += T2B @ Vector((0, 0, depth))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    return _keep(_mesh_obj(name, bm), color, bevel, 3, kind)


def garment(F, name, p, color, kind='shirt', ry=0.0, s=1.0, hang=WOOD, trim=None, accent=None):
    """Un vêtement sur son cintre (comme `Garment` du moteur) : la silhouette épaisse aux bords arrondis (épaules, manches qui pendent,
    ourlet), et par-dessus son col, sa patte et ses boutons, ses poches, sa ceinture ; le cintre de bois. `p` = le crochet ; devant vers +z."""
    G = Frame(p, ry, F)
    tr = trim if trim is not None else color
    half = HALF[kind]
    pts = []
    # le haut du col en arrondi, le côté droit, l'ourlet arrondi, le côté gauche
    for k in range(5):
        t = k / 4
        pts.append((-half[0][0] + 2 * half[0][0] * t, half[0][1] - 0.035 * 4 * t * (1 - t)))
    pts += [(x, y) for x, y in half[1:]]
    lx, ly = half[-1]
    for k in range(1, 4):
        t = k / 4
        pts.append((lx - 2 * lx * t, ly - 0.02 * 4 * t * (1 - t)))
    pts += [(-x, y) for x, y in reversed(half[1:-1])]
    pts = [(x * s, y * s) for x, y in pts]
    G.put(outline(name, pts, 0.07 * s, color, bevel=0.024 * s, kind='fabric'), (0, 0, 0))
    # le cintre de bois sous le col, son crochet chromé
    G.put(cyl(name + '_cintre', 0.013 * s, 0.4 * s, (0, 0, 0), hang, seg=10, kind='wood'), (0, -0.035 * s, 0.0), R(0, 0, PI2))
    G.sweep(name + '_crochet', [(0, -0.03 * s, 0), (0, 0.02 * s, 0), (0.022 * s, 0.05 * s, 0), (0.042 * s, 0.03 * s, 0)], 0.006 * s, CHROME, seg=6)
    z = 0.037 * s
    if kind == 'dress':
        G.box(name + '_ceinture', (0.22 * s, 0.035 * s, 0.02 * s), (0, -0.31 * s, z), tr, r=0.009 * s, seg=2)
        G.ell(name + '_noeud', (0.03 * s, 0.022 * s, 0.012 * s), (0.06 * s, -0.31 * s, z + 0.01 * s), tr, seg=10)
        for k in (-1, 0, 1):
            G.box(name + '_pli', (0.014 * s, 0.4 * s, 0.012 * s), (k * 0.08 * s, -0.63 * s, z - 0.002), color, r=0.006 * s, R3=R(0, 0, -k * 0.12), seg=2, kind='fabric')
        G.ell(name + '_encolure', (0.06 * s, 0.025 * s, 0.008 * s), (0, -0.04 * s, z), tr, seg=12)
        return G
    if kind == 'coat':
        for k in (-1, 1):
            G.box(name + '_revers', (0.07 * s, 0.2 * s, 0.014 * s), (k * 0.05 * s, -0.12 * s, z), tr, r=0.01 * s, R3=R(0, 0, -k * 0.3), seg=2)
            G.box(name + '_poche', (0.11 * s, 0.09 * s, 0.012 * s), (k * 0.1 * s, -0.66 * s, z), tr, r=0.012 * s, seg=2)
        G.box(name + '_ceinture', (0.43 * s, 0.045 * s, 0.022 * s), (0, -0.46 * s, z), tr, r=0.012 * s)
        G.box(name + '_boucle', (0.05 * s, 0.055 * s, 0.026 * s), (0, -0.46 * s, z + 0.004), BRASS, r=0.01 * s, seg=2)
        for k in range(3):
            G.ell(name + '_bouton', (0.014 * s, 0.014 * s, 0.008 * s), (0.05 * s, -0.27 * s - k * 0.1 * s, z), accent if accent is not None else FRAME_D, seg=8)
        return G
    for k in (-1, 1):
        G.box(name + '_col', (0.085 * s, 0.05 * s, 0.016 * s), (k * 0.04 * s, -0.035 * s, z), tr, r=0.01 * s, R3=R(0, 0, k * 0.5), seg=2)
        G.box(name + '_poignet', (0.07 * s, 0.035 * s, 0.016 * s), (k * 0.18 * s, -0.42 * s, z - 0.006), tr, r=0.008 * s, seg=2)
    G.box(name + '_patte', (0.035 * s, 0.56 * s, 0.012 * s), (0, -0.34 * s, z), tr, r=0.006 * s, seg=2)
    for k in range(4):
        G.ell(name + '_bouton', (0.011 * s, 0.011 * s, 0.006 * s), (0, -0.13 * s - k * 0.12 * s, z + 0.007 * s), accent if accent is not None else WHITE, seg=8)
    G.box(name + '_poche', (0.075 * s, 0.075 * s, 0.01 * s), (0.08 * s, -0.17 * s, z), tr, r=0.008 * s, seg=2)
    return G


def umbrella(F, name, p, color, h=0.75, lean=(0.0, 0.0), ry=0.0, handle=WOOD_D):
    """Un parapluie replié : la pointe, la toile roulée (fuseau à huit plis), la sangle et son bouton, le manche et sa crosse."""
    U = Frame(p, ry, F)
    Rl = R(lean[0], 0, lean[1])
    put = lambda o, q, R3=None: place(o, U.w(tuple(Rl @ Vector(q))), U.M @ Rl @ (R3 if R3 is not None else Matrix.Identity(3)))
    put(cyl(name + '_pointe', 0.008, 0.07, (0, 0, 0), CHROME, seg=8, r_top=0.004), (0, 0.035, 0))
    prof = [(0.0001, 0), (0.012, 0.0), (0.05, h * 0.22), (0.042, h * 0.5), (0.02, h * 0.7), (0.012, h * 0.74), (0.0001, h * 0.75)]
    o = lathe(name, prof, (0, 0, 0), color, seg=8, kind='fabric')
    put(o, (0, 0.05, 0), R(0, 0.2, 0))
    put(rbox(name + '_sangle', (0.1, 0.03, 0.1), (0, 0, 0), color, r=0.014, seg=3), (0, 0.05 + h * 0.32, 0), R(0, 0.5, 0))
    put(ell(name + '_pression', (0.012, 0.012, 0.012), (0, 0, 0), CHROME, seg=8), (0.045, 0.05 + h * 0.32, 0.03))
    put(cyl(name + '_tige', 0.008, 0.16, (0, 0, 0), CHROME, seg=8), (0, 0.05 + h * 0.78, 0))
    put(cyl(name + '_manche', 0.018, 0.13, (0, 0, 0), handle, seg=12, bevel=0.004, kind='wood'), (0, 0.05 + h * 0.9, 0))
    crook = [(0, 0.05 + h * 0.95, 0), (0, 0.05 + h * 1.0, 0), (0.025, 0.05 + h * 1.04, 0), (0.055, 0.05 + h * 1.02, 0), (0.06, 0.05 + h * 0.97, 0)]
    put(sweep(name + '_crosse', [tuple(Vector(q)) for q in crook], 0.017, handle, seg=10, kind='wood'), (0, 0, 0))
    return U


def include(script, pos=(0, 0, 0), ry=0.0):
    """Reprend un ancien modèle (son script, sans `reset()` ni `export()`) dans le modèle « zone » en cours, posé en `pos`, tourné de `ry`."""
    import re
    from gummy import _objs
    here = os.path.dirname(os.path.abspath(__file__))
    src = open(os.path.join(here, script), encoding='utf-8').read()
    src = re.sub(r'^reset\(\)\s*$', '', src, flags=re.M)
    src = src[:src.index('n = export(')] if 'n = export(' in src else src
    start = len(_objs)
    exec(compile(src, script, 'exec'), {'__file__': os.path.join(here, script), '__name__': 'included'})
    M = Matrix.Rotation(ry, 3, 'Y')
    Mb = (T2B @ M @ T2B.inverted()).to_4x4()
    Tb = Matrix.Translation(T2B @ Vector(pos))
    bpy.context.view_layer.update()
    for o in _objs[start:]:
        o.matrix_world = Tb @ Mb @ o.matrix_world
    bpy.context.view_layer.update()
