"""Le pouf de grosse maille : un coussin rond bien gonflé, dix-huit côtes de laine torsadées qui se rejoignent au centre sous un bouton de feutre, une ganse
canneberge à la taille et une étiquette cousue. Pied à l'origine, rayon 0,37, hauteur 0,36."""
from _lib import *
reset()
N = 18
ell('ame', (0.32, 0.16, 0.32), (0, 0.17, 0), 0xd9bfa0, seg=24)
for i in range(N):
    a0 = i / N * TAU
    pts, rad = [], []
    for k in range(13):                                              # une côte : du bas au centre du dessus, un peu en hélice
        t = -1.15 + k / 12 * 2.6
        r = 0.325 * max(0.12, math.cos(t)) ** 0.62
        a = a0 + 0.35 * (k / 12)
        pts.append((math.cos(a) * r, 0.178 + 0.155 * math.sin(t), math.sin(a) * r))
        rad.append(0.014 + 0.047 * max(0.0, math.cos(t)) ** 0.75)
    tube('cote', pts, rad, 0xf6e8d4 if i % 2 else 0xe9cfae, seg=8, kind='knit')
torus('ganse', 0.374, 0.021, (0, 0.165, 0), 0xc9475f, seg=40, minor=7, kind='fabric')
ell('bouton', (0.062, 0.03, 0.062), (0, 0.338, 0), 0xc9475f, seg=14, kind='fabric')
ell('bouton_c', (0.022, 0.012, 0.022), (0, 0.366, 0), 0xf6dcc4, seg=8)
turn(rbox('etiquette', (0.09, 0.055, 0.014), (0.372, 0.128, 0.0), 0x3f9474, r=0.005, seg=1, kind='fabric'), eul(0, PI2, 0))
save('pouf', bake=256, normal=0.6, pattern=0.35)
