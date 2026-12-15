"""La caisse d'un sèche-linge de la colonne (hauteur 0,82). Façade vers +x."""
import os
from _machine import *
machine(0.82)
n = export(os.path.join(OUT, 'dryer.glb'), bake=int(os.environ.get('BAKE', '256')), bake_ao=0.35, normal=0.3, pattern=0.3)
print('dryer', n)
