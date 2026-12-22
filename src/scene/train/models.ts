import { useEffect, useMemo } from 'react'
import { BufferGeometry, Float32BufferAttribute, NoColorSpace, type Material, type MeshPhysicalMaterial, type MeshStandardMaterial } from 'three'
import { skin } from '../materials'
import { preloadGlb, useGlb, useGlbSkin, useNightGlow } from '../glb'

// Les modèles Blender du train de nuit (scripts/blender/train/*.py → public/models/train/*.glb, voir docs/BLENDER.md) : la forme, la
// couleur, le grain et le relief sont cuits dans la texture ; le moteur garde le rendu gummy (vernis, reflet de velours, ombres).
// Les modèles du dehors (voiture suivante, bogies, chalet, poteaux) n'ont pas de texture : leurs couleurs sont dans les sommets.

/** Étoffes (velours, laine, draps) : mates, un reflet de velours. */
const SOFT = { roughness: 0.85, clearcoat: 0.05, sheen: 0.6, sheenRoughness: 0.55 }
/** Cuir, acajou, laiton, porcelaine : vernis. */
const GLOSSY = { roughness: 0.42, clearcoat: 0.7, clearcoatRoughness: 0.25, sheen: 0 }

const NAMES = [
  'clubchair', 'pouf', 'berth_low', 'berth_top', 'rackbags', 'opensuitcase', 'trunk', 'hatboxes', 'trolley', 'basket', 'curtains',
  'table', 'sideboard', 'bunkframe', 'console', 'washstand', 'chess', 'cardtable', 'gramophone', 'hourglass', 'clock', 'lamp', 'rug',
] as const
export type TrainModel = (typeof NAMES)[number]
preloadGlb('train', [...NAMES, 'nextcar', 'bogie', 'wheelset', 'chalet', 'keeper', 'pole', 'signal'])

/**
 * La géométrie d'un modèle cuit du train et son matériau. Le cuit est en hex bruts (le moteur n'a pas de gestion des couleurs) : la
 * texture est lue telle quelle (`NoColorSpace`), sinon tout sort plus sombre et plus saturé que le reste de la pièce. La nuit, la lampe
 * de table n'éclaire que les faces tournées vers elle : une lueur de la couleur du modèle monte avec la nuit (`useNightGlow`).
 */
export function useTrain(name: TrainModel, finish: 'soft' | 'glossy' = 'soft') {
  const { geo, map, normalMap } = useGlbSkin('train', name)
  const mat = useMemo(() => {
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    return skin({ map, normalMap, vertexColors: !map, ...(finish === 'soft' ? SOFT : GLOSSY), ...(map ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0 } : {}) })
  }, [map, normalMap, finish])
  useEffect(() => () => mat.dispose(), [mat])
  useNightGlow(mat, 0.04, 0.22)
  return [geo, mat] as const
}

/**
 * Une géométrie à couleurs de sommets prête à être fusionnée par `<Static>` : il lui faut des UV (même vides) et une couleur à trois
 * composantes, comme les maillages du code. Faite une fois par modèle et partagée (ne jamais la transformer sur place).
 */
const vcCache = new Map<string, BufferGeometry>()
export function useVcGlb(room: string, name: string) {
  const src = useGlb(room, name)
  const key = `${room}/${name}`
  let g = vcCache.get(key)
  if (!g) {
    g = src.clone()
    const n = g.attributes.position.count
    if (!g.attributes.uv) g.setAttribute('uv', new Float32BufferAttribute(new Float32Array(n * 2), 2))
    const c = g.attributes.color
    if (c && c.itemSize === 4) {
      const out = new Float32Array(n * 3)
      for (let i = 0; i < n; i++) for (let j = 0; j < 3; j++) out[i * 3 + j] = c.getComponent(i, j)
      g.setAttribute('color', new Float32BufferAttribute(out, 3))
    }
    vcCache.set(key, g)
  }
  return g
}

/** Le matériau partagé d'un modèle à couleurs de sommets, fait une seule fois (les copies d'un même modèle se fusionnent alors en un tracé). */
const matCache = new Map<string, Material>()
export function sharedMat<M extends MeshStandardMaterial | MeshPhysicalMaterial>(key: string, make: () => M): M {
  let m = matCache.get(key) as M | undefined
  if (!m) matCache.set(key, (m = make()))
  return m
}
