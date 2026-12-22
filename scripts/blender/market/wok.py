"""Le wok (la partie qui saute) : bol de fonte noire culotté (paroi épaisse, bord roulé, cercle bleui de chauffe sous le fond), longue poignée de bois
à virole d'acier et bout rond, anse d'appoint de l'autre côté, et dedans le dôme de nouilles avec ses boucles, quelques rondelles de ciboule.
Repère du groupe `pan` du TSX (le fond du wok à y = 0). Les ingrédients qui volent, la flamme, la vapeur et les étincelles restent en TSX."""
import math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
IRON, IRON_L, BLUE, WOOD_D, STEEL, NOODLE, NOODLE_D, SCAL, PORK = 0x2c2838, 0x4b5568, 0x3a4a78, 0x4e3128, 0xa5b0c2, 0xf2d88a, 0xd8b860, 0x6fcf6a, 0xe9a890
reset()
OUT_P = [(0.0001, 0.0), (0.06, 0.004), (0.13, 0.03), (0.2, 0.085), (0.255, 0.16), (0.285, 0.24), (0.295, 0.272)]
t = 0.009
prof = OUT_P + [(0.3, 0.282), (0.292, 0.29), (0.284, 0.282)] + [(r - t, y + t * 0.6) for r, y in reversed(OUT_P[1:-1])] + [(0.0001, t)]
lathe('wok', prof, (0, 0, 0), IRON, seg=40, kind='metal')
band('bleui', 0.1, 0.006, 0.02, BLUE, seg=28, minor=6)
band('bleui2', 0.165, 0.006, 0.054, IRON_L, seg=32, minor=6)
# la poignée de bois vers la gauche (-x), sa virole et sa tige de fer, le bout rond
A = Vector((-0.27, 0.27, 0))
d = Vector((-math.cos(0.12), math.sin(0.12), 0))
link('tige', tuple(A), tuple(A + d * 0.16), 0.011, IRON, seg=8)
link('virole', tuple(A + d * 0.13), tuple(A + d * 0.2), 0.024, STEEL, seg=12)
link('poignee', tuple(A + d * 0.19), tuple(A + d * 0.66), 0.021, WOOD_D, r1=0.025, seg=12)
ball('poignee-bout', 0.028, tuple(A + d * 0.665), WOOD_D, seg=12)
for k in (0.3, 0.45):
    m = mark()
    torus('bague', 0.023, 0.005, (0, 0, 0), IRON, seg=14, minor=5)
    group(m, tuple(A + d * (k + 0.06)), Rz(math.pi / 2 - 0.12))
# l'anse d'appoint à droite
m = mark()
torus('anse', 0.04, 0.01, (0, 0, 0), IRON, seg=16, minor=6)
group(m, (0.32, 0.262, 0), Rx(math.pi / 2) @ Ry(0))
# les nouilles : un dôme, des boucles, un peu de ciboule et deux lardons collés
ell('nouilles', (0.19, 0.07, 0.19), (0, 0.1, 0), NOODLE, seg=24)
for i in range(11):
    a = i * 2.4
    r = 0.03 + (i % 4) * 0.035
    y = 0.1 + 0.07 * math.sqrt(max(0, 1 - (r / 0.19) ** 2))
    m = mark()
    torus('boucle', 0.03 + (i % 3) * 0.01, 0.008, (0, 0, 0), NOODLE if i % 3 else NOODLE_D, seg=16, minor=6)
    group(m, (math.cos(a) * r, y - 0.004, math.sin(a) * r), Ry(-a) @ Rx(math.pi / 2 - 0.3 * r / 0.12))
for i in range(6):
    a = i * 1.7 + 0.4
    r = 0.05 + (i % 3) * 0.04
    y = 0.1 + 0.07 * math.sqrt(max(0, 1 - (r / 0.19) ** 2))
    torus('ciboule', 0.01, 0.0045, (math.cos(a) * r, y + 0.006, math.sin(a) * r), SCAL, seg=10, minor=5)
for a, r in ((2.0, 0.09), (4.4, 0.12)):
    y = 0.1 + 0.07 * math.sqrt(max(0, 1 - (r / 0.19) ** 2))
    rbox('lardon', (0.035, 0.016, 0.022), (math.cos(a) * r, y + 0.006, math.sin(a) * r), PORK, r=0.006, rot=(0, a, 0))
print('wok', export(os.path.join(OUT, 'wok.glb'), bake=BAKE), 'faces')
