"""La pendule de gare au mur du fond (texture 128) : platine murale et sa console, lunette de laiton moulurée, cadran crème, douze
repères (les quarts plus gros), aiguilles, contre-poids de la trotteuse, écrou central. Repère : le centre du cadran contre le mur, face +z."""
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from _lib import *

reset()
rbox('platine', (0.12, 0.42, 0.02), (0, 0, 0.0), MAHO_D, r=0.01, seg=2, kind='wood')
lathe('boitier', [(0.001, 0), (0.15, 0), (0.165, 0.012), (0.168, 0.04), (0.158, 0.05), (0.14, 0.046), (0.001, 0.046)], (0, 0, 0.012), BR, rot=(PI2, 0, 0), seg=36, kind='metal')
cyl('cadran', 0.138, 0.008, (0, 0, 0.056), CREAM_W, rot=(PI2, 0, 0), seg=36, kind='stone')
torus('lunette', 0.142, 0.012, (0, 0, 0.06), GOLD, rot=(PI2, 0, 0), seg=36, minor=6, kind='metal')
for i in range(12):
    a = i * math.tau / 12
    big = i % 3 == 0
    rbox('repere', (0.016 if big else 0.009, 0.034 if big else 0.02, 0.004), (math.sin(a) * 0.105, math.cos(a) * 0.105, 0.061), INK, r=0.002, rot=(0, 0, -a), seg=1)
rbox('heure', (0.013, 0.075, 0.004), (-0.022, 0.022, 0.064), INK, r=0.004, rot=(0, 0, 0.7), seg=2)
rbox('minute', (0.009, 0.11, 0.004), (0.03, 0.03, 0.067), INK, r=0.003, rot=(0, 0, -0.55), seg=2)
rbox('trotteuse', (0.004, 0.12, 0.003), (0.0, -0.03, 0.07), ROSE_D, r=0.0015, rot=(0, 0, 0.0), seg=1)
ell('contrepoids', (0.012, 0.012, 0.004), (0, -0.075, 0.07), ROSE_D, seg=8)
ell('ecrou', (0.012, 0.012, 0.008), (0, 0, 0.073), BR, seg=8, kind='metal')
save('clock', 128)
