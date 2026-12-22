"""Les petites choses accrochées ou posées près des murs, chacune en couleurs de sommets (posées avec B.plush, elles se fondent en un
seul tracé) :
- dreamcatcher : l'attrape-rêves (repère : le centre du cerceau, face vers +z) ;
- sill : le rebord de la fenêtre (repère du monde) : cactus, chat de céramique, arrosoir, pile de deux livres, bouture ;
- curtainrod : la tringle, ses bouts en étoile, les anneaux et les embrasses (repère du monde) ;
- pothos : le pot de l'étagère, sa plante retombante, et le cadre photo debout (repère du monde)."""
from _lib import *
import random
from mathutils import Vector


def leaf(p, d, L, W, c, up=(0, 1, 0), fold=0.28, arch=0.25, th=0.004, n=6, vein=None):
    """Une feuille en cœur : deux pans pliés le long de la nervure, un dessus et un dessous."""
    p, t = Vector(p), Vector(d).normalized()
    u = Vector(up)
    s = t.cross(u)
    s = (s if s.length > 1e-3 else Vector((1, 0, 0))).normalized()
    nn = s.cross(t).normalized()
    V, F = [], []
    for i in range(n):
        f = i / (n - 1)
        w = W * max(0.04, math.sin(PI * (0.17 + 0.83 * f)) ** 0.7 * (1 - 0.35 * f * f))
        c0 = p + t * (L * f) - nn * (arch * L * f * f)
        V += [tuple(c0 - s * w + nn * (fold * w)), tuple(c0), tuple(c0 + s * w + nn * (fold * w)), tuple(c0 - nn * th * 2)]
    for i in range(n - 1):
        a, b = i * 4, i * 4 + 4
        F += [[a, a + 1, b + 1, b], [a + 1, a + 2, b + 2, b + 1], [b, b + 3, a + 3, a], [b + 3, b + 2, a + 2, a + 3]]
    F += [[0, 3, 2, 1], [(n - 1) * 4 + k for k in (0, 1, 2, 3)]]
    o = raw('feuille', V, F, c)
    if vein:
        at = o.data.color_attributes['Col']
        for li, lp in enumerate(o.data.loops):
            if lp.vertex_index % 4 == 1:
                at.data[li].color = gummy._rgb(vein)
    return o


