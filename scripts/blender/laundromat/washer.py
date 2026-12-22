"""Le lave-linge de la laverie : la caisse et son hublot fixe (cadre, joint, bague chromée, poignée, charnières). Le verre, le tambour, le
linge et le bandeau peint restent dans Machines.tsx. Façade vers +x."""
import os
from _machine import *
machine(0.86, port=(0.2, 0.06, 0.4))
n = export(os.path.join(OUT, 'washer.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('washer', n)
