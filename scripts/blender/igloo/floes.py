"""Ce qu'on a posé sur les plaques de glace du dehors :
- le kayak inuit tiré sur sa plaque (repère : y = 0 au dessus de la plaque, la proue vers +x) : coque rouge effilée aux bouts ronds, pont
  sombre, hiloire du cockpit et le siège, sandows croisés sur le pont, poignées de proue et de poupe, un sac étanche jaune sanglé derrière,
  la pagaie double posée en travers (pales jaunes, bagues anti-goutte), un peu de neige sur le pont ;
- le campement du guitariste (repère de `GuitarCamp`, avant son échelle 0,7) : l'étui ouvert de travers (coque, doublure rouge, couvercle
  relevé et ses autocollants, fermoirs, poignée), le quart de cacao dedans, et la lanterne de neige (blocs empilés, arche ; la bougie
  lumineuse reste en TSX).
Écrit kayak.glb et guitarcamp.glb."""
import os, math
from _lib import *
BAKE = int(os.environ.get('BAKE', '256'))
HULL, DECK, BLADE, YEL, CASE, LINING = 0xd8552e, 0x2a2e38, 0xf4c040, 0xf0c040, 0x2c2a34, 0xa83a4a
FUR, TEAL = 0xf4efe6, 0x2f6a62


