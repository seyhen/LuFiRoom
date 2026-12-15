import { useMemo } from 'react'
import type { MeshPhysicalMaterialParameters } from 'three'
import { skin } from '../materials'
import { preloadGlb, useGlb, useGlbSkin } from '../glb'

// Les modèles Blender de la cabane (scripts/blender/cabin/*.py → public/models/cabin/*.glb, voir docs/BLENDER.md). Le modèle donne la forme,
// le moteur le rendu : matière `skin`, textures cuites (couleur + occlusion + normal map) ou couleurs de sommets pour les modèles sans cuisson.
preloadGlb('cabin', ['armchair', 'pouf', 'sheepskin', 'tree', 'gifts', 'chest', 'rug', 'logbasket', 'knitbasket', 'stockings', 'wreath', 'bootbench', 'fireplace'])

/** Un modèle aux textures cuites : sa géométrie et sa matière. `o` règle le vernis et le reflet de velours. */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}) {
  const { geo, map, normalMap } = useGlbSkin('cabin', name)
  // eslint-disable-next-line react-hooks/exhaustive-deps
  const m = useMemo(() => skin({ map, normalMap, vertexColors: false, sheen: 0, ...o }), [map, normalMap])
  return [geo, m] as const
}

/** Un modèle sans cuisson : la couleur vient des sommets. */
export function useVertex(name: string, o: MeshPhysicalMaterialParameters = {}) {
  const geo = useGlb('cabin', name)
  // eslint-disable-next-line react-hooks/exhaustive-deps
  const m = useMemo(() => skin({ sheen: 0, ...o }), [])
  return [geo, m] as const
}

/** Les réglages de matière des familles d'objets. */
export const VELVET = { roughness: 0.78, clearcoat: 0.05, sheen: 0.8, sheenRoughness: 0.55 }
export const WOOL_M = { roughness: 0.9, clearcoat: 0.03, sheen: 0.6, sheenRoughness: 0.6 }
export const WOOD_M = { roughness: 0.55, clearcoat: 0.3 }
export const GLOSS_M = { roughness: 0.4, clearcoat: 0.6 }
export const STONE_M = { roughness: 0.62, clearcoat: 0.1 }
