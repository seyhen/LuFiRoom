import { useEffect, useMemo } from 'react'
import { Color, NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'

// Les modèles Blender de l'oasis (scripts/blender/oasis/*.py → public/models/oasis/*.glb, voir docs/BLENDER.md) : la forme et la texture cuite
// viennent du modèle, le matériau gummy du moteur. Un matériau par modèle, partagé entre ses instances (sinon `<Static>` ne fusionne plus).
const NAMES = [
  'cushion_a', 'cushion_b', 'bolster', 'chest', 'oud', 'oudcushion', 'lantern', 'pondrocks',
  'teatray', 'brazier', 'matcorner', 'frontcorner', 'jarcorner', 'poles', 'leftwall', 'backwall', 'pouf', 'palm', 'camel',
]
preloadGlb('oasis', NAMES)

const cache = new Map<string, { m: ReturnType<typeof skin>; n: number }>()

/**
 * La géométrie d'un modèle cuit et son matériau (texture + normal map). Le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts :
 * sans `NoColorSpace` le GPU décode l'image comme du sRGB et tout sort plus sombre et plus saturé. `lift` éclaircit la texture (l'occlusion
 * cuite la rend un peu plus sombre que la couleur de la pièce) ; `glow` : la matière luit très doucement de sa propre couleur, et davantage la
 * nuit (`useNightGlow`) : la lanterne éclaire les modèles de dos, la caméra voit l'autre face.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1, glow = 0.06) {
  const { geo, map, normalMap } = useGlbSkin('oasis', name)
  const entry = useMemo(() => {
    let e = cache.get(name)
    if (!e) {
      if (map && map.colorSpace !== NoColorSpace) { map.colorSpace = NoColorSpace; map.needsUpdate = true }
      e = { m: skin({ map, normalMap, vertexColors: !map, color: new Color(lift, lift, lift), ...(map && glow ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: glow } : {}), ...o }), n: 0 }
      cache.set(name, e)
    }
    return e
  }, [name, map, normalMap]) // eslint-disable-line react-hooks/exhaustive-deps
  useNightGlow(entry.m, glow, map ? 0.2 : 0)
  useEffect(() => {
    entry.n++
    return () => { if (--entry.n === 0) entry.m.dispose() }
  }, [entry])
  return [geo, entry.m] as const
}

/** Réglages de matière : toile, bois, terre cuite, laiton. */
export const CLOTH = { roughness: 0.95, clearcoat: 0.02, sheen: 0.5, sheenRoughness: 0.55 } as const
export const WOODY = { roughness: 0.6, clearcoat: 0.2 } as const
export const CLAY = { roughness: 0.8, clearcoat: 0.06 } as const
export const BRASSY = { roughness: 0.4, metalness: 0.3, clearcoat: 0.5 } as const
export const LEATHERY = { roughness: 0.55, clearcoat: 0.3 } as const
export const STONY = { roughness: 0.9, clearcoat: 0.04 } as const
