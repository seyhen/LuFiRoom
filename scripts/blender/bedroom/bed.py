"""Le lit de la chambre, en deux modèles (repère du monde, comme Bed.tsx : le lit est centré en x = -1,6, z = -0,7) :
- bed : cadre de bois rebondi, son tiroir à étoile, pieds boules, matelas passepoilé, tête de lit nuage d'une seule peau, couette en
  patchwork gonflé d'une seule nappe (carrés menthe, crème, rose et lilas, étoiles et cœurs cousus) qui retombe en plis ;
- bedding : le revers, deux grands oreillers debout et deux couchés aux coins pincés et passepoilés, un petit cœur, le plaid à torsades
  et ses pompons, la lune en peluche, le masque de sommeil, le livre ouvert.
Le chat (objets/Cat) se couche sur la couette : le dessus des carrés reste à y = 0,92."""
from _lib import *
import math
from mathutils import noise, Vector

which = os.environ.get('WHICH', 'both')
# le dessus du lit : le rectangle à plat, puis l'étoffe se courbe (rayon RC) et tombe
X0, X1, Z0, Z1 = -2.12, -0.30, -1.86, 0.46
RC, TOP = 0.13, 0.875
CELL_X, CELL_Z = (X1 - X0) / 4, (Z1 - Z0) / 5


def drape(a, b, off=0.0, drop=0.5, wave=0.03, seed=0.0, x0=X0):
    """Le point de l'étoffe pour (a, b), coordonnées à plat (x, z) qui débordent du rectangle : au bord elle tourne et tombe.
    Rend (point, normale, longueur de chute 0..1)."""
    px, pz = min(max(a, x0), X1), min(max(b, Z0), Z1)
    ox, oz = a - px, b - pz
    d = max(abs(ox), abs(oz))
    if d < 1e-6:
        return Vector((px, TOP + off, pz)), Vector((0, 1, 0)), 0.0
    n = Vector((ox, 0, oz)).normalized()
    arc_ = RC * PI2
    if d < arc_:
        t = d / RC
        nr = n * math.sin(t) + Vector((0, math.cos(t), 0))
        return Vector((px, TOP - RC, pz)) + nr * (RC + off), nr, 0.0
    fall = d - arc_
    s = fall / drop
    # les plis : une onde le long du bord, plus ample en bas
    along = (pz if abs(ox) >= abs(oz) else px) + 0.35 * math.atan2(oz, ox if abs(ox) > 1e-6 else 1e-6) * RC * 2
    w = wave * min(1.0, s * 1.4) * (math.sin(along * 11 + seed) + 0.45 * math.sin(along * 23 + 1.3 + seed))
    return Vector((px, TOP - RC - fall, pz)) + n * (RC + off + w + 0.03 * s), n, min(1.0, s)


PATCH = [
    # du pied (x grand) vers la tête, par colonne de z : le motif d'un patchwork doux où la menthe domine
    'mcmbm', 'bmlmc', 'mlmcm', 'cmbml',
]
COLS = {'m': MINT, 'c': 0xfff1da, 'b': 0xf8c6d5, 'l': 0xcfbff2}


def quilt_col(a, b):
    i, j = math.floor((a - X0) / CELL_X), math.floor((b - Z0) / CELL_Z)
    row = PATCH[(i) % 4]
    ch = row[j % 5] if 0 <= j < 5 and 0 <= i < 4 else ('m' if (i + j) % 2 else ('b' if (i * 3 + j) % 4 == 0 else 'c'))
    c = COLS[ch]
    fu, fv = ((a - X0) / CELL_X) % 1, ((b - Z0) / CELL_Z) % 1
    e = min(fu, 1 - fu, fv, 1 - fv)
    return mix(mix(c, LILAC_D if ch == 'l' else MINT_D if ch == 'm' else BLUSH_D, 0.45), c, e / 0.09)


