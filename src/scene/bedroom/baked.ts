import { useEffect, useMemo } from 'react'
import { NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { useGlbSkin } from '../glb'
import { skin } from '../materials'

/**
 * Un modèle de la chambre fait dans Blender (scripts/blender/bedroom/*.py → public/models/bedroom/*.glb, voir docs/BLENDER.md) :
 * sa géométrie et son matériau gummy à textures cuites. `glow` : la peluche luit très doucement de sa propre couleur (comme
 * B.plush), pour que la nuit la lune ne vire pas à l'olive ni les chaussons au bleu nuit. Sans texture cuite (modèle de travail
 * en couleurs de sommets), le matériau lit les couleurs de sommets.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, glow = false) {
  const { geo, map, normalMap } = useGlbSkin('bedroom', name)
  const m = useMemo(
    () => {
      // le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts, comme les couleurs de sommets : sans cela le GPU décode
      // l'image comme du sRGB (glTF) et tout sort plus sombre et plus saturé
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      return skin({ map, normalMap, vertexColors: !map, ...(glow ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.12 } : {}), ...o })
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [map, normalMap, glow],
  )
  useEffect(() => () => m.dispose(), [m])
  return { geo, m }
}

/** Réglages de matière : du bois verni, de la peluche, du plastique laqué. */
export const WOOD = { roughness: 0.5, clearcoat: 0.4, sheen: 0 } as const
export const SOFT = { roughness: 0.82, clearcoat: 0.08 } as const
export const LACQUER = { roughness: 0.38, clearcoat: 0.6, clearcoatRoughness: 0.25, sheen: 0 } as const
export const LEAFY = { roughness: 0.5, clearcoat: 0.4, sheen: 0 } as const
