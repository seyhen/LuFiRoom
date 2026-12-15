"""Briques communes aux modèles de l'onsen : le repère, les couleurs de la pièce (materials.ts) et quelques aides. Le .glb brut va dans
public/models/onsen/ (ou dans le dossier de ONSEN_OUT pour les essais) ; build.py le compresse ensuite. BAKE=1 : avec textures cuites."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import gummy
from gummy import *  # noqa: F401,F403

OUT = os.environ.get('ONSEN_OUT') or os.path.join(HERE, '../../../public/models/onsen/')
PI, PI2, TAU = math.pi, math.pi / 2, math.tau

CEDAR, CEDAR_L = 0x4a3428, 0x5d4334
HINOKI, HINOKI_D = 0xd9b88a, 0xc09a6c
DECK = 0x8a5e3e
PAPER, CERAMIC, CELADON = 0xf7f0df, 0xeae4d8, 0xa8c8b0
RED, VERMILION, INK, IRON = 0xc23a3a, 0xd8402e, 0x2a2420, 0x2a2826
INDIGO, TOWEL = 0x2f3f6e, 0xfbf8f2
STONE_A, STONE_B, STONE_C = 0x9c968c, 0x868b92, 0x9a8676
MOSS, MOSS_D = 0x7d9a4e, 0x5e7e3e
BAMBOO = 0xb8a45c


def BK(n):
    return n if os.environ.get('BAKE') else 0


def save(name, bake=256, **kw):
    os.makedirs(OUT, exist_ok=True)
    kw.setdefault('pattern', 0.15)
    kw.setdefault('normal', 0.3)
    kw.setdefault('bake_ao', 0.3)
    n = gummy.export(os.path.join(OUT, name + '.glb'), bake=BK(bake), **kw)
    print(name, n, 'faces')
    return n


class Grp:
    """Un sous-ensemble placé (position + rotations) : g.p(local) -> position, g.r(rot local) -> rotation (Euler three)."""
    def __init__(self, pos, ry=0.0, rx=0.0, rz=0.0):
        from mathutils import Euler, Vector
        self.pos, self.M = Vector(pos), Euler((rx, ry, rz), 'XYZ').to_matrix()

    def p(self, v):
        from mathutils import Vector
        return tuple(self.pos + self.M @ Vector(v))

    def r(self, rot=(0, 0, 0)):
        from mathutils import Euler
        e = (self.M @ Euler(rot, 'XYZ').to_matrix()).to_euler('XYZ')
        return (e.x, e.y, e.z)
