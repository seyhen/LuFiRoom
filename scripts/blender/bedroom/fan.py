"""Le ventilateur de bureau (voir docs/FAN.md), en trois modèles car il bouge : fan_base (socle, fil, pied ; repère : le pied),
fan_head (moteur, grille en marguerite ; repère : la rotule de la tête, la grille vers +z) et fan_blades (l'hélice à quatre pétales ;
repère : son axe). Les touches, le témoin et les rubans restent dans le TSX. Couleurs de sommets, posés avec B.vinyl."""
from _lib import *

BT, BD, BL = 0xf6d071, 0xe2b34a, 0xfbe3a2
R = 0.25

# --- le socle : un galet bombé à jonc crème, le pied, sa bague, le fil qui file vers le mur
reset()
lathe('socle', [(0.001, 0), (0.185, 0), (0.205, 0.012), (0.207, 0.03), (0.192, 0.052), (0.14, 0.074), (0.07, 0.092), (0.001, 0.096)], (0, 0, 0), BT, seg=44)
torus('socle_jonc', 0.2, 0.012, (0, 0.03, 0), CREAM, seg=44, minor=8)
for i in range(4):
    a = i * PI2 + PI / 4
    ell('patin', (0.03, 0.012, 0.03), (0.15 * math.cos(a), 0.004, 0.15 * math.sin(a)), PLUM, seg=10)
lathe('pied', [(0.001, 0.06), (0.062, 0.075), (0.045, 0.10), (0.031, 0.15), (0.029, 0.24), (0.036, 0.30), (0.03, 0.33), (0.001, 0.335)], (0, 0, 0), CREAM, seg=24)
torus('pied_bague', 0.034, 0.012, (0, 0.215, 0), BD, seg=22, minor=8)
ell('rotule', (0.047, 0.047, 0.047), (0, 0.345, 0), BD, seg=20)
cord = [(0, 0.02, -0.17), (-0.05, 0.013, -0.24), (-0.13, 0.013, -0.27), (-0.22, 0.013, -0.25), (-0.30, 0.013, -0.28), (-0.35, 0.03, -0.33), (-0.36, 0.07, -0.37)]
tube('fil', cord, 0.012, 0x5d4a70, seg=6)
dome('coeur', heart_pts(0.026), 0.008, Grp((-0.05, 0.078, 0.108), -0.42, -1.0), 0xf08fae, back=False, rings=2)
finish_v('fan_base')

# --- la tête : coque de moteur en œuf, molette, cage à barreaux courbes, marguerite centrale
reset()
ell('moteur', (0.105, 0.105, 0.125), (0, 0, -0.085), BT, seg=28)
torus('moteur_jonc', 0.1, 0.012, (0, 0, -0.10), CREAM, rot=(PI2, 0, 0), seg=30, minor=8)
cyl('capot', 0.075, 0.05, (0, 0, -0.185), BD, rot=(PI2, 0, 0), r_top=0.05, seg=24, bevel=0.012)
for a in (0.5, 1.0, 1.5, 2.0, 2.5):
    rbox('ouie', (0.012, 0.045, 0.010), (0.106 * math.cos(a) * 0.86, 0.106 * math.sin(a) * 0.86, -0.145), BD, r=0.004, rot=(0, 0, a - PI2), seg=2)
cyl('molette_t', 0.012, 0.10, (0.07, -0.05, -0.06), BD, rot=(0, 0, PI2), seg=10)
cyl('molette', 0.03, 0.026, (0.125, -0.05, -0.06), CREAM, rot=(0, 0, PI2), seg=16, bevel=0.007)
torus('anneau', R, 0.024, (0, 0, 0.055), BT, rot=(PI2, 0, 0), seg=48, minor=12)
torus('anneau_d', R - 0.012, 0.012, (0, 0, -0.022), BD, rot=(PI2, 0, 0), seg=40, minor=8)
torus('anneau_i', R * 0.52, 0.0095, (0, 0, 0.118), BL, rot=(PI2, 0, 0), seg=32, minor=6)
# les barreaux : ils partent du bord, se bombent vers l'avant et rejoignent la marguerite
for i in range(16):
    a = i * math.tau / 16
    c, s = math.cos(a), math.sin(a)
    tube('barreau', [(r * c, r * s, z) for r, z in ((R - 0.004, 0.06), (R * 0.92, 0.088), (R * 0.72, 0.112), (R * 0.48, 0.12), (0.05, 0.124))], 0.0072, BL, seg=5, cap=False)
for i in range(8):
    a = i * math.tau / 8 + 0.2
    c, s = math.cos(a), math.sin(a)
    tube('barreau_d', [(r * c, r * s, z) for r, z in ((R - 0.012, -0.02), (R * 0.7, -0.05), (0.09, -0.058))], 0.007, BD, seg=5, cap=False)
for i in range(7):
    a = i * math.tau / 7 + 0.2
    ell('petale', (0.032, 0.022, 0.012), (0.046 * math.cos(a), 0.046 * math.sin(a), 0.130), CREAM, rot=(0, 0, a), seg=12)
ell('coeur', (0.028, 0.028, 0.018), (0, 0, 0.137), 0xf6aec6, seg=16)
finish_v('fan_head')

# --- l'hélice : quatre pétales vrillés, alternés crème et rose pâle, et leur moyeu
reset()
for i in range(4):
    a = i * PI2

    def pet(u, v, a=a, s=1):
        r, w = 0.03 + 0.185 * v, (u - 0.5) * 2
        wd = 0.082 * math.sin(PI * min(1, 0.16 + 0.835 * v)) ** 0.6
        x, z = w * wd, -w * 0.034 * (1 - 0.4 * v) + 0.012 * (1 - w * w)
        return (x * math.cos(a) - r * math.sin(a), x * math.sin(a) + r * math.cos(a), z)
    top = [[pet(u / 8, v / 8) for v in range(9)] for u in range(9)]
    verts = [p for row in top for p in row] + [(x, y, z - 0.012) for row in top for x, y, z in row]
    faces, N = [], 81
    for u in range(8):
        for v in range(8):
            q = [u * 9 + v, (u + 1) * 9 + v, (u + 1) * 9 + v + 1, u * 9 + v + 1]
            faces += [q, [k + N for k in q[::-1]]]
    rim = [v for v in range(9)] + [u * 9 + 8 for u in range(1, 9)] + [72 + v for v in range(7, -1, -1)] + [u * 9 for u in range(7, 0, -1)]
    for k in range(len(rim)):
        p, q = rim[k], rim[(k + 1) % len(rim)]
        faces.append([p, q, q + N, p + N])
    raw('pale', verts, faces, 0xfffaf6 if i % 2 else 0xfbd6e2, r=0.0)
cyl('moyeu', 0.047, 0.06, (0, 0, 0), CREAM, rot=(PI2, 0, 0), r_top=0.036, seg=22, bevel=0.010)
finish_v('fan_blades')
