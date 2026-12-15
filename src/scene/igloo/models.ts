import { useEffect, useMemo } from 'react'
import { Color, NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin } from '../glb'
import { skin } from '../materials'

// Les modèles Blender de l'igloo (scripts/blender/igloo/*.py → public/models/igloo/*.glb, voir docs/BLENDER.md) : traîneau, réchaud et sa
// casserole, caisses, quart et boîte de cacao, peaux, manchots. Le modèle donne la forme et la texture cuite ; le matériau gummy reste celui du moteur.
const NAMES = ['sled', 'stove', 'supplycrate', 'cocoa', 'reindeer', 'sheepskin', 'penguin_pink', 'penguin_blue']
preloadGlb('igloo', NAMES)

/**
 * La géométrie d'un modèle cuit et son matériau (texture + normal map), libéré avec le composant.
 * Le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts : l'image est lue comme `NoColorSpace` (sinon tout sort plus sombre et
 * plus saturé). `lift` éclaircit la texture (l'occlusion cuite la rend un peu plus sombre que la couleur de la fiche) ; `glow` : une lueur de
 * sa propre couleur, pour que la lune bleue ne vire pas le rouge et le rose au violet.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1, glow = 0) {
  const { geo, map, normalMap } = useGlbSkin('igloo', name)
  const m = useMemo(() => {
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    return skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), ...(glow ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: glow } : {}), ...o })
  }, [map, normalMap, lift, glow]) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => m.dispose(), [m])
  return [geo, m] as const
}

/** Réglages de matière. */
export const WOODY = { roughness: 0.55, clearcoat: 0.3 } as const
export const SOFTY = { roughness: 0.9, clearcoat: 0.04 } as const
export const GLOSSY = { roughness: 0.35, clearcoat: 0.7 } as const
