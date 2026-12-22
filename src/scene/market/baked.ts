import { useEffect, useMemo } from 'react'
import { NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'

// Les modèles Blender du marché (scripts/blender/market/*.py → public/models/market/*.glb, voir docs/BLENDER.md) : le modèle donne la forme
// et la texture cuite, le matériau gummy reste celui du moteur. Les enseignes, le menu, la vitrine du distributeur restent peints en TSX.
preloadGlb('market', ['yatai', 'stool', 'bowl', 'vending', 'bicycle', 'crates', 'grill', 'barrel', 'pot', 'wok', 'fruitstall', 'tv', 'izakaya', 'facade', 'props', 'sill', 'aquarium', 'stalls', 'yagura'])

/** La géométrie d'un modèle cuit et son matériau (texture + normal map, lueur de nuit), libéré avec le composant. */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}) {
  const { geo, map, normalMap } = useGlbSkin('market', name)
  const m = useMemo(
    () => {
      // le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts : sans cela le GPU décode l'image comme du sRGB
      // (glTF) et tout sort plus sombre et plus saturé
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      return skin({ map, normalMap, vertexColors: !map, roughness: 0.5, clearcoat: 0.4, ...(map ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0 } : {}), ...o })
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [map, normalMap],
  )
  useEffect(() => () => m.dispose(), [m])
  // la nuit, la lanterne et le néon n'éclairent que les faces tournées vers eux : une lueur de la texture cuite garde les modèles lisibles
  useNightGlow(m, 0.02, 0.2)
  return [geo, m] as const
}
