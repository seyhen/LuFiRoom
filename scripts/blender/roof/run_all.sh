#!/bin/bash
# régénère, compresse puis prévisualise (une cuisson à la fois)
S=/tmp/claude-0/-home-user-LuFiRoom/0158f348-d716-5d82-a05e-f2f07a7a3c85/scratchpad
PY=$S/bvenv/bin/python
cd /home/user/LuFiRoom
for o in "$@"; do
  nice -n 10 $PY scripts/blender/roof/$o.py > $S/roof-$o.log 2>&1
  for f in $(ls -t public/models/roof/*.glb | head -8); do :; done
done
echo done > $S/roof-run.done
