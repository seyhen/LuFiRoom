"""Régénère les modèles d'une pièce : python scripts/blender/build.py cafe [objet ...] [--all]

Lance chaque scripts/blender/<pièce>/<objet>.py (les fichiers qui commencent par « _ » et les bibliothèques sont ignorés), en parallèle,
puis compresse les .glb de public/models/<pièce>/ (meshopt, voir docs/BLENDER.md). Il faut un Python avec `bpy` (pip install bpy)
et Node (npx @gltf-transform/cli).
"""
import concurrent.futures as cf
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
LIBS = {'corner_lib.py'}


def run(script):
    r = subprocess.run([sys.executable, script], capture_output=True, text=True)
    return script, r.returncode, (r.stdout + r.stderr)[-400:]


def compress(src, dst):
    r = subprocess.run(['npx', '--yes', '@gltf-transform/cli@4', 'optimize', src, dst, '--compress', 'meshopt', '--simplify', 'false', '--texture-compress', 'webp'], capture_output=True, text=True, shell=os.name == 'nt')
    return dst, r.returncode


def main():
    room = sys.argv[1]
    every = '--all' in sys.argv
    only = {a for a in sys.argv[2:] if a != '--all'}
    import time
    start = time.time()
    d = os.path.join(HERE, room)
    scripts = [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith('.py') and not f.startswith('_') and f not in LIBS and (not only or f[:-3] in only)]
    out = os.path.join(ROOT, 'public', 'models', room)
    os.makedirs(out, exist_ok=True)
    before = set(os.listdir(out))
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for s, code, log in ex.map(run, scripts):
            print(('ok    ' if code == 0 else 'ECHEC ') + os.path.basename(s))
            if code:
                print(log)
    # Ne recompresse que les modèles que les scripts viennent d'écrire : recompresser un .glb déjà compressé réencode ses images WebP
    # (perte à chaque passage). `--all` recompresse tout (après une retouche à la main des .glb, par exemple `gltf-transform resize`).
    glbs = [f for f in sorted(os.listdir(out)) if f.endswith('.glb') and (every or os.path.getmtime(os.path.join(out, f)) >= start)]
    tmp = tempfile.mkdtemp()
    try:
        raw = {f: os.path.join(tmp, f) for f in glbs}
        for f in glbs:
            shutil.copy(os.path.join(out, f), raw[f])
        with cf.ThreadPoolExecutor(max_workers=4) as ex:
            for dst, code in ex.map(lambda f: compress(raw[f], os.path.join(out, f)), glbs):
                if code:
                    print('ECHEC compression', dst)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    allg = [f for f in os.listdir(out) if f.endswith('.glb')]
    print(len(glbs), 'compressés ;', len(allg), 'modèles,', round(sum(os.path.getsize(os.path.join(out, f)) for f in allg) / 1e6, 2), 'Mo')


if __name__ == '__main__':
    main()
