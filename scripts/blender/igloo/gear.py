"""L'équipement le long de la paroi, dans le repère de la scène de l'igloo (avant IGLOO_SCALE, l'origine au centre du sol) : un seul modèle
(une texture, un tracé) pour cinq objets posés aux mêmes endroits que dans l'ancien TSX (`polar` et `along` d'IglooShell.tsx) :
- le sac d'expédition debout contre la paroi (a = 276) : toile kaki, rabat, poches, sangles et boucles, gourde, mousqueton, piolet sanglé,
  tapis de sol roulé dessus, de la terre sur le fond ;
- la paire de raquettes appuyée (a = 292) : cadre de frêne en goutte, laçage de babiche, fixation de cuir, queue liée ;
- la patère (a = 178, y = 1,15) : deux chevilles, le bonnet bleu à pompon et revers côtelé, la corde orange lovée ;
- le bidon d'eau bleu et le tapis roulé (a = 236, r = 1,5) ;
- le piolet appuyé à la banquette (a = 206, r = 1,62).
Face avant de chaque objet vers le centre de l'igloo."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '512'))
CANVAS_D, DIRT, THERMOS, PAD, JUG, HAT, CREAM, RED = 0x5a6643, 0x6b5a40, 0x3f7a5a, 0x3f8a8a, 0x2f5f9a, 0x3f6e8a, 0xe9e2d2, 0xb83a32
LEATHER = 0x9a6038
reset()


def frame(pos, ry, R0=None):
    """Un repère local : `pos`, une rotation y, et une rotation intérieure (inclinaison)."""
    P = Vector(pos)
    R = eul(0, ry, 0) @ (R0 if R0 is not None else eul())
    def put(o, loc, R2=None):
        return place(o, tuple(P + R @ Vector(loc)), R @ (R2 if R2 is not None else eul()))
    def pt(loc):
        return tuple(P + R @ Vector(loc))
    return put, pt


def polar(a, r, y=0.0):
    return (math.cos(math.radians(a)) * r, y, math.sin(math.radians(a)) * r)


def along(a):
    return -(math.radians(a) + math.pi / 2)


# ---- le sac d'expédition
put, pt = frame(polar(276, 2.55), along(276), eul(-0.12, 0, 0))
put(rbox('corps', (0.4, 0.5, 0.25), (0, 0, 0), CANVAS, r=0.1, seg=5, kind='fabric'), (0, 0.3, 0))
put(ell('ventre', (0.215, 0.27, 0.13), (0, 0, 0), CANVAS, seg=28, kind='fabric'), (0, 0.3, 0.02))
put(rbox('fond', (0.38, 0.08, 0.24), (0, 0, 0), DIRT, r=0.04, seg=4, kind='leather'), (0, 0.045, 0))
put(rbox('rabat', (0.43, 0.14, 0.3), (0, 0, 0), CANVAS_D, r=0.06, seg=5, kind='fabric'), (0, 0.55, 0.015))
put(rbox('poche', (0.27, 0.16, 0.07), (0, 0, 0), CANVAS, r=0.035, seg=4, kind='fabric'), (0, 0.21, 0.145))
put(rbox('poche_rabat', (0.28, 0.045, 0.075), (0, 0, 0), CANVAS_D, r=0.02, seg=3, kind='fabric'), (0, 0.29, 0.15))
for s in (-1, 1):
    put(rbox('poche_cote', (0.08, 0.18, 0.16), (0, 0, 0), CANVAS, r=0.035, seg=4, kind='fabric'), (s * 0.225, 0.22, 0.01))
    # les sangles du rabat, jusqu'aux boucles de laiton
    put(rbox('sangle', (0.035, 0.19, 0.016), (0, 0, 0), LEATHER_D, r=0.006, seg=2, kind='leather'), (s * 0.1, 0.5, 0.165))
    put(rbox('sangle', (0.035, 0.12, 0.016), (0, 0, 0), LEATHER_D, r=0.006, seg=2, kind='leather'), (s * 0.1, 0.37, 0.148))
    put(rbox('boucle', (0.05, 0.036, 0.022), (0, 0, 0), BRASS, r=0.008, seg=2, kind='metal'), (s * 0.1, 0.42, 0.162))
# la gourde verte dans la poche de côté, son bouchon ; le mousqueton à la bretelle
put(cyl('gourde', 0.048, 0.2, (0, 0, 0), THERMOS, seg=18, bevel=0.012, kind='metal'), (0.245, 0.34, 0.03))
put(cyl('bouchon', 0.03, 0.04, (0, 0, 0), STEEL_D, seg=12, bevel=0.006), (0.245, 0.455, 0.03))
put(torus('mousqueton', 0.03, 0.0065, (0, 0, 0), BRASS, seg=16, minor=6, kind='metal'), (-0.25, 0.45, 0.05), eul(0, 0, math.pi / 2))
# le piolet sanglé sur le devant : le manche, la tête (pic d'un côté, herminette de l'autre)
put(cyl('manche', 0.016, 0.6, (0, 0, 0), WOOD, seg=10, kind='wood_v'), (-0.08, 0.37, 0.2), eul(0, 0, 0.15))
put(rbox('tete', (0.07, 0.045, 0.04), (0, 0, 0), STEEL, r=0.014, seg=3, kind='metal'), (-0.125, 0.665, 0.2), eul(0, 0, 0.15))
put(rbox('pic', (0.12, 0.028, 0.026), (0, 0, 0), STEEL, r=0.012, seg=3, kind='metal'), (-0.04, 0.66, 0.2), eul(0, 0, -0.1))
put(rbox('herminette', (0.07, 0.016, 0.06), (0, 0, 0), STEEL, r=0.007, seg=2, kind='metal'), (-0.2, 0.68, 0.2), eul(0, 0, 0.35))
# le tapis de sol roulé sur le dessus, sa sangle
put(cyl('tapis', 0.09, 0.5, (0, 0, 0), RUST, seg=24, bevel=0.03, kind='fabric'), (0, 0.71, -0.01), eul(0, 0, math.pi / 2))
put(cyl('tapis_bout', 0.07, 0.505, (0, 0, 0), 0xa8452a, seg=20, bevel=0.02, kind='fabric'), (0, 0.71, -0.01), eul(0, 0, math.pi / 2))
for x in (-0.15, 0.15):
    put(torus('sangle_t', 0.094, 0.01, (0, 0, 0), LEATHER_D, seg=24, minor=6, kind='leather'), (x, 0.71, -0.01), eul(0, 0, math.pi / 2))

# ---- les raquettes : un cadre de frêne en goutte, le laçage, la fixation
for i, x in enumerate((-0.17, 0.17)):
    put, pt = frame(polar(292, 2.72), along(292), eul(-0.22, 0, 0.06 if i else -0.06))
    S = 0.85
    # le cadre : une goutte (large en haut, les deux bois qui se rejoignent en queue)
    loop = []
    for k in range(25):
        t = k / 24 * math.tau
        w = 0.15 * (1 - 0.35 * max(0, -math.sin(t)))
        yy = 0.4 * math.sin(t) if math.sin(t) > 0 else 0.55 * math.sin(t)
        loop.append((x + math.cos(t) * w * S, 0.5 + yy * S, 0))
    sweep('cadre', [pt(q) for q in [loop[6]] + loop[7:] + loop[1:7]], 0.017, WOOD, seg=8, sub=3, kind='wood')
    # le laçage de babiche : un treillis clair dans le cadre
    for y in (-0.27, -0.18, -0.09, 0.0, 0.09, 0.18, 0.27):
        half = 0.13 * math.sqrt(max(0, 1 - (y / 0.4) ** 2)) * (1 if y > 0 else (1 - 0.3 * min(1, -y / 0.4)))
        link('lacet', pt((x - half * S, 0.5 + y * S, 0)), pt((x + half * S, 0.5 + y * S, 0)), 0.006, ROPE, seg=5)
    for dx in (-0.06, 0.0, 0.06):
        link('lacet', pt((x + dx * S, 0.5 - 0.38 * S, 0)), pt((x + dx * S, 0.5 + 0.36 * S, 0)), 0.006, ROPE, seg=5)
    # la fixation de cuir : la plaque, la sangle de talon, la queue liée
    put(rbox('fixation', (0.12, 0.07, 0.03), (0, 0, 0), LEATHER_D, r=0.01, seg=2, kind='leather'), (x, 0.55, 0.02))
    put(rbox('talon', (0.17, 0.022, 0.026), (0, 0, 0), LEATHER_D, r=0.008, seg=2, kind='leather'), (x, 0.49, 0.022))
    put(rbox('lien', (0.05, 0.035, 0.035), (0, 0, 0), LEATHER_D, r=0.012, seg=2, kind='leather'), (x, 0.5 - 0.53 * S, 0))

# ---- la patère : deux chevilles plantées dans la neige, le bonnet, la corde lovée
r = math.sqrt(3.0 ** 2 - 1.15 ** 2) - 0.02
put, pt = frame(polar(178, r, 1.15), along(178))
for x in (-0.22, 0.22):
    put(cyl('cheville', 0.024, 0.17, (0, 0, 0), WOOD, seg=10, bevel=0.008, r_top=0.02, kind='wood'), (x, 0, 0.07), eul(math.pi / 2 - 0.25, 0, 0))
    put(ell('bout', (0.026, 0.026, 0.02), (0, 0, 0), WOOD, seg=10), (x, 0.02, 0.15))
# le bonnet, pendu : la calotte bleue, la rayure rouge, le revers côtelé crème, le pompon
put(ell('calotte', (0.1, 0.105, 0.045), (0, 0, 0), HAT, seg=24, kind='knit'), (-0.22, -0.12, 0.13), eul(0, 0, 0.08))
put(ell('rayure', (0.103, 0.022, 0.047), (0, 0, 0), RED, seg=24, kind='knit'), (-0.22, -0.165, 0.13), eul(0, 0, 0.08))
put(rbox('revers', (0.22, 0.07, 0.1), (0, 0, 0), CREAM, r=0.035, seg=4, kind='knit'), (-0.21, -0.215, 0.13), eul(0, 0, 0.08))
for k in range(7):
    put(rbox('cote', (0.012, 0.066, 0.006), (0, 0, 0), 0xc9c0aa, r=0.004, seg=1), (-0.27 + k * 0.02, -0.215, 0.181), eul(0, 0, 0.08))
put(ell('pompon', (0.045, 0.045, 0.045), (0, 0, 0), CREAM, seg=14, kind='knit'), (-0.23, -0.01, 0.13))
# la corde lovée : trois tours orange et un bout qui pend
for i, rr in enumerate((0.13, 0.115, 0.1)):
    put(torus('corde', rr, 0.015, (0, 0, 0), ORANGE, seg=28, minor=8, kind='knit'), (0.22, -0.12 - i * 0.012, 0.12 + i * 0.012), eul(math.pi / 2, 0, 0))
sweep('corde_bout', [pt((0.3, -0.24, 0.13)), pt((0.32, -0.34, 0.14)), pt((0.3, -0.42, 0.15))], 0.014, ORANGE, seg=8, sub=4, kind='knit')
put(ell('noeud', (0.03, 0.028, 0.028), (0, 0, 0), ORANGE, seg=10, kind='knit'), (0.22, -0.02, 0.12))

# ---- le bidon d'eau bleu et le tapis roulé derrière
put, pt = frame(polar(236, 1.5), along(236) + 0.2)
put(rbox('bidon', (0.3, 0.36, 0.17), (0, 0, 0), JUG, r=0.06, seg=5), (0, 0.19, 0))
for y in (0.1, 0.19, 0.28):
    put(rbox('nervure', (0.31, 0.014, 0.18), (0, 0, 0), mix(JUG, 0x1f4a7a, 0.5), r=0.006, seg=2), (0, y, 0))
put(rbox('epaule', (0.12, 0.05, 0.1), (0, 0, 0), JUG, r=0.022, seg=3), (-0.07, 0.395, 0))
sweep('poignee', [pt((-0.12, 0.39, 0)), pt((-0.11, 0.45, 0)), pt((-0.03, 0.45, 0)), pt((-0.02, 0.39, 0))], 0.014, JUG, seg=8, sub=4)
put(cyl('bouchon', 0.03, 0.045, (0, 0, 0), STEEL, seg=16, bevel=0.006, kind='metal'), (0.07, 0.4, 0))
put(rbox('etiquette', (0.14, 0.08, 0.006), (0, 0, 0), PAPER, r=0.003, seg=1), (0.03, 0.24, 0.088))
put(cyl('tapis', 0.09, 0.5, (0, 0, 0), PAD, seg=24, bevel=0.03, kind='fabric'), (0.02, 0.09, -0.27), eul(0, 0.1, math.pi / 2))
put(cyl('tapis_bout', 0.07, 0.505, (0, 0, 0), 0x2f7070, seg=20, bevel=0.02, kind='fabric'), (0.02, 0.09, -0.27), eul(0, 0.1, math.pi / 2))
for x in (-0.14, 0.14):
    put(torus('sangle', 0.094, 0.009, (0, 0, 0), LEATHER, seg=24, minor=6, kind='leather'), (0.02 + x, 0.09, -0.27 + x * 0.1), eul(0, 0.1, math.pi / 2))

# ---- le piolet appuyé à la banquette
put, pt = frame(polar(206, 1.62), along(206), eul(-0.56, 0, 0))
put(cyl('manche', 0.017, 0.64, (0, 0, 0), WOOD, seg=10, r_top=0.019, kind='wood_v'), (0, 0.32, 0))
put(cyl('poignee', 0.022, 0.16, (0, 0, 0), RUBBER if False else 0x2a2a2e, seg=10, bevel=0.005), (0, 0.12, 0))
put(cone('pointe', 0.017, 0.06, (0, 0, 0), STEEL_D, seg=10), (0, -0.025, 0), eul(math.pi, 0, 0))
put(rbox('tete', (0.07, 0.055, 0.05), (0, 0, 0), STEEL, r=0.016, seg=3, kind='metal'), (0, 0.65, 0))
put(rbox('pic', (0.17, 0.03, 0.028), (0, 0, 0), STEEL, r=0.013, seg=3, kind='metal'), (0.1, 0.635, 0), eul(0, 0, -0.18))
put(rbox('herminette', (0.09, 0.016, 0.075), (0, 0, 0), STEEL, r=0.008, seg=2, kind='metal'), (-0.075, 0.655, 0), eul(0, 0, 0.2))
put(torus('dragonne', 0.045, 0.008, (0, 0, 0), ORANGE, seg=16, minor=6, kind='knit'), (0, 0.5, 0), eul(0, 0, math.pi / 2))

n = export(os.path.join(OUT, 'gear.glb'), bake=BAKE, bake_ao=0.35, normal=0.5, pattern=0.4)
print('gear', n)
