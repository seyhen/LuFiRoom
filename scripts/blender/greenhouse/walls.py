"""Ce qui est accroché aux deux parois de la serre, un modèle par paroi (origine : celle de la pièce ; backwall.glb pour le fond en
z = -3, leftwall.glb pour la gauche en x = -3). Le chauffage à eau chaude en fonte (deux tubes, colliers de laiton scellés, brides, vanne
à volant, manomètre), les briques d'aération, les lanterneaux et leur crémaillère à chaîne, l'hygromètre, le robinet et son tuyau sur
l'enrouleur, le store de toile à demi baissé, les rideaux de lierre qui pendent de la sablière ; à gauche le chapeau de paille et le
tablier du jardinier. Repère d'une paroi : u le long du mur, y la hauteur, n vers l'intérieur de la pièce."""
import os
from _plants import *
IN = -3.0
WALL = 'back'

def W(u, y, n):
    return (u, y, IN + n) if WALL == 'back' else (IN + n, y, u)

def box(name, s, p, color, r=0.01, kind=None):
    su, sy, sn = s
    return rbox(name, (su, sy, sn) if WALL == 'back' else (sn, sy, su), W(*p), color, r=r, seg=3, kind=kind)

def pipe(name, a, b, r, color, r1=None, seg=12, kind='metal'):
    return link(name, W(*a), W(*b), r, color, r1=r1, seg=seg, kind=kind)

def ring(name, R_, r, p, color, axis='u', seg=24, kind='metal'):
    ax = axis if WALL == 'back' else {'u': 'n', 'n': 'u', 'y': 'y'}[axis]
    rot = {'u': (0, 0, PI / 2), 'n': (PI / 2, 0, 0), 'y': (0, 0, 0)}[ax]
    return torus(name, R_, r, W(*p), color, rot=rot, seg=seg, minor=6, kind=kind)

def disc(name, R_, h, p, color, axis='n', seg=24, kind='metal'):
    a, b = list(p), list(p)
    i = {'u': 0, 'y': 1, 'n': 2}[axis]
    a[i] -= h / 2
    b[i] += h / 2
    return pipe(name, a, b, R_, color, seg=seg, kind=kind)

def heating(u0, u1, clamps, flanges):
    for y in (0.15, 0.27):
        pipe('tube', (u0, y, 0.06), (u1, y, 0.06), 0.04, IRON_D, seg=14)
        ring('soudure', 0.041, 0.006, (u0 + 0.6, y, 0.06), 0x2a4a3e)
    for u in clamps:
        box('patte', (0.05, 0.22, 0.04), (u, 0.21, 0.02), IRON, r=0.012, kind='metal')
        for y in (0.15, 0.27):
            ring('collier', 0.045, 0.01, (u, y, 0.06), BRASS)
    for u in flanges:
        for y in (0.15, 0.27):
            disc('bride', 0.062, 0.03, (u, y, 0.06), BRASS, axis='u')
            for k in range(4):
                a = k * PI / 2 + PI / 4
                ell('boulon', (0.009, 0.009, 0.009), W(u + 0.018, y + math.cos(a) * 0.05, 0.06 + math.sin(a) * 0.05), IRON_D, seg=6)

def airbrick(u):
    box('cadre', (0.3, 0.2, 0.03), (u, 0.6, 0.016), IRON_D, r=0.012, kind='metal')
    box('fond', (0.24, 0.14, 0.012), (u, 0.6, 0.034), 0x1a2a24, r=0.005)
    for y in (-0.045, -0.015, 0.015, 0.045):
        box('lame', (0.23, 0.016, 0.02), (u, 0.6 + y, 0.045), IRON, r=0.006, kind='metal')

def blind(u, L):
    pipe('enrouleur', (u - L / 2, 3.98, 0.1), (u + L / 2, 3.98, 0.1), 0.04, CREAM, seg=16, kind='fabric')
    for s in (-1, 1):
        disc('flasque', 0.052, 0.03, (u + s * (L / 2 + 0.01), 3.98, 0.1), IRON_D, axis='u')
    box('toile', (L - 0.04, 0.32, 0.012), (u, 3.79, 0.14), 0xe9dfc6, r=0.005, kind='fabric')
    for k in range(5):
        box('pli', (L - 0.05, 0.012, 0.016), (u, 3.66 + k * 0.05, 0.145), 0xddd2b6, r=0.005, kind='fabric')
    box('lest', (L - 0.04, 0.04, 0.03), (u, 3.63, 0.14), 0x8a6240, r=0.012, kind='wood')
    pipe('cordon', (u + L / 2 - 0.18, 3.62, 0.17), (u + L / 2 - 0.18, 3.32, 0.17), 0.004, CREAM, seg=5, kind=None)
    ell('gland', (0.022, 0.035, 0.022), W(u + L / 2 - 0.18, 3.3, 0.17), RUST, seg=10, kind='knit')

def drape(bag, u, seed, cols):
    for k, (du, dn, L) in enumerate(((0.0, 0.04, 1.5), (0.13, 0.05, 1.95), (-0.12, 0.05, 1.15))):
        ivy_strand(bag, W(u + du, 4.0, 0.1 + dn), L, cols, size=0.13, seed=seed * 3 + k, dx=0.0, dz=0.0, wave=0.06, stem_r=0.005)

