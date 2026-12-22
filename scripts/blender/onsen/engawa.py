"""Ce qui est posé sur l'engawa (repère du monde de la pièce ; le plancher est à y 0,42) : l'andon (lanterne de papier sur pied : socle
tourné, montants, cerclages, chapeau à deux dalles ; le papier qui s'allume reste un `Part` dans le TSX, une boîte de 0,2 × 0,4 × 0,2 au
centre), le bonsaï de pin dans son bac émaillé bleu sur sa planchette, le zabuton capitonné, et le yukata plié avec sa ceinture et sa
serviette. Le plateau de thé et le shamisen sont d'autres modèles."""
from _lib import *

reset()
D = 0.423
# ----- l'andon
g = Grp((-2.5, D, 1.32), ry=0.2)
lathe('andon_pied', [(0.0001, 0), (0.13, 0), (0.142, 0.014), (0.136, 0.032), (0.1, 0.046), (0.0001, 0.046)], g.p((0, 0, 0)), CEDAR, seg=20, kind='wood')
for x, z in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    rbox('andon_montant', (0.026, 0.47, 0.026), g.p((x * 0.112, 0.275, z * 0.112)), CEDAR, r=0.008, rot=g.r(), seg=2, kind='wood_v')
for y in (0.06, 0.265, 0.47):
    for sx, sz, w, d in ((0, 1, 0.25, 0.022), (0, -1, 0.25, 0.022), (1, 0, 0.022, 0.25), (-1, 0, 0.022, 0.25)):
        rbox('andon_cercle', (w, 0.02, d), g.p((sx * 0.112, y, sz * 0.112)), CEDAR, r=0.007, rot=g.r(), seg=2, kind='wood')
# le chapeau : deux dalles et un bouton, l'anse de fer
rbox('andon_chapeau', (0.3, 0.035, 0.3), g.p((0, 0.505, 0)), CEDAR, r=0.014, rot=g.r(), seg=3, kind='wood')
rbox('andon_chapeau2', (0.2, 0.035, 0.2), g.p((0, 0.537, 0)), 0x5d4334, r=0.014, rot=g.r(), seg=3, kind='wood')
ell('andon_bouton', (0.03, 0.026, 0.03), g.p((0, 0.57, 0)), HINOKI, seg=12)
torus('andon_anse', 0.06, 0.008, g.p((0, 0.6, 0)), IRON, rot=g.r((PI2, 0, 0)), seg=16, minor=6, kind='metal')
# ----- le bonsaï
g = Grp((-2.52, D, -2.42), ry=0.5)
rbox('bonsai_planche', (0.38, 0.02, 0.3), g.p((0, 0.01, 0)), HINOKI, r=0.008, rot=g.r(), seg=2, kind='wood')
lathe('bonsai_bac', [(0.0001, 0), (0.1, 0), (0.12, 0.012), (0.15, 0.04), (0.158, 0.075), (0.152, 0.092), (0.14, 0.09), (0.135, 0.075), (0.0001, 0.072)],
      g.p((0, 0.02, 0)), 0x2f5f8a, rot=g.r(), seg=28)
for a in (0.6, 2.2, 3.8, 5.4):
    rbox('bonsai_pied', (0.035, 0.022, 0.035), g.p((math.cos(a) * 0.1, 0.014, math.sin(a) * 0.08)), 0x26507a, r=0.008, rot=g.r(), seg=2)
