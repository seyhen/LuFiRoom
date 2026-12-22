"""La lampe du tabouret (repère de l'objet interactif, pied à l'origine) : pied tourné de sable, ventre de céramique turquoise à coulure de verre
de mer, collier de corde et de coquillages, col de bois, puis l'armature de rotin de l'abat-jour (cerces et baleines). Le dôme tressé, qui
s'allume, reste dans RattanLamp.tsx (rayon 0,3, base à y = 0,44, aplati à 0,75)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

TURQ, SEAG, SAND, ROPE, ROPE_D, WOOD, CANE, CANE_D = 0x3fb8b0, 0xb6e4d5, 0xf0dbb4, 0xe6d5b0, 0xc4a878, 0xb98a5e, 0xe2b981, 0xb98a52
reset()
lathe('socle', [(0.001, 0), (0.1, 0), (0.108, 0.01), (0.104, 0.026), (0.085, 0.034), (0.001, 0.034)], (0, 0, 0), SAND, seg=30)
o = lathe('ventre', [(0.001, 0.03), (0.076, 0.03), (0.104, 0.05), (0.13, 0.09), (0.138, 0.13), (0.133, 0.17), (0.112, 0.21), (0.082, 0.238), (0.06, 0.252), (0.056, 0.27), (0.001, 0.27)], (0, 0, 0), TURQ, seg=40)
apply_mods(o)
# la coulure d'émail clair, qui descend en gouttes
rows = []
for i in range(7):
    q = i / 6
    row = []
    for j in range(48):
        a = math.tau * j / 48
        low = 0.165 + 0.028 * math.sin(a * 5) + 0.014 * math.sin(a * 3 + 1)
        y = 0.254 + (low - 0.254) * q
        P = [(0.056, 0.27), (0.06, 0.252), (0.082, 0.238), (0.112, 0.21), (0.133, 0.17), (0.138, 0.13), (0.13, 0.09)]
        r = next((r0 + (r1 - r0) * (y0 - y) / (y0 - y1) for (r0, y0), (r1, y1) in zip(P, P[1:]) if y1 <= y <= y0), 0.1)
        r += 0.005 if i < 6 else -0.002
        row.append((math.cos(a) * r, y, math.sin(a) * r))
    rows.append(row)
grid('coulure', rows, SEAG, cap0=False, cap1=False)
for k in range(3):
    torus('collier', 0.06 + 0.002 * (k == 1), 0.0095, (0, 0.262 + k * 0.015, 0), ROPE if k % 2 else ROPE_D, seg=26, minor=7)
st = mark()
for k in range(5):
    a = 0.785 + (k - 2) * 0.42
    s2 = mark()
    scallop((0, 0, 0), 0.025, 0xfde7da if k % 2 else 0xf7c3b4, 0xf08a76, rot=(PI2 - 0.55, 0, 0), ribs=5)
    xf(s2, (0, 0, 0.108), (0, 0, 0))
    xf(s2, (0, 0.222, 0), (0, a, 0))
lathe('goulot', [(0.001, 0.262), (0.056, 0.262), (0.05, 0.285), (0.026, 0.296), (0.001, 0.296)], (0, 0, 0), WOOD, seg=24)
cyl('col', 0.02, 0.17, (0, 0.37, 0), WOOD, seg=16, bevel=0.004)
ell('noeud', (0.032, 0.022, 0.032), (0, 0.34, 0), WOOD, seg=18)
ell('douille', (0.034, 0.03, 0.034), (0, 0.425, 0), 0xe6b95a, seg=18)
# l'armature de l'abat-jour
R, S = 0.305, 0.75
braid('cerce', R + 0.004, 0.442, 0.018, CANE, CANE_D, turns=30)
torus('cerce2', R * math.cos(0.62) + 0.002, 0.009, (0, 0.44 + R * S * math.sin(0.62), 0), CANE_D, seg=36, minor=6)
torus('cerce3', R * math.cos(1.1) + 0.002, 0.009, (0, 0.44 + R * S * math.sin(1.1), 0), CANE_D, seg=30, minor=6)
for k in range(12):
    a = math.tau * k / 12
    tube('baleine', [(math.cos(a) * math.cos(b) * R, 0.442 + math.sin(b) * R * S, math.sin(a) * math.cos(b) * R) for b in (0.02, 0.4, 0.8, 1.15, 1.45)], 0.0095, CANE, seg=6, steps=2)
ell('faite', (0.05, 0.02, 0.05), (0, 0.44 + R * S, 0), CANE_D, seg=18)
ell('bouton', (0.024, 0.026, 0.024), (0, 0.44 + R * S + 0.028, 0), WOOD, seg=16)
vc('lampbase', ao=0.35, ao_dist=0.1, decimate=0.7)
