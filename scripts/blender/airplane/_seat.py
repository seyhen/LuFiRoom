"""Un bloc de sièges de cabine (bleu nuit, il regarde +x), d'une seule pièce : pour chaque place, l'assise bombée à bourrelets et
passepoil, le dossier matelassé incliné, l'appui-tête à housse blanche et ses ailes, la ceinture posée en travers (deux sangles, la
boucle), la pochette du gilet sous l'assise ; entre les places, les accoudoirs (un coussinet sur une coque sombre, le bouton
d'inclinaison, l'embout d'aluminium) ; dessous, le châssis (deux cadres de pieds sur leurs platines, deux poutres qui courent sous
le bloc). Repère : x vers l'avant de l'avion, z le long de la rangée, y le haut ; le sol sous le centre de la rangée (ROW_X) à
l'origine, les places à leur z du monde (SEAT_Z de layout.ts)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

NAVY, NAVY_D, NAVY_L, COVER, PIPE = 0x3f4a7c, 0x2e3760, 0x56639a, 0xf6f1e4, 0x6a79b4
SHELL, ALU, ALU_D, BELT, BUCKLE, CORAL, VEST = 0x2a3354, 0xcbd1da, 0x9aa3b4, 0x9aa3b4, 0xdfe4ea, 0xf09a86, 0xf4d27c
PI2 = math.pi / 2
TILT = 0.13
PX, PY = -0.24, 0.46
c, s = math.cos(TILT), math.sin(TILT)
Y = 0.43


def B(x, y, z=0.0):
    """un point du dossier (repère avant inclinaison, origine au pivot) -> repère du siège"""
    return (PX + c * x - s * y, PY + s * x + c * y, z)


def place(z, wear=0):
    """Une place, centrée sur z. `wear` : 0, 1 ou 2, une trace d'usage différente (coussin creusé, housse de travers)."""
    # l'assise : coque sombre dessous, gros coussin, bourrelets de côté, chute arrondie du devant, jonc de passepoil
    rbox('sous', (0.54, 0.06, 0.7), (-0.03, Y - 0.08, z), SHELL, r=0.025, seg=4)
    rbox('coussin', (0.64, 0.16, 0.78), (0, Y, z), NAVY, r=0.075, seg=6, kind='fabric')
    ell('creux', (0.27, 0.03, 0.29), (-0.02 + 0.02 * wear, Y + 0.074, z + 0.02 * (wear - 1)), 0x4a5588, seg=22, kind='fabric')
    ell('chute', (0.065, 0.08, 0.36), (0.29, Y - 0.02, z), NAVY, seg=20, kind='fabric')
    for sg in (-1, 1):
        rbox('bourrelet', (0.6, 0.075, 0.085), (-0.01, Y + 0.075, z + sg * 0.352), NAVY_D, r=0.036, seg=5, kind='fabric')
        cyl('jonc', 0.012, 0.6, (0.0, Y + 0.035, z + sg * 0.395), PIPE, rot=(0, 0, PI2), seg=10)
    cyl('jonc_av', 0.012, 0.72, (0.322, Y + 0.03, z), PIPE, rot=(PI2, 0, 0), seg=10)
    # la pochette du gilet de sauvetage sous l'assise : une poche de toile, sa languette jaune
    rbox('gilet', (0.06, 0.07, 0.3), (0.2, Y - 0.15, z), NAVY_D, r=0.025, seg=4, kind='fabric')
    rbox('gilet_t', (0.016, 0.03, 0.09), (0.232, Y - 0.15, z), VEST, r=0.008, seg=3)
    # le dossier : un panneau, la coque arrière, quatre bourrelets, le bombé lombaire, deux coutures
    rbox('dossier', (0.18, 0.88, 0.78), (*B(-0.07, 0.43)[:2], z), NAVY, r=0.08, rot=(0, 0, TILT), seg=6, kind='fabric')
    rbox('coque', (0.07, 0.9, 0.74), (*B(-0.175, 0.42)[:2], z), SHELL, r=0.03, rot=(0, 0, TILT), seg=4)
    for y in (0.22, 0.42, 0.61, 0.79):
        ell('bourrelet_d', (0.05, 0.085, 0.34), B(0.022, y, z), 0x4f5b92, rot=(0, 0, TILT), seg=20, kind='fabric')
    ell('lombaire', (0.09, 0.12, 0.34), B(0.01, 0.14, z), NAVY, rot=(0, 0, TILT), seg=18, kind='fabric')
    for sg in (-1, 1):
        cyl('couture', 0.008, 0.64, B(0.05, 0.46, z + sg * 0.1), PIPE, rot=(0, 0, TILT), seg=8)
    # l'appui-tête : un coussin, sa housse blanche (un liseré corail), deux ailes qui se rabattent
    rbox('tete', (0.15, 0.31, 0.52), B(-0.12, 1.05, z), NAVY, r=0.065, rot=(0, 0, TILT), seg=6, kind='fabric')
    hz = z + (0.015 if wear == 1 else 0)
    rbox('housse', (0.06, 0.26, 0.44), B(-0.05, 1.05, hz), COVER, r=0.03, rot=(0, 0, TILT), seg=5, kind='fabric')
    ell('housse_b', (0.03, 0.12, 0.2), B(-0.01, 1.05, hz), COVER, rot=(0, 0, TILT), seg=16, kind='fabric')
    cyl('liseré', 0.006, 0.42, B(-0.018, 0.94, hz), CORAL, rot=(PI2, 0, 0), seg=8)
    for sg in (-1, 1):
        ell('aile', (0.055, 0.14, 0.07), B(-0.045, 1.04, z + sg * 0.29), NAVY_L, rot=(0, sg * 0.5, TILT), seg=16, kind='fabric')
        ell('aile_c', (0.032, 0.065, 0.042), B(-0.03, 1.11, z + sg * 0.285), NAVY_D, rot=(0, sg * 0.5, TILT), seg=12, kind='fabric')
    # la ceinture : deux sangles posées en travers de l'assise (elles suivent le bombé), la boucle au milieu
    for sg in (-1, 1):
        tube('sangle', [(0.06, Y + 0.07, z + sg * 0.36), (0.07, Y + 0.088, z + sg * 0.22), (0.06, Y + 0.092, z + sg * 0.07)], 0.012, BELT, seg=6, kind='fabric')
        rbox('sangle_p', (0.07, 0.01, 0.2), (0.065, Y + 0.088, z + sg * 0.19), BELT, r=0.004, seg=2, kind='fabric')
    rbox('boucle', (0.1, 0.022, 0.08), (0.06, Y + 0.098, z), BUCKLE, r=0.01, seg=3, kind='metal')
    rbox('boucle_l', (0.05, 0.008, 0.04), (0.07, Y + 0.111, z), ALU_D, r=0.004, seg=2, kind='metal')


