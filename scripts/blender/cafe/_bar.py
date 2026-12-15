"""Briques en plus pour le côté bar du café (comptoir, jukebox, horloge, ardoise) : une forme 2D extrudée à arêtes arrondies."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import bpy
import bmesh
from mathutils import Vector
from gummy import *
from gummy import _mesh_obj, _place, _keep

OUT = os.path.join(os.path.dirname(__file__), '../../../public/models/cafe')


def extrude(name, pts, depth, pos, color, r=0.03, seg=4, rot=(0, 0, 0), kind=None):
    """Contour 2D (x, y, dans le repère three, sens anti-horaire vu de +z) extrudé en z sur `depth`, centré sur `pos`."""
    bm = bmesh.new()
    front = [bm.verts.new(Vector((x, 0, y)) + Vector((0, depth / 2, 0)) * -1) for x, y in pts]  # blender y = -z three
    back = [bm.verts.new(Vector((x, 0, y)) + Vector((0, depth / 2, 0))) for x, y in pts]
    # front : z three = +depth/2  <=>  blender y = -depth/2
    bm.faces.new(front)
    bm.faces.new(back[::-1])
    n = len(pts)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((front[i], front[j], back[j], back[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    return _keep(obj, color, r, seg, kind)


def arch_pts(w, y0, y1, steps=20):
    """Un rectangle de largeur w de y0 à y1, coiffé d'un demi-cercle de rayon w/2 (le centre de l'arc est en y1)."""
    h = w / 2
    pts = [(-h, y0), (h, y0), (h, y1)]
    for i in range(1, steps):
        a = math.pi * i / steps
        pts.append((h * math.cos(a), y1 + h * math.sin(a)))
    pts.append((-h, y1))
    return pts


def beads(prefix, centre, R, a0, a1, n, rb, z, color, y0=0, kind=None):
    """Un chapelet de perles le long d'un arc (centre en x, y ; angles en radians)."""
    for i in range(n):
        a = a0 + (a1 - a0) * i / (n - 1)
        ell(f'{prefix}{i}', (rb, rb, rb), (centre[0] + R * math.cos(a), centre[1] + R * math.sin(a), z), color, seg=10, kind=kind)


def bk(n):
    """Taille de texture à cuire : 0 (couleurs de sommets, itération rapide) sauf si BAKE=1 dans l'environnement."""
    return n if os.environ.get('BAKE') == '1' else 0


def band(name, cx, y0, cy, r_out, r_in, depth, pos, color, r=0.02, seg=4, kind=None, steps=18):
    """Une bande en U qui suit l'arche : deux jambes verticales de y0 à cy, un demi-cercle autour de (cx, cy), de r_in à r_out."""
    pts = [(cx - r_out, y0), (cx - r_out, cy)]
    for i in range(1, steps):
        a = math.pi - math.pi * i / steps
        pts.append((cx + r_out * math.cos(a), cy + r_out * math.sin(a)))
    pts += [(cx + r_out, cy), (cx + r_out, y0), (cx + r_in, y0), (cx + r_in, cy)]
    for i in range(1, steps):
        a = math.pi * i / steps
        pts.append((cx + r_in * math.cos(a), cy + r_in * math.sin(a)))
    pts += [(cx - r_in, cy), (cx - r_in, y0)]
    # sens anti-horaire vu de +z : la bande est parcourue d'abord par l'extérieur de gauche à droite (horaire) : on inverse
    return extrude(name, pts[::-1], depth, pos, color, r=r, seg=seg, kind=kind)


def tube(name, pts, rad, color, seg=10, kind=None, joint=True):
    """Un tuyau en segments de cylindre le long d'une ligne brisée (x, y, z), joints arrondis."""
    for i in range(len(pts) - 1):
        a, b = Vector(pts[i]), Vector(pts[i + 1])
        d = b - a
        L = d.length
        m = (a + b) / 2
        # axe y (three) -> direction d : rotation (rx, rz) en XYZ three
        q = Vector((0, 1, 0)).rotation_difference(d.normalized())
        e = q.to_euler('XYZ')
        cyl(f'{name}{i}', rad, L, tuple(m), color, rot=(e.x, e.y, e.z), seg=seg, bevel=0, kind=kind)
        if joint:
            ell(f'{name}j{i}', (rad, rad, rad), tuple(a), color, seg=10, kind=kind)
    if joint:
        ell(f'{name}jend', (rad, rad, rad), tuple(pts[-1]), color, seg=10, kind=kind)
