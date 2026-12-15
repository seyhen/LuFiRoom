"""Le lave-linge de la laverie (caisse seule : le hublot, le tambour et le linge sont dans Machines.tsx). Façade vers +x."""
import os
from _machine import *
machine(0.86)
n = export(os.path.join(OUT, 'washer.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('washer', n)
