import { useMemo } from 'react'
import { skin } from '../materials'
import { preloadGlb, useGlbSkin } from '../glb'

// Les modèles Blender du train de nuit (scripts/blender/train/*.py → public/models/train/*.glb, voir docs/BLENDER.md) : la forme, la
// couleur, le grain et le relief sont cuits dans la texture ; le moteur garde le rendu gummy (vernis, reflet de velours, ombres).

/** Étoffes (velours, laine, draps) : mates, un reflet de velours, et la lueur douce de `T.plush` pour que la lune ne les fasse pas virer. */
const SOFT = { roughness: 0.85, clearcoat: 0.05, sheen: 0.6, sheenRoughness: 0.55, emissive: 0xffffff, emissiveIntensity: 0.08 }
/** Cuir, acajou, laiton, porcelaine : vernis. */
const GLOSSY = { roughness: 0.42, clearcoat: 0.7, clearcoatRoughness: 0.25, sheen: 0 }

const NAMES = ['clubchair', 'pouf', 'berth_low', 'berth_top', 'rackbags', 'opensuitcase', 'trunk', 'hatboxes', 'trolley', 'basket', 'curtains']
preloadGlb('train', NAMES)

/** La géométrie d'un modèle du train et son matériau (texture cuite). */
export function useTrain(name: (typeof NAMES)[number], finish: 'soft' | 'glossy' = 'soft') {
  const { geo, map, normalMap } = useGlbSkin('train', name)
  const mat = useMemo(() => skin({ map, normalMap, vertexColors: false, ...(finish === 'soft' ? { ...SOFT, emissiveMap: map } : GLOSSY) }), [map, normalMap, finish])
  return [geo, mat] as const
}
