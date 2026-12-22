import { useEffect, useMemo } from 'react'
import { Color, NoColorSpace } from 'three'
import { far } from '../../materials'
import { snowTop } from '../../snowTop'
import { skyFade } from '../../outdoor'
import { preloadGlb, useGlbSkin, useNightGlow } from '../../glb'

// Les modèles Blender du dehors de la laverie (scripts/blender/laundromat/street.py, lamppost.py) : le platane, le scooter, la borne, les
// sacs, le banc, les poubelles de la cour ; le fût du réverbère. Même fondu dans le ciel et même neige posée que le reste de la rue.
preloadGlb('laundromat', ['street', 'lamppost'])
const F = { c: [0, 0] as [number, number], r0: 7.5, r1: 12.5 }

/** Un modèle du dehors : sa géométrie et son matériau (texture cuite, fondu dans le ciel, neige ; une lueur de sa couleur la nuit). */
export function useStreetModel(name: string) {
  const { geo, map, normalMap } = useGlbSkin('laundromat', name)
  const m = useMemo(() => {
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    return skyFade(snowTop(far(0xffffff, { map, normalMap, vertexColors: !map, roughness: 0.6, clearcoat: 0.2, color: new Color(1.0, 1.0, 1.0), ...(map ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0 } : {}) }), 0.8, 0.45, 0.85), F)
  }, [map, normalMap])
  useEffect(() => () => m.dispose(), [m])
  useNightGlow(m, 0.02, 0.16)
  return { geo, m }
}
