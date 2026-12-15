import { useEffect, useMemo } from 'react'
import { Color, NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin } from '../glb'
import { skin } from '../materials'

// Les modèles Blender de la serre (scripts/blender/greenhouse/*.py → public/models/greenhouse/*.glb, voir docs/BLENDER.md). Le modèle
// donne la forme et la texture cuite ; le matériau gummy reste celui du moteur.
const NAMES = ['bench', 'plantstand', 'chair', 'odds', 'rattan', 'barrow']
preloadGlb('greenhouse', NAMES)

/**
 * La géométrie d'un modèle cuit et son matériau (texture + normal map), libéré avec le composant. `lift` éclaircit la texture cuite
 * (l'occlusion et la matière cuites la rendent plus sombre que la couleur de la fiche) ; le cuit est en hex bruts comme les couleurs
 * de sommets, donc l'image n'est pas décodée comme du sRGB (le moteur n'a pas de gestion des couleurs).
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1) {
  const { geo, map, normalMap } = useGlbSkin('greenhouse', name)
  const m = useMemo(() => {
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    return skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.1, ...o })
  }, [map, normalMap, lift]) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => m.dispose(), [m])
  return [geo, m] as const
}
