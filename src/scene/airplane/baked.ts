import { useEffect, useMemo } from 'react'
import { Color, NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin } from '../glb'
import { skin } from '../materials'

// Les modèles Blender de l'avion (scripts/blender/airplane/*.glb → public/models/airplane/*.glb, voir docs/BLENDER.md) : la forme et la
// texture cuite viennent du modèle, le matériau gummy du moteur. `lift` remet à la teinte de la fiche une texture cuite plus sombre.
preloadGlb('airplane', ['seat', 'belongings'])

export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1) {
  const { geo, map, normalMap } = useGlbSkin('airplane', name)
  const m = useMemo(() => {
    // pas de gestion des couleurs dans le moteur : l'image cuite est en hex bruts
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    return skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), ...o })
  }, [map, normalMap, lift]) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => m.dispose(), [m])
  return [geo, m] as const
}
