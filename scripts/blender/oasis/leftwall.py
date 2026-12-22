"""Tout ce qui tient au mur de gauche de l'oasis, en un seul modèle (repère de la pièce, la face intérieure du mur en x = -3) : le moucharabieh de la
fenêtre (cadre et arc de bois sombre, treillis de fuseaux tournés et de perles), les quatre poutres de palmier qui sortent du mur, l'étagère de
poteries (planche, consoles, deux bols, une cruche de cuivre, un vase), le grand plateau de laiton repoussé pendu à sa cheville, le chapelet de
piments, le bouquet d'herbes qui sèche, la tresse d'ail, la tringle du kilim et ses glands. Le tissage du kilim (texture peinte) reste un plan."""
from _lib import *

IN = -3.0
WOOD, WOOD_D, BEAM, BEAM_END, BEAM_RING, ROPE = 0x8a5a30, 0x4f2f1a, 0x8a6a44, 0xc89a62, 0xa47a4a, 0xd8c69a
CLAY, CLAY_D, CLAY_P, CREAM, INDIGO, COPPER, BRASS, BRASS_D = 0xb86a3c, 0x8a4a28, 0xb86a3c, 0xe6cf9c, 0x2a417d, 0xc0663a, 0xd9a84a, 0xb98a38
CHILI, CHILI_D, STALK, HERB, HERB_D, GARLIC, GARLIC_D, TASSEL, TERRA = 0xc9301e, 0x9a2416, 0x5a7a34, 0x8f9a5a, 0x6f7a44, 0xf1e8d2, 0xd8c8b0, 0xd79a2c, 0xb5532c
WINDOW = dict(z0=-2.15, z1=-0.85, y0=0.95, top=2.0)
LEFT_H = 2.5

reset()
# ===== le moucharabieh : cadre, arc, treillis de fuseaux et de perles, dans l'épaisseur du mur
cz, R = (WINDOW['z0'] + WINDOW['z1']) / 2, (WINDOW['z1'] - WINDOW['z0']) / 2
spring, X = WINDOW['top'] - R, IN - 0.1
for z in (WINDOW['z0'] + 0.035, WINDOW['z1'] - 0.035):
    rbox('cadre', (0.12, spring - WINDOW['y0'] + 0.04, 0.07), (X, (spring + WINDOW['y0']) / 2, z), WOOD_D, r=0.025, seg=3, kind='wood_v')
rbox('appui', (0.16, 0.07, 1.36), (X + 0.01, WINDOW['y0'] + 0.01, cz), WOOD_D, r=0.028, seg=3, kind='wood')
tube('arc', [(X, spring + math.sin(a) * (R - 0.035), cz + math.cos(a) * (R - 0.035)) for a in [math.pi * i / 16 for i in range(17)]], 0.045, WOOD_D, seg=8, steps=2, kind='wood')
bars = [cz - R + 0.1 + i * (2 * R - 0.2) / 8 for i in range(9)]
rows = [1.12, 1.3, 1.48, 1.66, 1.84]
for z in bars:
    top = min(spring + math.sqrt(max(0.01, (R - 0.06) ** 2 - (z - cz) ** 2)), WINDOW['top'] - 0.07)
    h = top - WINDOW['y0'] - 0.04
    cyl('fuseau', 0.013, h, (X + 0.02, WINDOW['y0'] + 0.04 + h / 2, z), WOOD, seg=8, kind='wood_v')
    for y in rows:
        if y < top - 0.03:
            ell('perle', (0.026, 0.03, 0.026), (X + 0.02, y, z), WOOD, seg=10)
for y in rows:
    half = math.sqrt(max(0.0, (R - 0.06) ** 2 - max(0.0, y - spring) ** 2)) if y > spring else R - 0.06
    cyl('traverse', 0.011, 2 * half, (X + 0.005, y, cz), WOOD, rot=(math.pi / 2, 0, 0), seg=8, kind='wood_v')
