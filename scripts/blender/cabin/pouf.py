"""Le pouf de grosse maille : corps rond aplati, deux ceintures (canneberge, crème), bourrelet de dessus, pompon, une petite poignée de côté. Pied à l'origine."""
from _lib import *
reset()
RIB = 0xdcc6a8
ell('corps', (0.35, 0.18, 0.35), (0, 0.18, 0), CREAM, seg=32, kind='knit')
torus('ceinture', 0.333, 0.034, (0, 0.13, 0), 0xd25c72, seg=36, minor=8, kind='knit')
torus('liseré', 0.343, 0.014, (0, 0.205, 0), WOOL, seg=36, minor=6, kind='knit')
torus('liseré2', 0.277, 0.014, (0, 0.07, 0), WOOL, seg=36, minor=6, kind='knit')
torus('bourrelet', 0.14, 0.05, (0, 0.335, 0), 0xe9d6bc, seg=28, minor=10, kind='knit')
ell('pompon', (0.058, 0.052, 0.058), (0, 0.365, 0), WOOL, seg=16, kind='knit')
torus('poignée', 0.055, 0.016, (0.352, 0.2, 0), 0xb8475d, rot=(0, 0, PI2), seg=16, minor=6)
save('pouf', bake=128, normal=0.6, pattern=0.5)
