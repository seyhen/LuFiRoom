import { useEffect, useMemo } from 'react'
import { NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'
import type { MeshStandardMaterial } from 'three'

/**
 * Un modèle de l'onsen fait dans Blender (scripts/blender/onsen/*.py → public/models/onsen/*.glb, voir docs/BLENDER.md) : sa
 * géométrie et son matériau gummy à textures cuites.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, wrap?: (m: MeshStandardMaterial) => MeshStandardMaterial, glow: [number, number] = [0.03, 0.2]) {
  const { geo, map, normalMap } = useGlbSkin('onsen', name)
  const m = useMemo(
    () => {
      // pas de gestion des couleurs dans le moteur, et le cuit est en hex bruts : sans cela l'image sort plus sombre et plus saturée
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      // la nuit, une lueur de sa propre texture (useNightGlow) : vu de dos par rapport à la lanterne, un modèle cuit sortait presque noir
      const m = skin({ map, normalMap, vertexColors: !map, ...(map ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0 } : {}), ...o })
      if (!wrap) return m
      const w = wrap(m)
      if (w !== m) m.dispose()
      return w
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [map, normalMap],
  )
  useEffect(() => () => m.dispose(), [m])
  useNightGlow(m, glow[0], glow[1])
  return { geo, m }
}

/** Réglages de matière : bois verni, pierre mate, fourrure, laque et fonte. */
export const WOOD = { roughness: 0.5, clearcoat: 0.3, sheen: 0 } as const
export const STONE = { roughness: 0.85, clearcoat: 0.04, sheen: 0 } as const
export const FUR = { roughness: 0.82, clearcoat: 0.06 } as const
export const LACQUER = { roughness: 0.4, clearcoat: 0.6, clearcoatRoughness: 0.25, sheen: 0 } as const