# ===== les quatre poutres de palmier qui sortent du mur, sous le chaperon
for z in (0.15, 1.05, 1.95, 2.85):
    o = cyl('poutre', 0.06, 0.34, (IN + 0.16, LEFT_H - 0.35, z), BEAM, rot=(0, 0, math.pi / 2), seg=12, r_top=0.056, kind='wood')
    o = cyl('poutre_bout', 0.05, 0.012, (IN + 0.333, LEFT_H - 0.35, z), BEAM_END, rot=(0, 0, math.pi / 2), seg=12)
    paint_obj(o, lambda x, y, zz: BEAM_RING if 0.02 < math.hypot(x, zz) < 0.03 or math.hypot(x, zz) < 0.008 else None)
# ===== l'étagère de poteries
i0 = begin()
rbox('planche', (0.3, 0.05, 1.0), (0, 0, 0), WOOD_D, r=0.018, seg=3, kind='wood')
for z in (-0.38, 0.38):
    o = rbox('console', (0.2, 0.2, 0.05), (-0.05, -0.12, z), WOOD_D, r=0.02, seg=3, rot=(0, 0, 0.4), kind='wood')
    ell('cheville', (0.016, 0.016, 0.016), (0.06, -0.06, z + 0.026), WOOD, seg=8)
BOWL_A = [(0.001, 0), (0.03, 0), (0.034, 0.012), (0.062, 0.03), (0.082, 0.07), (0.084, 0.076), (0.078, 0.074), (0.058, 0.04), (0.03, 0.022), (0.001, 0.02)]
BOWL_B = [(0.001, 0), (0.026, 0), (0.03, 0.01), (0.05, 0.026), (0.066, 0.06), (0.068, 0.065), (0.062, 0.063), (0.046, 0.034), (0.024, 0.02), (0.001, 0.018)]
o = lathe('bol', BOWL_A, (0, 0.025, -0.3), CLAY, seg=28, kind='stone')
recolor(o, lambda r, y, nr, ny: INDIGO if (nr > 0 and 0.045 < y < 0.058) else (CREAM if (nr > 0 and 0.03 < y < 0.04) else (CLAY_D if nr < 0 else None)))
lathe('bol', BOWL_B, (0.02, 0.025, -0.14), CLAY_P, seg=28, kind='stone')
lathe('bol', [(r * 0.78, y * 0.78) for r, y in BOWL_B], (0.02, 0.05, -0.14), CLAY_D, seg=24, kind='stone')
JUG = [(0.001, 0), (0.04, 0), (0.058, 0.02), (0.07, 0.07), (0.062, 0.12), (0.04, 0.16), (0.032, 0.19), (0.04, 0.215), (0.052, 0.235), (0.046, 0.236), (0.028, 0.215), (0.001, 0.2)]
lathe('cruche', JUG, (0, 0.025, 0.16), COPPER, seg=28, kind='metal')
torus('cruche_bague', 0.068, 0.006, (0, 0.14, 0.16), BRASS, seg=28, minor=5)
tube('cruche_anse', [(-0.055, 0.2, 0.16), (-0.1, 0.18, 0.16), (-0.11, 0.12, 0.16), (-0.065, 0.075, 0.16)], 0.009, COPPER, seg=6, steps=4)
o = cyl('cruche_bec', 0.01, 0.06, (0.072, 0.225, 0.16), COPPER, seg=8, r_top=0.008)
turn(o, (0, 0, -0.9))
VASE = [(0.001, 0), (0.022, 0), (0.036, 0.03), (0.042, 0.08), (0.03, 0.14), (0.02, 0.18), (0.02, 0.21), (0.03, 0.235), (0.026, 0.236), (0.001, 0.22)]
o = lathe('vase', VASE, (0, 0.025, 0.4), CLAY_D, seg=24, kind='stone')
recolor(o, lambda r, y, nr, ny: CREAM if 0.1 < y < 0.115 else None)
end(i0, (IN + 0.15, 1.35, 1.0))
# ===== le grand plateau de laiton repoussé, face à la pièce (+x), sa cheville et sa cordelette
i0 = begin()
cyl('plateau', 0.28, 0.018, (0, 0, 0), BRASS_D, rot=(0, 0, math.pi / 2), seg=48, r_top=0.27, kind='metal')
torus('plateau_bord', 0.278, 0.013, (0, 0, 0), BRASS, rot=(0, 0, math.pi / 2), seg=48, minor=6, kind='metal')
for r, c in ((0.23, BRASS), (0.16, COPPER), (0.09, BRASS)):
    torus('plateau_frise', r, 0.006, (0.011, 0, 0), c, rot=(0, 0, math.pi / 2), seg=40, minor=5, kind='metal')
