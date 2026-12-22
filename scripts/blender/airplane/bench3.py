"""Le bloc de trois sièges du flanc (A hublot, B, C couloir), voir _seat.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _seat import bench
bench([-2.3, -1.42, -0.54], 'bench3', 512)
