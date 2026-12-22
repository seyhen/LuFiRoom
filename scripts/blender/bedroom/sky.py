"""Le dehors de la chambre (repère du monde, voir src/scene/bedroom/sky/), tout en couleurs de sommets :
- clouds : le banc de nuages qui porte la chambre, les bancs de côté, les nuages au loin et la guirlande, chacun fondu en une seule peau ;
- puff : un petit nuage seul (les nuages qui passent, Drifters.tsx) ;
- islet et islet_win : l'îlot du village sur sa colline, et ses fenêtres qui s'allument ;
- skymoon, skystar, balloon : la lune au bonnet, l'étoile qui sourit (blanche, teintée par son matériau), le ballon."""
from _lib import *
import math
from mathutils import Vector

RX, UP, TO, LOOK = (0.7071, 0, -0.7071), (-0.344, 0.861, -0.344), (0.615, 0.492, 0.615), (0, 1.85, 0)


def S(sx, sy, dz=0.0):
    """Coordonnées d'écran -> monde (layout.ts)."""
    return tuple(LOOK[i] + RX[i] * sx + UP[i] * sy + TO[i] * dz for i in range(3))


SC, SH = -0.07, 3.43
CTOP, CSIDE, CUND = 0xf6f0fa, 0xf4e2ee, 0xd3c4f0


def cloud(balls, voxel, tris, smooth=3):
    """Fond des boules (centre, rayons) en un nuage : bosses en plus sur le dessus, ventre aplati, teinte du dessus crème au dessous lilas."""
    r = rng(int(abs(balls[0][0][0]) * 1000) + 7)
    objs = []
    for c, s in balls:
        objs.append(ell('n', s, c, CTOP, seg=20))
        rad = min(s[0], s[2])
        if rad < 0.3:
            continue
        for _ in range(min(6, max(3, round(rad * 4)))):
            a, el = r() * math.tau, 0.15 + r() * 0.95
            d = (math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el))
            b = rad * (0.42 + r() * 0.2)
            objs.append(ell('n', (b, b * 0.92, b), tuple(c[i] + d[i] * s[i] * 0.72 for i in range(3)), CTOP, seg=14))
    o = meld(objs, voxel, smooth)
    n = len(o.data.polygons) * 2
    if n > tris:
        m = o.modifiers.new('dec', 'DECIMATE')
        m.ratio = tris / n
    lo = min(c[1] - s[1] for c, s in balls)
    hi = max(c[1] + s[1] for c, s in balls)
    paint(o, lambda x, y, z: mix(CUND, mix(CSIDE, CTOP, (y - lo) / (hi - lo) * 1.6 - 0.5), (y - lo) / (hi - lo) / 0.38))
    return o


def heap(c, w, h, n, size, r, flat=0.8):
    out = []
    for i in range(n):
        t = 0.5 if n == 1 else i / (n - 1)
        x, mid = (t - 0.5) * 2 * w, 1 - abs(t - 0.5) * 1.5
        s = size * (0.55 + 0.6 * mid) * (0.85 + 0.3 * r())
        y = h * mid * (0.6 + 0.5 * r()) - s * 0.2
        out.append(((c[0] + x * 0.7071, c[1] + y, c[2] - x * 0.7071 + (r() - 0.5) * 0.5), (s, s * flat, s)))
    # le ventre : trois boules aplaties en file
    for t in (-0.55, 0, 0.55):
        out.append(((c[0] + w * t * 0.7071, c[1] - size * 0.22, c[2] - w * t * 0.7071), (w * 0.5, size * 0.42, w * 0.5)))
    return out


