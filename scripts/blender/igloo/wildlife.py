"""Les bêtes du dehors, sur leurs plaques de glace (repère de Wildlife.tsx : pieds au sol, tête vers +x) :
- l'ours blanc qui marche, la tête basse : le corps long, la bosse des épaules, la croupe, le cou épais, la tête au museau allongé, le nez
  et les yeux noirs, les oreilles rondes, quatre pattes avec coude ou genou et de larges pattes aux griffes sombres, la petite queue ;
  la fourrure crème, plus ombrée sur le dos et le flanc de derrière ;
- le phoque gris couché : le corps en fuseau, le cou, la tête ronde au museau clair, les moustaches, les yeux, les nageoires avant et la
  queue en éventail, des taches sombres sur le dos et le ventre pâle.
Chacun d'une seule peau (remaillage `blend`). Écrit bear.glb et seal.glb."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
W, WD, WP, INK, CLAW = 0xf1ece0, 0xd9d1bf, 0xf6f2e8, 0x1c1c22, 0x5a5048


def bear():
    reset()
    ell('corps', (0.48, 0.26, 0.23), (0, 0.38, 0), W, seg=32, kind='knit')
    ell('epaules', (0.28, 0.29, 0.24), (0.3, 0.42, 0), W, seg=28, kind='knit')
    ell('bosse', (0.2, 0.12, 0.17), (0.22, 0.6, 0), W, seg=20, kind='knit')
    ell('croupe', (0.28, 0.27, 0.22), (-0.3, 0.39, 0), W, seg=28, kind='knit')
    link('cou', (0.45, 0.45, 0), (0.75, 0.33, 0), 0.17, W, r1=0.13, seg=20)
    ell('tete', (0.17, 0.125, 0.115), (0.84, 0.3, 0), W, seg=24, kind='knit')
    ell('museau', (0.13, 0.07, 0.075), (0.99, 0.26, 0), WP, seg=20, kind='knit')
    ell('nez', (0.035, 0.028, 0.04), (1.11, 0.27, 0), INK, seg=12)
    ell('bouche', (0.04, 0.01, 0.03), (1.06, 0.215, 0), 0x8a7a70, seg=10)
    for s in (-1, 1):
        ell('oeil', (0.022, 0.022, 0.016), (0.92, 0.335, s * 0.072), INK, seg=10)
        ell('oreille', (0.045, 0.045, 0.025), (0.79, 0.41, s * 0.085), WD, rot=(0, 0, -0.2), seg=12, kind='knit')
        ell('creux', (0.025, 0.028, 0.012), (0.8, 0.41, s * 0.1), 0xb8ab98, seg=10)
    # les pattes : épaule ou cuisse, coude ou genou, avant-bras, grosse patte plate et ses griffes
    LEGS = [(0.34, 0.15, 0.48, 0.15, W), (0.34, -0.15, 0.22, -0.15, WD), (-0.3, 0.15, -0.42, 0.15, W), (-0.3, -0.15, -0.18, -0.15, WD)]
    for (hx, hz, fx, fz, c) in LEGS:
        knee = ((hx + fx) / 2 + (0.03 if hx < 0 else -0.02), 0.17, (hz + fz) / 2)
        link('cuisse', (hx, 0.32, hz), knee, 0.1 if hx > 0 else 0.11, c, r1=0.08, seg=16)
        ell('genou', (0.085, 0.085, 0.08), knee, c, seg=14, kind='knit')
        link('jambe', knee, (fx, 0.06, fz), 0.08, c, r1=0.075, seg=16)
        ell('patte', (0.085, 0.04, 0.072), (fx + 0.02, 0.04, fz), mix(c, WD, 0.5), seg=16, kind='knit')
        for k in (-1, 0, 1):
            ell('griffe', (0.012, 0.01, 0.01), (fx + 0.1, 0.03, fz + k * 0.028), CLAW, seg=6)
    ell('queue', (0.07, 0.06, 0.06), (-0.6, 0.45, 0), W, seg=12, kind='knit')
    n = export(os.path.join(OUT, 'bear.glb'), blend=0.014, bake=BAKE, bake_ao=0.35, normal=0.4, pattern=0.3)
    print('bear', n)


GREY, GREY_L, GREY_D, BELLY, SPOT = 0x8c949e, 0xb7bdc6, 0x6c747e, 0xd6dade, 0x4d5560


def seal():
    reset()
    o = ell('corps', (0.42, 0.15, 0.17), (0, 0.15, 0), GREY, seg=72, kind='leather')
    ell('hanches', (0.3, 0.135, 0.155), (-0.2, 0.135, 0), GREY, seg=24, kind='leather')
    link('cou', (0.28, 0.17, 0), (0.46, 0.25, 0), 0.13, mix(GREY, GREY_L, 0.45), r1=0.1, seg=18)
    ell('tete', (0.14, 0.11, 0.105), (0.5, 0.265, 0), GREY_L, seg=24, kind='leather')
    ell('museau', (0.075, 0.055, 0.068), (0.62, 0.235, 0), 0xc8ced6, seg=16)
    ell('truffe', (0.022, 0.018, 0.026), (0.69, 0.245, 0), INK, seg=10)
    for s in (-1, 1):
        ell('oeil', (0.022, 0.024, 0.016), (0.58, 0.29, s * 0.068), INK, seg=10)
        ell('nageoire', (0.1, 0.022, 0.05), (0.2, 0.05, s * 0.18), GREY_D, rot=(0, s * 0.5, s * -0.2), seg=14, kind='leather')
        ell('queue', (0.11, 0.022, 0.06), (-0.52, 0.07, s * 0.07), GREY_D, rot=(0, s * -0.5, 0), seg=14, kind='leather')
        for k in range(3):
            link('moustache', (0.65, 0.23 - k * 0.012, s * 0.05), (0.68, 0.22 - k * 0.02, s * 0.14), 0.003, 0xeeeeee, seg=4)
    def paint(p, c):
        if p.y < 0.07:
            return mix(GREY, BELLY, 0.8)
        spot = math.sin(p.x * 17 + 1) * math.sin(p.z * 19) * math.sin(p.y * 15 + p.x * 7)
        if p.y > 0.06 and spot > 0.42:
            return mix(GREY, SPOT, 0.6)
        return None
    # le motif est calculé dans le repère propre de la pièce : on recentre (la pièce est créée en place, puis déplacée)
    repaint(o, lambda p, c: paint(Vector((p.x, p.y + 0.15, p.z)), c))
    n = export(os.path.join(OUT, 'seal.glb'), blend=0.012, bake=BAKE, bake_ao=0.35, normal=0.4, pattern=0.25)
    print('seal', n)


bear()
seal()
