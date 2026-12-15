"""Le vélo de ville hollandais du libraire (omafiets), gummy : cadre col de cygne vert menthe, fourche arquée, garde-boue complets, carter de
chaîne, selle de cuir sur ressorts, guidon relevé, panier avant en osier avec tulipes et une baguette, porte-bagages, béquille.
bicycle.glb : tout sauf les roues ; bikewheel.glb : une roue au moyeu (axe z), posée deux fois par le TSX à (±0,55 ; 0,34).
Repère : pied au sol (y = 0), le vélo regarde vers +x. BAKE=256 pour cuire la texture."""
import math
from _street import *

BAKE = int(os.environ.get('BAKE', '0'))
MINT, MINT_L, IRON, STEEL, SOOT = 0x2fb08a, 0x6ed4ae, 0x2a2a38, 0xd2d8e4, 0x15101a
LEATHER, MUSTARD, BURG, CREAM, RED, WICKER, WICKER_D = 0xb06a3a, 0xf2b93a, 0xc23048, 0xfff3dc, 0xe0303e, 0xd7a35e, 0xa87438
LEAF = 0x4fae66

# ---- la roue (pneu gras, jante d'acier, huit gros rayons)
def wheel_parts(x=0.0, y=0.0):
    torus('pneu', 0.29, 0.052, (x, y, 0), SOOT, rot=(math.pi / 2, 0, 0), seg=30, minor=10)
    torus('jante', 0.232, 0.022, (x, y, 0), STEEL, rot=(math.pi / 2, 0, 0), seg=30, minor=8)
    for i in range(8):
        a = i * math.pi / 4
        link('rayon', (x + 0.04 * math.cos(a), y + 0.04 * math.sin(a), 0.0), (x + 0.23 * math.cos(a), y + 0.23 * math.sin(a), 0), 0.012, STEEL, seg=6)
    cyl('moyeu', 0.05, 0.11, (x, y, 0), MINT_L, rot=(math.pi / 2, 0, 0), seg=14, bevel=0.012)


reset()
wheel_parts()
print('bikewheel', export(os.path.join(OUT, 'bikewheel.glb')), 'faces')

# ---- le corps
reset()
BB = (0, 0.3, 0)
# tube de selle, col de cygne (tube courbe de la tête de fourche vers le tube de selle), tube diagonal
link('selle-tube', (0.0, 0.3, 0), (-0.16, 0.8, 0), 0.036, MINT)
sweep('col-de-cygne', [(0.40, 0.8, 0), (0.33, 0.62, 0), (0.18, 0.5, 0), (0.0, 0.46, 0), (-0.1, 0.5, 0)], 0.036, MINT, r1=0.034, seg=10, sub=6, kind='metal')
link('diagonal', BB, (0.40, 0.58, 0), 0.04, MINT)
link('direction', (0.43, 0.88, 0), (0.39, 0.56, 0), 0.052, MINT_L)
for p, r in ((BB, 0.06), ((0.42, 0.86, 0), 0.062), ((0.39, 0.58, 0), 0.06), ((-0.16, 0.8, 0), 0.05)):
    ball('noeud', r, p, MINT_L, seg=12)
# fourche arquée (deux lames), garde-boue, bases et haubans arrière en paires
for s in (-1, 1):
    sweep('fourche', [(0.39, 0.58, s * 0.05), (0.45, 0.46, s * 0.065), (0.52, 0.38, s * 0.07), (0.55, 0.34, s * 0.075)], 0.03, MINT, r1=0.022, seg=8, sub=5, kind='metal')
    link('hauban', (-0.16, 0.76, 0), (-0.55, 0.34, s * 0.075), 0.024, MINT)
    link('base', BB, (-0.55, 0.34, s * 0.075), 0.028, MINT)
    cyl('ecrou', 0.042, 0.03, (-0.55, 0.34, s * 0.09), STEEL, rot=(math.pi / 2, 0, 0), seg=10)
    cyl('ecrou-av', 0.042, 0.03, (0.55, 0.34, s * 0.09), STEEL, rot=(math.pi / 2, 0, 0), seg=10)
