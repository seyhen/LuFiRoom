"""Le mobilier du parc autour de la serre (le dehors, scripts écrits pour out/Surroundings.tsx), en couleurs de sommets avec l'ombre
cuite : la fontaine (son bassin, sa vasque, son mascaron ; l'eau et le jet restent en TSX), le kiosque à musique, les lampadaires de
fonte (la lanterne qui s'allume reste en TSX), les bancs de bois à joues de fonte, les urnes sur leur socle, la balustrade et la
treille de roses (le feuillage et les roses restent en TSX). Un modèle par objet ; tous partagent un matériau qui se fond dans la brume."""
import os
from _plants import *
STONE, STONE_L, STONE_D, WHITE, ROOF, IRONP, GOLD = 0xd8cfba, 0xe6dcc6, 0xb8ae98, 0xece6d8, 0x7aa8a0, 0x26332e, 0xd9a84a
MOSS = 0x7fa070
EXP = dict(PLANT_EXPORT, ao=0.4, ao_dist=0.3, edge=0.15)

# ---------------------------------------------------------------- la fontaine (pied du bassin à y = 0 ; l'eau en TSX à 0,455 et 1,04)
reset()
cyl('dalle', 1.15, 0.1, (0, 0.05, 0), STONE_D, r_top=1.1, seg=40, bevel=0.02)
lathe('bassin', [(0.001, 0.1), (0.98, 0.1), (0.95, 0.42), (0.82, 0.44), (0.8, 0.3), (0.001, 0.3)], (0, 0, 0), STONE, seg=48)
torus('margelle', 0.85, 0.13, (0, 0.44, 0), STONE_L, seg=48, minor=12)
for k in range(12):
    a = k * math.tau / 12
    rbox('pilastre', (0.1, 0.24, 0.06), (math.cos(a) * 0.975, 0.24, math.sin(a) * 0.975), STONE_L, r=0.025, seg=3, rot=(0, -a + PI / 2, 0))
for a in (3.5, 3.9, 4.4):
    ell('mousse', (0.2, 0.05, 0.12), (math.cos(a) * 0.86, 0.56, math.sin(a) * 0.86), MOSS, rot=(0, -a, 0), seg=12)
    ell('mousse_p', (0.18, 0.06, 0.08), (math.cos(a) * 1.0, 0.13, math.sin(a) * 1.0), MOSS, rot=(0, -a, 0), seg=12)
lathe('pied', [(0.001, 0.3), (0.22, 0.3), (0.2, 0.38), (0.12, 0.48), (0.1, 0.7), (0.14, 0.82), (0.12, 0.88), (0.001, 0.88)], (0, 0, 0), STONE_L, seg=28)
lathe('vasque', [(0.001, 0.86), (0.12, 0.87), (0.3, 0.95), (0.42, 1.03), (0.44, 1.06), (0.41, 1.07), (0.36, 1.03), (0.001, 1.0)], (0, 0, 0), STONE, seg=40)
torus('vasque_b', 0.42, 0.04, (0, 1.05, 0), STONE_L, seg=40, minor=8)
lathe('bouton', [(0.001, 1.0), (0.07, 1.02), (0.09, 1.08), (0.06, 1.16), (0.03, 1.2), (0.001, 1.21)], (0, 0, 0), STONE_L, seg=18)
# quatre mascarons (une tête ronde, une bouche) sur le pied
for k in range(4):
    a = k * PI / 2 + PI / 4
    ell('masque', (0.05, 0.06, 0.04), (math.cos(a) * 0.11, 0.62, math.sin(a) * 0.11), STONE_D, rot=(0, -a, 0), seg=10)
    ell('bouche', (0.018, 0.014, 0.01), (math.cos(a) * 0.15, 0.6, math.sin(a) * 0.15), 0x6a6a5a, rot=(0, -a, 0), seg=8)
print('park_fountain', export(os.path.join(OUT, 'park_fountain.glb'), **EXP), 'faces')