def dreamcatcher():
    reset()
    R = 0.30
    THREAD, RIB, WD = 0xfff3e6, 0xf6aec6, 0xd8ad85
    # le cerceau enrubanné : un tore épais et le ruban en spirale
    torus('cerceau', R, 0.021, (0, 0, 0), RIB, rot=(PI2, 0, 0), seg=48, minor=10)
    N = 22
    tube('ruban', [((R + 0.023 * math.cos(N * t)) * math.cos(t), (R + 0.023 * math.cos(N * t)) * math.sin(t), 0.023 * math.sin(N * t)) for t in [math.tau * i / 200 for i in range(201)]], 0.0062, 0xfbdce6, seg=4)
    # la toile en fleur : trois tours de festons noués, des perles aux nœuds
    prev = [(R * 0.97 * math.cos(math.tau * i / 9), R * 0.97 * math.sin(math.tau * i / 9)) for i in range(9)]
    for k, r in enumerate((0.215, 0.145, 0.085)):
        cur = [(r * math.cos(math.tau * (i + (k + 1) * 0.5) / 9), r * math.sin(math.tau * (i + (k + 1) * 0.5) / 9)) for i in range(9)]
        for i in range(9):
            for q in (prev[i], prev[(i + 1) % 9]):
                a, b = Vector(q), Vector(cur[i])
                m = (a + b) / 2 * 0.95
                tube('fil', [(a.x, a.y, 0), (m.x, m.y, 0.004), (b.x, b.y, 0.006)], 0.0042, THREAD, seg=4, cap=False)
            if k < 2 and i % 3 == k:
                ell('perle', (0.012, 0.012, 0.012), (cur[i][0], cur[i][1], 0.008), (BUTTER, MINT_L)[k], seg=8)
        prev = cur
    # au centre, un croissant et une étoile
    plush_moon(Grp((0.02, 0.0, 0.02), 0, 0, 0.35), 0.085, face=False)
    dome('etoile', star_pts(0.032, 0.016), 0.012, Grp((0.045, 0.02, 0.022)), 0xfff3e6, rings=2)
    # l'attache, un nœud de ruban en haut
    tube('attache', [(0, R + 0.01, 0), (0, R + 0.13, -0.01)], 0.005, THREAD, seg=5)
    for s in (-1, 1):
        ell('noeud', (0.048, 0.027, 0.018), (s * 0.045, R + 0.035, 0.022), LILAC, rot=(0, 0, s * 0.35), seg=14)
        ell('noeud_pan', (0.014, 0.048, 0.010), (s * 0.028, R - 0.02, 0.028), LILAC, rot=(0, 0, s * 0.3), seg=10)
    ell('noeud_c', (0.019, 0.022, 0.02), (0, R + 0.032, 0.028), LILAC_D, seg=10)
    # cinq pendants : fils, perles, plumes larges à barbes
    for k, (x, ln, c) in enumerate(((-0.20, 0.10, 0xfff0df), (-0.105, 0.17, 0x9fdcc8), (0.0, 0.22, LILAC), (0.105, 0.15, BLUSH_D), (0.20, 0.09, BUTTER))):
        y0 = -math.sqrt(R * R - x * x)
        y1 = y0 - ln
        tube('pendant', [(x, y0, 0.0), (x, y1, 0.0)], 0.004, THREAD, seg=4)
        for f, rr, cc in ((0.45, 0.020, WD), (0.72, 0.015, BUTTER if c != BUTTER else 0xf6aec6), (0.92, 0.019, WD)):
            ell('perle_b', (rr, rr, rr), (x, y0 - ln * f, 0.0), cc, seg=9)

        def plume(u, v, x=x, y1=y1, sgn=1):
            w = (u - 0.5) * 2
            wd = 0.037 * math.sin(PI * min(1, 0.10 + 0.88 * v)) ** 0.6 * (1 - 0.25 * v)
            y = y1 - 0.17 * v - 0.022 * abs(w)
            return (x + w * wd + 0.02 * v * v, y, (0.013 * (1 - w * w) + 0.004) * sgn)
        nb = 14
        cf = lambda u, v, c=c: mix(c, 0xfff7ef, 0.75 if abs(u - 0.5) < 0.08 else (0.38 if int(v * nb + abs(u - 0.5) * 5) % 2 else 0.0))
        sheet('plume', lambda u, v: plume(1 - u, v), 6, nb, colorfn=cf)
        sheet('plume', lambda u, v: plume(u, v, sgn=-1), 6, nb, colorfn=cf)
    finish_v('dreamcatcher', ao=0.15)