link('fourche-pont', (0.39, 0.58, -0.06), (0.39, 0.58, 0.06), 0.034, MINT_L)
# garde-boue complets : arcs de plaques larges, bavette au bout
def fender(cx, a0, a1, R, n, wd):
    for i in range(n):
        u0 = math.radians(a0) + math.radians(a1 - a0) * i / n
        u1 = math.radians(a0) + math.radians(a1 - a0) * (i + 1) / n
        am = (u0 + u1) / 2
        o = rbox('garde-boue', (R * (u1 - u0) * 1.2, 0.03, wd), (0, 0, 0), MINT, r=0.013, seg=2)
        place(o, (cx + R * math.cos(am), 0.34 + R * math.sin(am), 0), eul(0, 0, am + math.pi / 2))
fender(-0.55, 0, 170, 0.395, 10, 0.15)
fender(0.55, 10, 175, 0.395, 10, 0.15)
ell('bavette', (0.05, 0.07, 0.07), (-0.55 + 0.395 * math.cos(math.radians(172)) - 0.02, 0.34 + 0.395 * math.sin(math.radians(172)) - 0.06, 0), MINT, seg=10)
# carter de chaîne : une grosse coque lisse par-dessus le pédalier, le plateau et la chaîne
ell('carter', (0.3, 0.1, 0.045), (-0.27, 0.32, 0.11), MINT_L, rot=(0, 0, -0.04), seg=24)
cyl('plateau', 0.1, 0.03, (0, 0.3, -0.105), STEEL, rot=(math.pi / 2, 0, 0), seg=16, bevel=0.008)
cyl('axe-pedalier', 0.04, 0.3, (0, 0.3, 0), IRON, rot=(math.pi / 2, 0, 0), seg=10)
link('manivelle', (0, 0.3, 0.15), (0.12, 0.2, 0.15), 0.026, IRON)
rbox('pedale', (0.15, 0.04, 0.09), (0.12, 0.2, 0.2), SOOT, r=0.018, seg=3)
link('manivelle-2', (0, 0.3, -0.15), (-0.12, 0.4, -0.15), 0.026, IRON)
rbox('pedale-2', (0.15, 0.04, 0.09), (-0.12, 0.4, -0.2), SOOT, r=0.018, seg=3)
# selle de cuir sur ressorts, tige
link('tige', (-0.16, 0.8, 0), (-0.18, 0.94, 0), 0.028, STEEL)
ell('selle', (0.17, 0.05, 0.11), (-0.2, 1.03, 0), LEATHER, rot=(0, 0, 0.05), seg=20, kind='leather')
ell('selle-nez', (0.08, 0.045, 0.055), (-0.05, 1.025, 0), LEATHER, rot=(0, 0, 0.05), seg=14, kind='leather')
for z in (-0.06, 0.06):
    pts = []
    for k in range(13):
        a = k / 12 * math.tau * 2.5
        pts.append((-0.2 + 0.03 * math.cos(a), 0.945 + 0.07 * k / 12, z + 0.03 * math.sin(a)))
    sweep('ressort', pts, 0.011, STEEL, seg=6, sub=2)
# guidon relevé et courbé en arrière, grips épais, sonnette, phare
link('potence', (0.43, 0.88, 0), (0.4, 1.0, 0), 0.03, STEEL)
sweep('guidon', [(0.2, 1.04, -0.4), (0.3, 1.07, -0.3), (0.39, 1.06, -0.12), (0.39, 1.06, 0.12), (0.3, 1.07, 0.3), (0.2, 1.04, 0.4)], 0.025, STEEL, seg=8, sub=6, kind='metal')
for s in (-1, 1):
    sweep('poignee', [(0.2, 1.04, s * 0.37), (0.17, 1.03, s * 0.43), (0.15, 1.025, s * 0.47)], 0.042, LEATHER, seg=10, sub=3, kind='leather')
    ball('poignee-bout', 0.042, (0.15, 1.025, s * 0.47), LEATHER, seg=8)
