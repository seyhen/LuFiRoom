import { useEffect, useMemo } from 'react'
import { Color, NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'

// Les modèles Blender de la cabane perchée (scripts/blender/treehouse/*.py → public/models/treehouse/*.glb, voir docs/BLENDER.md) : le
// modèle donne la forme et la texture cuite, le matériau gummy reste celui du moteur. Tout ce qui bouge ou joue un son (le banjo qui
// rebondit, le hamac qui se balance, les cordes qui vibrent) reste dans le TSX autour du modèle.
const NAMES = [
  'hammock', 'cushions', 'fernpot', 'bookcrate', 'stump', 'banjo', 'chest', 'ladder', 'picnic',
  'frame', 'oakbits', 'lemonade', 'birdhouse', 'jars', 'telescope', 'lantern', 'kit', 'basket', 'porch', 'planter', 'herbs',
  'nest', 'bridge', 'tire', 'squirrel', 'squirreltail', 'owl', 'owlhead', 'robin',
]
preloadGlb('treehouse', NAMES)

/**
 * La géométrie d'un modèle cuit et son matériau (texture + normal map), libéré avec le composant. `lift` éclaircit la texture cuite
 * (l'occlusion et la matière la rendent un peu plus sombre que la couleur de la fiche, voir docs/BLENDER.md, « Couleurs »).
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1) {
  const { geo, map, normalMap } = useGlbSkin('treehouse', name)
  const m = useMemo(
    () => {
      // le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts : sans cela le GPU décode l'image comme du sRGB (glTF)
      // et tout sort plus sombre et plus saturé
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      // la nuit, le modèle luit doucement de sa propre texture : vu de dos par rapport aux bocaux, il ne tombe pas au noir
      return skin({ map, normalMap, vertexColors: !map, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, ...o })
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [map, normalMap, lift],
  )
  useEffect(() => () => m.dispose(), [m])
  useNightGlow(m)
  return { geo, m }
}

/** Réglages de matière : du bois verni, du tissu, des feuilles et de la terre cuite. */
export const WOOD = { roughness: 0.55, clearcoat: 0.3, sheen: 0 } as const
export const CLOTH = { roughness: 0.86, clearcoat: 0.05, sheen: 0.45 } as const
export const GLAZE = { roughness: 0.5, clearcoat: 0.4, sheen: 0 } as const
