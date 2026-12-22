import { useEffect, useMemo } from 'react'
import { Color, NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin } from '../glb'
import { skin } from '../materials'

/** Les modèles de la salle de bain faits dans Blender (scripts/blender/bathroom/*.py → public/models/bathroom/*.glb, voir docs/BLENDER.md). */
export const BATH_MODELS = ['tub', 'sink', 'shelf', 'hamper', 'basket', 'stool', 'bathmat', 'monstera_stand', 'strelitzia_pot', 'capy_body', 'capy_head', 'capy_tub', 'kalimba', 'faucet', 'shower_head', 'shower_stall', 'window', 'sinkwall', 'cart', 'floor', 'walldeco', 'backwall', 'fern']
preloadGlb('bathroom', BATH_MODELS)

/**
 * La géométrie d'un modèle cuit et son matériau gummy (texture + normal map), libéré avec le composant. Le moteur n'a pas de gestion des
 * couleurs et le cuit est en hex bruts : la texture est lue sans conversion (sinon tout sort plus sombre et plus saturé).
 * `lift` éclaircit la texture (l'occlusion et la matière cuites la rendent un peu plus sombre que la couleur de la fiche).
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1) {
  const { geo, map, normalMap } = useGlbSkin('bathroom', name)
  const m = useMemo(
    () => {
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      return skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.08, ...o })
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [map, normalMap, lift],
  )
  useEffect(() => () => m.dispose(), [m])
  return [geo, m] as const
}

/** Réglages de matière : de la céramique laquée, du tissu d'éponge, du bois, de l'osier. */
export const CERAMIC = { roughness: 0.3, clearcoat: 0.7, clearcoatRoughness: 0.2, sheen: 0 } as const
export const TERRY = { roughness: 0.95, clearcoat: 0, sheen: 0.4 } as const
export const WOODY = { roughness: 0.6, clearcoat: 0.2, sheen: 0 } as const
/** Le pelage du capybara : mat, à peine satiné. */
export const FUR = { roughness: 0.85, clearcoat: 0.05, sheen: 0.3 } as const
/** Le laiton et le chrome : brillants, un peu métalliques. */
export const METAL = { roughness: 0.25, metalness: 0.25, clearcoat: 0.9, clearcoatRoughness: 0.15, sheen: 0 } as const
export const WICKER = { roughness: 0.8, clearcoat: 0.05, sheen: 0 } as const