def bed():
    reset()
    # le cadre rebondi, sa plinthe plus sombre, ses pieds boules
    rbox('cadre', (2.78, 0.26, 2.52), (-1.6, 0.31, -0.7), WOOD_L, r=0.12, seg=6, kind='wood')
    rbox('cadre_jonc', (2.82, 0.07, 2.56), (-1.6, 0.41, -0.7), 0xf4d9b6, r=0.034, seg=4, kind='wood')
    for x, z in ((-2.82, -1.80), (-2.82, 0.40), (-0.36, -1.80), (-0.36, 0.40)):
        ell('pied', (0.11, 0.1, 0.11), (x, 0.1, z), WOOD_LEG, seg=18, kind='wood')
        torus('pied_col', 0.075, 0.022, (x, 0.185, z), BUTTER_D, seg=18, minor=6)
    # deux tiroirs bombés côté caméra, une étoile pour bouton
    for x in (-2.02, -0.98):
        rbox('tiroir', (0.92, 0.17, 0.07), (x, 0.285, 0.57), 0xf0d0aa, r=0.034, seg=5, kind='wood')
        dome('tiroir_etoile', star_pts(0.07, 0.036), 0.028, Grp((x, 0.285, 0.602)), BUTTER, back=False)
    # le matelas et ses deux passepoils
    rbox('matelas', (2.6, 0.32, 2.36), (-1.6, 0.58, -0.7), CREAM, r=0.13, seg=6, kind='fabric')
    for y in (0.5, 0.66):
        cyl('passepoil', 0.02, 2.4, (-1.6, y, 0.487), BLUSH_D, rot=(0, 0, PI2), seg=8, kind='fabric')
    # la tête de lit : un nuage d'une seule peau, massif
    C = 0xfff1f3
    puffs = [rbox('n', (0.26, 0.62, 2.36), (-2.84, 0.72, -0.7), C, r=0.12, seg=4)]
    for z, y, r in ((-1.78, 0.92, 0.33), (-1.36, 1.17, 0.36), (-0.78, 1.36, 0.42), (-0.2, 1.2, 0.36), (0.26, 0.93, 0.35), (-1.08, 0.98, 0.4), (-0.42, 0.98, 0.4)):
        puffs.append(ell('n', (0.17, r, r), (-2.84 + 0.02 * (r - 0.3), y, z), C, seg=24))
    nu = meld(puffs, 0.032, 4, 0.55, 'fabric')
    paint(nu, lambda x, y, z: mix(0xf3d9ec, 0xfffaf6, (y - 0.5) / 0.75))
    # la couette : une seule nappe, 4 x 5 carrés gonflés, une couture en creux entre eux
    NA, NB = 58, 80
    OA, OB = 0.52, 0.54
    a0, a1, b0, b1 = X0, X1 + OA, Z0 - OB, Z1 + OB

    def q(u, v):
        a, b = a0 + (a1 - a0) * v, b0 + (b1 - b0) * u
        p, n, s = drape(a, b, drop=0.42, wave=0.022)
        fu, fv = ((a - X0) / CELL_X) % 1, ((b - Z0) / CELL_Z) % 1
        h = (abs(math.sin(PI * fu)) * abs(math.sin(PI * fv))) ** 0.45
        h *= 1 + 0.12 * noise.noise(Vector((a * 5, b * 5, 0)))
        if v > 0.985 or u < 0.012 or u > 0.988:
            h = 0.2      # l'ourlet
        return p + n * (0.052 * h - 0.012)
    cou = sheet('couette', q, NB, NA, colorfn=lambda u, v: quilt_col(a0 + (a1 - a0) * v, b0 + (b1 - b0) * u), kind='fabric')
    # le biais au bas de l'étoffe, un boudin rose qui suit les plis
    edge = [q(1, 0.02 + 0.98 * k / 40) for k in range(41)] + [q(1 - k / 60, 1) for k in range(1, 61)] + [q(0, 1 - k / 20) for k in range(1, 12)]
    tube('biais', [tuple(e) for e in edge], 0.022, BLUSH, seg=7, kind='fabric')
    from mathutils.bvhtree import BVHTree
    import bpy
    skin_ = BVHTree.FromObject(cou, bpy.context.evaluated_depsgraph_get())

    def top(x, z):
        ys = [skin_.ray_cast(T2B @ Vector((x + dx, 3, z + dz)), Vector((0, 0, -1)))[0] for dx, dz in ((0, 0), (0.05, 0), (-0.05, 0), (0, 0.05), (0, -0.05))]
        return max(p.z for p in ys if p) + 0.002
    # les appliques cousues : étoiles beurre et cœurs, au milieu de quelques carrés du dessus
    for i, j, what in ((3, 0, 's'), (3, 2, 'h'), (3, 4, 's'), (2, 1, 'h'), (2, 3, 's'), (1, 4, 'h'), (1, 0, 's'), (0, 1, 's')):
        x, z = X0 + (i + 0.5) * CELL_X, Z0 + (j + 0.5) * CELL_Z
        g = Grp((x, top(x, z), z), 0, -PI2)  # couché, face au ciel, posé sur le gonflant du carré
        dome('applique', star_pts(0.105, 0.055, a0=PI2 + 0.3 * j) if what == 's' else heart_pts(0.085), 0.018, g, BUTTER if what == 's' else 0xf08fae, 'fabric', back=False, rings=3)
    finish('bed', 512)