for k in range(16):
    a = k / 16 * math.tau
    ell('plateau_goutte', (0.007, 0.018, 0.014), (0.012, math.cos(a) * 0.195, math.sin(a) * 0.195), BRASS, rot=(-a, 0, 0), seg=8)
for k in range(8):
    a = k / 8 * math.tau + 0.2
    ell('plateau_point', (0.006, 0.012, 0.012), (0.012, math.cos(a) * 0.125, math.sin(a) * 0.125), COPPER, seg=8)
ell('plateau_bouton', (0.016, 0.042, 0.042), (0.012, 0, 0), BRASS, seg=16)
cyl('plateau_cheville', 0.011, 0.06, (-0.03, 0.31, 0), WOOD_D, rot=(0, 0, math.pi / 2), seg=8)
tube('plateau_corde', [(-0.012, 0.27, -0.06), (-0.02, 0.31, -0.02), (-0.02, 0.32, 0.0), (-0.02, 0.31, 0.02), (-0.012, 0.27, 0.06)], 0.005, ROPE, seg=5, steps=3)
end(i0, (IN + 0.05, 1.5, -0.4))
# ===== le chapelet de piments sur la poutre (z = 1,05)
i0 = begin()
cyl('ficelle', 0.004, 0.5, (0, -0.22, 0), ROPE, seg=5)
torus('ficelle_noeud', 0.05, 0.006, (0, 0.0, 0), ROPE, rot=(0, 0, math.pi / 2), seg=14, minor=4)
for i in range(13):
    s = 1 if i % 2 else -1
    i1 = begin()
    lathe('piment', [(0.0001, -0.09), (0.006, -0.085), (0.014, -0.05), (0.018, -0.015), (0.017, 0.0), (0.0001, 0.004)], (0, 0, 0), CHILI if i % 3 else CHILI_D, seg=10)
    lathe('piment_queue', [(0.0001, 0.0), (0.014, 0.0), (0.01, 0.012), (0.004, 0.03), (0.0001, 0.032)], (0, 0.0, 0), STALK, seg=8)
    end(i1, (s * 0.018, -0.04 - i * 0.034, s * 0.01), (s * 0.25, i * 0.9, s * 0.35))
end(i0, (IN + 0.3, LEFT_H - 0.42, 1.05))
# ===== le bouquet d'herbes la tête en bas (z = 0,15) : tiges ficelées, un éventail de feuilles qui retombent
i0 = begin()
cyl('ficelle', 0.004, 0.12, (0, -0.04, 0), ROPE, seg=5)
torus('ficelle_noeud', 0.05, 0.006, (0, 0.04, 0), ROPE, rot=(0, 0, math.pi / 2), seg=14, minor=4)
for k in range(11):
    a = k / 11 * math.tau
    lean = 0.18 + (k % 3) * 0.08
    i1 = begin()
    cyl('herbe_tige', 0.004, 0.14, (0, -0.07, 0), HERB_D, seg=5)
    for j in range(4):
        o = ell('herbe', (0.016, 0.04, 0.008), (0.012 * (1 if j % 2 else -1), -0.09 - j * 0.04, 0), HERB if (k + j) % 2 else HERB_D, seg=8)
        turn(o, (0, 0, (0.4 if j % 2 else -0.4)))
    end(i1, (0, -0.12, 0), (lean * math.cos(a), a, lean * math.sin(a)))
