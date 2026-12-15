import { useGLTF } from '@react-three/drei'
import { useFrame } from '@react-three/fiber'
import { type Texture, type MeshStandardMaterial, type MeshPhysicalMaterial, BufferAttribute, BufferGeometry, Float32BufferAttribute, type InterleavedBufferAttribute, type Mesh } from 'three'

// Les modèles faits dans Blender (scripts/blender/*.py → public/models/<pièce>/*.glb, voir docs/BLENDER.md) : une seule géométrie par
// fichier, couleurs de sommets (COLOR_0), sans matériau. Le matériau, lui, vient du moteur (`skin`, `K.*`…) : le modèle donne la forme,
// le moteur garde le rendu gummy. Le chargement passe par Suspense (le décor attend ses modèles) ; le résultat est partagé et en cache.
// Les fichiers sont compressés (meshopt, positions quantifiées avec une transformation sur le nœud) : on les ramène en flottants et on
// applique cette transformation, pour que la géométrie rendue soit celle du script.

import { smooth } from '../math'
import { mood } from './anim'

const url = (room: string, name: string) => `${import.meta.env.BASE_URL}models/${room}/${name}.glb`

const toFloat = (a: BufferAttribute | InterleavedBufferAttribute) => {
  const s = a.itemSize, out = new Float32Array(a.count * s)
  for (let i = 0; i < a.count; i++) for (let j = 0; j < s; j++) out[i * s + j] = a.getComponent(i, j)
  return new Float32BufferAttribute(out, s)
}

const cache = new Map<string, BufferGeometry>()
const texCache = new Map<string, { geo: BufferGeometry; map: Texture | null; normalMap: Texture | null }>()

/** La géométrie d'un modèle (partagée : ne jamais la transformer sur place, `.clone()` d'abord). */
export function useGlb(room: string, name: string): BufferGeometry {
  const u = url(room, name)
  const { scene } = useGLTF(u)
  let geo = cache.get(u)
  if (!geo) {
    let mesh: Mesh | undefined
    scene.updateMatrixWorld(true)
    scene.traverse((o) => { if (!mesh && (o as Mesh).isMesh) mesh = o as Mesh })
    if (!mesh) throw new Error(`Modèle vide : ${room}/${name}`)
    const src = mesh.geometry
    geo = new BufferGeometry()
    for (const k of ['position', 'normal', 'color', 'uv'] as const) if (src.attributes[k]) geo.setAttribute(k, toFloat(src.attributes[k]))
    if (src.index) geo.setIndex(src.index.clone())
    geo.applyMatrix4(mesh.matrixWorld)
    geo.computeBoundingSphere()
    cache.set(u, geo)
  }
  return geo
}

/** Lance le chargement avant que la pièce ne s'affiche. */
export const preloadGlb = (room: string, names: string[]) => names.forEach((n) => useGLTF.preload(url(room, n)))

/** Un modèle aux textures cuites (moteur v3, `export(bake=…)`) : sa géométrie (avec UV) et ses images, à passer à `skin({ map, normalMap })`. */
export function useGlbSkin(room: string, name: string) {
  const u = url(room, name)
  const geo = useGlb(room, name)
  let t = texCache.get(u)
  if (!t) {
    const { scene } = useGLTF(u)
    let mesh: Mesh | undefined
    scene.traverse((o) => { if (!mesh && (o as Mesh).isMesh) mesh = o as Mesh })
    const m = mesh?.material as MeshStandardMaterial | undefined
    t = { geo, map: m?.map ?? null, normalMap: m?.normalMap ?? null }
    texCache.set(u, t)
  }
  return t
}

/**
 * La lueur de nuit d'un modèle cuit : sa propre couleur (la texture cuite en `emissiveMap`, `emissive` blanc) monte avec la nuit.
 * De nuit une pièce n'a qu'une ou deux lampes, qui n'éclairent que les faces tournées vers elles ; la caméra voit souvent les autres, et
 * un fauteuil ou un coffre vus de dos sortaient presque noirs (phare, 2026-12-15). `base` le jour, `base + night` en pleine nuit.
 */
export function useNightGlow(m: MeshPhysicalMaterial | MeshStandardMaterial, base = 0.03, night = 0.2) {
  useFrame(() => void (m.emissiveIntensity = base + smooth(mood.night) * night))
}