def bedding():
    reset()
    F = 'fabric'
    # le revers du drap : une bande rose pâle à pois, rabattue et bombée, qui retombe un peu devant
    def rev(u, v):
        b = Z0 - 0.42 + (Z1 - Z0 + 0.84) * u
        t = v * PI
        a = -2.10 - 0.20 * math.cos(t)
        p, n, s = drape(max(a, -2.12), b, off=0.045 + 0.06 * math.sin(t) ** 0.6 + 0.010 * noise.noise(Vector((b * 6, v * 3, 2))), drop=0.42, wave=0.022)
        p.x = a
        return p
    sheet('revers', rev, 70, 12, colorfn=lambda u, v: BLUSH_L if 0.12 < v < 0.88 else BLUSH_D, kind=F)
    # deux grands oreillers debout, aux coins pincés, passepoilés ; une étoile, un cœur cousus
    for z, c, pc, ry, what in ((-1.24, LILAC, LILAC_D, 0.08, 's'), (-0.16, BLUSH, BLUSH_D, -0.06, 'h')):
        g = Grp((-2.52, 1.14, z), PI2 + ry, -0.30, 0.0)
        g = Grp((-2.52, 1.14, z)); g.M = _pillow_m(PI2 + ry, -0.34)
        pillow('oreiller', 0.98, 0.68, 0.30, g, c, pc, n=20)
        k = Grp(g.p((0, 0, 0.143))); k.M = g.M
        dome('oreiller_motif', star_pts(0.13, 0.066) if what == 's' else heart_pts(0.11), 0.03, k, 0xfff1d8 if what == 's' else 0xfff4ee, F, back=False, rings=3)
    # deux couchés devant, crème
    for z, ry in ((-1.30, -0.06), (-0.10, 0.07)):
        g = Grp((-2.27, 0.99, z)); g.M = _pillow_m(PI2 + ry, -1.18)
        pillow('couche', 0.94, 0.5, 0.24, g, 0xfffaf4, 0xf3e2ea, n=16)
    # un petit coussin cœur, calé entre les deux
    g = Grp((-2.12, 1.12, -0.72)); g.M = _pillow_m(PI2 + 0.25, -0.5)
    dome('coeur', heart_pts(0.2, 36), 0.085, g, 0xf08fae, F, rings=6)
    # le masque de sommeil sur l'oreiller de devant : deux yeux clos brodés
    g = Grp((-2.17, 1.085, 0.12)); g.M = _pillow_m(PI2 - 0.2, -1.15)
    ell('masque', (0.13, 0.055, 0.02), g.p((0, 0, 0)), LILAC_D, rot=g.r(), seg=18, kind=F)
    for s in (-1, 1):
        tube('masque_oeil', [g.p((s * 0.055 + 0.028 * math.cos(t), 0.008 + 0.018 * math.sin(t), 0.021)) for t in [PI + PI * i / 6 for i in range(7)]], 0.005, 0xfff6e2, seg=5)
    # le plaid à grosses torsades : il suit l'étoffe, au pied du lit, et retombe devant et au pied
    PA0, PA1, PB0, PB1 = -0.92, X1 + 0.44, Z0 - 0.40, Z1 + 0.40
    A, Bc, Cr = 0xf7bccd, 0xee9db6, 0xfff0ea
    NU, NV = 108, 32

    def pl(u, v):
        a, b = PA0 + (PA1 - PA0) * v, PB0 + (PB1 - PB0) * u
        p, n, s = drape(a, b, off=0.052, drop=0.42, wave=0.022)
        # torsades : des côtes qui courent en travers, et une maille en chevron dedans
        w = (b - PB0) / 0.145
        f = w % 1
        rope = abs(math.sin(PI * f)) ** 0.6
        twist = abs(math.sin(PI * (a / 0.13 + (f if int(w) % 2 else 1 - f)))) ** 0.7
        return p + n * (0.030 * rope * (0.55 + 0.45 * twist))

    def plc(u, v):
        a, b = PA0 + (PA1 - PA0) * v, PB0 + (PB1 - PB0) * u
        w = (b - PB0) / 0.145
        f = w % 1
        twist = abs(math.sin(PI * (a / 0.13 + (f if int(w) % 2 else 1 - f))))
        base = Cr if int(w) % 4 == 2 else A
        return mix(mix(Bc, A, 0.35) if base == A else 0xf3cfd4, base, min(1, abs(math.sin(PI * f)) * 0.7 + twist * 0.5))
    sheet('plaid', pl, NU, NV, colorfn=plc, kind='knit')
    edge = [pl(1, k / 24) for k in range(25)] + [pl(1 - k / 50, 1) for k in range(1, 51)] + [pl(0, 1 - k / 24) for k in range(1, 25)]
    tube('plaid_bord', [tuple(e) for e in edge], 0.026, Bc, seg=7, kind='knit')
    tube('plaid_bord', [tuple(pl(k / 50, 0)) for k in range(51)], 0.026, Bc, seg=7, kind='knit')
    # les pompons
    for i in range(9):
        p = pl(0.17 + 0.66 * i / 8, 1)
        ell('pompon', (0.05, 0.05, 0.05), (p.x + 0.012, p.y - 0.045, p.z), (0xfff0ea, 0xf6d071, 0xcdbcf0)[i % 3], seg=12, kind='knit')
    # la lune en peluche, assise contre l'oreiller
    g = Grp((-1.78, 1.13, -1.32)); g.M = _pillow_m(PI2 - 0.45, -0.35, 0.35)
    plush_moon(g, 0.29)
    # un livre ouvert : ses deux pages bombées, le marque-page
    g = Grp((-1.62, 0.95, 0.16), 0.55)
    for s in (-1, 1):
        rbox('livre_couv', (0.21, 0.02, 0.29), g.p((s * 0.1, 0.012, 0)), 0x5fb8c4, r=0.009, rot=g.r((0, 0, s * 0.10)), seg=2, kind='leather')
        rbox('livre_pages', (0.186, 0.034, 0.262), g.p((s * 0.095, 0.036, 0)), 0xfff5e6, r=0.015, rot=g.r((0, 0, s * 0.10)), seg=4)
        for k in range(4):
            rbox('ligne', (0.11, 0.004, 0.008), g.p((s * 0.095, 0.0545, -0.07 + k * 0.04)), 0xc9b8dd, r=0.0015, rot=g.r((0, 0, s * 0.10)), seg=1)
    rbox('signet', (0.022, 0.005, 0.12), g.p((0.0, 0.05, 0.06)), BLUSH_D, r=0.002, rot=g.r(), seg=1)
    finish('bedding', 512)


def _pillow_m(ry, rx, rz=0.0):
    """Ry · Rx · Rz : l'oreiller regarde +z, on le penche (rx < 0 : vers l'arrière), puis on le tourne."""
    from mathutils import Matrix
    return Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X') @ Matrix.Rotation(rz, 3, 'Z')


if which in ('both', 'bed'):
    bed()
if which in ('both', 'bedding'):
    bedding()
