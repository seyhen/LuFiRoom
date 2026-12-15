"""Les caisses de bois du toit : la grande caisse du boombox (0,95 x 0,5 x 0,55), la caisse à vin du coin du feu (0,5 x 0,42 x 0,42) avec sa
bouteille debout, deux caisses à fruits empilées pour le pot d'aloès (0,55 x 0,32 x 0,4 et 0,45 x 0,3 x 0,36, décalées). Planches à clairevoie,
montants d'angle, poignées découpées, pochoir. Pied au sol, face +z et +x vues de la caméra. Les verres et le bouchon restent en TSX."""
import math, os
from _lib import *
BAKE = int(os.environ.get('BAKE', '128'))
T1, T2, T3, TD, TAR = 0xa8754a, 0xb98558, 0x946440, 0x5e3f2a, 0x3a2e2a
PI2 = math.pi / 2


def crate(w, h, d, boards, pos=(0, 0, 0), ry=0.0, stencil=True, top=True, hand=True, cleats=True):
    """Une caisse : corps sombre, planches sur les quatre faces, montants, couvercle à lattes. Les décalages se font par `pos`."""
    px, py, pz = pos
    c, s = math.cos(ry), math.sin(ry)

    def P(x, y, z):  # un point local → le monde du modèle, tourné de ry autour de y
        return (px + x * c + z * s, py + y, pz - x * s + z * c)
    t = 0.03
    rbox('ame', (w - 0.04, h - 0.04, d - 0.04), P(0, h / 2, 0), TAR, r=0.01, seg=2, rot=(0, ry, 0))
    bh = (h - 0.06) / boards
    for i in range(boards):
        y = 0.03 + bh * (i + 0.5)
        col = (T1, T2, T3, T2)[i % 4]
        for sz in (-1, 1):
            rbox('planche', (w - 0.02, bh - 0.014, t), P(0, y, sz * (d / 2 - t / 2)), col, r=0.012, seg=3, rot=(0, ry, 0), kind='wood')
        for sx in (-1, 1):
            rbox('planche_b', (t, bh - 0.014, d - 0.02), P(sx * (w / 2 - t / 2), y, 0), col, r=0.012, seg=3, rot=(0, ry, 0), kind='wood')
    for sx in (-1, 1):
        for sz in (-1, 1):
            rbox('montant', (0.06, h, 0.06), P(sx * (w / 2 - 0.03), h / 2, sz * (d / 2 - 0.03)), TD, r=0.02, seg=3, rot=(0, ry, 0), kind='wood')
    if top:
        n = max(3, round(d / 0.12))
        for i in range(n):
            z = -d / 2 + 0.05 + i * (d - 0.1) / (n - 1)
            rbox('couv', (w - 0.02, 0.025, (d - 0.1) / n - 0.012), P(0, h - 0.002, z), (T2, T1, T3)[i % 3], r=0.01, seg=3, rot=(0, ry, 0), kind='wood')
        for sx in ((-1, 1) if cleats else ()):
            rbox('liteau', (0.05, 0.03, d - 0.02), P(sx * (w / 2 - 0.05), h + 0.012, 0), TD, r=0.012, seg=3, rot=(0, ry, 0), kind='wood')
    if stencil:
        rbox('pochoir', (w * 0.38, 0.03, 0.006), P(-w * 0.15, h * 0.58, d / 2 + 0.002), 0xe9d5b0, r=0.003, seg=1, rot=(0, ry, 0))
        rbox('pochoir', (0.006, 0.03, d * 0.32), P(w / 2 + 0.002, h * 0.58, 0), 0xe9d5b0, r=0.003, seg=1, rot=(0, ry, 0))
    if hand:
        rbox('poignee', (0.14, 0.035, 0.012), P(0, h * 0.8, d / 2 + 0.003), TAR, r=0.012, seg=3, rot=(0, ry, 0))


def bottle(pos, col, label=0xf3e6c8, cap=0xd9b25a, tilt=(0, 0, 0), s=1.0):
    x, y, z = pos
    prof = [(0.001, 0.0), (0.036 * s, 0.0), (0.041 * s, 0.012 * s), (0.041 * s, 0.16 * s), (0.036 * s, 0.2 * s), (0.02 * s, 0.235 * s), (0.016 * s, 0.29 * s), (0.019 * s, 0.3 * s), (0.001, 0.3 * s)]
    lathe('bouteille', prof, (x, y, z), col, rot=tilt, seg=16)
    lathe('etiquette', [(0.0425 * s, 0.05 * s), (0.0425 * s, 0.12 * s), (0.001, 0.12 * s), (0.001, 0.05 * s)] if False else [(0.001, 0.05 * s), (0.0428 * s, 0.05 * s), (0.0428 * s, 0.12 * s), (0.001, 0.12 * s)], (x, y, z), label, rot=tilt, seg=16)
    lathe('capsule', [(0.001, 0.25 * s), (0.0185 * s, 0.25 * s), (0.0185 * s, 0.305 * s), (0.001, 0.305 * s)], (x, y, z), cap, rot=tilt, seg=12)


reset()
crate(0.95, 0.5, 0.55, 4, cleats=False)
export(os.path.join(OUT, 'crate_radio.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.35)

reset()
crate(0.5, 0.42, 0.42, 3, top=True)
bottle((0.02, 0.43, 0.1), 0x7a1f30)
export(os.path.join(OUT, 'crate_wine.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.35)

reset()
crate(0.55, 0.32, 0.4, 3, pos=(0, 0, 0), top=True, cleats=False)
crate(0.45, 0.3, 0.36, 2, pos=(0.05, 0.325, 0.0), ry=0.2, top=False, stencil=False)
export(os.path.join(OUT, 'crate_stack.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.35)

# les bouteilles de l'ancien bac à glace (coordonnées du bac) : quatre bouteilles penchées, vin, vert, ambre, vert
reset()
for x, z, col, a in ((-0.1, 0.06, 0x7a1f30, -0.2), (0.08, -0.07, 0x3f6f48, 0.22), (0.1, 0.1, 0xd9a441, 0.15), (-0.06, -0.12, 0x3f6f48, -0.25)):
    bottle((x, 0.12, z), col, tilt=(a, 0, a * 0.6), s=1.05)
export(os.path.join(OUT, 'bottles.glb'), bake=0)
print('crates ok')
