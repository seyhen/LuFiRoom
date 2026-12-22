"""Régénère les modèles d'une pièce : python scripts/blender/build.py cafe [objet ...] [--all]

Lance chaque scripts/blender/<pièce>/<objet>.py (les fichiers qui commencent par « _ » et les bibliothèques sont ignorés), en parallèle,
puis compresse les .glb de public/models/<pièce>/ (meshopt, voir docs/BLENDER.md). Il faut un Python avec `bpy` (pip install bpy)
et Node (npx @gltf-transform/cli).

Les textures : BAKE n'a pas le même sens d'une pièce à l'autre (un interrupteur dans les unes, une taille en pixels dans les autres). Ne le pose
pas : ce script le règle pour chaque modèle. Et un modèle qui avait une texture et ressort sans elle (ou en un pixel) est remis comme avant.
"""
import concurrent.futures as cf
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
LIBS = {'corner_lib.py'}
SWITCH = {'bedroom', 'cafe', 'oasis', 'onsen', 'submarine', 'train', 'treehouse'}  # `BK(taille)` : sans BAKE=1, pas de texture


def bake_env(script):
    """L'environnement d'un script : BAKE=1 là où c'est un interrupteur, rien là où c'est une taille (BAKE=1 y ferait une texture d'un pixel)."""
    env = dict(os.environ)
    sized = "int(os.environ.get('BAKE'" in open(script, encoding='utf-8').read()
    if os.path.basename(os.path.dirname(script)) in SWITCH and not sized:
        env.setdefault('BAKE', '1')
    elif env.get('BAKE') == '1':
        del env['BAKE']
    return env


def image_bytes(path):
    """Le poids de la plus grosse image d'un .glb (0 s'il n'en a pas)."""
    with open(path, 'rb') as f:
        f.seek(12)
        n, = struct.unpack('<I', f.read(4))
        f.read(4)
        g = json.loads(f.read(n))
    views = g.get('bufferViews', [])
    return max((views[i['bufferView']]['byteLength'] for i in g.get('images', []) if 'bufferView' in i), default=0)


def run(script):
    r = subprocess.run([sys.executable, script], capture_output=True, text=True, env=bake_env(script))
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
    old = tempfile.mkdtemp()
    for f in os.listdir(out):
        if f.endswith('.glb'):
            shutil.copy2(os.path.join(out, f), os.path.join(old, f))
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
    lost = [f for f in glbs if os.path.exists(os.path.join(old, f)) and image_bytes(os.path.join(out, f)) < image_bytes(os.path.join(old, f)) * 0.1]
    for f in lost:
        shutil.copy2(os.path.join(old, f), os.path.join(out, f))
        print('ECHEC', f, ': sa texture a disparu, ancien modèle remis (si c\'est voulu, supprime le .glb puis relance)')
    shutil.rmtree(old, ignore_errors=True)
    allg = [f for f in os.listdir(out) if f.endswith('.glb')]
    print(len(glbs), 'compressés ;', len(allg), 'modèles,', round(sum(os.path.getsize(os.path.join(out, f)) for f in allg) / 1e6, 2), 'Mo')
    return 1 if lost else 0


if __name__ == '__main__':
    sys.exit(main())
