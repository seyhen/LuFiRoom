"""Briques communes aux modèles du sous-marin : le repère, la palette de la pièce (materials.ts) et la finition (la bibliothèque de la
chambre fournit limb, finish...). Sans BAKE=1 les modèles s'écrivent en couleurs de sommets (essais) ; avec, en textures cuites."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'cafe'))
from corner_lib import *  # noqa: F401,F403
import gummy
from gummy import *  # noqa: F401,F403

OUT = os.environ.get('SUB_OUT') or os.path.join(HERE, '../../../public/models/submarine/')
PI = math.pi
PI2 = math.pi / 2

# la palette du sous-marin (src/scene/submarine/materials.ts)
WINE, WINE_D, WINE_L = 0x8a3038, 0x5e1f27, 0xa8444c
TEAL, TEAL_L = 0x1f6a70, 0x2c8890
BRASS, BRASS_D, BAND = 0xd9b45a, 0xb98c3e, 0xc99a5a
COPPER, COPPER_D = 0xc97c4c, 0x9a5a34
VERD, STEEL, IRON, HULL_D = 0x76b6a4, 0x6b8794, 0x2d3a44, 0x233640
WOOD, WOOD_D, WOOD_L = 0x6d3a2a, 0x47261d, 0x93573a
CREAM, PAPER, RED = 0xf0e6c8, 0xf2e8cc, 0xd8404a


def finish(name, bake=256, **kw):
    kw.setdefault('pattern', 0.15)
    kw.setdefault('normal', 0.3)
    kw.setdefault('bake_ao', 0.3)
    n = gummy.export(OUT + name + '.glb', bake=BK(bake), **kw)
    print(name, n, 'faces')
    return n


def limb(name, p0, p1, r, color, r1=None, seg=16, kind=None):
    from mathutils import Vector
    a, b = Vector(p0), Vector(p1)
    d = b - a
    h = d.length
    q = Vector((0, 1, 0)).rotation_difference(d.normalized()).to_euler('XYZ')
    return ell(name, (r, h / 2 + r * 0.75, r1 or r), tuple((a + b) / 2), color, rot=(q.x, q.y, q.z), seg=seg, kind=kind)


class Grp:
    """Un sous-ensemble placé (position + rotations) : g.p(local) -> position du repère de la pièce, g.r(rot) -> rotation."""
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


def aim(forward):
    """Rotation (Euler three) qui envoie +y sur `forward` (un anneau dont l'axe suit une direction)."""
    from mathutils import Vector
    q = Vector((0, 1, 0)).rotation_difference(Vector(forward).normalized()).to_euler('XYZ')
    return (q.x, q.y, q.z)
