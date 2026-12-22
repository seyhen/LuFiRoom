import { useEffect, useMemo } from 'react'
import { NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { skin } from '../materials'
import { bakedOut } from './out/materials'
import { preloadGlb, useGlbSkin, useNightGlow } from '../glb'

// Les modèles Blender du phare (scripts/blender/lighthouse/*.py → public/models/lighthouse/*.glb, voir docs/BLENDER.md). Le modèle donne la
// forme et la couleur (textures cuites : couleur + occlusion + normal map), le moteur le rendu gummy. Ce qui bouge ou qui s'allume (la flamme,
// la vapeur, le mica du poêle, la lampe, les avirons) reste dans le TSX de chaque objet.
preloadGlb('lighthouse', [
  'clubchair', 'stove', 'seachest', 'cargo', 'anchor', 'charttable', 'rowboat', 'tower',
  // seconde passe (2026-12-16) : presque tout le reste de la pièce et du dehors proche
  'staircase', 'roperug', 'gueridon', 'logdesk', 'quill', 'barometer', 'bell', 'bellbracket', 'foghorn', 'oillamp',
  'concertina_end', 'concertina_bellows', 'backwall', 'leftwall', 'floor', 'islet',
  'dock', 'bellbuoy', 'sailboat', 'trawler', 'fisher', 'crew',
])

/**
 * Un modèle aux textures cuites : sa géométrie et sa matière gummy. `o` règle le vernis et le reflet.
 * La nuit, la lampe de lecture n'éclaire que les faces tournées vers elle : le fauteuil et le coffre, vus de l'autre côté, sortaient
 * presque noirs. Une lueur de leur propre couleur (la texture cuite) monte avec la nuit et les garde lisibles, sans toucher au jour.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}) {
  const { geo, map, normalMap } = useGlbSkin('lighthouse', name)
  const m = useMemo(
    () => {
      // le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts : sans cela le GPU décode l'image comme du sRGB (glTF)
      // et tout sort plus sombre et plus saturé que le reste de la pièce
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      return skin({ map, normalMap, vertexColors: !map, sheen: 0, ...(map ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0 } : {}), ...o })
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [map, normalMap],
  )
  useEffect(() => () => m.dispose(), [m])
  useNightGlow(m)
  return { geo, m }
}

/** Les réglages de matière : cuir et bois cirés, métal, tout dans un seul modèle (la texture cuite porte les matières). */
export const LEATHER_M = { roughness: 0.55, clearcoat: 0.35, clearcoatRoughness: 0.3, sheen: 0.1 } as const
export const WOOD_M = { roughness: 0.52, clearcoat: 0.38 } as const
export const IRON_M = { roughness: 0.45, clearcoat: 0.4 } as const

/**
 * Un modèle du dehors (ponton, bouée, bateaux, pêcheur) : même chargement, mais la matière du dehors (`bakedOut` : fondu dans le ciel au
 * large, gain de lune la nuit) au lieu du gummy de l'intérieur.
 */
export function useBakedOut(name: string) {
  const { geo, map, normalMap } = useGlbSkin('lighthouse', name)
  const m = useMemo(() => {
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    return bakedOut(map, normalMap)
  }, [map, normalMap])
  useEffect(() => () => m.dispose(), [m])
  return { geo, m }
}