def sill():
    reset()
    Y = 2.12
    Z = -2.88
    # le cactus : un tonneau à côtes, deux bras, des épines en points, une couronne de fleurs ; pot rose à visage endormi
    x = 0.62
    lathe('soucoupe', [(0.001, 0), (0.085, 0), (0.105, 0.014), (0.1, 0.02), (0.001, 0.012)], (x, Y, Z), LILAC, seg=28)
    lathe('pot', [(0.001, 0.012), (0.066, 0.012), (0.082, 0.05), (0.09, 0.10), (0.10, 0.112), (0.10, 0.135), (0.088, 0.14), (0.08, 0.125), (0.001, 0.125)], (x, Y, Z), 0xf6b8a6, seg=32)
    ell('terre', (0.08, 0.018, 0.08), (x, Y + 0.123, Z), 0x5a4046, seg=16)
    for s in (-1, 1):
        g = Grp((x, Y, Z), 0.6)
        tube('oeil', [g.p((s * 0.028 + 0.012 * math.cos(t), 0.075 + 0.010 * math.sin(t), 0.0865)) for t in [PI + PI * i / 6 for i in range(7)]], 0.0035, PLUM, seg=4)
        ell('joue', (0.011, 0.008, 0.005), g.p((s * 0.052, 0.062, 0.066)), 0xf08fae, rot=g.r((0, s * 0.65, 0)), seg=8)

    def cact(cx, cy, cz, r, h, ribs=9):
        def f(u, v):
            t = v * PI2 * 1.0
            a = -u * math.tau
            yy = h * v
            k = 1.0 if v < 0.55 else math.cos((v - 0.55) / 0.45 * PI2)
            rr = r * (k ** 0.6) * (1 + 0.12 * math.cos(ribs * a)) * (0.86 + 0.14 * min(1, v * 4))
            return (cx + rr * math.cos(a), cy + yy, cz + rr * math.sin(a))
        sheet('cactus', f, ribs * 4, 12, colorfn=lambda u, v: mix(mix(0x4f9a6b, 0x86c99a, 0.5 + 0.5 * math.cos(ribs * u * math.tau)), 0xb6e2bd, max(0, v - 0.6) * 1.2), close_u=True)
        for i in range(ribs):
            for v in (0.25, 0.5, 0.72):
                a = i * math.tau / ribs
                p = f(-a / math.tau, v)
                ell('epine', (0.0065, 0.0065, 0.0065), p, 0xfff7e0, seg=5)
    cact(x, Y + 0.12, Z, 0.066, 0.21)
    for s, y0, h in ((1, 0.20, 0.11), (-1, 0.16, 0.09)):
        tube('bras', [(x + s * 0.05, Y + y0, Z + 0.01), (x + s * 0.10, Y + y0 + 0.005, Z + 0.015), (x + s * 0.115, Y + y0 + 0.04, Z + 0.016), (x + s * 0.115, Y + y0 + h - 0.02, Z + 0.016)], 0.027, 0x66b384, seg=9)
        ell('bras_b', (0.027, 0.027, 0.027), (x + s * 0.115, Y + y0 + h - 0.02, Z + 0.016), 0x86c99a, seg=10)
        ell('bras_c', (0.029, 0.026, 0.027), (x + s * 0.106, Y + y0 + 0.012, Z + 0.015), 0x66b384, seg=10)
    for i in range(6):
        a = i * math.tau / 6
        ell('fleur', (0.024, 0.010, 0.016), (x + 0.021 * math.cos(a), Y + 0.338, Z + 0.021 * math.sin(a)), 0xf59bb5, rot=(0, -a, 0.35), seg=9)
    ell('fleur_c', (0.013, 0.012, 0.013), (x, Y + 0.345, Z), BUTTER, seg=8)

    # l'arrosoir lilas, sa pomme beurre
    g = Grp((1.47, Y, Z + 0.02), 0.35)
    lathe('arrosoir', [(0.001, 0), (0.075, 0), (0.085, 0.012), (0.078, 0.08), (0.066, 0.125), (0.072, 0.135), (0.064, 0.137), (0.055, 0.12), (0.001, 0.11)], g.p((0, 0, 0)), LILAC, seg=28)
    torus('arrosoir_jonc', 0.081, 0.008, g.p((0, 0.035, 0)), CREAM, seg=28, minor=6)
    tube('bec', [g.p(v) for v in ((0.06, 0.045, 0), (0.11, 0.07, 0), (0.145, 0.12, 0), (0.165, 0.155, 0))], 0.013, LILAC_D, seg=8)
    ell('pomme', (0.03, 0.013, 0.03), g.p((0.172, 0.165, 0)), BUTTER, rot=g.r((0, 0, -0.7)), seg=12)
    tube('anse', [g.p((-0.062 - 0.055 * math.sin(PI * i / 10), 0.025 + 0.095 * i / 10, 0)) for i in range(11)], 0.0105, LILAC_D, seg=8)
    dome('arrosoir_coeur', heart_pts(0.03), 0.008, Grp(g.p((0.0, 0.078, 0.079)), 0.35), 0xf08fae, back=False, rings=2)

    # le chat de céramique, assis bien rond : corps en goutte, tête, oreilles, queue autour, un grelot
    g = Grp((2.0, Y, Z + 0.02), 0.45)
    W, PT = 0xfff7ef, 0xf6b6a0
    parts = [ell('c', (0.075, 0.075, 0.07), g.p((0, 0.068, 0)), W, rot=g.r(), seg=20), ell('c', (0.055, 0.06, 0.05), g.p((0, 0.125, 0.005)), W, seg=16),
             ell('c', (0.066, 0.054, 0.056), g.p((0, 0.195, 0.012)), W, rot=g.r(), seg=20)]
    for s in (-1, 1):
        parts.append(limb('c', g.p((s * 0.035, 0.225, 0.008)), g.p((s * 0.048, 0.258, 0.006)), 0.018, W, seg=10))
        parts.append(ell('c', (0.024, 0.018, 0.034), g.p((s * 0.03, 0.02, 0.062)), W, rot=g.r(), seg=12))
    meld(parts, 0.008, 3, 0.4)
    paint(gummy._objs[-1], lambda x_, y, z: PT if (y > Y + 0.215 and (Vector((x_, 0, z)) - Vector((g.p((0.045, 0, 0))[0], 0, g.p((0.045, 0, 0))[2]))).length < 0.043) else W)
    tube('queue', [g.p((0.06 * math.cos(t) * 1.25, 0.022, 0.075 * math.sin(t) * 1.15)) for t in [-1.2 + 2.3 * i / 10 for i in range(11)]], 0.016, PT, seg=8)
    torus('collier', 0.047, 0.008, g.p((0, 0.155, 0.006)), 0xf08fae, seg=22, minor=6)
    ell('grelot', (0.013, 0.013, 0.013), g.p((0, 0.147, 0.056)), BUTTER, seg=10)
    for s in (-1, 1):
        tube('oeil', [g.p((s * 0.026 + 0.011 * math.cos(t), 0.198 + 0.008 * math.sin(t), 0.064 - 0.002)) for t in [PI + PI * i / 6 for i in range(7)]], 0.0036, PLUM, seg=4)
        ell('joue', (0.011, 0.008, 0.005), g.p((s * 0.043, 0.183, 0.052)), 0xf6aec6, rot=g.r((0, s * 0.6, 0)), seg=8)
    ell('nez', (0.006, 0.0045, 0.005), g.p((0, 0.188, 0.068)), 0xf08fae, seg=6)

    # deux petits livres et une bouture dans un pot coquetier
    for y, w, r, c in ((0.018, 0.21, 0.12, MINT_D), (0.052, 0.18, -0.18, BUTTER)):
        rbox('livre', (w, 0.034, 0.15), (2.36, Y + y, Z), c, r=0.009, rot=(0, r, 0), seg=2)
        rbox('livre_p', (w - 0.016, 0.022, 0.156), (2.362, Y + y, Z), 0xfff5e6, r=0.006, rot=(0, r, 0), seg=1)
    lathe('coquetier', [(0.001, 0), (0.04, 0), (0.03, 0.018), (0.042, 0.04), (0.05, 0.075), (0.046, 0.08), (0.04, 0.068), (0.001, 0.066)], (2.36, Y + 0.069, Z), 0xfbd6e2, seg=22)
    for i in range(9):
        a, el = i * 2.4, 0.35 + 0.11 * i
        d = (math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el))
        ell('succulente', (0.018, 0.045, 0.010), (2.36 + d[0] * 0.036, Y + 0.139 + d[1] * 0.036, Z + d[2] * 0.036), 0x9fdcb0 if i % 2 else 0x7fc89a, rot=basis_euler(d), seg=9)
    finish_v('sill')