def clouds():
    reset()
    r = rng(31)
    # la jupe autour du socle, plus basse devant ; dessous, trois couronnes qui rétrécissent
    bank = []
    half = SH + 0.08
    N = 24
    for i in range(N):
        a = (i / N) * math.tau + (r() - 0.5) * 0.14
        dx, dz = math.cos(a), math.sin(a)
        edge = half / max(abs(dx), abs(dz))
        rad = 0.72 + r() * 0.55
        d = edge + 0.35 + r() * 0.55
        y = (-1.0 if dx > 0.3 or dz > 0.3 else -0.58) + (r() - 0.5) * 0.22
        bank.append(((SC + dx * d, y, SC + dz * d), (rad, rad * 0.8, rad)))
    for y, k, n, sz in ((-1.5, 0.92, 14, 1.25), (-2.25, 0.68, 9, 1.2), (-2.95, 0.4, 5, 1.0)):
        for i in range(n):
            a = (i / n) * math.tau + y + (r() - 0.5) * 0.2
            d, rad = SH * k + 0.4, sz * (0.85 + r() * 0.35)
            bank.append(((SC + math.cos(a) * d, y + (r() - 0.5) * 0.2, SC + math.sin(a) * d), (rad, rad * 0.8, rad)))
    bank.append(((SC, -3.2, SC), (1.8, 0.9, 1.8)))
    o = cloud(bank, 0.085, 26000)
    # ce que la dalle cache (sous le plancher) ne se dessine pas
    import bmesh
    bpy_apply(o)
    bm = bmesh.new(); bm.from_mesh(o.data)
    # (seulement les faces dont tous les sommets sont bien dessous : un trou à dents de scie se verrait au bord du socle)
    k = SH - 0.35
    bad = [f for f in bm.faces if all(abs(v.co.x - SC) < k and abs(-v.co.y - SC) < k and v.co.z > -1.6 for v in f.verts)]
    bmesh.ops.delete(bm, geom=bad, context='FACES')
    bm.to_mesh(o.data); bm.free()
    H = [(S(-7.3, -3.5, -0.5), 2.7, 1.0, 7, 1.15, 5200), (S(7.6, -2.6, -2.5), 2.6, 0.95, 7, 1.1, 5200), (S(8.2, 4.4, -4), 0.8, 0.3, 3, 0.5, 1300),
         (S(9.9, -3.7, -10), 1.5, 0.7, 6, 1.1, 3200), (S(7.5, -0.7, -1.2), 1.6, 0.35, 6, 0.55, 2600), (S(-4.6, -7.4, -2), 2.4, 0.7, 5, 1.1, 2600),
         (S(4.2, -7.0, -2), 2.4, 0.7, 5, 1.1, 2600), (S(-9.8, 3.4, -9), 1.5, 0.55, 5, 0.65, 2200), (S(9.6, 4.8, -9), 1.6, 0.55, 5, 0.7, 2200),
         (S(2.0, 8.6, -9), 1.5, 0.5, 5, 0.6, 1600), (S(-3.2, 9.4, -9), 1.3, 0.45, 4, 0.55, 1200), (S(7.2, 8.0, -6), 1.0, 0.4, 4, 0.5, 1200)]
    for c, w, h, n, size, tris in H:
        cloud(heap(c, w, h, n, size, r), 0.07 if size > 0.9 else 0.05, tris)
    # la guirlande de petits nuages (les mêmes points que `sag` de Toys.tsx)
    A, B_, C_ = S(-4.1, 5.7, -3), S(2.2, 7.2, -5), S(8.2, 4.4, -4)
    for a, b, drop in ((A, B_, 1.0), (B_, C_, 1.4)):
        for i in range(2, 24, 3):
            t = i / 24
            p = [a[k] + (b[k] - a[k]) * t for k in range(3)]
            p[1] -= drop * 4 * t * (1 - t)
            k = 0.24 + 0.07 * ((i // 3) % 2)
            q = lambda dx, dy: (p[0] + dx * k * 0.7071, p[1] - k * 0.85 + dy * k, p[2] - dx * k * 0.7071)
            objs = [ell('g', (k * rr, k * rr * 0.9, k * rr), q(dx, dy), CTOP, seg=14) for dx, dy, rr in ((0, 0.12, 1.0), (-0.85, -0.12, 0.72), (0.85, -0.15, 0.66), (-0.4, -0.25, 0.7), (0.4, -0.25, 0.7), (1.35, -0.32, 0.42), (-1.35, -0.3, 0.45))]
            o = meld(objs, 0.035, 2, 0.42)
            y0 = p[1] - k * 1.7
            tint = (CTOP, 0xfde6ee, 0xeae2fb, 0xe4f6f1)[(i // 3) % 4]
            paint(o, lambda x, y, z: mix(CUND, tint, (y - y0) / (k * 1.1)))
    finish_v('clouds', ao=0.34, ao_dist=0.55, ao_rays=24, edge=0.0, vary=0.0)


def bpy_apply(o):
    import bpy
    bpy.context.view_layer.objects.active = o
    for m in list(o.modifiers):
        bpy.ops.object.modifier_apply(modifier=m.name)


def puff():
    reset()
    cloud([((0, 0, 0), (1, 0.66, 0.8)), ((-0.78, -0.14, 0), (0.66, 0.46, 0.55)), ((0.75, -0.16, 0), (0.6, 0.42, 0.5)), ((1.22, -0.22, 0), (0.38, 0.28, 0.34)), ((0.1, -0.3, 0), (1.1, 0.26, 0.5))], 0.05, 1500, 1)
    finish_v('puff', ao=0.3, ao_dist=0.4, edge=0.0, vary=0.0)


def islet(win=False):
    """L'îlot : colline lilas en dôme, terrasses, trois maisons champignons, arbres en barbe à papa, clôture, lanternes, fleurs ;
    dessous, une roche en gradins pastel et des cristaux. `win` : seulement les fenêtres (matériau K.win)."""
    reset()
    HILL, HILL2, ROCK, CREAM_, WALL = 0xcdb9ec, 0xdccdf4, 0xe6dcf2, 0xfff3e6, 0xfaeef3
    R = 1.7

    def dome_y(d):
        return math.cos(math.asin(min(1, d / R))) ** 0.9 * 0.95 - 0.02
    if not win:
        o = lathe('colline', [(0.001, dome_y(0))] + [(R * math.sin(PI2 * i / 14), dome_y(R * math.sin(PI2 * i / 14))) for i in range(1, 15)] + [(1.72, -0.06), (1.62, -0.12), (0.001, -0.14)], (0, 0, 0), HILL, seg=56)
        paint(o, lambda x, y, z: mix(mix(HILL, 0xb7a0e0, 0.6), HILL2, y / 0.85 + 0.12 * math.sin(x * 5) * math.sin(z * 5)))
        # le bord de gazon qui goutte sur la roche
        for i in range(30):
            a = i * math.tau / 30
            ell('goutte', (0.25, 0.13 + 0.10 * (i % 3 == 0) + 0.04 * (i % 2), 0.10), (1.62 * math.cos(a), -0.05, 1.62 * math.sin(a)), mix(HILL, 0xb7a0e0, 0.42 + 0.12 * (i % 3)), rot=(0, -a + PI2, 0), seg=18)
        # la roche en gradins
        prof = [(0.001, -1.95), (0.18, -1.92), (0.36, -1.74), (0.40, -1.60), (0.62, -1.50), (0.72, -1.28), (0.95, -1.16), (1.06, -0.92), (1.26, -0.80), (1.38, -0.52), (1.53, -0.40), (1.62, -0.10), (0.001, -0.08)]
        o = lathe('roche', prof, (0, 0, 0), ROCK, seg=22)
        paint(o, lambda x, y, z: (0xf3e6f2, 0xe0d3f3, 0xf7dfe8, 0xd6e9ee, 0xe6dcf2)[int((-y) / 0.34) % 5])
        for x, z, y, h, c in ((0.95, 0.75, -1.0, 0.34, 0x9fdcd0), (0.70, 0.95, -1.12, 0.24, 0xf6b4c9), (1.25, 0.15, -0.78, 0.28, 0xc3b1ee), (0.2, 1.15, -0.95, 0.26, 0xf6d071)):
            n = Vector((x, -0.9, z)).normalized()
            ell('cristal', (0.095, h * 0.8, 0.095), (x, y - 0.04, z), c, rot=basis_euler(tuple(n)), seg=12)
        # le chemin de galets qui descend et relie les portes
        for i in range(12):
            t = i / 11
            x, z = -0.55 + 1.45 * t + 0.10 * math.sin(t * 7), 0.52 + 0.78 * t + 0.14 * math.sin(t * 6)
            d = math.hypot(x, z)
            if d < 1.32:
                n = Vector((x / R, 1.15, z / R))
                ell('galet', (0.085, 0.022, 0.065), (x, dome_y(d) + 0.006, z), CREAM_ if i % 2 else 0xf9dfe6, rot=basis_euler(tuple(n)), seg=10)
    HOUSES = (((-0.62, 0.74, 0.05), 0.15, 0.42, 0.56, 0xef9db6, 0xfbc3d2), ((0.48, 0.74, -0.36), 0.75, 0.36, 0.50, 0x86cdbf, 0xb4e6da), ((0.66, 0.54, 0.72), 0.5, 0.31, 0.42, 0xf4c564, 0xfbe09c))
    for p, ry, r, h, roof, roofl in HOUSES:
        g = Grp(p, ry)
        if win:
            for a in (-0.72, 0.85):
                n = Grp(g.p((math.sin(a) * r * 0.985, h * 0.55, math.cos(a) * r * 0.985)), ry + a)
                ell('fenetre', (r * 0.20, r * 0.22, 0.03), n.p((0, 0, 0)), 0xffffff, rot=n.r(), seg=14)
            continue
        lathe('mur', [(0.001, -0.10), (r * 1.06, -0.10), (r * 1.08, 0.02), (r * 1.0, h * 0.5), (r * 0.88, h), (0.001, h)], p, WALL, seg=26)
        # le toit champignon, ses pois, son ourlet, sa cheminée qui penche et sa bouffée
        lathe('toit', [(r * 0.55, h * 0.93), (r * 1.14, h * 0.86), (r * 1.27, h * 0.92), (r * 1.26, h * 1.05), (r * 1.08, h * 1.40), (r * 0.72, h * 1.68), (r * 0.28, h * 1.82), (0.001, h * 1.85)], p, roof, seg=32)
        paint(gummy._objs[-1], lambda x, y, z: mix(mix(roof, 0x8a5a8a, 0.18), roof, (y - p[1] - h * 0.86) / 0.12))
        for a, e in ((0.5, 0.35), (1.6, 0.42), (2.7, 0.30), (-0.6, 0.45), (0.0, 0.75), (1.2, 0.95), (3.9, 0.5), (5.0, 0.7)):
            rr, yy = r * (1.21 - 0.84 * e * e), h * (1.10 + 0.70 * e)
            q = Vector((rr * math.cos(a), 0, rr * math.sin(a)))
            n = Vector((math.cos(a) * (1.1 - e), 0.45 + e, math.sin(a) * (1.1 - e)))
            ell('pois', (0.052, 0.016, 0.052), (p[0] + q.x, p[1] + yy, p[2] + q.z), 0xfff7ef, rot=basis_euler(tuple(n)), seg=9)
        cyl('cheminee', 0.052, 0.24, g.p((r * 0.62, h * 1.72, -r * 0.1)), 0xd9b3c4, rot=(0, 0, -0.12), seg=12, bevel=0.012)
        torus('cheminee_b', 0.054, 0.018, g.p((r * 0.62 + 0.014, h * 1.72 + 0.115, -r * 0.1)), WALL, rot=(0, 0, -0.12), seg=14, minor=6)
        # la porte ronde, son cadre, son bouton ; les cadres des fenêtres, une jardinière
        n = Grp(g.p((math.sin(0.08) * r * 1.02, h * 0.26, math.cos(0.08) * r * 1.02)), ry + 0.08)
        ell('porte_c', (r * 0.33, h * 0.42, 0.035), n.p((0, 0, -0.008)), CREAM_, rot=n.r(), seg=16)
        ell('porte', (r * 0.26, h * 0.36, 0.04), n.p((0, -0.01, 0.006)), mix(roof, 0x8a5a8a, 0.25), rot=n.r(), seg=16)
        ell('porte_b', (0.013, 0.013, 0.013), n.p((r * 0.14, 0, 0.045)), BUTTER, seg=6)
        for a in (-0.72, 0.85):
            n = Grp(g.p((math.sin(a) * r * 0.985, h * 0.55, math.cos(a) * r * 0.985)), ry + a)
            torus('fen_c', r * 0.215, 0.022, n.p((0, 0, 0.01)), roofl, rot=n.r((PI2, 0, 0)), seg=18, minor=6)
            for dx, c in ((-0.05, 0xf08fae), (0.0, 0xf6d071), (0.05, 0xf08fae)):
                ell('fleurs', (0.026, 0.024, 0.024), n.p((dx, -r * 0.27, 0.045)), c, seg=7)
    if win:
        finish_v('islet_win', ao=0, vary=0, edge=0)
        return
    # les arbres en barbe à papa : un tronc, trois volumes fondus, teintes menthe, rose, lilas
    for (x, z, s, c, c2) in ((-0.10, -0.80, 0.42, 0x8fd2b0, 0xbfeccb), (-1.12, -0.42, 0.34, 0xf3a9c3, 0xfbd3df), (-0.30, 0.98, 0.27, 0xb9a4ea, 0xdccdf8), (1.18, -0.10, 0.28, 0x8fd2b0, 0xc6f0d2), (-1.12, 0.66, 0.22, 0x9fdcd0, 0xcdf2ea)):
        y = dome_y(math.hypot(x, z)) - 0.02
        tube('tronc', [(x, y - 0.05, z), (x + 0.02, y + s * 0.4, z), (x, y + s * 0.8, z)], s * 0.13, 0xc49a9a, seg=8)
        o = meld([ell('h', (s * rr, s * rr * 0.92, s * rr), (x + s * dx, y + s * dy, z + s * dz), c, seg=14) for dx, dy, dz, rr in ((0, 1.15, 0, 0.80), (-0.58, 0.95, 0.15, 0.55), (0.56, 1.0, -0.1, 0.57), (0.1, 0.92, 0.58, 0.52), (-0.25, 1.65, 0.1, 0.52), (0.32, 1.72, 0.0, 0.46))], s * 0.11, 2, 0.6)
        paint(o, lambda X, Y, Z: mix(c, c2, (Y - y - s * 0.7) / (s * 1.6)))
    # la clôture basse sur le devant, piquets ronds
    F = []
    for i in range(12):
        a = -0.15 + i * 0.15
        F.append((math.cos(a) * 1.50, dome_y(1.50) - 0.02, math.sin(a) * 1.50))
    for q in F:
        limb('piquet', q, (q[0], q[1] + 0.17, q[2]), 0.030, CREAM_, seg=9)
    for yy in (0.07, 0.15):
        tube('lisse', [(q[0], q[1] + yy, q[2]) for q in F], 0.015, CREAM_, seg=6)
    # deux lanternes, des touffes de fleurs
    for x, z in ((-0.15, 0.62), (0.98, 0.98)):
        y = dome_y(math.hypot(x, z))
        tube('lampadaire', [(x, y - 0.03, z), (x, y + 0.34, z), (x + 0.05, y + 0.40, z), (x + 0.10, y + 0.37, z)], 0.014, 0x8a7aa8, seg=6)
        ell('lanterne', (0.045, 0.055, 0.045), (x + 0.10, y + 0.31, z), 0xffe6a8, seg=12)
    r = rng(5)
    for i in range(26):
        a, d = r() * math.tau, 0.55 + 0.95 * r()
        x, z = math.cos(a) * d, math.sin(a) * d
        if x + z < -0.4:
            continue
        y = dome_y(d)
        c = (0xf6aec6, 0xfff3e6, 0xf6d071, 0xf08fae)[i % 4]
        ell('fleur', (0.034, 0.024, 0.034), (x, y + 0.045, z), c, seg=8)
        ell('fleur_f', (0.05, 0.022, 0.03), (x + 0.01, y + 0.008, z), 0x9fd8b4, rot=(0, a, 0), seg=7)
    # la guirlande de fanions entre les deux maisons du haut
    a, b = Vector((-0.45, 1.30, 0.12)), Vector((0.40, 1.24, -0.22))
    for i in range(7):
        t = i / 6
        p = a.lerp(b, t) - Vector((0, 0.42 * t * (1 - t), 0))
        if 0 < i < 6:
            ell('fanion', (0.034, 0.040, 0.016), (p.x, p.y - 0.045, p.z), (0xf6aec6, 0xf6d071, 0x9fdcc8)[i % 3], rot=(0, 0.4, 0), seg=9)
    tube('fanion_fil', [tuple(a.lerp(b, i / 12) - Vector((0, 0.42 * i / 12 * (1 - i / 12), 0))) for i in range(13)], 0.007, CREAM_, seg=4)
    finish_v('islet', ao=0.35, ao_dist=0.25)


def skymoon():
    reset()
    crescent('lune', Grp((0, 0, 0), 0, 0, PI2), 0.30, BUTTER, seg=22, n=44)
    # le visage sur le ventre du croissant (en berceau : le creux en haut), son bonnet de nuit au bout de la corne gauche
    R, y0 = 0.30, -0.204
    for s in (-1, 1):
        tube('oeil', [(s * 0.064 + 0.030 * math.cos(t), y0 + 0.030 + 0.021 * math.sin(t), 0.1045) for t in [PI + PI * i / 8 for i in range(9)]], 0.0068, 0x6a4a72, seg=6)
        for k in (-1, 0, 1):
            tube('cil', [(s * 0.064 + k * 0.017, y0 + 0.012 - (0.006 if k == 0 else 0), 0.1035), (s * 0.064 + k * 0.023, y0 - 0.004 - (0.006 if k == 0 else 0), 0.101)], 0.0036, 0x6a4a72, seg=4)
        ell('joue', (0.028, 0.019, 0.010), (s * 0.118, y0 - 0.010, 0.088), 0xf59bb5, rot=(0, s * 0.4, 0), seg=12)
    tube('bouche', [(0.014 * math.cos(t), y0 - 0.012 + 0.010 * math.sin(t), 0.107) for t in [PI + PI * i / 6 for i in range(7)]], 0.005, 0x6a4a72, seg=5)
    for s in (-1, 1):
        dome('couture', star_pts(0.030, 0.015), 0.008, Grp((s * 0.215, -0.07, 0.072), s * 0.35), 0xfff0c2, back=False, rings=2)
    # le bonnet : un cône mou qui retombe, son revers, son pompon
    P = [(-0.255, 0.095, 0), (-0.275, 0.16, 0), (-0.32, 0.215, 0.0), (-0.375, 0.225, 0.01), (-0.41, 0.19, 0.02)]
    n = len(P)
    parts = []
    for i in range(17):
        t = i / 16 * (n - 1)
        k = min(int(t), n - 2)
        f = t - k
        q = tuple(P[k][j] * (1 - f) + P[k + 1][j] * f for j in range(3))
        rr = 0.078 * (1 - i / 16) + 0.022
        parts.append(ell('bonnet', (rr, rr * 0.8, rr), q, 0xb9a4ea, seg=14))
    b = meld(parts, 0.012, 2, 0.4)
    paint(b, lambda x, y, z: 0xf6c3d3 if int((x - y * 0.8) * 26 + 100) % 2 else 0xc3b1ee)
    torus('revers', 0.072, 0.026, (-0.252, 0.088, 0), 0xfff4ee, rot=(0, 0, 0.35), seg=24, minor=10)
    ell('pompon', (0.042, 0.042, 0.042), (-0.415, 0.165, 0.022), 0xfff4ee, seg=14)
    finish_v('skymoon', ao=0.2)


def skystar():
    reset()
    dome('etoile', star_pts(0.40, 0.225, round_=3), 0.13, Grp((0, 0, 0)), 0xffffff, rings=6)
    cord('couture', [(x, y, 0) for x, y in star_pts(0.402, 0.228, round_=3)[::2]], 0.012, 0xf3ecf6, seg=6)
    for s in (-1, 1):
        ell('oeil', (0.020, 0.027, 0.012), (s * 0.066, 0.012, 0.128), 0x5a4668, seg=10)
        ell('oeil_l', (0.007, 0.008, 0.006), (s * 0.066 + 0.006, 0.022, 0.138), 0xffffff, seg=6)
        ell('joue', (0.028, 0.018, 0.010), (s * 0.118, -0.028, 0.110), 0xf3a0b8, seg=10)
    tube('bouche', [(0.018 * math.cos(t), -0.018 + 0.013 * math.sin(t), 0.131) for t in [PI + PI * i / 6 for i in range(7)]], 0.0055, 0x5a4668, seg=5)
    finish_v('skystar', ao=0.15)


def balloon():
    reset()
    # huit côtes à peine marquées, un nœud en jupe, un reflet
    def f(u, v):
        a = PI * (1 - v)
        low = max(0.0, -math.cos(a))
        r = math.sin(a) * (1 - 0.32 * low * low) * (1 + 0.012 * math.cos(8 * u * math.tau))
        t = -u * math.tau
        return (r * math.cos(t), math.cos(a) - 0.12 * low ** 3, r * math.sin(t))
    sheet('ballon', f, 32, 20, 0xffffff, close_u=True)
    lathe('noeud', [(0.001, -1.10), (0.055, -1.115), (0.05, -1.15), (0.10, -1.23), (0.085, -1.235), (0.001, -1.19)], (0, 0, 0), 0xffffff, seg=14)
    finish_v('balloon', ao=0, vary=0, edge=0)


for f in (clouds, puff, islet, skymoon, skystar, balloon):
    if os.environ.get('WHICH', f.__name__) == f.__name__:
        f()
if os.environ.get('WHICH', 'islet_win') == 'islet_win':
    islet(True)
