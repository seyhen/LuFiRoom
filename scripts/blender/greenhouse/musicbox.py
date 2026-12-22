"""La boîte à musique, sans ce qui bouge (repère du coffret, avant l'échelle 1,5 du TSX ; le cylindre à picots, la danseuse et la clé
restent en TSX) : un coffret de bois verni sur quatre pieds en boule, coins de laiton, filets et rinceaux de marqueterie claire, le
couvercle ouvert vers l'arrière avec son miroir ovale et ses charnières, le peigne de laiton et ses dents, les deux paliers du
cylindre, le pivot de la danseuse, le fermoir et une petite plaque gravée."""
import os
from _lib import *
reset()
LAC, LAC_D, INL = 0x6e3a26, 0x56301e, 0xe2bf8a
rbox('coffret', (0.34, 0.09, 0.24), (0, 0.055, 0), LAC, r=0.02, seg=4, kind='wood')
rbox('socle', (0.36, 0.02, 0.26), (0, 0.016, 0), LAC_D, r=0.009, seg=3, kind='wood')
for sx in (-1, 1):
    for sz in (-1, 1):
        ell('pied', (0.018, 0.012, 0.018), (sx * 0.15, 0.004, sz * 0.1), BRASS, seg=10, kind='metal')
        ell('coin', (0.016, 0.03, 0.016), (sx * 0.168, 0.06, sz * 0.118), BRASS, seg=10, kind='metal')
rbox('plateau', (0.35, 0.012, 0.25), (0, 0.104, 0), INL, r=0.006, seg=2, kind='wood')
rbox('fond', (0.3, 0.004, 0.2), (0, 0.111, 0), 0x3f7a5e, r=0.002, seg=1, kind='fabric')
# la marqueterie : un filet clair sur la façade (+z) et le flanc (+x), un rinceau en ovale
rbox('filet', (0.3, 0.008, 0.004), (0.0, 0.085, 0.1215), INL, r=0.002, seg=1)
rbox('filet', (0.3, 0.008, 0.004), (0.0, 0.03, 0.1215), INL, r=0.002, seg=1)
torus('rinceau', 0.022, 0.004, (0.0, 0.058, 0.121), INL, rot=(PI / 2, 0, 0), seg=18, minor=4)
rbox('filet', (0.004, 0.008, 0.2), (0.1715, 0.085, 0), INL, r=0.002, seg=1)
rbox('filet', (0.004, 0.008, 0.2), (0.1715, 0.03, 0), INL, r=0.002, seg=1)
rbox('plaque', (0.004, 0.022, 0.06), (0.1725, 0.058, 0), BRASS, r=0.003, seg=2, kind='metal')
rbox('fermoir', (0.012, 0.03, 0.03), (0.176, 0.098, 0), BRASS, r=0.005, seg=2, kind='metal')
# le couvercle ouvert : il monte depuis les charnières de l'arrière, un peu renversé ; dedans un miroir ovale cerclé de laiton
import math as _m
a = 1.8
def lid(u, v, w=0.0):
    """Un point du couvercle : u le long (de la charnière vers le haut), v en profondeur, w l'épaisseur (vers l'intérieur, +x)."""
    return (-0.17 + _m.cos(a) * u + _m.sin(a) * w, 0.112 + _m.sin(a) * u - _m.cos(a) * w * 1, v)
rbox('couvercle', (0.2, 0.022, 0.25), lid(0.1, 0), LAC, r=0.01, seg=3, rot=(0, 0, a), kind='wood')
rbox('couvercle_f', (0.17, 0.006, 0.21), lid(0.1, 0, 0.013), INL, r=0.003, seg=2, rot=(0, 0, a), kind='wood')
ell('miroir', (0.065, 0.004, 0.085), lid(0.1, 0, 0.018), 0xc8d2d8, rot=(0, 0, a), seg=24, kind='metal')
torus('cadre', 0.07, 0.005, lid(0.1, 0, 0.018), BRASS, rot=(0, 0, a), seg=28, minor=5, kind='metal')
for z in (-0.08, 0.08):
    cyl('charniere', 0.008, 0.035, (-0.17, 0.112, z), BRASS, rot=(PI / 2, 0, 0), seg=10, kind='metal')
# le mouvement : la platine, les deux paliers du cylindre (le cylindre tourne en TSX à y = 0,145), le peigne et ses dents
rbox('platine', (0.26, 0.008, 0.13), (-0.02, 0.117, 0.0), 0xb88a36, r=0.004, seg=2, kind='metal')
for x in (-0.125, 0.085):
    rbox('palier', (0.012, 0.04, 0.03), (x, 0.135, -0.03), BRASS, r=0.005, seg=2, kind='metal')
rbox('peigne', (0.2, 0.012, 0.04), (-0.02, 0.126, 0.06), 0xd8aa4a, r=0.004, seg=2, kind='metal')
for i in range(12):
    link('dent', (-0.11 + i * 0.016, 0.131, 0.05), (-0.11 + i * 0.016, 0.131, 0.012), 0.0035, 0xe2b860, r1=0.0028, seg=6)
for x in (-0.1, 0.06):
    ell('vis', (0.008, 0.005, 0.008), (x, 0.134, 0.07), STEEL, seg=8)
# le pivot de la danseuse
cyl('pivot', 0.032, 0.012, (0.07, 0.124, -0.04), BRASS, seg=18, kind='metal')
torus('pivot_b', 0.03, 0.004, (0.07, 0.131, -0.04), 0xe2b860, seg=18, minor=4)
print('musicbox', export(os.path.join(OUT, 'musicbox.glb'), bake=256, bake_ao=0.35, normal=0.6, pattern=0.35), 'faces')