def curtainrod():
    reset()
    TOP, ZR = 3.99, -2.865
    cyl('tringle', 0.027, 3.64, (1.32, TOP, ZR), PLUM, rot=(0, 0, PI2), seg=14)
    for x in (-0.53, 3.17):
        dome('etoile', star_pts(0.105, 0.058), 0.045, Grp((x, TOP, ZR + 0.02)), BUTTER, rings=4)
        ell('bague', (0.022, 0.042, 0.042), (x + (0.10 if x < 0 else -0.10), TOP, ZR), BUTTER_D, seg=14)
    for x in (0.28, 2.52):
        limb('support', (x, TOP - 0.01, ZR), (x, TOP - 0.05, -3.0), 0.018, PLUM, seg=10)
        ell('support_b', (0.045, 0.045, 0.016), (x, TOP - 0.05, -2.985), PLUM, seg=14)
    for x0, d, w in ((-0.5, 1, 0.68), (3.17, -1, 0.6)):
        for i in range(7):
            xx = x0 + d * ((i + 0.5) / 7) * w
            torus('anneau', 0.046, 0.0125, (xx, TOP - 0.03, ZR), BUTTER, rot=(0, 0, PI2), seg=16, minor=6)
        # l'embrasse : une cordelière tressée, un nœud, deux glands
        bx = x0 + d * 0.22
        PY = 2.85
        tube('embrasse', [(x0 + d * (0.02 + 0.44 * i / 12), PY - 0.05 * math.sin(PI * i / 12) - 0.012, -2.82 + 0.055 * math.sin(PI * i / 12)) for i in range(13)], 0.021, 0xfff0df, seg=8)
        for s in (-1, 1):
            ell('noeud', (0.065, 0.040, 0.026), (bx + s * 0.055, PY - 0.045, -2.75), BUTTER, rot=(0, 0, s * 0.35), seg=14)
            tube('gland_f', [(bx + s * 0.015, PY - 0.06, -2.75), (bx + s * 0.032, PY - 0.17, -2.747)], 0.008, BUTTER, seg=5)
            ell('gland', (0.024, 0.036, 0.024), (bx + s * 0.034, PY - 0.20, -2.747), 0xfff0df, seg=10)
        ell('noeud_c', (0.028, 0.032, 0.03), (bx, PY - 0.045, -2.737), BUTTER_D, seg=12)
    finish_v('curtainrod')


