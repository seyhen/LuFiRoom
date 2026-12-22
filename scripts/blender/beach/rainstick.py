"""Le bâton de pluie (repère du bâton, long de 1,1 le long de y, qui bascule autour de l'origine) : un bambou à noeuds renflés, les bandes peintes
corail, turquoise et marine, des points clairs, les épines en spirale, le cordon noué au milieu, deux bouchons de bois. Couleurs de sommets."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _kit import *

CANE, CANE_D, CORAL, TURQ, NAVY, CREAM, WOOD, ROPE, ROPE_D = 0xe2b981, 0xb98a52, 0xf08a76, 0x3fb8b0, 0x2f4a6b, 0xfff4e0, 0xa8784e, 0xe6d5b0, 0xc4a878
reset()
NODES = (-0.4, -0.2, 0.2, 0.4)
rows, ys = [], []
y = -0.54
while y <= 0.5401:
    ys.append(y)
    y += 0.02
for y in ys:
    r = 0.07 + sum(0.012 * math.exp(-((y - n) / 0.012) ** 2) for n in NODES) - 0.004 * math.cos(y * math.tau / 0.2)
    rows.append([(math.cos(math.tau * j / 24) * r, y, math.sin(math.tau * j / 24) * r) for j in range(24)])
def paint(i, j):
    y = (ys[i] + ys[min(i + 1, len(ys) - 1)]) / 2
    a = abs(y)
    if 0.44 < a < 0.52:
        return CORAL
    if 0.24 < a < 0.36:  # un zigzag turquoise sur crème, entre deux filets marine
        if a < 0.262 or a > 0.342:
            return NAVY
        z = abs(((j / 24 * 6) % 1) * 2 - 1)
        return TURQ if (a - 0.262) / 0.08 < 0.2 + 0.6 * z else CREAM
    return mix(CANE, CANE_D, 0.25 * (0.5 + 0.5 * math.sin(j * 2.3)) + (0.35 if any(abs(y - n) < 0.014 for n in NODES) else 0))
grid('bambou', rows, CANE, paint=paint)
for s in (-1, 1):
    lathe('bouchon', [(0.001, 0), (0.074, 0), (0.08, 0.012), (0.078, 0.03), (0.055, 0.05), (0.03, 0.058), (0.001, 0.06)], (0, s * 0.535, 0), WOOD, rot=(0 if s > 0 else PI, 0, 0), seg=24)
    torus('jonc', 0.077, 0.012, (0, s * 0.525, 0), CREAM, seg=28, minor=8)
    for k in range(10):
        a = math.tau * k / 10
        ell('point', (0.009, 0.009, 0.009), (math.cos(a) * 0.0715, s * 0.48, math.sin(a) * 0.0715), CREAM, seg=8)
for k in range(26):  # les épines plantées en spirale : de petites têtes rondes
    a, y = k * 0.75, -0.18 + 0.36 * k / 25
    if abs(y) > 0.055:
        ell('epine', (0.008, 0.008, 0.008), (math.cos(a) * 0.069, y, math.sin(a) * 0.069), WOOD, seg=8)
for k in range(5):
    torus('cordon', 0.077, 0.0105, (0, -0.036 + k * 0.018, 0), ROPE if k % 2 else ROPE_D, seg=26, minor=7)
ell('noeud', (0.026, 0.022, 0.02), (0.03, 0.0, 0.085), ROPE, seg=12)
vc('rainstick', ao=0.3, ao_dist=0.08, decimate=0.65)