# ---------------------------------------------------------------- le kiosque (centre du socle au sol ; la lanterne en TSX)
reset()
N, R = 8, 1.4
OCT = PI / N  # les octogones ont leurs sommets sous les colonnes
for i, (r0, r1, h, y) in enumerate(((1.74, 1.68, 0.14, 0.07), (1.62, 1.56, 0.14, 0.2), (1.5, 1.46, 0.12, 0.33))):
    lathe('degre', [(0.001, y - h / 2), (r0, y - h / 2), (r1, y + h / 2), (0.001, y + h / 2)], (0, 0, 0), STONE_L if i == 1 else STONE, rot=(0, OCT, 0), seg=N, bevel=0.03)
for i in range(3):
    d, top = 2.02 - 0.17 * i, 0.125 + 0.128 * i
    rbox('marche', (0.34, top, 0.92 - i * 0.05), (math.cos(PI / 4) * d, top / 2, math.sin(PI / 4) * d), STONE, r=0.03, seg=3, rot=(0, -PI / 4, 0))
y0, hc = 0.4, 1.9
for i in range(N):
    a = (i + 0.5) / N * math.tau
    b = (i + 1.5) / N * math.tau
    x, z = math.cos(a) * R, math.sin(a) * R
    lathe('colonne', [(0.001, 0), (0.12, 0), (0.12, 0.04), (0.09, 0.1), (0.075, 0.14), (0.055, hc - 0.22), (0.07, hc - 0.18), (0.1, hc - 0.1), (0.11, hc - 0.06), (0.001, hc - 0.06)], (x, y0 - 0.01, z), WHITE, seg=14)
    p0 = Vector((math.cos(a), 0, math.sin(a))) * R
    p1 = Vector((math.cos(b), 0, math.sin(b))) * R
    pm = (p0 + p1) / 2 * 0.98
    # une frise en arc sous l'entablement, entre deux colonnes
    tube('frise', [(p0.x, y0 + hc - 0.3, p0.z), (pm.x, y0 + hc - 0.13, pm.z), (p1.x, y0 + hc - 0.3, p1.z)], 0.018, WHITE, seg=6, steps=4)
    if i == 0:  # l'entrée, sur la diagonale de la caméra
        continue
    for y in (0.1, 0.78):
        link('lisse', (p0.x, y0 + y, p0.z), (p1.x, y0 + y, p1.z), 0.035, WHITE, seg=8)
    for t in (0.27, 0.5, 0.73):
        p = p0.lerp(p1, t)
        lathe('balustre', [(0.001, 0), (0.05, 0), (0.05, 0.05), (0.035, 0.1), (0.058, 0.25), (0.04, 0.4), (0.028, 0.5), (0.045, 0.6), (0.001, 0.62)], (p.x, y0 + 0.12, p.z), WHITE, seg=10)
lathe('entablement', [(1.3, y0 + hc - 0.08), (1.54, y0 + hc - 0.08), (1.54, y0 + hc + 0.12), (1.3, y0 + hc + 0.12)], (0, 0, 0), WHITE, rot=(0, PI / N, 0), seg=N, bevel=0.03)
lathe('larmier', [(0.001, y0 + hc + 0.12), (1.72, y0 + hc + 0.12), (1.7, y0 + hc + 0.22), (0.001, y0 + hc + 0.22)], (0, 0, 0), ROOF, rot=(0, PI / N, 0), seg=N, bevel=0.03)
lathe('toit', [(0.001, y0 + hc + 0.2), (1.66, y0 + hc + 0.2), (1.1, y0 + hc + 0.62), (0.45, y0 + hc + 1.25), (0.1, y0 + hc + 1.65), (0.001, y0 + hc + 1.7)], (0, 0, 0), ROOF, rot=(0, OCT, 0), seg=N, bevel=0.04)
for i in range(N):
    a = (i + 0.5) / N * math.tau
    pts = [(math.cos(a) * r, y0 + hc + y, math.sin(a) * r) for r, y in ((1.7, 0.23), (1.12, 0.64), (0.46, 1.27), (0.11, 1.66))]
    tube('arete', pts, 0.03, 0x6a988e, seg=6, steps=4)
lathe('lanterneau', [(0.001, y0 + hc + 1.66), (0.1, y0 + hc + 1.66), (0.06, y0 + hc + 1.85), (0.001, y0 + hc + 1.86)], (0, 0, 0), WHITE, seg=12)
ell('bouton', (0.1, 0.1, 0.1), (0, y0 + hc + 1.98, 0), GOLD, seg=14)
cyl('fleche', 0.02, 0.4, (0, y0 + hc + 2.25, 0), GOLD, r_top=0.008, seg=8)
link('tige', (0, y0 + hc + 0.05, 0), (0, y0 + hc - 0.45, 0), 0.012, IRONP, seg=6)
print('park_bandstand', export(os.path.join(OUT, 'park_bandstand.glb'), **EXP), 'faces')

