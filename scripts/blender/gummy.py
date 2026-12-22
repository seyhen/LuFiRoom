"""Briques Blender pour LufiRoom : des formes gummy (arêtes très arrondies, couleurs de sommets) exportées en .glb.

Usage (voir docs/BLENDER.md) :
    from gummy import *
    reset()
    rbox('assise', (0.9, 0.3, 0.8), (0, 0.4, 0), 0x8e2f3a, r=0.08)
    export('public/models/cafe/armchair.glb')

Repère : celui de three.js (x droite, y HAUT, z vers la caméra), en mètres, pied de l'objet à l'origine, face avant vers +z.
Toutes les positions, tailles et rotations se donnent dans ce repère ; le module convertit vers le Z-haut de Blender.
Les couleurs sont des hex (comme dans le code), écrits tels quels dans les sommets.
"""
import math
import bpy
import bmesh
from mathutils import Euler, Matrix, Vector, noise as _noise
from mathutils.bvhtree import BVHTree

__all__ = ['KINDS', 'set_kind', '_polish_defaults', 'reset', 'rbox', 'ell', 'cyl', 'cone', 'lathe', 'torus', 'export', 'T2B']

# three (x, y, z) -> Blender (x, -z, y) ; rotation propre (déterminant 1)
T2B = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))
_objs = []

# Matières procédurales cuites en texture (voir `_bake`) : on marque chaque pièce de sa matière, `kind='wood'`, ou après coup `set_kind(obj, 'wood')`.
KINDS = {None: 0, 'wood': 1, 'wood_v': 2, 'fabric': 3, 'marble': 4, 'metal': 5, 'leather': 6, 'stone': 7, 'knit': 8}


def set_kind(obj, kind):
    obj['gummy_kind'] = KINDS[kind]
    return obj


def _rgb(hexc):
    # le moteur désactive la gestion des couleurs (ColorManagement.enabled = false dans scene/materials.ts) : les sommets prennent les
    # valeurs hex brutes, comme les `blob`. Une conversion en linéaire assombrissait tout.
    return (((hexc >> 16) & 255) / 255, ((hexc >> 8) & 255) / 255, (hexc & 255) / 255, 1.0)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _objs.clear()


def _place(obj, pos, rot):
    obj.location = T2B @ Vector(pos)
    m = T2B @ Euler(rot, 'XYZ').to_matrix() @ T2B.inverted()
    obj.rotation_euler = m.to_euler('XYZ')


def _paint(obj, color):
    me = obj.data
    attr = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER')
    col = _rgb(color)
    for i in range(len(me.loops)):
        attr.data[i].color = col


def _keep(obj, color, bevel, seg, kind=None):
    if bevel:
        m = obj.modifiers.new('bevel', 'BEVEL')
        m.width = bevel
        m.segments = seg
        m.limit_method = 'ANGLE'
        m.angle_limit = math.radians(25)
        m.harden_normals = False
    _paint(obj, color)
    obj['gummy_color'] = color
    obj['gummy_kind'] = KINDS[kind]
    _objs.append(obj)
    return obj


def _mesh_obj(name, bm):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    obj = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def rbox(name, size, pos, color, r=0.03, rot=(0, 0, 0), seg=4, scale_xz=None, kind=None):
    """Boîte à arêtes arrondies. `size` = largeur, hauteur, profondeur totales ; `pos` = son centre."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector((v.co.x * size[0], -v.co.z * size[2], v.co.y * size[1]))
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    return _keep(obj, color, r, seg, kind)


def ell(name, radii, pos, color, rot=(0, 0, 0), seg=24, kind=None):
    """Ellipsoïde : `radii` = rayons en x, y, z."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(8, seg // 2), radius=1.0)
    for v in bm.verts:
        # les pôles de create_uvsphere sont sur Z (Blender) = y (three) : pas de permutation, seulement les rayons
        v.co = Vector((v.co.x * radii[0], v.co.y * radii[2], v.co.z * radii[1]))
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    return _keep(obj, color, 0, 1, kind)


def outward(bm):
    """Retourne un volume fermé dont les faces regardent dedans. `recalc_face_normals` se trompe parfois sur tout le volume, et Blender ne le montre
    pas (il dessine les deux faces) : dans l'app on voyait l'intérieur, cuit dans le noir (coussins de l'oasis, lanterne et pagode de l'onsen)."""
    area = sum(f.calc_area() for f in bm.faces)
    if not area:
        return
    total = sum((f.normal * f.calc_area() for f in bm.faces), Vector())
    if total.length < area * 0.02 and bm.calc_volume(signed=True) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)


