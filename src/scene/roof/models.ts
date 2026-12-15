import { useEffect, useMemo } from 'react'
import { Color, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlb, useGlbSkin } from '../glb'
import { skin } from '../materials'

// Les modèles Blender du toit (scripts/blender/roof/*.py → public/models/roof/*.glb, voir docs/BLENDER.md). Le modèle donne la forme et
// la texture cuite ; le matériau gummy reste celui du moteur. La peluche luit très doucement de sa couleur (la lune ne la fait pas virer).
const NAMES = ['sofa', 'watertower', 'planter', 'kettle', 'boombox', 'adirondack_teal', 'adirondack_mustard', 'crate_radio', 'crate_wine', 'crate_stack', 'bottles', 'woodtank', 'bulb', 'socket', 'barrel']
preloadGlb('roof', NAMES)

/** La géométrie d'un modèle cuit et son matériau (texture + normal map), libéré avec le composant. */
/**
 * `lift` éclaircit la texture cuite : l'occlusion et la matière cuites la rendent plus sombre que la couleur de la pièce (bois × 0,65 à 0,75, tissu
 * × 0,85), on la remet à la teinte de la fiche (voir docs/BLENDER.md, « Couleurs »).
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1) {
  const { geo, map, normalMap } = useGlbSkin('roof', name)
  const m = useMemo(() => skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.1, ...o }), [map, normalMap, lift]) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => m.dispose(), [m])
  return [geo, m] as const
}

/** Un modèle sans texture (couleurs de sommets). */
export function useFlat(name: string, o: MeshPhysicalMaterialParameters = {}) {
  const geo = useGlb('roof', name)
  const m = useMemo(() => skin(o), []) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => m.dispose(), [m])
  return [geo, m] as const
}