cyl('sonnette-socle', 0.035, 0.03, (0.36, 1.09, 0.2), STEEL, seg=12)
ell('sonnette', (0.06, 0.045, 0.06), (0.36, 1.115, 0.2), MUSTARD, seg=14)
ball('phare', 0.075, (0.52, 0.8, 0), MUSTARD, seg=14, sy=0.9)
cyl('phare-bague', 0.08, 0.02, (0.575, 0.8, 0), STEEL, rot=(0, 0, math.pi / 2), seg=14)
link('phare-pied', (0.45, 0.74, 0), (0.5, 0.78, 0), 0.02, IRON)
# porte-bagages arrière, ses jambes, feu rouge, béquille
rbox('porte-bagages', (0.42, 0.04, 0.22), (-0.68, 0.8, 0), STEEL, r=0.018, seg=3)
for s in (-1, 1):
    link('jambe', (-0.85, 0.8, s * 0.09), (-0.55, 0.34, s * 0.075), 0.02, STEEL, seg=6)
ball('feu-arriere', 0.045, (-0.9, 0.78, 0), RED, seg=10, sy=0.8)
link('bequille', (0, 0.28, -0.08), (0.05, 0.03, -0.22), 0.024, IRON)
ball('pied-bequille', 0.04, (0.05, 0.03, -0.22), SOOT, seg=8, sy=0.7)
# panier avant en osier : fond, tresse (anneaux), montants, bord, fleurs, baguette
bx, by = 0.68, 0.76
lathe('panier', [(0.0001, by), (0.15, by), (0.18, by + 0.03), (0.22, by + 0.22), (0.2, by + 0.22), (0.0001, by + 0.0)], (bx, 0, 0), WICKER, seg=24, bevel=0.012, kind='wood')
for k, rr in enumerate((0.185, 0.2, 0.213)):
    band('tresse', rr, 0.02, by + 0.07 + k * 0.065, WICKER_D if k % 2 == 0 else WICKER, pos=(bx, 0, 0), seg=24, minor=6)
band('bord', 0.222, 0.026, by + 0.222, WICKER_D, pos=(bx, 0, 0), seg=24, minor=7)
for i in range(10):
    a = i / 10 * math.tau
    link('montant-osier', (bx + 0.155 * math.cos(a), by + 0.01, 0.155 * math.sin(a)), (bx + 0.222 * math.cos(a), by + 0.222, 0.222 * math.sin(a)), 0.014, WICKER_D, seg=6)
cyl('terre-panier', 0.19, 0.03, (bx, by + 0.14, 0), 0x6b4a2a, seg=16)
# la baguette qui dépasse, trois tulipes
bag = ell('baguette', (0.26, 0.05, 0.05), (0, 0, 0), 0xe0a860, seg=14)
place(bag, (bx - 0.02, by + 0.27, 0.07), eul(0.6, 0.3, 0.9))
for dx, dz, c in ((0.08, -0.06, 0xf06a9c), (-0.05, -0.1, 0xf6d23c), (0.0, 0.0, 0xe0303e)):
    link('tige', (bx + dx, by + 0.15, dz), (bx + dx * 1.3, by + 0.36, dz * 1.3), 0.015, LEAF, seg=6)
    ell('tulipe', (0.055, 0.07, 0.055), (bx + dx * 1.3, by + 0.4, dz * 1.3), c, seg=12)
ell('feuille', (0.1, 0.014, 0.04), (bx - 0.1, by + 0.3, -0.04), LEAF, rot=(0, 0, 0.5), seg=10)
if os.environ.get('PREVIEW'):
    wheel_parts(-0.55, 0.34)
    wheel_parts(0.55, 0.34)
import gummy
for o in list(gummy._objs):
    b = o.name.split('.')[0]
    if b in ('selle-tube', 'diagonal', 'direction', 'base', 'hauban', 'garde-boue', 'carter', 'porte-bagages'):
        set_kind(o, 'metal')
print('bicycle', export(os.path.join(os.environ.get('PREVIEW') or OUT, 'bicycle.glb'), bake=BAKE), 'faces')
