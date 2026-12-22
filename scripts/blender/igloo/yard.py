"""Le devant de l'île, dans le repère de la scène de l'igloo (avant IGLOO_SCALE) : un seul modèle (une texture, un tracé) pour
- la pelle à neige plantée dans sa congère (manche de bois, poignée en D, lame d'acier à rebords, un peu de neige collée) ;
- le muret de blocs qu'on monte en pare-vent (deux rangs décalés, un bloc qui attend, la scie à neige plantée, ses dents arrondies) ;
- les skis plantés à l'entrée (spatules recourbées, fixations, carres), les deux bâtons croisés (rondelles, poignées, dragonnes) et le corps
  de la petite lanterne pendue (le verre et la lueur restent en TSX) ;
- le tabouret pliant du pêcheur (pieds croisés, toile kaki tendue, rivets) ;
- le seau du pêcheur, ouvert (paroi, dedans, fond, bord roulé, anse) : l'eau et la truite restent en TSX.
Positions et orientations reprises de l'ancien TSX (Extras.tsx, Outside.tsx, Camp.tsx)."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '512'))
SNOW_S, INK, KHAKI, RUBBER, RED = 0xd2e0ee, 0x23282d, 0x6f7a52, 0x2a2a2e, 0xc23a32
reset()


def frame(pos, ry, R0=None):
    P = Vector(pos)
    R = eul(0, ry, 0) @ (R0 if R0 is not None else eul())
    def put(o, loc, R2=None):
        return place(o, tuple(P + R @ Vector(loc)), R @ (R2 if R2 is not None else eul()))
    def pt(loc):
        return tuple(P + R @ Vector(loc))
    return put, pt


def polar(a, r, y=0.0):
    return (math.cos(math.radians(a)) * r, y, math.sin(math.radians(a)) * r)


def along(a):
    return -(math.radians(a) + math.pi / 2)


# ---- la pelle à neige
put, pt = frame((-0.2, 0, 2.6), 0.9)
put(ell('congere', (0.27, 0.09, 0.21), (0, 0, 0), SNOW_S, seg=20), (0, 0.0, 0))
put(ell('motte', (0.08, 0.05, 0.07), (0, 0, 0), SNOW, seg=12), (0.15, 0.05, 0.08))
put2, pt2 = frame((-0.2, 0, 2.6), 0.9, eul(-0.28, 0, 0.1))
put2(cyl('manche', 0.019, 0.8, (0, 0, 0), WOOD, seg=12, r_top=0.017, kind='wood_v'), (0, 0.5, 0))
sweep('poignee', [pt2((-0.065, 0.9, 0)), pt2((-0.06, 0.97, 0)), pt2((0, 0.99, 0)), pt2((0.06, 0.97, 0)), pt2((0.065, 0.9, 0))], 0.015, WOOD, seg=8, sub=4, kind='wood')
put2(cyl('traverse', 0.015, 0.13, (0, 0, 0), WOOD, seg=10, bevel=0.004, kind='wood'), (0, 0.9, 0), eul(0, 0, math.pi / 2))
put2(cyl('douille', 0.028, 0.09, (0, 0, 0), STEEL_D, seg=14, bevel=0.006, kind='metal'), (0, 0.15, 0))
put2(rbox('lame', (0.31, 0.018, 0.36), (0, 0, 0), STEEL, r=0.03, seg=4, kind='metal'), (0, 0.0, 0.08))
for s in (-1, 1):
    put2(rbox('rebord', (0.018, 0.045, 0.34), (0, 0, 0), STEEL, r=0.008, seg=2, kind='metal'), (s * 0.155, 0.018, 0.08))
put2(ell('neige_collee', (0.1, 0.02, 0.08), (0, 0, 0), SNOW, seg=12), (0.03, 0.015, 0.12))

# ---- le muret de blocs et la scie à neige
put, pt = frame(polar(76, 3.6), along(76))
for i, x in enumerate((-0.5, -0.02, 0.46)):
    put(rbox('bloc', (0.46, 0.24, 0.3), (0, 0, 0), SNOW_S if i % 2 else SNOW, r=0.055, seg=4, kind='stone'), (x, 0.122, 0), eul(0, (i - 1) * 0.08, 0))
for i, x in enumerate((-0.26, 0.22)):
    put(rbox('bloc', (0.44, 0.22, 0.28), (0, 0, 0), SNOW if i else SNOW_S, r=0.055, seg=4, kind='stone'), (x, 0.36, 0.012))
put(rbox('bloc', (0.44, 0.22, 0.28), (0, 0, 0), SNOW, r=0.055, seg=4, kind='stone'), (0.95, 0.11, 0.2), eul(0, 0.5, 0))
# des miettes de neige au pied
for (x, z, r) in ((-0.7, 0.2, 0.04), (0.7, 0.25, 0.035), (0.1, 0.22, 0.03)):
    put(ell('miette', (r, r * 0.6, r), (0, 0, 0), SNOW, seg=10), (x, r * 0.3, z))
# la scie : la lame large, ses dents arrondies, la poignée de bois en D, ses rivets
put3, pt3 = frame(pt((-0.95, 0, 0.1)), along(76) + 0.4, eul(0.15, 0, 0.12))
put3(rbox('lame', (0.14, 0.5, 0.01), (0, 0, 0), STEEL, r=0.004, seg=2, kind='metal'), (0, 0.2, 0))
for y in (0.0, 0.07, 0.14, 0.21, 0.28, 0.35):
    put3(ell('dent', (0.02, 0.022, 0.006), (0, 0, 0), STEEL, seg=10), (0.07, y, 0))
put3(rbox('poignee', (0.06, 0.13, 0.045), (0, 0, 0), WOOD, r=0.018, seg=3, kind='wood'), (0, 0.5, 0))
put3(torus('anneau', 0.058, 0.016, (0, 0, 0), WOOD, seg=20, minor=8, kind='wood'), (0, 0.59, 0), eul(math.pi / 2, 0, 0))
for y in (0.46, 0.52):
    put3(ell('rivet', (0.008, 0.008, 0.026), (0, 0, 0), BRASS, seg=8), (0, y, 0))
put(ell('congere', (0.14, 0.05, 0.12), (0, 0, 0), SNOW_S, seg=14), (-0.95, 0.0, 0.1))

# ---- les skis, les bâtons, la lanterne pendue
SP = polar(140, 3.62)
put, pt = frame(SP, math.pi / 4)
put(ell('congere', (0.32, 0.06, 0.2), (0, 0, 0), SNOW_S, seg=20), (0, 0.0, 0.03))
for i, x in enumerate((-0.09, 0.09)):
    col = RUST if i else ORANGE
    puts, pts = frame(pt((x, 0, 0)), math.pi / 4, eul(0, 0, -0.06 if i else 0.05))
    puts(rbox('ski', (0.085, 1.5, 0.026), (0, 0, 0), col, r=0.012, seg=3), (0, 0.75, 0))
    puts(rbox('carre', (0.089, 1.5, 0.008), (0, 0, 0), STEEL_D, r=0.004, seg=2, kind='metal'), (0, 0.75, -0.016))
    sweep('spatule', [pts((0, 1.45, 0)), pts((0, 1.53, -0.01)), pts((0, 1.58, -0.05)), pts((0, 1.585, -0.1))], 0.03, col, r1=0.025, seg=10, sub=4)
    puts(rbox('fixation', (0.09, 0.07, 0.045), (0, 0, 0), STEEL_D, r=0.012, seg=3, kind='metal'), (0, 0.62, 0.024))
    puts(rbox('talonniere', (0.07, 0.04, 0.035), (0, 0, 0), RED, r=0.01, seg=2), (0, 0.5, 0.02))
    # une bande de peinture écaillée
    puts(rbox('ecaille', (0.06, 0.05, 0.004), (0, 0, 0), 0xf6c29a, r=0.002, seg=1), (0.005, 0.35, 0.014))
for s in (-1, 1):
    putb, ptb = frame(pt((s * 0.2, 0, 0.12)), math.pi / 4, eul(0, 0, s * 0.22))
    putb(cyl('baton', 0.012, 1.25, (0, 0, 0), STEEL_D, seg=10, kind='metal'), (0, 0.62, 0))
    putb(cyl('rondelle', 0.06, 0.014, (0, 0, 0), INK, seg=16, bevel=0.005), (0, 0.08, 0))
    putb(cyl('poignee', 0.024, 0.15, (0, 0, 0), LEATHER_D, seg=12, bevel=0.008, kind='leather'), (0, 1.2, 0))
    sweep('dragonne', [ptb((0, 1.26, 0)), ptb((0.04, 1.2, 0.03)), ptb((0.03, 1.12, 0.04)), ptb((0, 1.16, 0.01))], 0.006, LEATHER_D, seg=6, sub=4, kind='leather')
# la lanterne (son corps ; le verre et la lueur en TSX, en (0,15 ; 1,0 ; 0,12) du repère des skis)
L = Vector(pt((0.15, 1.0, 0.12)))
link('lien', tuple(L + Vector((0, 0.13, 0))), pt((0.07, 1.2, 0.12)), 0.008, LEATHER_D, seg=6)
cyl('lan_pied', 0.05, 0.04, tuple(L + Vector((0, -0.04, 0))), STEEL_D, seg=16, bevel=0.008, r_top=0.055, kind='metal')
lathe('lan_toit', [(0.0001, 0.08), (0.055, 0.08), (0.05, 0.1), (0.025, 0.12), (0.0001, 0.125)], tuple(L), STEEL_D, seg=16, bevel=0.002, kind='metal')
for k in range(3):
    a = k * math.tau / 3
    link('lan_fil', tuple(L + Vector((math.cos(a) * 0.05, -0.02, math.sin(a) * 0.05))), tuple(L + Vector((math.cos(a) * 0.05, 0.085, math.sin(a) * 0.05))), 0.004, STEEL_D, seg=5)
torus('lan_anneau', 0.018, 0.005, tuple(L + Vector((0, 0.135, 0))), STEEL_D, seg=12, minor=5)

# ---- le tabouret pliant
put, pt = frame((3.15, 0, 1.45), 0.6)
for z in (-0.14, 0.14):
    for s in (-1, 1):
        link('pied', pt((-s * 0.13, 0.0, z)), pt((s * 0.13, 0.36, z)), 0.013, WOOD, seg=8)
        put(ell('patin', (0.02, 0.01, 0.02), (0, 0, 0), RUBBER, seg=8), (-s * 0.13, 0.008, z))
    put(cyl('rivet', 0.014, 0.012, (0, 0, 0), BRASS, seg=10), (0, 0.18, z + (0.012 if z > 0 else -0.012)), eul(math.pi / 2, 0, 0))
for s in (-1, 1):
    link('barre', pt((s * 0.13, 0.36, -0.16)), pt((s * 0.13, 0.36, 0.16)), 0.015, WOOD, seg=10)
# la toile tendue, qui ploie un peu, ses ourlets
sweep('toile', [pt((-0.13, 0.36, 0)), pt((-0.07, 0.345, 0)), pt((0, 0.34, 0)), pt((0.07, 0.345, 0)), pt((0.13, 0.36, 0))], 0.006, KHAKI, seg=6, sub=4, kind='fabric')
put(rbox('toile_p', (0.24, 0.012, 0.3), (0, 0, 0), KHAKI, r=0.005, seg=2, kind='fabric'), (0, 0.348, 0))
for s in (-1, 1):
    put(rbox('ourlet', (0.03, 0.02, 0.3), (0, 0, 0), mix(KHAKI, 0x4a5236, 0.5), r=0.008, seg=2, kind='fabric'), (s * 0.12, 0.358, 0))

# ---- le seau du pêcheur, ouvert : paroi, dedans, fond, bord roulé, anse et ses oreilles
B = (2.85, 0, -0.3)
lathe('seau', [(0.0001, 0.0), (0.12, 0.0), (0.124, 0.01), (0.15, 0.26), (0.138, 0.26), (0.11, 0.022), (0.0001, 0.022)], B, STEEL, seg=36, bevel=0.003, kind='metal')
torus('bord', 0.145, 0.009, (B[0], 0.26, B[2]), STEEL_D, seg=36, minor=8, kind='metal')
torus('cercle', 0.135, 0.006, (B[0], 0.09, B[2]), STEEL_D, seg=36, minor=6, kind='metal')
for s in (-1, 1):
    a = 0.5
    ell('oreille', (0.015, 0.02, 0.012), (B[0] + s * math.cos(a) * 0.148, 0.245, B[2] - s * math.sin(a) * 0.148), STEEL_D, seg=8)
sweep('anse', [(B[0] + math.cos(0.5) * 0.15, 0.245, B[2] - math.sin(0.5) * 0.15), (B[0] + math.cos(0.5) * 0.16, 0.36, B[2] - math.sin(0.5) * 0.16), (B[0], 0.42, B[2]), (B[0] - math.cos(0.5) * 0.16, 0.36, B[2] + math.sin(0.5) * 0.16), (B[0] - math.cos(0.5) * 0.15, 0.245, B[2] + math.sin(0.5) * 0.15)], 0.006, STEEL_D, seg=6, sub=4, kind='metal')
place(cyl('poignee', 0.014, 0.07, (0, 0, 0), WOOD, seg=10, bevel=0.005, kind='wood'), (B[0], 0.42, B[2]), rot_to((math.cos(0.5), 0, -math.sin(0.5))))
# une bosse et une coulure de rouille côté caméra
ell('bosse', (0.04, 0.03, 0.01), (B[0] + 0.07, 0.14, B[2] + 0.125), 0x7f8a94, rot=(0, 0.5, 0), seg=10)
ell('rouille', (0.012, 0.05, 0.006), (B[0] + 0.0, 0.18, B[2] + 0.143), 0xa86a3a, seg=8)
n = export(os.path.join(OUT, 'yard.glb'), bake=BAKE, bake_ao=0.3, normal=0.5, pattern=0.35)
print('yard', n)
