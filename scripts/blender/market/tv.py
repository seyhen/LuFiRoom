"""Le vieux poste de télévision (la partie qui rebondit au clic) : coffre de bois sombre aux angles très ronds, cadre d'écran biseauté, deux boutons
crantés, sélecteur de chaînes, grille de haut-parleur, plaque de laiton, pieds en boule, oreilles de lapin sur leur socle, un napperon crème posé
dessus avec un petit chat de céramique. Repère du groupe `radio` du TSX (le dessous du poste à y = 0, l'écran vers +z) ; l'écran peint reste en TSX
(plan à z = 0,302, centré en x = −0,07, y = 0,3)."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
WOOD_D, WOOD, IRON, STEEL, BRASS, CREAM, RED, GLASS = 0x4e3128, 0x8a5636, 0x2c2838, 0xa5b0c2, 0xf2b93a, 0xf0e6d0, 0xd6334f, 0x262a30
reset()
rbox('coffre', (0.78, 0.6, 0.56), (0, 0.3, 0), WOOD_D, r=0.08, kind='wood')
# le cadre biseauté de l'écran (un anneau de quatre côtés, l'écran peint au milieu)
for y, h in ((0.3 + 0.2, 0.06), (0.3 - 0.2, 0.06)):
    rbox('cadre-h', (0.56, h, 0.05), (-0.07, y, 0.275), IRON, r=0.02)
for x in (-0.07 - 0.255, -0.07 + 0.255):
    rbox('cadre-v', (0.06, 0.46, 0.05), (x, 0.3, 0.275), IRON, r=0.02)
rbox('ecran-fond', (0.48, 0.37, 0.02), (-0.07, 0.3, 0.282), GLASS, r=0.01)
# le panneau de droite : deux boutons crantés, sélecteur, grille, plaque
rbox('panneau', (0.15, 0.5, 0.02), (0.27, 0.3, 0.282), WOOD, r=0.008, kind='wood')
for y in (0.42, 0.33):
    cyl('bouton', 0.032, 0.035, (0.27, y, 0.3), STEEL, rot=(math.pi / 2, 0, 0), seg=16, bevel=0.008, kind='metal')
    rbox('bouton-repere', (0.008, 0.03, 0.008), (0.27, y + 0.01, 0.32), IRON, r=0.003, seg=1)
for i in range(6):
    rbox('grille', (0.11, 0.012, 0.012), (0.27, 0.15 + i * 0.022, 0.296), IRON, r=0.004, seg=2)
rbox('plaque', (0.08, 0.02, 0.006), (0.27, 0.53, 0.294), BRASS, r=0.003, seg=1)
for x in (-0.3, 0.3):
    for z in (-0.2, 0.2):
        ell('pied', (0.035, 0.022, 0.035), (x, -0.005, z), IRON, seg=10)
# les oreilles de lapin
ell('antenne-socle', (0.07, 0.03, 0.06), (0, 0.62, 0), IRON, seg=16)
for s, l in ((-1, 0.5), (1, 0.46)):
    a = Vector((0, 0.62, 0))
    d = Vector((s * math.sin(0.5), math.cos(0.5), 0.02 if s > 0 else 0))
    link('antenne', tuple(a), tuple(a + d * l), 0.009, STEEL, r1=0.006, seg=6)
    ball('antenne-bout', 0.016, tuple(a + d * l), STEEL, seg=8)
# le napperon et le petit chat de céramique sur le dessus
cyl('napperon', 0.13, 0.006, (0.22, 0.603, 0.06), CREAM, seg=20, kind='fabric')
for i in range(10):
    a = i / 10 * math.tau
    ell('feston', (0.025, 0.006, 0.025), (0.22 + math.cos(a) * 0.13, 0.603, 0.06 + math.sin(a) * 0.13), CREAM, seg=8)
ell('chat-corps', (0.04, 0.05, 0.035), (0.22, 0.655, 0.06), CREAM, seg=14)
ell('chat-tete', (0.035, 0.03, 0.032), (0.22, 0.72, 0.065), CREAM, seg=14)
for s in (-1, 1):
    cone('chat-oreille', 0.012, 0.025, (0.22 + s * 0.02, 0.75, 0.065), CREAM, seg=8)
    ell('chat-oeil', (0.005, 0.007, 0.004), (0.22 + s * 0.012, 0.722, 0.095), IRON, seg=6)
torus('chat-collier', 0.026, 0.005, (0.22, 0.692, 0.065), RED, seg=14, minor=5)
print('tv', export(os.path.join(OUT, 'tv.glb'), bake=BAKE), 'faces')
