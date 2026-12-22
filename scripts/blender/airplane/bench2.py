"""Le bloc de deux sièges de l'autre côté de l'allée (D, E), voir _seat.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _seat import bench
bench([1.62, 2.5], 'bench2', 512)