# ---------------------------------------------------------------- le fond
reset()
WALL = 'back'
heating(-2.85, 3.0, (-1.9, -0.2, 1.3, 2.75), (-1.1, 2.0))
# la vanne et son volant
box('corps', (0.1, 0.07, 0.1), (0.5, 0.325, 0.06), IRON_D, r=0.02, kind='metal')
pipe('tige', (0.5, 0.33, 0.06), (0.5, 0.5, 0.06), 0.012, BRASS, seg=8)
ring('volant', 0.055, 0.01, (0.5, 0.52, 0.06), 0xd8aa4a, axis='y', seg=20)
pipe('rayon', (0.445, 0.52, 0.06), (0.555, 0.52, 0.06), 0.006, BRASS, seg=6)
pipe('rayon', (0.5, 0.52, 0.005), (0.5, 0.52, 0.115), 0.006, BRASS, seg=6)
# le manomètre sur son tuyau montant
pipe('montant', (2.9, 0.11, 0.06), (2.9, 0.72, 0.06), 0.028, IRON_D, seg=10)
disc('boitier', 0.075, 0.045, (2.9, 0.72, 0.1), BRASS)
disc('cadran', 0.06, 0.01, (2.9, 0.72, 0.124), 0xf2ead4, kind=None)
pipe('aiguille', (2.9, 0.72, 0.131), (2.92, 0.755, 0.131), 0.004, RUST, seg=5, kind=None)
for k in range(7):
    a = -2.2 + k * 0.73
    pipe('trait', (2.9 + math.sin(a) * 0.045, 0.72 + math.cos(a) * 0.045, 0.13), (2.9 + math.sin(a) * 0.052, 0.72 + math.cos(a) * 0.052, 0.13), 0.0025, IRON_D, seg=4, kind=None)
for u in (0.75, 2.45):
    airbrick(u)
# les deux lanterneaux : châssis, croisillon, charnières, crémaillère, pignon, chaîne et taquet
for u in (-0.6, 1.2):
    box('haut', (0.9, 0.05, 0.05), (u, 4.06, 0.01), IRON, r=0.015, kind='metal')
    box('bas', (0.9, 0.05, 0.05), (u, 3.52, 0.01), IRON, r=0.015, kind='metal')
    for du in (-0.45, 0.45):
        box('cote', (0.05, 0.59, 0.05), (u + du, 3.79, 0.01), IRON, r=0.015, kind='metal')
    box('croisillon', (0.03, 0.54, 0.04), (u, 3.79, 0.01), IRON, r=0.01, kind='metal')
    for du in (-0.3, 0.3):
        disc('charniere', 0.02, 0.1, (u + du, 4.08, 0.01), BRASS, axis='u')
    box('poignee', (0.12, 0.03, 0.03), (u, 3.56, 0.06), BRASS, r=0.01, kind='metal')
    box('cremaillere', (0.025, 0.7, 0.02), (u + 0.55, 3.2, 0.045), BRASS, r=0.006, kind='metal')
    for k in range(10):
        box('dent', (0.04, 0.012, 0.016), (u + 0.55, 2.92 + k * 0.065, 0.058), 0xc8963c, r=0.004)
    disc('pignon', 0.045, 0.03, (u + 0.55, 2.8, 0.06), BRASS)
    disc('axe', 0.015, 0.03, (u + 0.55, 2.8, 0.085), IRON_D)
    pipe('commande', (u + 0.55, 1.8, 0.04), (u + 0.55, 2.78, 0.04), 0.01, IRON_D, seg=8)
    for k in range(14):
        ell('maillon', (0.008, 0.014, 0.008), W(u + 0.53 + math.sin(k * 0.5) * 0.004, 2.7 - k * 0.045, 0.085), STEEL, seg=6, kind='metal')
    box('taquet', (0.1, 0.025, 0.04), (u + 0.53, 2.04, 0.06), BRASS, r=0.01, kind='metal')
# l'hygromètre
disc('hygro', 0.085, 0.04, (1.133, 1.55, 0.06), BRASS)
disc('hygro_c', 0.07, 0.01, (1.133, 1.55, 0.084), 0xf2ead4, kind=None)
ring('hygro_v', 0.071, 0.006, (1.133, 1.55, 0.088), 0xe2b860, axis='n', seg=28)
pipe('hygro_a', (1.133, 1.55, 0.092), (1.12, 1.6, 0.092), 0.0035, IRON_D, seg=5, kind=None)
for k in range(7):
    a = -2.4 + k * 0.8
    pipe('trait', (1.133 + math.sin(a) * 0.052, 1.55 + math.cos(a) * 0.052, 0.09), (1.133 + math.sin(a) * 0.062, 1.55 + math.cos(a) * 0.062, 0.09), 0.003, IRON_D, seg=4, kind=None)
