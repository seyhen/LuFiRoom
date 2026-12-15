"""Aperçu d'un modèle en gros plan, rendu par Blender (Cycles) : python scripts/blender/preview.py <modèle.glb> <sortie.png> [taille]

Deux vues côte à côte : la vue de la caméra de l'app (trois quarts, d'en haut, faces +x et +z) et une vue plus basse, de face.
Éclairage doux de studio, matière proche du gummy du moteur (vernis léger). Sert à regarder un objet pendant qu'on le modélise,
sans lancer l'app ; la vérification finale reste une capture de la pièce (voir docs/BLENDER.md). Le .glb doit être non compressé
(celui qu'écrit `export()`, avant `build.py`).
"""
import math
import os
import sys

import bpy
from mathutils import Vector

src, out = sys.argv[1], sys.argv[2]
size = int(sys.argv[3]) if len(sys.argv) > 3 else 560

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
objs = [o for o in bpy.context.scene.objects if o.type == 'MESH']
if not objs:
    sys.exit('modèle vide')

for o in objs:
    me = o.data
    if not me.materials or me.materials[0] is None:
        # couleurs de sommets : une matière qui les lit
        m = bpy.data.materials.new('vc')
        m.use_nodes = True
        nt = m.node_tree
        bs = nt.nodes['Principled BSDF']
        at = nt.nodes.new('ShaderNodeAttribute')
        at.attribute_name = me.color_attributes[0].name if me.color_attributes else 'Col'
        nt.links.new(at.outputs['Color'], bs.inputs['Base Color'])
        me.materials.append(m)
    for m in me.materials:
        if m and m.use_nodes and 'Principled BSDF' in m.node_tree.nodes:
            bs = m.node_tree.nodes['Principled BSDF']
            bs.inputs['Roughness'].default_value = 0.6
            if 'Coat Weight' in bs.inputs:
                bs.inputs['Coat Weight'].default_value = 0.25
                bs.inputs['Coat Roughness'].default_value = 0.25
            if 'Sheen Weight' in bs.inputs:
                bs.inputs['Sheen Weight'].default_value = 0.2

# boîte englobante
lo = Vector((1e9, 1e9, 1e9))
hi = Vector((-1e9, -1e9, -1e9))
for o in objs:
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        lo = Vector(map(min, lo, w))
        hi = Vector(map(max, hi, w))
center = (lo + hi) / 2
radius = (hi - lo).length / 2

scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 32
scene.cycles.use_denoising = True
scene.render.resolution_x = size
scene.render.resolution_y = size
scene.render.film_transparent = False
scene.view_settings.view_transform = 'Standard'
scene.view_settings.look = 'None'

world = bpy.data.worlds.new('w')
world.use_nodes = True
world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.93, 0.9, 0.95, 1)
world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.45
scene.world = world

# sol clair pour les ombres de contact
bpy.ops.mesh.primitive_plane_add(size=radius * 12, location=(center.x, center.y, lo.z - 0.001))
floor = bpy.context.active_object
fm = bpy.data.materials.new('floor')
fm.use_nodes = True
fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.88, 0.85, 0.9, 1)
floor.data.materials.append(fm)

sun = bpy.data.lights.new('sun', 'SUN')
sun.energy = 2.2
sun.angle = math.radians(12)
so = bpy.data.objects.new('sun', sun)
scene.collection.objects.link(so)
so.rotation_euler = (math.radians(50), 0, math.radians(35))
fill = bpy.data.lights.new('fill', 'AREA')
fill.energy = 25 * radius * radius + 8
fill.size = radius * 4
fo = bpy.data.objects.new('fill', fill)
scene.collection.objects.link(fo)
fo.location = center + Vector((radius * 3, -radius * 3, radius * 2))
fo.rotation_euler = (Vector((0, 0, 0)) - Vector((3, -3, 2))).to_track_quat('-Z', 'Y').to_euler()

cam_data = bpy.data.cameras.new('cam')
cam_data.type = 'ORTHO'
cam = bpy.data.objects.new('cam', cam_data)
scene.collection.objects.link(cam)
scene.camera = cam

# repère three.js -> Blender : (x, y, z) -> (x, -z, y). La caméra de l'app regarde depuis +x, +y, +z (three).
views = [Vector((1, -1, 0.95)), Vector((0.35, -1, 0.3))]
tiles = []
for i, d in enumerate(views):
    d = d.normalized()
    cam.location = center + d * radius * 6
    cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
    cam_data.ortho_scale = radius * 2.15
    cam_data.clip_end = radius * 20
    p = f'{out}.{i}.png'
    scene.render.filepath = p
    bpy.ops.render.render(write_still=True)
    tiles.append(p)

# deux vues côte à côte
imgs = [bpy.data.images.load(p) for p in tiles]
w, h = imgs[0].size
res = bpy.data.images.new('out', w * 2, h)
px = [0.0] * (w * 2 * h * 4)
for k, im in enumerate(imgs):
    src_px = list(im.pixels)
    for y in range(h):
        row = src_px[y * w * 4:(y + 1) * w * 4]
        px[(y * w * 2 + k * w) * 4:(y * w * 2 + k * w + w) * 4] = row
res.pixels = px
res.filepath_raw = out
res.file_format = 'PNG'
res.save()
for p in tiles:
    os.remove(p)
print('aperçu', out)
