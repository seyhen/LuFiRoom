import { useMemo } from 'react'
import type { MeshPhysicalMaterialParameters } from 'three'
import { skin } from '../materials'
import { preloadGlb, useGlbSkin } from '../glb'

// Les modèles Blender de la plage (scripts/blender/beach/*.py → public/models/beach/*.glb, voir docs/BLENDER.md) : la forme et la couleur
// (cuites en texture avec l'occlusion) viennent du modèle, le moteur garde le rendu gummy. Une matière par modèle.

export const MODELS = ['daybed', 'egg', 'peacock', 'ukulele', 'coffeetable', 'lounge', 'cooler', 'deckchair', 'parasol', 'sandcastle', 'rowboat', 'skiff'] as const
export type ModelName = (typeof MODELS)[number]

/** Lance le chargement avant que la pièce ne s'affiche. */
export const preloadBeach = (names: ModelName[] = [...MODELS]) => preloadGlb('beach', names)

/** Rotin, osier, tissu et bois d'une même pièce : mat, un peu de velours (le moteur ajoute l'éclat). */
export const WICKER: MeshPhysicalMaterialParameters = { roughness: 0.72, clearcoat: 0.12, sheen: 0.25, sheenRoughness: 0.6 }
export const WOODY: MeshPhysicalMaterialParameters = { roughness: 0.6, clearcoat: 0.2, sheen: 0.05 }

/** Un modèle aux textures cuites : sa géométrie (partagée) et sa matière `skin`. */
export function useBeachModel(name: ModelName, o: MeshPhysicalMaterialParameters = WICKER) {
  const { geo, map, normalMap } = useGlbSkin('beach', name)
  // eslint-disable-next-line react-hooks/exhaustive-deps
  const m = useMemo(() => skin({ map, normalMap, vertexColors: false, ...o }), [map, normalMap])
  return [geo, m] as const
}