# le robinet et le tuyau d'arrosage sur son enrouleur
tu, ty = 1.45, 0.62
disc('platine', 0.055, 0.025, (tu, ty, 0.012), IRON_D)
pipe('fut', (tu, ty, 0.02), (tu, ty, 0.14), 0.02, BRASS, seg=10)
pipe('bec', (tu, ty, 0.14), (tu, ty - 0.07, 0.15), 0.018, BRASS, r1=0.015, seg=10)
pipe('tige', (tu, ty, 0.07), (tu, ty + 0.075, 0.07), 0.012, BRASS, seg=8)
box('volant', (0.12, 0.016, 0.016), (tu, ty + 0.082, 0.07), IRON_D, r=0.006, kind='metal')
ru = tu + 0.3
box('planche', (0.42, 0.42, 0.025), (ru, ty, 0.02), 0x8a6240, r=0.012, kind='wood')
for nn in (0.032, 0.2):
    disc('flasque', 0.16, 0.014, (ru, ty, nn), IRON)
disc('tambour', 0.05, 0.19, (ru, ty, 0.11), 0xc4985f, kind='wood')
for k in range(5):
    ring('spire', 0.12 + (k % 2) * 0.004, 0.016, (ru, ty, 0.05 + k * 0.031), 0x6fae4e, axis='n', seg=28, kind=None)
pipe('lance', (ru + 0.17, ty - 0.03, 0.05), (ru + 0.2, ty - 0.2, 0.05), 0.012, 0xd8aa4a, r1=0.016, seg=8)
pipe('pend', (tu, ty - 0.07, 0.15), (tu + 0.02, ty - 0.26, 0.16), 0.015, 0x6fae4e, seg=8, kind=None)
blind(-2.0, 1.6)
bag = Bag()
drape(bag, -2.55, 1, [G_LEAF, G_LIGHT, 0x5aa266])
drape(bag, 2.75, 2, [G_DARK, G_LEAF, 0x3f8a52])
bag.flush('lierre')
print('backwall', export(os.path.join(OUT, 'backwall.glb'), bake=512, bake_ao=0.3, normal=0.5, pattern=0.3), 'faces')

# ---------------------------------------------------------------- la gauche
reset()
WALL = 'left'
heating(-2.85, 2.95, (-2.2, -0.5, 1.2, 2.55), (-1.4, 0.5))
for u in (-1.3, 2.0):
    airbrick(u)
blind(-1.2, 1.5)
# le chapeau de paille au clou : bord, calotte, ruban rouille et son nœud
hu, hy = -1.967, 1.6
pipe('clou', (hu, hy, 0.0), (hu, hy, 0.09), 0.01, BRASS, seg=8)
disc('bord', 0.22, 0.016, (hu, hy - 0.12, 0.07), HONEY, kind='knit')
ell('calotte', (0.11, 0.1, 0.11), W(hu, hy - 0.12, 0.14), HONEY, seg=18, kind='knit')
ring('ruban', 0.108, 0.016, (hu, hy - 0.12, 0.115), RUST, axis='n', seg=28, kind='fabric')
ell('noeud', (0.04, 0.03, 0.02), W(hu + 0.1, hy - 0.1, 0.12), RUST, seg=10, kind='fabric')
# le tablier : bavette, poche, cordons, liens qui pendent
au, ay = -0.933, 1.45
pipe('clou', (au, ay, 0.0), (au, ay, 0.09), 0.01, BRASS, seg=8)
box('jupe', (0.4, 0.5, 0.022), (au, ay - 0.4, 0.08), RUST, r=0.012, kind='fabric')
box('bavette', (0.24, 0.22, 0.022), (au, ay - 0.04, 0.08), RUST, r=0.01, kind='fabric')
box('poche', (0.26, 0.17, 0.014), (au, ay - 0.5, 0.1), CREAM, r=0.008, kind='fabric')
box('couture', (0.4, 0.012, 0.012), (au, ay - 0.17, 0.095), CREAM, r=0.004)
for du in (-0.07, 0.07):
    box('outil', (0.015, 0.06, 0.008), (au + du, ay - 0.41, 0.112), IRON_D, r=0.003, kind='metal')
tube('cordon', [W(au - 0.07, ay + 0.06, 0.075), W(au - 0.04, ay + 0.12, 0.072), W(au, ay + 0.02, 0.06), W(au + 0.04, ay + 0.12, 0.072), W(au + 0.07, ay + 0.06, 0.075)], 0.007, RUST, seg=6, steps=3, kind='fabric')
for s in (-1, 1):
    pipe('lien', (au + s * 0.16, ay - 0.64, 0.09), (au + s * 0.18, ay - 0.84, 0.095), 0.01, RUST, seg=6, kind='fabric')
bag = Bag()
drape(bag, -2.2, 3, [G_DARK, G_LIGHT, G_LEAF])
drape(bag, 0.0, 4, [G_LEAF, G_LIGHT, 0x5aa266])
drape(bag, 1.7, 5, [G_LEAF, G_DARK, 0x3f8a52])
bag.flush('lierre')
print('leftwall', export(os.path.join(OUT, 'leftwall.glb'), bake=512, bake_ao=0.3, normal=0.5, pattern=0.3), 'faces')
