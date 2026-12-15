"""Les coussins de sol du tapis (repère de Props.tsx `Lounge` : l'origine est celle du tapis ; le gros coussin capitonné à (-0,8, 1,15),
le pouf vert à (1, -0,45) avec son coussin moutarde jeté dessus). Capitons et passepoil, glands aux coins, pouf à couture et bouton."""
from _lib import *
reset()

# le gros coussin terracotta capitonné : un carré mou aux coins ronds, cinq capitons, un passepoil plus sombre à mi-flanc, quatre glands
g = Grp((-0.8, 0.0, 1.15), ry=0.12, rz=0.02)
rbox('coussin', (0.84, 0.27, 0.8), g.p((0, 0.165, 0)), TERRA, r=0.12, seg=7, rot=g.r(), kind='fabric')
rbox('passepoil', (0.865, 0.03, 0.825), g.p((0, 0.15, 0)), TERRA_D, r=0.014, seg=3, rot=g.r(), kind='fabric')
for x, z in ((0, 0), (0.2, 0.19), (-0.2, 0.19), (0.2, -0.19), (-0.2, -0.19)):
    ell('capiton', (0.05, 0.016, 0.05), g.p((x, 0.292, z)), TERRA_D, rot=g.r(), seg=14)
    torus('capiton_pli', 0.07, 0.011, g.p((x, 0.288, z)), 0xc66a44, rot=g.r(), seg=18, minor=6)
    ell('bouton', (0.022, 0.014, 0.022), g.p((x, 0.305, z)), BLANKET, rot=g.r(), seg=10)
for sx, sz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
    c = g.p((sx * 0.42, 0.13, sz * 0.4))
    ell('gland_tete', (0.024, 0.024, 0.024), (c[0], c[1] + 0.02, c[2]), MUSTARD, seg=10)
    cyl('gland', 0.016, 0.075, (c[0] + sx * 0.014, c[1] - 0.035, c[2] + sz * 0.014), MUSTARD, r_top=0.026, seg=8, kind='knit')
    cyl('gland_fil', 0.004, 0.03, (c[0] + sx * 0.012, c[1] - 0.085, c[2] + sz * 0.012), MUSTARD_D, seg=6)

# le pouf vert : tambour tassé, passepoil moutarde, bouton et couture du dessus
P = (1.0, 0.0, -0.45)
lathe('pouf', [(0.001, 0.0), (0.30, 0.0), (0.352, 0.035), (0.372, 0.115), (0.352, 0.2), (0.285, 0.248), (0.12, 0.258), (0.0, 0.245)], P, GREEN, seg=44, kind='fabric')
torus('pouf_passepoil', 0.366, 0.014, (P[0], P[1] + 0.118, P[2]), MUSTARD, seg=44, minor=8, kind='knit')
torus('pouf_couture', 0.2, 0.008, (P[0], P[1] + 0.256, P[2]), GREEN_D, seg=34, minor=6)
ell('pouf_bouton', (0.03, 0.02, 0.03), (P[0], P[1] + 0.262, P[2]), GREEN_D, seg=12)
for k in range(8):
    a = k * PI / 4
    rbox('pouf_pli', (0.012, 0.006, 0.17), (P[0] + 0.2 * math.cos(a), P[1] + 0.253, P[2] + 0.2 * math.sin(a)), GREEN_D, r=0.003, seg=2, rot=(0, -a + PI2, -0.1), kind='fabric')

# le coussin moutarde jeté dessus : bombé, pincé au milieu, quatre oreilles
g = Grp((P[0] + 0.05, 0.305, P[2] + 0.02), ry=0.5, rx=0.2, rz=0.15)
rbox('oreiller', (0.31, 0.1, 0.25), g.p((0, 0, 0)), MUSTARD, r=0.045, seg=6, rot=g.r(), kind='fabric')
ell('oreiller_bouton', (0.018, 0.01, 0.018), g.p((0, 0.05, 0)), MUSTARD_D, rot=g.r(), seg=10)
torus('oreiller_pli', 0.05, 0.01, g.p((0, 0.044, 0)), 0xe0b050, rot=g.r(), seg=16, minor=6)
finish('cushions', 256)
