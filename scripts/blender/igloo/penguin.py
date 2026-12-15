"""Les deux manchots rondins (rose bonbon et bleu glacier) : un corps en œuf, le ventre crème bombé, une grosse tête sans cou, le masque crème qui
couvre tout le devant du visage MAIS une calotte de la couleur du pelage au sommet du crâne (sinon, vu d'en haut, un manchot chauve), yeux
noirs brillants et bec orange posés sur le masque, joues roses, petite queue, une houppette de trois plumes. Les ailerons (qui battent)
et les pieds palmés restent en TSX. Pied au sol (y = 0), face avant +z, hauteur 0,6. Écrit penguin_pink.glb et penguin_blue.glb."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
CREAM, BEAK, CHEEK, INK = 0xfff3e4, 0xf7a23a, 0xff80a8, 0x1c2024


def shade(c, k):
    r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
    return (int(r * k) << 16) | (int(g * k) << 8) | int(b * k)


def penguin(coat, name):
    reset()
    dk = shade(coat, 0.9)
    # le corps : un œuf (le dos un peu plus sombre), le ventre crème qui dépasse devant et s'amincit vers le bas
    ell('corps', (0.185, 0.245, 0.17), (0, 0.245, 0), coat, seg=36)
    ell('dos', (0.178, 0.24, 0.12), (0, 0.25, -0.05), dk, seg=28)
    ell('ventre', (0.145, 0.2, 0.125), (0, 0.215, 0.062), CREAM, seg=32)
    ell('cou', (0.16, 0.1, 0.15), (0, 0.37, 0.0), coat, seg=28)
    # la tête, fondue dans le corps, et le masque crème qui monte jusqu'à y = 0,55 (la tête va à 0,595 : une calotte de pelage)
    ell('tete', (0.15, 0.135, 0.14), (0, 0.46, 0.012), coat, seg=36)
    ell('masque', (0.13, 0.1, 0.12), (0, 0.452, 0.06), CREAM, seg=36)
    # la calotte : une houppette de trois plumes courtes, un peu plus sombres
    for dx, ry in ((-0.02, -0.5), (0.0, 0.0), (0.02, 0.5)):
        ell('plume', (0.012, 0.035, 0.008), (dx, 0.6, 0.0), dk, rot=(0.15, 0, ry * 0.5), seg=10)
    # les joues roses, sous les yeux
    for s in (-1, 1):
        ell('joue', (0.032, 0.024, 0.012), (s * 0.095, 0.428, 0.138), CHEEK, rot=(0, s * -0.4, 0), seg=14)
    # les yeux : une bille noire vernie, deux reflets (grand en haut à droite, petit en bas à gauche)
    for s in (-1, 1):
        ell('oeil', (0.03, 0.037, 0.016), (s * 0.055, 0.482, 0.163), INK, rot=(0, s * -0.25, 0), seg=18)
        ell('reflet', (0.0105, 0.0105, 0.006), (s * 0.055 + 0.008, 0.496, 0.176), 0xffffff, seg=8)
        ell('reflet2', (0.0052, 0.0052, 0.004), (s * 0.055 - 0.01, 0.47, 0.177), 0xffffff, seg=6)
        # un sourcil de plume : un trait de pelage au-dessus de l'œil, qui donne l'expression
        ell('sourcil', (0.026, 0.006, 0.01), (s * 0.058, 0.53, 0.14), dk, rot=(0, 0, s * -0.25), seg=10)
    # le bec : le haut, et le bas qui dépasse à peine
    ell('bec', (0.037, 0.026, 0.046), (0, 0.433, 0.185), BEAK, seg=18)
    ell('bec_b', (0.028, 0.013, 0.036), (0, 0.414, 0.183), 0xe8902a, seg=14)
    # la petite queue
    ell('queue', (0.05, 0.035, 0.065), (0, 0.075, -0.15), dk, rot=(0.5, 0, 0), seg=14)
    n = export(os.path.join(OUT, name), bake=BAKE, bake_ao=0.35, normal=0.0, pattern=0.0)
    print(name, n)


penguin(0xf29ac0, 'penguin_pink.glb')
penguin(0x6fa8e6, 'penguin_blue.glb')