def pothos():
    reset()
    rnd = random.Random(4)
    P = (-0.75, 2.34, -2.76)
    # le pot : une tasse rose à visage, à lèvre roulée
    lathe('pot', [(0.001, 0), (0.072, 0), (0.086, 0.02), (0.108, 0.13), (0.118, 0.145), (0.116, 0.165), (0.103, 0.165), (0.096, 0.145), (0.001, 0.145)], P, 0xf6b8a6, seg=32)
    ell('terre', (0.097, 0.02, 0.097), (P[0], P[1] + 0.145, P[2]), 0x5a4046, seg=16)
    G3 = [0x5cb48c, 0x3f9f78, 0x86cf9f, 0x4aa885]
    V = 0xb9e8b4
    # la touffe du dessus
    for i in range(13):
        a = i * 2.4
        el = 0.25 + 0.95 * rnd.random()
        d = Vector((math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el) * 0.8 + 0.15))
        b = Vector((P[0], P[1] + 0.15, P[2]))
        e = b + d * (0.09 + 0.08 * rnd.random())
        tube('tige', [tuple(b), tuple(e)], 0.006, 0x86bf8c, seg=4, cap=False)
        leaf(e, d + Vector((0, -0.35, 0.1)), 0.13, 0.054, G3[i % 4], up=(d.x * -0.3, 1, 0.5), vein=V)
    # quatre lianes qui passent le bord et pendent, chacune ondule à sa façon
    for k, (dx, ln) in enumerate(((-0.105, 0.78), (0.03, 0.98), (0.125, 0.58))):
        pts = [Vector((P[0] + dx * 0.5, P[1] + 0.16, P[2] + 0.05)), Vector((P[0] + dx * 0.9, P[1] + 0.185, P[2] + 0.12)), Vector((P[0] + dx, P[1] + 0.13, P[2] + 0.165))]
        n = max(4, int(ln / 0.10))
        for i in range(1, n + 1):
            f = i / n
            pts.append(Vector((P[0] + dx * (1 + 0.5 * f) + 0.035 * math.sin(f * 6 + k * 2), P[1] + 0.13 - ln * f, P[2] + 0.17 + 0.018 * math.sin(f * 8 + k))))
        tube('liane', [tuple(p) for p in pts], 0.0065, 0x86bf8c, seg=5)
        for i in range(2, len(pts)):
            for q in range(2):
                s = 1 if (i + q) % 2 else -1
                p = pts[i] if q == 0 else (pts[i] + pts[i - 1]) / 2
                f = i / len(pts)
                sz = 0.115 * (1 - 0.42 * f) * rnd.uniform(0.85, 1.1)
                leaf(p, (s * 0.85, -0.5, 0.45), sz, sz * 0.42, G3[(i + q + k) % 4], up=(0, 0.35, 1), vein=V, n=5)
    # le cadre photo debout : bois prune arrondi, sa marie-louise et un petit nœud (l'image est un plan du TSX)
    g = Grp((-1.13, 2.34, -2.86), 0.2, -0.1)
    rbox('cadre', (0.25, 0.31, 0.034), g.p((0, 0.16, -0.004)), PLUM, r=0.016, rot=g.r(), seg=3)
    rbox('marie', (0.205, 0.262, 0.012), g.p((0, 0.16, 0.0105)), 0xfff4ee, r=0.005, rot=g.r(), seg=1)
    rbox('bequille', (0.035, 0.2, 0.012), g.p((0, 0.105, -0.05)), PLUM, r=0.005, rot=g.r((0.35, 0, 0)), seg=1)
    for s in (-1, 1):
        ell('noeud', (0.028, 0.017, 0.012), g.p((s * 0.026, 0.318, 0.018)), 0xf08fae, rot=g.r((0, 0, s * 0.3)), seg=10)
    ell('noeud_c', (0.012, 0.013, 0.012), g.p((0, 0.317, 0.022)), 0xe58aa8, seg=8)
    finish_v('pothos')


for f in (dreamcatcher, sill, curtainrod, pothos):
    if os.environ.get('WHICH', f.__name__) == f.__name__:
        f()
