"""La caisse à pommes de la citronnade (repère de Lemonade.tsx : pied de la caisse à l'origine, dessus de la nappe à TOP = 0,4).
Caisse à claire-voie (lattes, montants, poignées découpées, pointes), nappe à carreaux qui retombe avec ses plis, planchette, demi-citron
et couteau, rondelles dans le pichet, brin de menthe, paille rayée, un citron entier et un torchon au pied de la caisse.
Le verre, la citronnade, les glaçons et les bulles restent dans le TSX."""
from _lib import *
reset()
TOP = 0.4
PX, PZ, PR, FILL = -0.06, 0.0, 0.1, 0.2
LEMON, FLESH, CHECK, CLOTHC = 0xf2d23a, 0xfaf0a8, 0xd88a64, 0xf2e2c4

# la caisse : trois lattes devant et derrière, deux montants pleins sur les côtés (bois plus sombre), poignée découpée
for y in (0.06, 0.18, 0.3):
    for z in (0.21, -0.21):
        rbox('latte', (0.62, 0.085, 0.028), (0, y, z), PLANK if y != 0.18 else 0xd6b07c, r=0.012, kind='wood')
        for x in (-0.27, 0.27):
            ell('pointe', (0.008, 0.008, 0.004), (x, y, z + (0.015 if z > 0 else -0.015)), IRON, seg=8)
for x in (-0.3, 0.3):
    rbox('montant', (0.03, 0.37, 0.44), (x, 0.185, 0), PLANK_D, r=0.014, kind='wood')
    # la poignée découpée : un creux sombre ovale, son bord usé plus clair
    rbox('poignee', (0.012, 0.045, 0.14), (x + (0.012 if x > 0 else -0.012), 0.29, 0), WALNUT, r=0.02)
    rbox('poignee_bord', (0.008, 0.062, 0.16), (x + (0.009 if x > 0 else -0.009), 0.29, 0), 0xcfa676, r=0.025)
rbox('dessus', (0.64, 0.028, 0.46), (0, 0.372, 0), PLANK, r=0.012, kind='wood')
# un tampon de pomme sur la latte du milieu, devant : pomme rouge et feuille
cyl('tampon', 0.03, 0.004, (0.12, 0.18, 0.226), 0xc9643f, rot=(PI2, 0, 0), seg=16)
ell('tampon_f', (0.012, 0.02, 0.003), (0.14, 0.215, 0.226), GREEN_D, rot=(0, 0, -0.6), seg=8)

# la nappe : un plateau souple, qui retombe devant et sur la droite, à carreaux tissés
rbox('nappe', (0.52, 0.014, 0.44), (0.02, 0.392, 0), CLOTHC, r=0.006, kind='fabric')
for x in (-0.18, -0.06, 0.06, 0.18):
    rbox('carreau_x', (0.05, 0.004, 0.44), (0.02 + x, 0.4005, 0), CHECK, r=0.002, kind='fabric')
for z in (-0.15, -0.03, 0.09):
    rbox('carreau_z', (0.52, 0.004, 0.05), (0.02, 0.4012, z), CHECK, r=0.002, kind='fabric')
# le pan qui retombe devant, avec deux plis
ribbon('pan', lambda u, v: (0.02 - 0.26 + 0.52 * u, 0.395 - 0.13 * v, 0.222 + 0.02 * v + 0.012 * math.sin(u * 18) * v), 30, 6, 0.012, CLOTHC, kind='fabric')
for x in (-0.18, -0.06, 0.06, 0.18):
    ribbon('pan_carreau', lambda u, v, x=x: (0.02 + x - 0.025 + 0.05 * u, 0.395 - 0.13 * v, 0.232 + 0.02 * v + 0.012 * math.sin((x + 0.235 + 0.05 * u) / 0.52 * 18) * v), 4, 6, 0.004, CHECK, kind='fabric')
for k in range(9):
    ell('gland', (0.012, 0.016, 0.012), (-0.22 + k * 0.055, 0.258, 0.246 + 0.012 * math.sin((k * 0.055 + 0.02) / 0.52 * 18)), CHECK, seg=8, kind='knit')

# le dessous du pichet : son assise sur la nappe (la citronnade et le verre sont dans le TSX) ; les rondelles collées à la paroi
def slice_(name, p, rot, s=1.0):
    cyl(name + '_ecorce', 0.038 * s, 0.012 * s, p, LEMON, rot=rot, seg=20)
    g = Grp(p)
    # la chair, un peu en retrait : les quartiers en relief
    for side in (-1, 1):
        M = Euler(rot, 'XYZ').to_matrix()
        off = M @ Vector((0, side * 0.0065 * s, 0))
        cyl(name + '_chair', 0.031 * s, 0.002, tuple(Vector(p) + off), FLESH, rot=rot, seg=20)
