"""Le brasero de l'oasis et le tas de bois voisin, en un seul modèle (un seul tracé) : la coupe de terre cuite évasée (frise incisée, bord roulé,
deux anses, trois pieds), la cendre et les braises, une grille de fer, la bouilloire noircie (panse, couvercle, bouton de laiton, bec, anse de
fer), deux morceaux de charbon, la pince, un éventail de palmier pour attiser ; à 1,3 à droite, le tas de rondins de palmier ficelé et ses
brindilles. Le rougeoiement et la vapeur restent dans le TSX (le disque des braises est à y = 0,262). Pied du brasero à l'origine."""
from _lib import *

CLAY, CLAY_D, CLAY_L, ASH, COAL, IRON, IRON_D, BRASS = 0xb86a3c, 0x8a4a28, 0xd08a58, 0x6a625a, 0x2a2420, 0x3a3836, 0x2a2826, 0xd9a84a
BEAM, BEAM_END, BEAM_RING, ROPE, PALM, PALM_D = 0x8a6a44, 0xc89a62, 0xa47a4a, 0xd8c69a, 0xc8a060, 0x8a6a3a

reset()
# --- la coupe : terre cuite tournée, paroi épaisse, l'intérieur sombre
lathe('coupe', [(0.0001, 0.0), (0.12, 0.0), (0.14, 0.012), (0.16, 0.04), (0.19, 0.11), (0.212, 0.2), (0.214, 0.212), (0.2, 0.214), (0.186, 0.2), (0.16, 0.12),
                (0.13, 0.07), (0.0001, 0.06)], (0, 0.09, 0), CLAY, seg=40)
recolor(last(), lambda r, y, nr, ny: CLAY_D if (nr < -0.1 or (ny > 0.6 and y > 0.05)) else (CLAY_L if 0.13 < y < 0.15 else (CLAY_D if 0.095 < y < 0.105 else None)))
torus('bord', 0.205, 0.016, (0, 0.302, 0), CLAY_L, seg=44, minor=8)
# la frise incisée : des triangles en relief autour de la panse
for k in range(16):
    t = k / 16 * math.tau
    o = cone('frise', 0.016, 0.026, (math.cos(t) * 0.182, 0.24, math.sin(t) * 0.182), CLAY_D, seg=6)
    turn(o, (0, -t, -math.pi / 2 + 0.35))
for s in (-1, 1):
    o = torus('anse', 0.045, 0.013, (s * 0.215, 0.255, 0), CLAY, seg=16, minor=6)
    turn(o, (0, math.pi / 2, 0))
for i in range(3):
    a = i / 3 * math.tau + 0.4
    o = lathe('pied', [(0.0001, -0.06), (0.018, -0.06), (0.026, -0.02), (0.022, 0.04), (0.03, 0.06), (0.0001, 0.06)], (math.cos(a) * 0.1, 0.055, math.sin(a) * 0.1), CLAY_D, seg=10)
    turn(o, (-math.sin(a) * 0.25, 0, math.cos(a) * 0.25))
# --- la cendre (sous le disque rougeoyant du TSX) et les braises qui dépassent
cyl('cendre', 0.172, 0.02, (0, 0.248, 0), ASH, seg=32)
for k, (x, z, r) in enumerate([(0.06, 0.07, 0.05), (-0.07, 0.03, 0.055), (0.0, -0.08, 0.05), (-0.09, -0.06, 0.04), (0.09, -0.04, 0.045), (0.11, 0.06, 0.035), (-0.03, 0.1, 0.04)]):
    rock(f'braise{k}', (x, 0.258, z), (r, r * 0.55, r * 0.85), COAL, seed=k + 3, bump=0.25, kind='stone')
# la grille de fer sur le bord
for z in (-0.08, 0.0, 0.08):
    cyl('grille', 0.007, 0.4, (0, 0.31, z), IRON, rot=(0, 0, math.pi / 2), seg=6)
# --- la bouilloire noircie sur la grille
i0 = begin()
lathe('bouilloire', [(0.0001, 0.0), (0.08, 0.0), (0.11, 0.025), (0.13, 0.07), (0.125, 0.11), (0.1, 0.15), (0.075, 0.168), (0.07, 0.175), (0.0001, 0.175)], (0, 0, 0), IRON, seg=28)
paint_obj(last(), lambda x, y, z: IRON_D if y < 0.04 else None)
lathe('couvercle', [(0.0001, 0.0), (0.075, 0.0), (0.072, 0.012), (0.05, 0.028), (0.0001, 0.034)], (0, 0.172, 0), IRON, seg=24)
ell('bouton', (0.02, 0.016, 0.02), (0, 0.212, 0), BRASS, seg=12)
tube('bec', [(0.11, 0.06, 0), (0.16, 0.1, 0), (0.19, 0.16, 0), (0.205, 0.19, 0)], 0.02, IRON, seg=8, r_end=0.012, steps=4)
tube('anse', [(-0.1, 0.15, 0), (-0.08, 0.25, 0), (0.0, 0.29, 0), (0.08, 0.25, 0), (0.1, 0.15, 0)], 0.008, IRON_D, seg=6, steps=4)
for s in (-1, 1):
    torus('oreille', 0.016, 0.006, (s * 0.1, 0.148, 0), IRON_D, rot=(math.pi / 2, 0, 0), seg=10, minor=4)