def lathe(name, profile, pos, color, rot=(0, 0, 0), seg=24, bevel=0.0, kind=None):
    """Pièce tournée autour de y : `profile` = [(rayon, hauteur), ...] du bas vers le haut. Un rayon 0 ferme le bout."""
    bm = bmesh.new()
    prev = None
    verts = []
    for r, y in profile:
        verts.append(bm.verts.new(Vector((r, 0, y))))
    for a, b in zip(verts, verts[1:]):
        bm.edges.new((a, b))
    bmesh.ops.spin(bm, geom=bm.verts[:] + bm.edges[:], axis=Vector((0, 0, 1)), cent=Vector((0, 0, 0)), angle=math.tau, steps=seg)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    outward(bm)
    obj = _mesh_obj(name, bm)
    _place(obj, pos, rot)
    # le profil est déjà dans le repère Blender (Z haut) : pas de conversion, seule la position/rotation en a besoin
    return _keep(obj, color, bevel, 3, kind)


def cyl(name, r, h, pos, color, rot=(0, 0, 0), seg=24, bevel=0.0, r_top=None, kind=None):
    """Cylindre (ou tronc de cône si `r_top`), centré sur `pos`, axe y."""
    rt = r if r_top is None else r_top
    return lathe(name, [(0.0001, -h / 2), (r, -h / 2), (rt, h / 2), (0.0001, h / 2)], pos, color, rot, seg, bevel, kind)


def cone(name, r, h, pos, color, rot=(0, 0, 0), seg=24, kind=None):
    return lathe(name, [(0.0001, -h / 2), (r, -h / 2), (0.0001, h / 2)], pos, color, rot, seg, 0.0, kind)


def torus(name, R, r, pos, color, rot=(0, 0, 0), seg=32, minor=12, kind=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=seg, minor_segments=minor)
    obj = bpy.context.active_object
    obj.name = name
    _place(obj, pos, rot)
    return _keep(obj, color, 0, 1, kind)


# ---------------------------------------------------------------------------------------------------------------------------------
# Finition : ce qui fait passer un assemblage de formes à un objet « fini ». Tout est cuit dans les couleurs de sommets (le moteur les
# lit telles quelles) : occlusion ambiante, arêtes qui accrochent la lumière, creux sombres, variation de teinte, pied plus sombre.
# ---------------------------------------------------------------------------------------------------------------------------------


def _blend(obj, size, smooth=2):
    """Fond tous les volumes en une seule peau lisse (remaillage voxel), comme l'union lisse des `blob` du moteur : les jointures
    deviennent des congés. Les couleurs sont reprises sur la forme d'origine (point le plus proche). À réserver aux corps épais :
    une pièce plus fine que 2 voxels (rayon de roue, frange) disparaît."""
    src_me = obj.data.copy()
    src = bpy.data.objects.new('src', src_me)
    bpy.context.scene.collection.objects.link(src)
    attr = src_me.color_attributes['Col']
    bpy.context.view_layer.objects.active = obj
    obj.data.remesh_voxel_size = size
    obj.data.remesh_voxel_adaptivity = 0.0
    bpy.ops.object.voxel_remesh()
    bm_src = bmesh.new()
    bm_src.from_mesh(src_me)
    bvh = BVHTree.FromBMesh(bm_src)
    me = obj.data
    if 'Col' in me.color_attributes:
        me.color_attributes.remove(me.color_attributes['Col'])
    col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER')
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.faces.ensure_lookup_table()
    cl = bm.loops.layers.float_color.new('Col') if 'Col' not in bm.loops.layers.float_color else bm.loops.layers.float_color['Col']
    for f in bm.faces:
        _, _, idx, _ = bvh.find_nearest(f.calc_center_median())
        c = tuple(attr.data[src_me.polygons[idx].loop_start].color)
        for l in f.loops:
            l[cl] = c
    for _ in range(smooth):
        bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bm.to_mesh(me)
    bm.free()
    # la matière (`kind`) suit aussi : point le plus proche de la forme d'origine
    if 'kind' in src_me.attributes:
        ka = src_me.attributes['kind']
        if 'kind' in me.attributes:
            me.attributes.remove(me.attributes['kind'])
        kn = me.attributes.new('kind', 'FLOAT', 'POINT')
        for v in me.vertices:
            _, _, idx, _ = bvh.find_nearest(v.co)
            kn.data[v.index].value = ka.data[src_me.polygons[idx].vertices[0]].value
    bm_src.free()
    bpy.data.objects.remove(src)
    bpy.data.meshes.remove(src_me)


