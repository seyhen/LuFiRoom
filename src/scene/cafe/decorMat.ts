import { useMemo } from 'react'
import type { MeshPhysicalMaterialParameters } from 'three'
import { skin } from '../materials'
import { useGlbSkin } from '../glb'

// Les matières des modèles Blender de la déco du café (tables, plantes, appui, chariot) : la couleur vient des sommets (COLOR_0 du .glb),
// la matière ne fait que le grain. Une matière par famille : le pied de fonte, le laiton et le bois (vernis), la porcelaine, le marbre, le tissu.
/** Bois, fonte, laiton : un vernis net. */
export const lacquer = skin({ roughness: 0.46, clearcoat: 0.55, sheen: 0 })
/** Porcelaine et émail : brillant. */
export const china = skin({ roughness: 0.3, clearcoat: 0.85, sheen: 0 })
/** Marbre poli. */
export const stone = skin({ roughness: 0.2, clearcoat: 1, clearcoatRoughness: 0.1, sheen: 0 })
/** Laine, feutre, terre, bruyère : mat et doux. */
export const cloth = skin({ roughness: 0.9, clearcoat: 0.02, sheen: 0.5, sheenRoughness: 0.6 })
/** L'eau d'une flaque (la teinte vient des sommets) : lisse et à moitié transparente. */
export const puddleSkin = skin({ roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.02, transparent: true, opacity: 0.6, sheen: 0 })

/** Un modèle aux textures cuites (couleur, occlusion, normal map : moteur v3) : sa géométrie et sa matière `skin`. */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}) {
  const { geo, map, normalMap } = useGlbSkin('cafe', name)
  // eslint-disable-next-line react-hooks/exhaustive-deps
  const m = useMemo(() => skin({ map, normalMap, vertexColors: false, sheen: 0, ...o }), [map, normalMap])
  return [geo, m] as const
}
/** Les réglages de matière des familles d'objets. */
export const GLOSS = { roughness: 0.3, clearcoat: 0.85 }
export const METAL = { roughness: 0.4, clearcoat: 0.6 }
export const WOOD = { roughness: 0.5, clearcoat: 0.5 }
export const MARBLE = { roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.1 }
export const CLOTH = { roughness: 0.9, clearcoat: 0.02, sheen: 0.5, sheenRoughness: 0.6 }