def armrest(z, inner=True):
    """Un accoudoir entre deux places (ou au bout du bloc) : coque sombre, coussinet moulé, bouton d'inclinaison, embout d'aluminium."""
    rbox('acc_coque', (0.36, 0.11, 0.07), (-0.07, 0.72, z), SHELL, r=0.03, seg=4)
    rbox('acc_pied', (0.1, 0.3, 0.06), (-0.22, 0.56, z), SHELL, r=0.025, seg=4)
    rbox('acc_pad', (0.34, 0.05, 0.085), (-0.05, 0.79, z), NAVY_L, r=0.024, seg=5, kind='leather')
    ell('acc_bout', (0.04, 0.04, 0.046), (0.13, 0.776, z), NAVY_D, seg=14, kind='leather')
    rbox('acc_cap', (0.03, 0.055, 0.066), (0.165, 0.735, z), ALU, r=0.012, seg=3, kind='metal')
    # le bouton d'inclinaison, sur le dessus côté avant
    cyl('acc_btn', 0.012, 0.012, (0.08, 0.815, z), ALU, seg=12)
    if inner:
        # le cendrier condamné : une petite trappe sur le côté
        rbox('acc_trappe', (0.07, 0.035, 0.074), (0.04, 0.72, z), ALU_D, r=0.01, seg=3)


def frame(z0, z1, legs):
    """Le châssis : deux poutres sous le bloc (de z0 à z1), des cadres de pieds aux z de `legs` (pied avant, pied arrière, platine)."""
    for x, y in ((0.06, 0.32), (-0.18, 0.3)):
        cyl('poutre', 0.026, z1 - z0, (x, y, (z0 + z1) / 2), ALU, rot=(PI2, 0, 0), seg=14, kind='metal')
        for zz in (z0, z1):
            ell('bouchon', (0.03, 0.03, 0.018), (x, y, zz), ALU_D, seg=12)
    for z in legs:
        bar('pied_av', (0.12, 0.03, z), (0.06, 0.34, z), 0.026, ALU, seg=12, kind='metal')
        bar('pied_ar', (-0.26, 0.03, z), (-0.18, 0.32, z), 0.026, ALU, seg=12, kind='metal')
        rbox('traverse', (0.32, 0.04, 0.04), (-0.06, 0.2, z), ALU_D, r=0.015, seg=3, kind='metal')
        rbox('platine', (0.48, 0.03, 0.08), (-0.07, 0.018, z), ALU_D, r=0.012, seg=3, kind='metal')
        for x in (0.12, -0.26):
            cyl('verrou', 0.02, 0.018, (x, 0.04, z), 0x4a5068, seg=12)


def legs(zs):
    """Les z des cadres de pieds (les rails du plancher passent dessous : SeatTracks de Details.tsx)."""
    return [zs[0] + 0.3, zs[-1] - 0.3] if len(zs) == 3 else [zs[0] + 0.1, zs[-1] - 0.1]


def bench(zs, name, size=512):
    reset()
    for i, z in enumerate(zs):
        place(z, wear=i % 3)
    edges = [zs[0] - 0.44] + [(a + b) / 2 for a, b in zip(zs, zs[1:])] + [zs[-1] + 0.44]
    for i, z in enumerate(edges):
        armrest(z, inner=0 < i < len(edges) - 1)
    frame(zs[0] - 0.36, zs[-1] + 0.36, legs(zs))
    save(name, bake=size, normal=0.4, pattern=0.35)