slice_('rondelle', (PX + 0.055, TOP + 0.12, PZ + 0.06), e3(1.3, 0.7, 0))
slice_('rondelle', (PX - 0.06, TOP + 0.08, PZ + 0.05), e3(1.2, -0.6, 0), 0.9)
slice_('rondelle', (PX + 0.01, TOP + FILL + 0.024, PZ + 0.03), e3(0.15, 0, 0.1))
# la menthe qui dépasse du pichet
tube('menthe_tige', [(PX - 0.03, TOP + FILL - 0.02, PZ - 0.03), (PX - 0.045, TOP + FILL + 0.06, PZ - 0.035), (PX - 0.06, TOP + FILL + 0.13, PZ - 0.03)], 0.005, 0x6f8c45, seg=6)
for i in range(5):
    a = i * 2.2
    leaf('menthe', (PX - 0.04 - 0.004 * i, TOP + FILL + 0.03 + i * 0.022, PZ - 0.032), (0.9 + 0.2 * (i % 2), 0, a), 0.036, 0.06, 0x5f9a4a, vein=0x8fc070)
# le verre entamé : sa paille rayée
for k in range(6):
    t0, t1 = k / 6, (k + 1) / 6
    a = Vector((0.15, TOP + 0.02, -0.11)); b = Vector((0.2, TOP + 0.21, -0.11))
    rod('paille', tuple(a + (b - a) * t0), tuple(a + (b - a) * t1), 0.0075, TERRA if k % 2 else LINEN, seg=8)
# la rondelle à cheval sur le bord du verre plein
slice_('rondelle_verre', (0.17 + 0.048, TOP + 0.1, 0.1), (0, 0, PI2), 0.85)

# la planchette, le demi-citron coupé vers le haut, le couteau, des pépins
g = Grp((-0.16, TOP + 0.01, 0.13), ry=0.3)
rbox('planche', (0.18, 0.02, 0.13), g.p((0, 0, 0)), CHEST_L, r=0.008, rot=g.r(), kind='wood')
rbox('planche_manche', (0.05, 0.02, 0.04), g.p((-0.11, 0, 0)), CHEST_L, r=0.012, rot=g.r(), kind='wood')
ell('trou', (0.008, 0.012, 0.008), g.p((-0.125, 0.0, 0)), WALNUT, seg=8)
lathe('demi_citron', [(0.0001, 0.0), (0.02, 0.004), (0.036, 0.016), (0.044, 0.034), (0.044, 0.046), (0.0001, 0.046)], (-0.17, TOP + 0.02, 0.14), LEMON, seg=24)
ell('bout', (0.01, 0.008, 0.01), (-0.17, TOP + 0.022, 0.14), 0xd8b830, seg=8)
cyl('chair', 0.039, 0.004, (-0.17, TOP + 0.067, 0.14), FLESH, seg=24)
for i in range(4):
    rbox('quartier', (0.07, 0.003, 0.004), (-0.17, TOP + 0.0705, 0.14), 0xf0e080, r=0.001, rot=(0, i * PI / 4, 0), seg=1)
cyl('coeur', 0.006, 0.004, (-0.17, TOP + 0.071, 0.14), 0xfffad0, seg=10)
g = Grp((-0.12, TOP + 0.024, 0.07), ry=-0.5)
rbox('lame', (0.1, 0.005, 0.022), g.p((0.04, 0, 0)), CHROME, r=0.002, rot=g.r(), kind='metal')
rbox('manche', (0.07, 0.016, 0.02), g.p((-0.04, 0.003, 0)), WALNUT, r=0.007, rot=g.r(), kind='wood')
for x in (-0.055, -0.025):
    ell('rivet', (0.004, 0.002, 0.004), g.p((x, 0.012, 0)), BRASS, seg=6)
for (x, z) in ((-0.1, 0.17), (-0.11, 0.16)):
    ell('pepin', (0.006, 0.003, 0.004), (x, TOP + 0.022, z), 0xf4ead0, seg=6)

# au pied de la caisse : un citron entier qui a roulé, et un torchon plié
lathe('citron', [(0.0001, -0.05), (0.012, -0.046), (0.03, -0.03), (0.036, 0.0), (0.03, 0.03), (0.012, 0.046), (0.0001, 0.05)], (0.38, 0.036, 0.16), LEMON, rot=(0, 0.6, PI2), seg=18)
ell('citron_feuille', (0.03, 0.004, 0.014), (0.36, 0.07, 0.15), GREEN, rot=(0.2, 0.4, 0.3), seg=10)
rbox('torchon', (0.2, 0.024, 0.14), (-0.42, 0.012, 0.12), LINEN, r=0.01, rot=(0, 0.4, 0), kind='fabric')
for k in (-1, 1):
    rbox('torchon_bande', (0.205, 0.026, 0.018), (-0.42 + k * 0.02, 0.012, 0.12 + k * 0.045), TERRA, r=0.008, rot=(0, 0.4, 0), kind='fabric')
finish('lemonade', 256)
