"""L'ours en peluche du coin de devant (repère de Teddy.tsx : assis au pied de l'origine, il regarde vers +z ; le groupe le tourne de 45°
et l'agrandit de 1,2). Caramel, ventre et museau crème, nœud papillon rose, une pièce cousue sur la cuisse, une oreille un peu affaissée."""
from _lib import *

CARAMEL, CARAMEL_D, CREAM_B, EAR, INK, BOW = 0xd9a066, 0xc98f58, 0xf2d4ac, 0xf0b6a0, 0x4a3a5a, 0xf3a6bd
reset()
F = 'fabric'
# le corps assis, le ventre rond, un derrière bombé
ell('corps', (0.3, 0.34, 0.27), (0, 0.34, 0), CARAMEL, seg=28, kind=F)
ell('corps_fesses', (0.28, 0.17, 0.26), (0, 0.17, -0.03), CARAMEL_D, seg=24, kind=F)
ell('corps_ventre', (0.2, 0.23, 0.11), (0, 0.35, 0.2), CREAM_B, seg=24, kind=F)
# la tête un peu penchée en avant
ell('tete', (0.26, 0.23, 0.24), (0, 0.8, 0.04), CARAMEL, seg=28, kind=F)
ell('tete_nuque', (0.22, 0.16, 0.2), (0, 0.66, -0.02), CARAMEL_D, seg=20, kind=F)
# les oreilles : rondes, creuses de rose ; celle de droite (écran) un peu affaissée
for s, drop_ in ((-1, 0.0), (1, 0.05)):
    ell('oreille', (0.1, 0.1, 0.055), (s * 0.2, 0.99 - drop_, 0.0), CARAMEL, rot=(0, s * 0.3, s * 0.25 * (1 + drop_ * 6)), seg=20, kind=F)
    ell('oreille_i', (0.062, 0.062, 0.03), (s * 0.2 + s * 0.012, 0.985 - drop_, 0.04), EAR, rot=(0, s * 0.3, s * 0.25 * (1 + drop_ * 6)), seg=16, kind=F)
# museau, nez, bouche, yeux, joues
ell('museau', (0.115, 0.088, 0.1), (0, 0.725, 0.215), CREAM_B, seg=22, kind=F)
ell('nez', (0.036, 0.026, 0.028), (0, 0.76, 0.31), INK, seg=14)
cyl('bouche', 0.006, 0.05, (0, 0.715, 0.31), INK, seg=8)
for s in (-1, 1):
    ell('oeil', (0.03, 0.037, 0.026), (s * 0.095, 0.825, 0.25), INK, seg=14)
    ell('oeil_l', (0.011, 0.012, 0.01), (s * 0.088, 0.838, 0.272), 0xffffff, seg=8)
    ell('joue', (0.04, 0.026, 0.012), (s * 0.155, 0.745, 0.235), 0xf3a6bd, rot=(0, s * -0.7, 0), seg=12)
    cyl('bouche_c', 0.005, 0.03, (s * 0.018, 0.704, 0.304), INK, rot=(0, 0, s * 0.9), seg=6)
# les bras, noués autour du ventre et posés sur les cuisses
for s in (-1, 1):
    limb('bras', (s * 0.2, 0.56, 0.05), (s * 0.3, 0.3, 0.22), 0.1, CARAMEL, seg=18, kind=F)
    ell('patte_main', (0.09, 0.08, 0.09), (s * 0.31, 0.26, 0.26), CARAMEL, seg=16, kind=F)
    # les jambes : cuisses qui avancent, pieds avec plante crème et petit coussinet
    ell('cuisse', (0.14, 0.12, 0.21), (s * 0.2, 0.12, 0.2), CARAMEL, rot=(0, s * -0.12, 0), seg=20, kind=F)
    ell('pied', (0.105, 0.09, 0.115), (s * 0.22, 0.1, 0.4), CARAMEL, seg=18, kind=F)
    ell('plante', (0.075, 0.07, 0.022), (s * 0.225, 0.115, 0.5), CREAM_B, rot=(0, s * -0.12, 0), seg=16, kind=F)
    ell('coussinet', (0.034, 0.026, 0.014), (s * 0.225, 0.095, 0.516), EAR, seg=10)
    for dx in (-0.032, 0, 0.032):
        ell('orteil', (0.014, 0.014, 0.01), (s * 0.225 + dx, 0.14, 0.518), EAR, seg=8)
# le nœud papillon
for s in (-1, 1):
    ell('noeud', (0.085, 0.052, 0.034), (s * 0.085, 0.53, 0.25), BOW, rot=(0, 0, s * -0.3), seg=18, kind=F)
ell('noeud_c', (0.036, 0.036, 0.034), (0, 0.53, 0.268), 0xe58aa8, seg=14, kind=F)
# une pièce cousue sur la cuisse gauche (côté écran) : lilas, points crème
ell('piece', (0.07, 0.02, 0.06), (-0.2, 0.235, 0.17), 0xcdbcf0, rot=(0, 0.4, 0), seg=16, kind=F)
torus('piece_p', 0.066, 0.005, (-0.2, 0.248, 0.17), 0xfff6e2, rot=(0, 0.4, 0), seg=20, minor=5)
# la queue (pompon derrière)
ell('queue', (0.08, 0.08, 0.07), (0, 0.15, -0.3), CARAMEL_D, seg=14, kind=F)
finish('teddy', 256)
