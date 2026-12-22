"""Le lave-linge n° 3, porte grande ouverte : la caisse, le joint du tambour vide, la porte pivotée sur ses charnières, la chaussette rayée
qui pend du joint. Le verre de la porte, le fond du tambour et le bandeau peint restent dans Machines.tsx. Façade vers +x."""
import os
from _machine import *
machine(0.86, port=(0.2, 0.06, 0.4), door='open')
n = export(os.path.join(OUT, 'washeropen.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('washeropen', n)
