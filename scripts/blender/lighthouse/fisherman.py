"""Le pêcheur de la barque du large, en deux modèles. `fisher` : le buste d'une seule peau (il se penche à chaque coup de rame) : le
ciré jaune large d'épaules, ses coutures et sa ceinture, le col relevé, la nuque, une barbe grise, le suroît à long bord de nuque et sa
jugulaire. Il tourne le dos à la proue (il regarde vers -x). Repère : le bassin à l'origine (le groupe `torso` de Rowboat.tsx). Les bras
qui bougent restent dans le TSX. `crew` : ses jambes en ciré et ses bottes, dans le fond de la barque (repère de la coque)."""
from _lib import *
SLICK, SLICK_D, SKIN, HAT, HAT_D, STRAP, BEARD = 0xf2c14e, 0xd9a232, 0xe8b898, 0xe8b43c, 0xc88e22, 0x4a3a30, 0xcfcac2
reset()
ell('torse', (0.12, 0.2, 0.17), (0, 0.17, 0), SLICK, seg=20, kind='leather')
ell('poitrine', (0.11, 0.1, 0.2), (0, 0.3, 0), SLICK, seg=20, kind='leather')
ell('ceinture', (0.128, 0.04, 0.168), (0, 0.05, 0), SLICK_D, seg=18, kind='leather')
ell('sac', (0.045, 0.09, 0.1), (0.11, 0.2, 0), SLICK_D, seg=14, kind='leather')
for s in (-1, 1):
    ell('epaule', (0.075, 0.075, 0.075), (0, 0.31, s * 0.15), SLICK, seg=14, kind='leather')
ell('col', (0.09, 0.05, 0.105), (0, 0.4, 0), SLICK_D, seg=16, kind='leather')
ell('tete', (0.068, 0.068, 0.066), (-0.01, 0.46, 0), SKIN, seg=16)
ell('barbe', (0.05, 0.05, 0.06), (-0.06, 0.43, 0), BEARD, seg=12, kind='knit')
ell('nez', (0.02, 0.018, 0.016), (-0.078, 0.465, 0), 0xd89c80, seg=8)
for s in (-1, 1):
    ell('oreille', (0.016, 0.022, 0.012), (0.0, 0.46, s * 0.066), SKIN, seg=8)
ell('calotte', (0.085, 0.06, 0.09), (-0.02, 0.505, 0), HAT, seg=16, kind='leather')
ell('bord_nuque', (0.12, 0.022, 0.125), (0.04, 0.46, 0), HAT_D, rot=(0, 0, -0.35), seg=18, kind='leather')
ell('visiere', (0.045, 0.014, 0.1), (-0.1, 0.475, 0), HAT_D, rot=(0, 0, 0.25), seg=12, kind='leather')
ell('jugulaire', (0.012, 0.022, 0.075), (-0.03, 0.425, 0), STRAP, seg=8, kind='leather')
save('fisher', blend=0.014, bake=256, normal=0.4, pattern=0.25, bake_ao=0.4)

reset()
for z in (-0.075, 0.075):
    tube('cuisse', [(0.02, 0.26, z), (-0.14, 0.27, z), (-0.29, 0.25, z)], 0.055, SLICK, seg=10, kind='leather')
    tube('jambe', [(-0.29, 0.25, z), (-0.3, 0.14, z), (-0.31, 0.09, z)], 0.05, SLICK, seg=10, kind='leather')
    ell('genou', (0.06, 0.058, 0.058), (-0.29, 0.25, z), SLICK_D, seg=12, kind='leather')
    ell('botte', (0.1, 0.05, 0.06), (-0.34, 0.07, z), 0x2e3a4a, seg=12, kind='leather')
    cyl('tige', 0.055, 0.1, (-0.31, 0.12, z), 0x2e3a4a, seg=12, bevel=0.015, kind='leather')
save('crew', bake=128, normal=0.4, pattern=0.25, bake_ao=0.4)