ell('bonsai_mousse', (0.13, 0.016, 0.1), g.p((0, 0.092, 0)), MOSS_D, rot=g.r(), seg=18, kind='fabric')
ell('bonsai_mousse2', (0.05, 0.02, 0.04), g.p((0.07, 0.1, 0.03)), MOSS, rot=g.r(), seg=10, kind='fabric')
tube('bonsai_tronc', [g.p(p) for p in ((0, 0.08, 0), (0.03, 0.16, 0.01), (-0.02, 0.23, 0.0), (0.035, 0.29, -0.01), (0.055, 0.35, 0))], 0.03, 0.016, 0x4a3a30, seg=9, kind='wood_v')
tube('bonsai_branche', [g.p(p) for p in ((0.0, 0.2, 0), (-0.08, 0.23, 0.01), (-0.16, 0.21, 0.02))], 0.014, 0.008, 0x4a3a30, seg=7, kind='wood_v')
tube('bonsai_branche2', [g.p(p) for p in ((0.03, 0.29, -0.01), (0.1, 0.31, -0.04), (0.15, 0.3, -0.06))], 0.011, 0.007, 0x4a3a30, seg=7, kind='wood_v')
# les nuages d'aiguilles : chacun trois coussins aplatis, plus clairs dessus
for (x, y, z, w), c in zip(((0.055, 0.37, 0, 0.13), (-0.17, 0.235, 0.02, 0.1), (0.16, 0.32, -0.06, 0.08), (-0.03, 0.3, -0.05, 0.08)), (0x5f9466, 0x4a7c58, 0x5f9466, 0x4a7c58)):
    ell('pin', (w, w * 0.42, w * 0.85), g.p((x, y, z)), c, rot=g.r(), seg=16, kind='knit')
    ell('pin_haut', (w * 0.7, w * 0.3, w * 0.6), g.p((x + 0.01, y + w * 0.22, z)), 0x76a874, rot=g.r(), seg=14, kind='knit')
# ----- le zabuton : un matelas carré capitonné, sa couture, le nœud au centre, quatre glands aux coins
g = Grp((-2.45, D, -0.62), ry=0.12)
rbox('zabuton', (0.6, 0.08, 0.6), g.p((0, 0.04, 0)), INDIGO, r=0.04, rot=g.r(), seg=5, kind='fabric')
rbox('zabuton_dessus', (0.52, 0.03, 0.52), g.p((0, 0.072, 0)), 0x3a4c80, r=0.014, rot=g.r(), seg=3, kind='fabric')
ell('zabuton_noeud', (0.03, 0.016, 0.03), g.p((0, 0.09, 0)), 0xc23a3a, rot=g.r(), seg=12, kind='fabric')
for sx in (-1, 1):
    for sz in (-1, 1):
        ell('zabuton_gland', (0.02, 0.016, 0.02), g.p((sx * 0.3, 0.05, sz * 0.3)), 0xc23a3a, rot=g.r(), seg=10, kind='fabric')
# ----- le yukata plié, sa ceinture rouge, la serviette blanche, un éventail (uchiwa) posé à côté
g = Grp((-2.5, D, 0.65), ry=0.2)
rbox('yukata', (0.52, 0.064, 0.4), g.p((0, 0.032, 0)), 0x6f86c4, r=0.026, rot=g.r(), seg=4, kind='fabric')
for k in range(5):
    rbox('yukata_motif', (0.06, 0.004, 0.06), g.p((-0.18 + k * 0.09, 0.066, 0.12 - (k % 2) * 0.22)), 0xf4efe6, r=0.002, rot=g.r((0, 0.785, 0)), seg=1)
rbox('yukata_col', (0.48, 0.05, 0.38), g.p((0, 0.088, 0)), 0xf4efe6, r=0.022, rot=g.r(), seg=4, kind='fabric')
rbox('obi', (0.4, 0.03, 0.34), g.p((0, 0.124, 0.01)), 0xc23a3a, r=0.014, rot=g.r(), seg=3, kind='fabric')
rbox('serviette', (0.34, 0.04, 0.28), g.p((0, 0.158, 0)), 0xfbf8f2, r=0.016, rot=g.r(), seg=3, kind='fabric')
rbox('serviette_bande', (0.342, 0.012, 0.05), g.p((0, 0.16, 0.08)), INDIGO, r=0.005, rot=g.r(), seg=1, kind='fabric')
u = Grp((-2.22, D, 0.98), ry=-0.6)
ell('uchiwa', (0.13, 0.008, 0.12), u.p((0, 0.008, 0)), 0xf7f0df, rot=u.r(), seg=20)
ell('uchiwa_rond', (0.06, 0.006, 0.06), u.p((0.02, 0.014, 0.01)), 0xd8402e, rot=u.r(), seg=16)
rbox('uchiwa_manche', (0.02, 0.014, 0.16), u.p((0, 0.008, 0.2)), BAMBOO, r=0.006, rot=u.r(), seg=2, kind='wood_v')
save('engawa', bake=256)
