"""Amphenol STEP to STL: python3 step_to_stl.py MUSBRM5C1M0.stp MUSBR-M5C1_raw.stl (needs build123d)."""
import sys
from build123d import import_step, export_stl, Mesher
s = import_step(sys.argv[1])
bb = s.bounding_box()
print('bbox', [round(v,3) for v in (bb.min.X,bb.min.Y,bb.min.Z,bb.max.X,bb.max.Y,bb.max.Z)])
sols = s.solids(); print('solids', len(sols), 'volume', round(s.volume,1))
export_stl(s, sys.argv[2], tolerance=0.01, angular_tolerance=0.1)