# ---------------------------------------------------------------- le lampadaire (pied au sol ; la lanterne à 2,45 en TSX)
reset()
P = [(0.001, 0), (0.17, 0), (0.19, 0.03), (0.17, 0.07), (0.14, 0.1), (0.15, 0.2), (0.11, 0.34), (0.085, 0.42), (0.1, 0.46), (0.065, 0.5), (0.05, 0.56), (0.045, 1.4), (0.052, 1.46), (0.08, 1.5), (0.05, 1.54), (0.04, 1.62), (0.04, 2.2), (0.075, 2.26), (0.1, 2.3), (0.001, 2.3)]
lathe('fut', P, (0, 0, 0), IRONP, seg=16)
for k in range(8):
    a = k * math.tau / 8
    link('cannelure', (math.cos(a) * 0.05, 0.6, math.sin(a) * 0.05), (math.cos(a) * 0.045, 1.38, math.sin(a) * 0.045), 0.01, 0x34443e, seg=5)
torus('bague', 0.06, 0.012, (0, 1.5, 0), GOLD, seg=16, minor=6)
for k in range(4):
    a = k * PI / 2 + PI / 4
    c, sn = math.cos(a), math.sin(a)
    tube('console', [(c * 0.04, 2.0, sn * 0.04), (c * 0.13, 2.08, sn * 0.13), (c * 0.15, 2.2, sn * 0.15), (c * 0.1, 2.3, sn * 0.1)], 0.012, IRONP, seg=6, steps=3)
    ell('bout', (0.022, 0.022, 0.022), (c * 0.15, 2.16, sn * 0.15), GOLD, seg=8)
lathe('chapeau', [(0.001, 2.58), (0.2, 2.58), (0.17, 2.62), (0.12, 2.66), (0.05, 2.74), (0.025, 2.84), (0.001, 2.9)], (0, 0, 0), IRONP, seg=6, bevel=0.01)
ell('fleuron', (0.04, 0.04, 0.04), (0, 2.92, 0), GOLD, seg=10)
print('park_lamp', export(os.path.join(OUT, 'park_lamp.glb'), **EXP), 'faces')

# ---------------------------------------------------------------- le banc (pied au sol, assise face à +z, dossier côté -z)
reset()
for s in (-1, 1):
    tube('joue', [(s * 0.62, 0.0, 0.22), (s * 0.62, 0.2, 0.18), (s * 0.62, 0.42, 0.16), (s * 0.62, 0.42, -0.18), (s * 0.62, 0.0, -0.22)], 0.03, IRONP, seg=8, steps=4)
    tube('dossier', [(s * 0.62, 0.42, -0.18), (s * 0.62, 0.62, -0.24), (s * 0.62, 0.86, -0.28)], 0.028, IRONP, seg=8, steps=4)
    tube('accoudoir', [(s * 0.64, 0.42, 0.18), (s * 0.64, 0.6, 0.12), (s * 0.64, 0.62, -0.12)], 0.025, IRONP, seg=8, steps=4)
    ell('volute', (0.03, 0.04, 0.04), (s * 0.64, 0.6, 0.14), IRONP, seg=10)
for k in range(5):
    rbox('latte', (1.36, 0.035, 0.065), (0, 0.44, -0.15 + k * 0.08), 0x8a6240 if k % 2 else 0x9a7048, r=0.015, seg=3)
for k in range(3):
    rbox('latte_d', (1.36, 0.07, 0.03), (0, 0.6 + k * 0.1, -0.235 - k * 0.018), 0x8a6240 if k % 2 else 0x9a7048, r=0.012, seg=3, rot=(-0.2, 0, 0))
rbox('plaque', (0.12, 0.04, 0.006), (0, 0.66, -0.22), GOLD, r=0.005, seg=2, rot=(-0.2, 0, 0))
print('park_bench', export(os.path.join(OUT, 'park_bench.glb'), **EXP), 'faces')