end(i0, (0.02, 0.318, 0.0))
# --- à côté : trois morceaux de charbon, la pince, l'éventail de palmier
for k, (x, z, r, ry) in enumerate([(0.34, 0.12, 0.05, 0.4), (0.4, 0.24, 0.04, 1.0), (0.3, 0.3, 0.035, 2.0)]):
    rock(f'charbon{k}', (x, r * 0.5, z), (r * 1.1, r * 0.6, r * 0.8), COAL, seed=k + 11, bump=0.2, floor=0.0, kind='stone')
i0 = begin()
for s in (-1, 1):
    tube('pince', [(0.0, 0.012, 0.0), (0.18, 0.016, s * 0.012), (0.36, 0.014, s * 0.03), (0.42, 0.01, s * 0.035)], 0.007, IRON, seg=6, steps=3)
torus('pince_anneau', 0.018, 0.006, (-0.012, 0.014, 0), IRON, rot=(math.pi / 2, 0, 0), seg=12, minor=4)
end(i0, (-0.38, 0, 0.18), (0, -0.35, 0))
# l'éventail de palmier tressé (pour attiser) posé contre la coupe : une palette ovale, sa tresse en bord, son manche
i0 = begin()
o = cyl('eventail', 0.11, 0.012, (0, 0, 0), PALM, seg=24)
squash(o, 1.0, 0.8, 1.0)
paint_obj(o, lambda x, y, z: PALM_D if (int((x + 0.2) / 0.022) + int((z + 0.2) / 0.022)) % 2 else None)
o = torus('eventail_bord', 0.11, 0.01, (0, 0, 0), PALM_D, seg=28, minor=5)
squash(o, 1.0, 0.8, 1.0)
cyl('manche', 0.011, 0.16, (0, -0.16, 0), BEAM, rot=(0, 0, 0), seg=8)
end(i0, (-0.12, 0.13, 0.26), (-1.15, 0.5, 0))
# --- le tas de bois, à 1,3 à droite : six rondins de palmier en pyramide, leurs bouts clairs à cernes, la corde, les brindilles
i0 = begin()
logs = [(-0.125, 0.058, 0.01), (0.0, 0.058, -0.01), (0.125, 0.058, 0.02), (-0.062, 0.162, 0.0), (0.062, 0.162, 0.01), (0.0, 0.266, -0.01)]
for i, (x, y, dz) in enumerate(logs):
    r = 0.056 + (i % 2) * 0.005
    o = cyl('rondin', r, 0.52, (x, y, dz), BEAM, rot=(math.pi / 2, 0, 0), seg=14)
    # l'écorce fibreuse du palmier : des anneaux sombres
    paint_obj(o, lambda px, py, pz: 0x6a4e32 if int((pz + 0.3) / 0.045) % 3 == 0 and abs(pz) < 0.255 else None)
    for s in (-1, 1):
        o = cyl('bout', r - 0.008, 0.01, (x, y, dz + s * 0.262), BEAM_END, rot=(math.pi / 2, 0, 0), seg=14)
        paint_obj(o, lambda px, py, pz, cx=x, cy=y: BEAM_RING if 0.018 < math.hypot(px - cx, py - cy) < 0.026 or math.hypot(px - cx, py - cy) < 0.008 else None)
# la corde qui fait le tour du tas et son nœud
tube('corde', [(-0.21, 0.02, 0.2), (-0.2, 0.2, 0.2), (-0.1, 0.32, 0.2), (0.0, 0.34, 0.2), (0.1, 0.32, 0.2), (0.2, 0.2, 0.2), (0.21, 0.02, 0.2)], 0.011, ROPE, seg=6, steps=4)
ell('noeud', (0.022, 0.02, 0.018), (0.0, 0.345, 0.205), ROPE, seg=10)
tube('corde_bout', [(0.0, 0.34, 0.21), (0.03, 0.3, 0.23), (0.04, 0.24, 0.235)], 0.008, ROPE, seg=6, steps=3)
for i in range(4):
    o = cyl('brindille', 0.009, 0.34, (0.26 + i * 0.014, 0.15, -0.1 + i * 0.07), BEAM, seg=6, r_top=0.006)
    turn(o, (0, 0, -0.35 - i * 0.04))
end(i0, (1.3, 0, -0.13), (0, 0.2, 0))
kinds(coupe='stone', bord='stone', frise='stone', anse='stone', pied='stone', cendre='stone', bouilloire='metal', couvercle='metal', bec='metal', anse_='metal',
      grille='metal', pince='metal', eventail='fabric', manche='wood', rondin='wood', bout='wood_v', corde='knit', brindille='wood')
print(save('brazier', bake=BK(256)))