def kayak():
    reset()
    put, pt = (lambda o, loc, R2=None: place(o, tuple(Vector(loc)), R2)), (lambda loc: tuple(loc))
    Y = 0.13
    # la coque : un fuseau, ses bouts relevés et arrondis, la quille
    ell('coque', (1.05, 0.13, 0.2), (0, Y, 0), HULL, seg=40, kind='wood')
    for s in (-1, 1):
        ell('bout', (0.12, 0.07, 0.06), (s * 0.98, Y + 0.06, 0), HULL, rot=(0, 0, -s * 0.4), seg=16)
        torus('poignee', 0.03, 0.007, (s * 1.02, Y + 0.12, 0), 0x2a2a2e, seg=12, minor=5)
    ell('liseret', (1.0, 0.02, 0.195), (0, Y + 0.035, 0), 0xf6e6d0, seg=40)
    ell('pont', (0.95, 0.06, 0.15), (0, Y + 0.07, 0), DECK, seg=36, kind='fabric')
    # le cockpit : l'hiloire (un anneau ovale), le creux sombre, le dossier du siège
    loop = [(0.05 + math.cos(t) * 0.2, Y + 0.12, math.sin(t) * 0.12) for t in [k / 16 * math.tau for k in range(17)]]
    sweep('hiloire', loop, 0.016, 0xc89a62, seg=8, sub=3, kind='wood')
    ell('creux', (0.18, 0.025, 0.105), (0.05, Y + 0.115, 0), 0x14161c, seg=24)
    rbox('dossier', (0.04, 0.06, 0.16), (-0.1, Y + 0.14, 0), DECK, r=0.015, seg=3)
    # les sandows croisés sur le pont avant et arrière
    for x0 in (0.45, -0.45):
        for s in (-1, 1):
            link('sandow', (x0 - 0.15, Y + 0.115, s * 0.1), (x0 + 0.15, Y + 0.115, -s * 0.1), 0.006, 0x2f5f9a, seg=5)
        for s in (-1, 1):
            for dx in (-0.15, 0.15):
                ell('oeillet', (0.012, 0.008, 0.012), (x0 + dx, Y + 0.112, s * 0.1), STEEL, seg=8)
    # le sac étanche jaune, sanglé sur le pont arrière, son rabat roulé
    rbox('sac', (0.26, 0.11, 0.15), (-0.5, Y + 0.17, 0), YEL, r=0.05, seg=4, kind='fabric')
    cyl('rabat', 0.03, 0.17, (-0.36, Y + 0.17, 0), 0xd8a830, rot=(math.pi / 2, 0, 0), seg=12, bevel=0.01)
    # un peu de neige tombée sur le pont avant
    ell('neige', (0.12, 0.025, 0.07), (0.7, Y + 0.105, 0.02), SNOW, seg=14)
    # la pagaie double posée en travers (repère de l'ancien TSX : (0,1 ; 0,17), rotation y 0,9)
    R = eul(0, 0.9, 0.05)
    C = Vector((0.1, Y + 0.17 - 0.0, 0))
    place(cyl('manche', 0.016, 1.4, (0, 0, 0), 0xc89a62, seg=10, kind='wood'), tuple(C), R @ eul(0, 0, math.pi / 2))
    for s in (-1, 1):
        place(ell('pale', (0.15, 0.014, 0.065), (0, 0, 0), BLADE, seg=18), tuple(C + R @ Vector((s * 0.74, 0, 0))), R)
        place(torus('bague', 0.026, 0.007, (0, 0, 0), 0x2a2a2e, seg=12, minor=5), tuple(C + R @ Vector((s * 0.5, 0, 0))), R @ eul(0, 0, math.pi / 2))
    n = export(os.path.join(OUT, 'kayak.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.25)
    print('kayak', n)


def camp():
    reset()
    # l'étui ouvert, posé de travers (centre au sol en (-0,95 ; 0 ; 0,7), rotation 0,5)
    def frame(pos, ry, R0=None):
        P = Vector(pos)
        R = eul(0, ry, 0) @ (R0 if R0 is not None else eul())
        return (lambda o, loc, R2=None: place(o, tuple(P + R @ Vector(loc)), R @ (R2 if R2 is not None else eul()))), (lambda loc: tuple(P + R @ Vector(loc)))
    put, pt = frame((-0.95, 0, 0.7), 0.5)
    put(rbox('coque', (0.72, 0.1, 0.3), (0, 0, 0), CASE, r=0.04, seg=4, kind='leather'), (0, 0.05, 0))
    put(rbox('doublure', (0.64, 0.02, 0.22), (0, 0, 0), LINING, r=0.01, seg=2, kind='fabric'), (0, 0.105, 0))
    put(rbox('creux', (0.2, 0.03, 0.12), (0, 0, 0), mix(LINING, 0x000000, 0.35), r=0.012, seg=2, kind='fabric'), (0.2, 0.108, 0))
    for x in (-0.2, 0.2):
        put(rbox('fermoir', (0.05, 0.035, 0.02), (0, 0, 0), BRASS, r=0.008, seg=2, kind='metal'), (x, 0.06, 0.155))
    sweep('poignee', [pt((-0.08, 0.06, 0.155)), pt((-0.06, 0.06, 0.2)), pt((0.06, 0.06, 0.2)), pt((0.08, 0.06, 0.155))], 0.012, 0x1c1c22, seg=6, sub=4)
    putl, ptl = frame(pt((0, 0.1, -0.14)), 0.5, eul(-1.1, 0, 0))
    putl(rbox('couvercle', (0.72, 0.28, 0.045), (0, 0, 0), CASE, r=0.03, seg=4, kind='leather'), (0, 0.14, 0))
    putl(rbox('doublure_c', (0.64, 0.22, 0.01), (0, 0, 0), LINING, r=0.005, seg=2, kind='fabric'), (0, 0.14, 0.024))
    for (x, y, c) in ((-0.2, 0.12, YEL), (0.1, 0.17, 0x58b8a8), (0.24, 0.08, FUR)):
        putl(cyl('autocollant', 0.04, 0.008, (0, 0, 0), c, seg=16, bevel=0.002), (x, y, -0.026), eul(math.pi / 2, 0, 0))
    # le quart de cacao, posé dedans, et son anse
    put(cyl('quart', 0.045, 0.07, (0, 0, 0), TEAL, seg=16, bevel=0.006, r_top=0.048), (0.18, 0.15, 0.02))
    put(cyl('cacao', 0.04, 0.006, (0, 0, 0), 0x6a3a22, seg=14), (0.18, 0.183, 0.02))
    put(torus('anse', 0.022, 0.006, (0, 0, 0), TEAL, seg=12, minor=5), (0.235, 0.15, 0.02), eul(math.pi / 2, 0, 0))
    # la lanterne de neige (échelle 1,5 : centre au sol en (1 ; 0 ; 0,5)) : deux rangs de blocs, l'arche, le chapeau ; la bougie en TSX
    L = Vector((1.0, 0, 0.5)); S = 1.5
    for k in range(7):
        a = k / 7 * math.tau
        rbox('bloc', (0.1 * S, 0.1 * S, 0.06 * S), tuple(L + Vector((math.cos(a) * 0.13 * S, 0.05 * S, math.sin(a) * 0.13 * S))), FUR, r=0.02, seg=3, rot=(0, -a + math.pi / 2, 0), kind='stone') if abs(a - math.pi / 2) > 0.5 else None
    for k in range(6):
        a = k / 6 * math.tau + 0.5
        rbox('bloc', (0.09 * S, 0.09 * S, 0.055 * S), tuple(L + Vector((math.cos(a) * 0.1 * S, 0.145 * S, math.sin(a) * 0.1 * S))), FUR, r=0.02, seg=3, rot=(0, -a + math.pi / 2, 0), kind='stone')
    ell('chapeau', (0.08 * S, 0.06 * S, 0.08 * S), tuple(L + Vector((0, 0.23 * S, 0))), FUR, seg=16)
    ell('fond', (0.1 * S, 0.02 * S, 0.1 * S), tuple(L + Vector((0, 0.01, 0))), 0xd2e0ee, seg=16)
    n = export(os.path.join(OUT, 'guitarcamp.glb'), bake=BAKE, bake_ao=0.3, normal=0.4, pattern=0.3)
    print('guitarcamp', n)


kayak()
camp()
