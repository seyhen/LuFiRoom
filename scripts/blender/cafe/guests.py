"""Les deux clients du café : corps (jambes, chaussures, buste, bras, mains) et tête (cou, crâne, oreilles, coiffure), en quatre .glb.
Le repère est celui de Guests.tsx : le groupe du client est à la table, `dir` = côté de la table (+1 : x vers la table).
Le buste penché (rotation-z = dir * -0.12 autour de (dir*0.02, 0.62, 0)) est cuit dans le corps. Yeux, joues et nez restent dans le TSX."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gummy import *
import gummy

_ell = ell
def ell(n, r, p, c, rot=(0, 0, 0), seg=14):
    return _ell(n, r, p, c, rot, seg)

FINAL = True
BK = {'bake': 256, 'normal': 0.6, 'pattern': 0.4} if FINAL else {}
BKH = {'bake': 128, 'normal': 0.5, 'pattern': 0.3} if FINAL else {}  # {} : aperçu rapide en couleurs de sommets ; {'bake': 256, 'normal': 0.6, 'pattern': 0.4} pour la version finale
KNIT = ('torse', 'epaules', 'ventre', 'cotes', 'col', 'bras', 'manche', 'avantbras', 'poignet', 'echarpe', 'pan')
FABRIC = ('cuisse', 'genou', 'tibia', 'revers')
LEATHER = ('chaussure', 'bout', 'semelle')


def kinds():
    for o in gummy._objs:
        if o.name.startswith(KNIT): set_kind(o, 'knit')
        elif o.name.startswith(FABRIC): set_kind(o, 'fabric')
        elif o.name.startswith(LEATHER): set_kind(o, 'leather')

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/cafe')

def body(name, dir, skin, body_c, body_l, legs, shoes, sole, scarf=None, scarf2=None):
    f = lambda v: v * dir
    reset()
    for s in (-1, 1):
        z = s * 0.105
        rbox('cuisse', (0.38, 0.15, 0.15), (f(0.15), 0.6, z), legs, r=0.07, seg=5)
        ell('genou', (0.095, 0.095, 0.09), (f(0.3), 0.6, z), legs)
        rbox('tibia', (0.14, 0.46, 0.14), (f(0.31), 0.34, z), legs, r=0.065, seg=5)
        rbox('revers', (0.16, 0.05, 0.16), (f(0.31), 0.12, z), body_l if False else legs, r=0.018, seg=3)
        rbox('chaussure', (0.22, 0.09, 0.14), (f(0.35), 0.05, z), shoes, r=0.045, seg=5)
        ell('bout', (0.065, 0.05, 0.07), (f(0.44), 0.05, z), shoes)
        rbox('semelle', (0.24, 0.02, 0.15), (f(0.36), 0.01, z), sole, r=0.006, seg=2)
    # buste : repère local penché
    ang = -0.12 * dir
    pv = (f(0.02), 0.62, 0.0)
    c, sn = math.cos(ang), math.sin(ang)
    def tp(x, y, z):
        return (pv[0] + c * x - sn * y, pv[1] + sn * x + c * y, z)
    rz = lambda extra=0.0: (0, 0, ang + extra)
    ell('torse', (0.185, 0.27, 0.145), tp(0, 0.24, 0), body_c, rot=rz(), seg=20)
    ell('epaules', (0.2, 0.1, 0.2), tp(0.01, 0.46, 0), body_c, rot=rz(), seg=18)
    ell('ventre', (0.2, 0.09, 0.165), tp(0.01, 0.1, 0), body_c, rot=rz(), seg=18)
    # bord côtelé du bas
    torus('cotes', 0.165, 0.03, tp(0.01, 0.09, 0), body_l, rot=(0, 0, ang), seg=24, minor=8)
    if scarf:
        torus('echarpe', 0.12, 0.07, tp(0, 0.52, 0), scarf, rot=(0, 0, ang), seg=24, minor=10)
        torus('echarpe2', 0.12, 0.028, tp(0, 0.575, 0), scarf2, rot=(0, 0, ang), seg=24, minor=8)
        torus('echarpe3', 0.12, 0.028, tp(0, 0.47, 0), scarf2, rot=(0, 0, ang), seg=24, minor=8)
        rbox('pan', (0.07, 0.26, 0.11), tp(f(0.17), 0.36, 0.06), scarf, r=0.018, rot=(0, 0, ang + f(-0.1)), seg=4)
        rbox('pan2', (0.074, 0.045, 0.114), tp(f(0.17), 0.27, 0.06), scarf2, r=0.012, rot=(0, 0, ang + f(-0.1)), seg=3)
    else:
        cyl('col', 0.115, 0.1, tp(0, 0.53, 0), body_l, rot=rz(), bevel=0.04, seg=18)
    # bras : épaule -> coude -> main posée sur la table
    for s in (-1, 1):
        sh = tp(f(0.06), 0.43, s * 0.16)
        el = (f(0.16), 0.905, s * 0.15)
        # on place le coude/avant-bras dans le repère du groupe (sur la table)
        up_c = ((sh[0] + el[0]) / 2, (sh[1] + el[1]) / 2, (sh[2] + el[2]) / 2)
        dx, dy = el[0] - sh[0], el[1] - sh[1]
        ell('bras', (0.068, math.hypot(dx, dy) / 2 + 0.04, 0.068), up_c, body_c, rot=(0, 0, math.atan2(-dx, dy) * -1 if False else -math.atan2(dx, dy)), seg=14)
        ell('manche', (0.075, 0.075, 0.075), el, body_c)
        fo = (f(0.31), 0.235, s * 0.12)
        ell('avantbras', (0.15, 0.06, 0.062), (f(0.28), 0.875, s * 0.125), body_c, rot=(0, f(s * 0.25), f(0.04)), seg=14)
        torus('poignet', 0.055, 0.022, (f(0.4), 0.875, s * 0.095), body_l, rot=(0, f(s * 0.25), math.pi / 2), seg=16, minor=8)
        ell('main', (0.07, 0.05, 0.058), (f(0.45), 0.885, s * 0.092), skin, rot=(0, f(s * 0.25), 0))
        ell('pouce', (0.032, 0.02, 0.02), (f(0.455), 0.89, s * 0.115), skin)
    kinds()
    n = export(os.path.join(OUT, name + '.glb'), **BK)
    print(name, n)

def head(name, dir, skin, hair, style, accent):
    f = lambda v: v * dir
    reset()
    cyl('cou', 0.06, 0.1, (0, -0.12, 0), skin, bevel=0.02, seg=14)
    ell('crane', (0.15, 0.145, 0.14), (0, 0, 0), skin, seg=24)
    ell('menton', (0.105, 0.075, 0.1), (f(0.03), -0.07, 0), skin)
    for s in (-1, 1):
        ell('oreille', (0.04, 0.05, 0.03), (f(-0.01), -0.005, s * 0.14), skin)
        ell('sourcil', (0.035, 0.012, 0.028), (f(0.12), 0.06, s * 0.05), hair, rot=(0, 0, f(-0.12)))
    ell('nez', (0.026, 0.024, 0.024), (f(0.15), -0.015, 0), skin)
    ell('levres', (0.018, 0.012, 0.04), (f(0.142), -0.06, 0), 0xd9747f)
    ell('joue_g', (0.03, 0.03, 0.03), (f(0.11), -0.03, 0.085), skin)
    ell('joue_d', (0.03, 0.03, 0.03), (f(0.11), -0.03, -0.085), skin)
    if style == 'bun':
        ell('cheveux', (0.165, 0.115, 0.16), (f(-0.012), 0.06, 0), hair, seg=22)
        ell('nuque', (0.155, 0.125, 0.155), (f(-0.045), 0.0, 0), hair, seg=22)
        ell('chignon', (0.095, 0.095, 0.095), (f(-0.08), 0.18, 0), hair)
        torus('elastique', 0.07, 0.022, (f(-0.08), 0.125, 0), accent, rot=(0, 0, 0.0), seg=16, minor=6)
        for s in (-1, 1):
            ell('meche', (0.06, 0.09, 0.05), (f(0.06), 0.0, s * 0.125), hair)
        ell('frange', (0.08, 0.04, 0.13), (f(0.075), 0.1, 0), hair, rot=(0, 0, f(-0.35)))
    else:
        ell('cheveux', (0.165, 0.105, 0.16), (f(-0.02), 0.07, 0), hair, seg=22)
        n = 9
        for i in range(n):
            a = (i / n) * math.tau
            fr = 1 if a > math.pi else 0.6
            ell('boucle', (0.085, 0.085, 0.085), (f(-0.03 + math.cos(a) * 0.1 * fr), 0.1 + math.sin(i * 1.7) * 0.025, math.sin(a) * 0.12), hair, seg=12)
        ell('boucle_haut', (0.1, 0.09, 0.1), (f(-0.06), 0.17, 0), hair, seg=12)
        for s in (-1, 1):
            ell('boucle3', (0.075, 0.075, 0.075), (f(-0.02), -0.03, s * 0.135), hair, seg=12)
    n = export(os.path.join(OUT, name + '.glb'), **BKH)
    print(name, n)

body('guest_a', 1, 0xf4c6a5, 0x3f9a6c, 0x7fd0a4, 0x2a3f78, 0x6e4430, 0x3a2a24)
body('guest_b', -1, 0xc68d6a, 0xa02a3a, 0xc44456, 0x9a7e56, 0x3a2a24, 0x241a16, scarf=0xe0533f, scarf2=0x2f8a5e)
head('guest_a_head', 1, 0xf4c6a5, 0xd9733a, 'bun', 0xf3afc6)
head('guest_b_head', -1, 0xc68d6a, 0x3a2a24, 'curls', 0xe9b948)
