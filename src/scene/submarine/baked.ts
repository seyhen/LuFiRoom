import { useEffect, useMemo } from 'react'
import { NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'

/**
 * Un modèle du sous-marin fait dans Blender (scripts/blender/submarine/*.py → public/models/submarine/*.glb, voir docs/BLENDER.md) :
 * sa géométrie et son matériau gummy à textures cuites. Le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts, comme les
 * couleurs de sommets : sans `NoColorSpace` le GPU décode l'image comme du sRGB et tout sort plus sombre et plus saturé.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}) {
  const { geo, map, normalMap } = useGlbSkin('submarine', name)
  const m = useMemo(
    () => {
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      return skin({ map, normalMap, vertexColors: !map, ...(map ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0 } : {}), ...o })
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [map, normalMap],
  )
  useEffect(() => () => m.dispose(), [m])
  useNightGlow(m, 0.02, 0.16)
  return { geo, m }
}

preloadGlb('submarine', ['banquette', 'tubchair', 'octopus', 'helmet', 'periscope', 'tanks', 'barrel', 'organ', 'stool', 'sonar', 'telegraph', 'gauge', 'valvetank', 'table', 'lamp', 'trim', 'hull', 'conch', 'conchshell'])

/** Réglages de matière : cuir lie-de-vin verni, peluche, cuivre et laiton, bois ciré. */
export const LEATHER = { roughness: 0.5, clearcoat: 0.5, clearcoatRoughness: 0.28, sheen: 0.15 } as const
export const PLUSH = { roughness: 0.4, clearcoat: 0.7 } as const
export const METAL = { roughness: 0.34, clearcoat: 0.8 } as const
export const WOODY = { roughness: 0.5, clearcoat: 0.5 } as const
export const PEARL = { roughness: 0.28, clearcoat: 1, clearcoatRoughness: 0.15, sheen: 0.6 } as const
export const TRIM = { roughness: 0.42, clearcoat: 0.6 } as const