# ---------------------------------------------------------------- l'urne sur son socle (pied au sol ; la touffe en TSX à 0,88)
reset()
rbox('socle', (0.5, 0.3, 0.5), (0, 0.15, 0), STONE, r=0.05, seg=3)
rbox('corniche', (0.56, 0.05, 0.56), (0, 0.29, 0), STONE_L, r=0.02, seg=3)
for s in (-1, 1):
    rbox('panneau', (0.3, 0.16, 0.012), (0, 0.15, s * 0.252), STONE_D, r=0.008, seg=2)
    rbox('panneau', (0.012, 0.16, 0.3), (s * 0.252, 0.15, 0), STONE_D, r=0.008, seg=2)
U = [(0.001, 0), (0.16, 0), (0.18, 0.03), (0.1, 0.08), (0.09, 0.14), (0.2, 0.24), (0.27, 0.34), (0.24, 0.44), (0.17, 0.5), (0.2, 0.53), (0.3, 0.55), (0.26, 0.58), (0.001, 0.56)]
lathe('urne', [(r * 1.15, 0.32 + y * 1.15) for r, y in U], (0, 0, 0), STONE_L, seg=24)
for k in range(10):
    a = k * math.tau / 10
    link('godron', (math.cos(a) * 0.24, 0.6, math.sin(a) * 0.24), (math.cos(a) * 0.3, 0.72, math.sin(a) * 0.3), 0.025, STONE, seg=6)
for s in (-1, 1):
    torus('anse', 0.07, 0.018, (s * 0.3, 0.8, 0), STONE_L, rot=(PI / 2, 0, 0), seg=14, minor=6)
ell('terre', (0.27, 0.04, 0.27), (0, 0.95, 0), 0x6b5040, seg=16)
print('park_urn', export(os.path.join(OUT, 'park_urn.glb'), **EXP), 'faces')

# ---------------------------------------------------------------- la balustrade (milieu au sol, le long de x)
reset()
B = [(0.001, 0), (0.1, 0), (0.1, 0.05), (0.07, 0.09), (0.1, 0.18), (0.115, 0.3), (0.09, 0.42), (0.055, 0.5), (0.05, 0.58), (0.085, 0.62), (0.09, 0.7), (0.001, 0.7)]
for i in range(7):
    lathe('balustre', B, (-2.3 + i * 0.7, 0.068, 0), STONE, seg=12)
rbox('main', (5.0, 0.1, 0.24), (0, 0.82, 0), STONE_L, r=0.035, seg=3)
rbox('plinthe', (5.0, 0.075, 0.28), (0, 0.037, 0), STONE_D, r=0.03, seg=3)
for x in (-2.5, 2.4):
    rbox('pilier', (0.3, 0.9, 0.3), (x, 0.45, 0), STONE_L, r=0.05, seg=3)
    ell('boule', (0.14, 0.12, 0.14), (x, 1.0, 0), STONE_L, seg=16)
for x in (-1.6, 0.9):
    ell('mousse', (0.2, 0.04, 0.1), (x, 0.88, 0.04), MOSS, seg=12)
print('park_balustrade', export(os.path.join(OUT, 'park_balustrade.glb'), **EXP), 'faces')

# ---------------------------------------------------------------- la treille de roses (le centre du passage au sol ; arcs dans le plan y-z)
reset()
SPAN, TOP = 1.05, 2.3 - 1.05
for x in (-0.42, 0, 0.42):
    pts = [(x, 0, SPAN)] + [(x, TOP + math.sin(a) * SPAN, math.cos(a) * SPAN) for a in [PI * j / 12 for j in range(13)]] + [(x, 0, -SPAN)]
    tube('arc', pts, 0.035, IRONP, seg=8, steps=2)
    for s in (-1, 1):
        ell('pied', (0.06, 0.04, 0.06), (x, 0.02, s * SPAN), IRONP, seg=10)
link('faitage', (-0.48, 2.3, 0), (0.48, 2.3, 0), 0.022, IRONP, seg=8)
for s in (-1, 1):
    for y in (0.6, 1.2):
        link('traverse', (-0.45, y, s * SPAN), (0.45, y, s * SPAN), 0.016, IRONP, seg=6)
print('park_arch', export(os.path.join(OUT, 'park_arch.glb'), **EXP), 'faces')