def _densify(bm, maxlen, cap):
    """Coupe les arêtes plus longues que `maxlen` (les couleurs de sommets ont besoin de sommets pour porter l'ombre) sans dépasser
    `cap` faces : au-delà, la longueur maximale grandit."""
    backup = bm.copy()
    for _ in range(6):
        work = backup.copy()
        for _ in range(4):
            edges = [e for e in work.edges if e.calc_length() > maxlen]
            if not edges:
                break
            bmesh.ops.subdivide_edges(work, edges=edges, cuts=1, use_grid_fill=True)
        if len(work.faces) <= cap:
            bm.clear()
            work.to_mesh(_tmp := bpy.data.meshes.new('tmp'))
            bm.from_mesh(_tmp)
            bpy.data.meshes.remove(_tmp)
            work.free()
            backup.free()
            return
        work.free()
        maxlen *= 1.4
    backup.free()


def _hemisphere(n):
    """n directions réparties en cosinus sur l'hémisphère (z = normale)."""
    out = []
    for i in range(n):
        u = (i + 0.5) / n
        v = (i * 0.618034) % 1.0
        r = math.sqrt(u)
        a = math.tau * v
        out.append(Vector((r * math.cos(a), r * math.sin(a), math.sqrt(max(0.0, 1 - u)))))
    return out


def _polish(obj, ao=0.4, ao_rays=20, ao_dist=0.18, edge=0.35, disp=0.0, disp_freq=9.0, vary=0.06, foot=0.0, maxlen=0.09, cap=9000, seed=1):
    me = obj.data
    bm = bmesh.new()
    bm.from_mesh(me)
    if maxlen:
        _densify(bm, maxlen, cap)
    bm.normal_update()
    if disp:
        # plis et bosselures : les sommets glissent le long de leur normale selon un bruit (tissu, cuir, plâtre, pâte)
        bm.verts.ensure_lookup_table()
        off = [v.normal.normalized() * (disp * (_noise.noise(v.co * disp_freq + Vector((7, 3, 1))) + 0.5 * _noise.noise(v.co * disp_freq * 2.3))) for v in bm.verts]
        for v, o in zip(bm.verts, off):
            v.co += o
        bm.normal_update()
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()
    bvh = BVHTree.FromBMesh(bm)
    dirs = _hemisphere(ao_rays)
    top = max((v.co.z for v in bm.verts), default=1.0)
    fac = {}
    for v in bm.verts:
        n = v.normal.normalized()
        t = n.cross(Vector((0, 0, 1)) if abs(n.z) < 0.9 else Vector((1, 0, 0))).normalized()
        b = n.cross(t)
        o = v.co + n * 0.004
        occ = 0.0
        for d in dirs:
            w = t * d.x + b * d.y + n * d.z
            hit = bvh.ray_cast(o, w, ao_dist)
            if hit[0] is not None:
                occ += 1.0 - hit[3] / ao_dist
        a = 1.0 - ao * (occ / ao_rays)
        # arêtes : convexe (angle > 0) accroche la lumière, concave se creuse
        ang = [e.calc_face_angle_signed(0.0) for e in v.link_edges]
        c = sum(ang) / len(ang) if ang else 0.0
        c = max(-1.0, min(1.0, c / 0.5))
        # variation de matière, basse et moyenne fréquence, et un pied plus sombre (poussière, contact avec le sol)
        k = 1.0 + vary * _noise.noise(v.co * 6.0 + Vector((seed, 0, 0))) + vary * 0.45 * _noise.noise(v.co * 26.0)
        h = (v.co.z + 0.0) / max(top, 1e-3)
        g = 1.0 - foot * max(0.0, 1.0 - h / 0.18) ** 1.5
        fac[v.index] = (a, c, k * g)
    cl = bm.loops.layers.float_color['Col']
    for f in bm.faces:
        for l in f.loops:
            a, c, k = fac[l.vert.index]
            r, g_, b_, al = l[cl]
            m = a * k
            if c > 0:
                w = c * edge
                r, g_, b_ = r + (1 - r) * w * 0.6, g_ + (1 - g_) * w * 0.6, b_ + (1 - b_) * w * 0.6
                m = a * k
            else:
                m *= 1.0 + c * 0.25 * edge * 1.5
            l[cl] = (min(1.0, r * m), min(1.0, g_ * m), min(1.0, b_ * m), 1.0)
    bm.to_mesh(me)
    bm.free()
    bvh = None