torus('herbe_lien', 0.024, 0.008, (0, -0.12, 0), ROPE, seg=12, minor=5)
end(i0, (IN + 0.3, LEFT_H - 0.42, 0.15))
# ===== la tresse d'ail (z = 2,92) : la tresse de fanes, les têtes renflées à côtes et leurs racines
i0 = begin()
cyl('ficelle', 0.004, 0.08, (0, -0.04, 0), ROPE, seg=5)
tube('tresse', [(0, -0.08, 0), (0.012, -0.2, 0.004), (-0.01, -0.3, -0.004), (0.006, -0.4, 0)], 0.014, 0xc8b88a, seg=6, steps=4, kind='knit')
for i in range(7):
    s = 1 if i % 2 else -1
    i1 = begin()
    lathe('ail', [(0.0001, -0.034), (0.012, -0.03), (0.032, -0.012), (0.036, 0.004), (0.026, 0.022), (0.01, 0.034), (0.006, 0.05), (0.0001, 0.052)], (0, 0, 0), GARLIC, seg=14)
    for k in range(6):
        t = k / 6 * math.tau
        ell('ail_cote', (0.008, 0.026, 0.008), (math.cos(t) * 0.03, -0.004, math.sin(t) * 0.03), GARLIC_D if k % 2 else GARLIC, seg=6)
    ell('ail_racine', (0.014, 0.008, 0.014), (0, -0.035, 0), 0xb8a888, seg=8)
    end(i1, (s * 0.034, -0.11 - i * 0.042, s * 0.012), (s * 0.5, 0, 0))
end(i0, (IN + 0.3, LEFT_H - 0.42, 2.92))
# ===== la tringle du kilim (tissage à x = -2,972, de z = 1,7 à 2,7) : tige, deux pommeaux, deux attaches, et huit glands épais en bas
KX, KZ = -2.972, 2.2
cyl('tringle', 0.024, 1.18, (KX + 0.025, 1.92, KZ), WOOD_D, rot=(math.pi / 2, 0, 0), seg=10, kind='wood')
for s in (-1, 1):
    ell('pommeau', (0.034, 0.034, 0.034), (KX + 0.025, 1.92, KZ + s * 0.6), WOOD, seg=12)
    tube('attache', [(KX + 0.025, 1.92, KZ + s * 0.42), (KX + 0.012, 2.04, KZ + s * 0.2), (KX + 0.008, 2.1, KZ)], 0.005, ROPE, seg=5, steps=3)
ell('clou', (0.012, 0.018, 0.018), (KX + 0.01, 2.1, KZ), 0x3a3836, seg=8)
for i in range(8):
    z = KZ - 0.44 + i * 0.88 / 7
    col = (TASSEL, TERRA, INDIGO, CREAM)[i % 4]
    cyl('gland_fil', 0.006, 0.04, (KX + 0.01, 0.985, z), ROPE, seg=5)
    ell('gland_tete', (0.016, 0.016, 0.016), (KX + 0.012, 0.955, z), col, seg=10)
    lathe('gland', [(0.0001, -0.07), (0.012, -0.068), (0.022, -0.045), (0.019, -0.01), (0.0001, 0.0)], (KX + 0.012, 0.945, z), col, seg=10, kind='fabric')
kinds(cadre='wood_v', fuseau='wood_v', perle='wood', poutre='wood', planche='wood', console='wood', cruche='metal', plateau='metal', piment=None, herbe=None)
print(save('leftwall', bake=BK(512)))