# ---------------------------------------------------------------------------------------------------------------------------------
# Textures cuites (moteur v3) : matières procédurales (bois veiné, velours tissé, marbre, métal brossé, cuir, pierre), dépliage UV,
# cuisson de la couleur + occlusion + normal map dans des images, exportées dans le .glb. Côté moteur : `useGlbSkin` (scene/glb.ts).
# ---------------------------------------------------------------------------------------------------------------------------------
import numpy as np


def _n(nt, typ, x=0, y=0, **kw):
    node = nt.nodes.new(typ)
    node.location = (x, y)
    for k, v in kw.items():
        setattr(node, k, v)
    return node


def _pattern_material(pat=0.5):
    """Une matière qui lit la couleur de sommets `Col` et l'attribut `kind`, et les module par un motif propre à chaque matière
    (échelle en mètres, coordonnées d'objet). Sort aussi une hauteur pour la normal map."""
    mat = bpy.data.materials.new('gummy_bake')
    mat.use_nodes = True
    nt = mat.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    L = nt.links
    out = _n(nt, 'ShaderNodeOutputMaterial', 1800, 0)
    bsdf = _n(nt, 'ShaderNodeBsdfPrincipled', 1500, 0)
    L.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    col = _n(nt, 'ShaderNodeAttribute', -1200, 400, attribute_name='Col')
    kind = _n(nt, 'ShaderNodeAttribute', -1200, -400, attribute_name='kind')
    tc = _n(nt, 'ShaderNodeTexCoord', -1200, 0)
    obj = tc.outputs['Object']

    def mapping(scale, y):
        m = _n(nt, 'ShaderNodeMapping', -1000, y)
        m.inputs['Scale'].default_value = scale
        L.new(obj, m.inputs['Vector'])
        return m.outputs['Vector']

    def noise(scale, y, detail=4.0, rough=0.55, vec=None, distort=0.0):
        t = _n(nt, 'ShaderNodeTexNoise', -800, y)
        t.inputs['Scale'].default_value = scale
        t.inputs['Detail'].default_value = detail
        t.inputs['Roughness'].default_value = rough
        t.inputs['Distortion'].default_value = distort
        L.new(vec or obj, t.inputs['Vector'])
        return t.outputs['Fac']

    def mathv(op, a, b=None, y=0, x=-600, clamp=False):
        m = _n(nt, 'ShaderNodeMath', x, y, operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                m.inputs[i].default_value = v
            else:
                L.new(v, m.inputs[i])
        return m.outputs[0]

    pats = {}
    # bois, fil dans le sens de x (Blender) : anneaux autour de x, étirés
    w = _n(nt, 'ShaderNodeTexWave', -800, 1000, wave_type='RINGS', rings_direction='X', wave_profile='SAW')
    w.inputs['Scale'].default_value = 9.0
    w.inputs['Distortion'].default_value = 5.0
    w.inputs['Detail'].default_value = 3.0
    w.inputs['Detail Scale'].default_value = 1.5
    L.new(mapping((0.25, 1.0, 1.0), 1000), w.inputs['Vector'])
    pats['wood'] = (mathv('ADD', mathv('MULTIPLY', w.outputs['Fac'], 0.7, 980), mathv('MULTIPLY', noise(60, 940, 2.0, 0.5, mapping((0.1, 1, 1), 940)), 0.3, 920), 900), 0.55)
    w2 = _n(nt, 'ShaderNodeTexWave', -800, 800, wave_type='RINGS', rings_direction='Z', wave_profile='SAW')
    w2.inputs['Scale'].default_value = 9.0
    w2.inputs['Distortion'].default_value = 5.0
    w2.inputs['Detail'].default_value = 3.0
    L.new(mapping((1.0, 1.0, 0.25), 800), w2.inputs['Vector'])
    pats['wood_v'] = (mathv('ADD', mathv('MULTIPLY', w2.outputs['Fac'], 0.7, 780), mathv('MULTIPLY', noise(60, 740, 2.0, 0.5, mapping((1, 1, 0.1), 740)), 0.3, 720), 700), 0.55)
    # tissu : trame fine (damier) + mottes
    ch = _n(nt, 'ShaderNodeTexChecker', -800, 600)
    ch.inputs['Scale'].default_value = 170.0
    L.new(obj, ch.inputs['Vector'])
    pats['fabric'] = (mathv('ADD', mathv('MULTIPLY', ch.outputs['Fac'], 0.45, 580), mathv('MULTIPLY', noise(14, 540, 4.0), 0.55, 520), 500), 0.28)
    # marbre : veines ondulées
    # marbre : veines fines et irrégulières sur un fond clair. Une veine est là où un bruit lent passe par sa valeur médiane
    # (|n - 0,5| petit) : des lignes sinueuses, rares, qui se ramifient. Les ondes de la passe 3 faisaient des rayures de camouflage
    # ou de zèbre (guéridon, cheminée, 2026-12-14).
    nv = noise(2.2, 400, 5.0, 0.55, None, 0.6)
    d = mathv('ABSOLUTE', mathv('SUBTRACT', nv, 0.5, 390), None, 380)
    vein = mathv('SUBTRACT', 1.0, mathv('MULTIPLY', d, 28.0, 370), 360, clamp=True)
    pats['marble'] = (mathv('SUBTRACT', 1.0, mathv('ADD', mathv('MULTIPLY', vein, 0.75, 350), mathv('MULTIPLY', noise(9, 340, 3.0), 0.1, 320), 300), 290), 0.22)
    # métal brossé : stries fines dans un sens
    pats['metal'] = (noise(6, 200, 3.0, 0.7, mapping((1.0, 1.0, 90.0), 200)), 0.22)
    # cuir : cellules craquelées
    vo = _n(nt, 'ShaderNodeTexVoronoi', -800, 0, feature='DISTANCE_TO_EDGE')
    vo.inputs['Scale'].default_value = 70.0
    L.new(obj, vo.inputs['Vector'])
    pats['leather'] = (mathv('ADD', mathv('MULTIPLY', mathv('MINIMUM', mathv('MULTIPLY', vo.outputs['Distance'], 6.0, -20), 1.0, -40), 0.6, -60), mathv('MULTIPLY', noise(30, -100, 3.0), 0.4, -120), -140), 0.35)
    # pierre / brique : grain + taches
    pats['stone'] = (mathv('ADD', mathv('MULTIPLY', noise(11, -300, 6.0, 0.6), 0.65, -320), mathv('MULTIPLY', noise(90, -360, 2.0), 0.35, -380), -400), 0.35)
    # tricot : mailles en V (bandes croisées)
    kw = _n(nt, 'ShaderNodeTexWave', -800, -500, wave_type='BANDS', bands_direction='Z', wave_profile='SAW')
    kw.inputs['Scale'].default_value = 60.0
    kw.inputs['Distortion'].default_value = 2.0
    L.new(obj, kw.inputs['Vector'])
    pats['knit'] = (mathv('ADD', mathv('MULTIPLY', kw.outputs['Fac'], 0.6, -520), mathv('MULTIPLY', noise(20, -560, 3.0), 0.4, -580), -600), 0.3)

    # sélection par matière : mod = 1 + amp * (f - 0.5) * 2 ; hauteur = f
    mod = None
    height = None
    cur_mod = 1.0
    cur_h = 0.5
    for name, idx in KINDS.items():
        if not name:
            continue
        f, amp = pats[name]
        is_k = mathv('COMPARE', kind.outputs['Fac'], float(idx), 0, -300)
        is_k_node = is_k
        m = _n(nt, 'ShaderNodeMath', -100, -700 - 40 * idx, operation='COMPARE')
        L.new(kind.outputs['Fac'], m.inputs[0])
        m.inputs[1].default_value = float(idx)
        m.inputs[2].default_value = 0.5
        mk = mathv('ADD', 1.0, mathv('MULTIPLY', mathv('SUBTRACT', f, 0.5, -700 - 40 * idx), 2.0 * amp * pat, -700 - 40 * idx), -700 - 40 * idx)
        mixm = _n(nt, 'ShaderNodeMix', 100, -700 - 40 * idx, data_type='FLOAT')
        L.new(m.outputs[0], mixm.inputs['Factor'])
        if cur_mod is None or isinstance(cur_mod, float):
            mixm.inputs['A'].default_value = cur_mod
        else:
            L.new(cur_mod, mixm.inputs['A'])
        L.new(mk, mixm.inputs['B'])
        cur_mod = mixm.outputs['Result']
        mixh = _n(nt, 'ShaderNodeMix', 100, -1400 - 40 * idx, data_type='FLOAT')
        L.new(m.outputs[0], mixh.inputs['Factor'])
        if isinstance(cur_h, float):
            mixh.inputs['A'].default_value = cur_h
        else:
            L.new(cur_h, mixh.inputs['A'])
        L.new(f, mixh.inputs['B'])
        cur_h = mixh.outputs['Result']
    cm = _n(nt, 'ShaderNodeMix', 900, 300, data_type='RGBA', blend_type='MULTIPLY')
    cm.inputs['Factor'].default_value = 1.0
    L.new(col.outputs['Color'], cm.inputs['A'])
    comb = _n(nt, 'ShaderNodeCombineColor', 700, 300)
    for c in ('Red', 'Green', 'Blue'):
        L.new(cur_mod, comb.inputs[c])
    L.new(comb.outputs['Color'], cm.inputs['B'])
    L.new(cm.outputs['Result'], bsdf.inputs['Base Color'])
    bump = _n(nt, 'ShaderNodeBump', 1100, -200)
    bump.inputs['Strength'].default_value = 0.0
    bump.inputs['Distance'].default_value = 0.01
    L.new(cur_h, bump.inputs['Height'])
    L.new(bump.outputs['Normal'], bsdf.inputs['Normal'])
    bsdf.inputs['Roughness'].default_value = 0.8
    return mat, bump


def _bake(obj, size=256, normal=1.0, ao=0.7, samples=24, ao_dist=0.25, pattern=0.5):
    """Déplie `obj`, cuit couleur + occlusion (+ normal map à demi-taille), remplace sa matière par une matière à images exportable.
    Budget mobile (2026-12-14) : sur le GPU une image prend 4 octets par pixel plus ses mipmaps (512 px = 1,4 Mo, quelle que soit la
    taille du WebP) ; 256 px par défaut, 512 pour une ou deux pièces maîtresses par pièce, jamais plus. Le test de fumée mesure le total."""
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = samples
    scene.cycles.use_denoising = False
    world = bpy.data.worlds.new('w')
    world.use_nodes = True
    world.light_settings.distance = ao_dist
    scene.world = world
    me = obj.data
    # l'attribut `kind` par sommet (la matière de la pièce d'origine)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.012, area_weight=0.4)
    bpy.ops.object.mode_set(mode='OBJECT')
    mat, bump = _pattern_material(pattern)
    me.materials.clear()
    me.materials.append(mat)
    nt = mat.node_tree

    def target(name, noncolor=False, half=False):
        n = max(64, size // 2) if half else size
        img = bpy.data.images.new(name, n, n, alpha=False, float_buffer=False)
        if noncolor:
            img.colorspace_settings.name = 'Non-Color'
        node = nt.nodes.new('ShaderNodeTexImage')
        node.image = img
        nt.nodes.active = node
        return img, node

    # couleur (avec motifs)
    # Non-Color : les couleurs de sommets sont des hex bruts (le moteur n'a pas de gestion des couleurs) ; une image sRGB les
    # réencodait et éclaircissait tout (bordeaux du fauteuil devenu rose, 2026-12-14).
    albedo, n1 = target('albedo', True)
    bpy.ops.object.bake(type='DIFFUSE', pass_filter={'COLOR'}, margin=6, use_clear=True)
    nt.nodes.remove(n1)
    # occlusion
    aoi, n2 = target('ao', True)
    bpy.ops.object.bake(type='AO', margin=6, use_clear=True)
    nt.nodes.remove(n2)
    # normal map (relief des motifs)
    nrm = None
    if normal:
        bump.inputs['Strength'].default_value = normal
        nrm, n3 = target('normal', True, half=True)
        bpy.ops.object.bake(type='NORMAL', normal_space='TANGENT', margin=6, use_clear=True)
        nt.nodes.remove(n3)
    # albedo × occlusion
    a = np.empty(size * size * 4, dtype=np.float32)
    o = np.empty_like(a)
    albedo.pixels.foreach_get(a)
    aoi.pixels.foreach_get(o)
    a = a.reshape(-1, 4)
    o = o.reshape(-1, 4)
    a[:, :3] *= (1.0 - ao + ao * o[:, :1])
    a[:, 3] = 1.0
    final = bpy.data.images.new('gummy_albedo', size, size, alpha=False)
    final.colorspace_settings.name = 'Non-Color'
    final.pixels.foreach_set(a.ravel())
    final.pack()
    final.filepath_raw = ''
    # matière d'export : images seulement
    em = bpy.data.materials.new('gummy_export')
    em.use_nodes = True
    ent = em.node_tree
    bs = ent.nodes['Principled BSDF']
    it = ent.nodes.new('ShaderNodeTexImage')
    it.image = final
    ent.links.new(it.outputs['Color'], bs.inputs['Base Color'])
    bs.inputs['Roughness'].default_value = 0.8
    if nrm is not None:
        nrm.pack()
        nt2 = ent.nodes.new('ShaderNodeTexImage')
        nt2.image = nrm
        nm = ent.nodes.new('ShaderNodeNormalMap')
        ent.links.new(nt2.outputs['Color'], nm.inputs['Color'])
        ent.links.new(nm.outputs['Normal'], bs.inputs['Normal'])
    me.materials.clear()
    me.materials.append(em)
    for im in (albedo, aoi):
        bpy.data.images.remove(im)


_polish_defaults = {}


def export(path, smooth_angle=50, subsurf=0, decimate=None, blend=None, polish=False, soft=False, bake=0, normal=1.0, bake_ao=0.7, pattern=0.5, **kw):
    """Joint tout, applique les modificateurs, lisse, et écrit le .glb (couleurs de sommets, sans matériau)."""
    bpy.ops.object.select_all(action='DESELECT')
    for o in _objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = _objs[0]
    # applique les modificateurs de chaque objet avant la jonction
    for o in _objs:
        bpy.context.view_layer.objects.active = o
        for m in list(o.modifiers):
            bpy.ops.object.modifier_apply(modifier=m.name)
    for o in _objs:
        a = o.data.attributes.new('kind', 'FLOAT', 'POINT')
        k = float(o.get('gummy_kind', 0))
        for i in range(len(o.data.vertices)):
            a.data[i].value = k
    bpy.ops.object.select_all(action='DESELECT')
    for o in _objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = _objs[0]
    bpy.ops.object.join()
    obj = bpy.context.active_object
    obj.name = 'gummy'
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.shade_smooth()
    if subsurf:
        m = obj.modifiers.new('sub', 'SUBSURF')
        m.levels = subsurf
        bpy.ops.object.modifier_apply(modifier=m.name)
    if decimate:
        m = obj.modifiers.new('dec', 'DECIMATE')
        m.ratio = decimate
        bpy.ops.object.modifier_apply(modifier=m.name)
    if soft:
        # corps mou d'une seule peau : volumes fondus, plis légers, un peu d'ombre cuite (fauteuil, coussin, personnage, pâtisserie)
        blend = blend or 0.03
        polish = True
        for k, v in dict(disp=0.006, disp_freq=11.0, ao=0.25, edge=0.3, vary=0.04).items():
            kw.setdefault(k, v)
    if blend:
        _blend(obj, blend)
        bpy.ops.object.shade_smooth()
    if polish:
        opts = dict(_polish_defaults)
        opts.update(kw)
        _polish(obj, **opts)
    if bake:
        _bake(obj, size=bake, normal=normal, ao=bake_ao, pattern=pattern)
    me = obj.data
    me.color_attributes.active_color = me.color_attributes['Col']
    me.color_attributes.render_color_index = me.color_attributes.active_color_index
    bpy.ops.export_scene.gltf(
        filepath=path, export_format='GLB', use_selection=True, export_apply=True, export_yup=True,
        export_materials='EXPORT' if bake else 'NONE', export_vertex_color='NONE' if bake else 'ACTIVE', export_active_vertex_color_when_no_material=True,
        export_normals=True, export_texcoords=bool(bake), export_cameras=False, export_lights=False,
    )
    return len(me.polygons)
