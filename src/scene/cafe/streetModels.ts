import { useMemo } from 'react'
import { far, skin } from '../materials'
import { useGlbSkin } from '../glb'
import { outside } from './streetMaterials'

// Les matériaux des modèles Blender de la rue (scripts/blender/cafe/*.py → public/models/cafe/*.glb, voir docs/BLENDER.md) : la couleur
// vient des sommets, ou de la texture cuite du modèle (moteur v3 : `export(bake=…)`). `prop` est la version du dehors (légère, elle se fond
// dans la brume de la rue et prend la neige), `soft` celle des objets qu'on voit de près ou derrière la vitre (le vernis gummy du café).
export const prop = outside(far(0xffffff, { vertexColors: true, roughness: 0.5 }), [0.6, 0.5, 0.85])
export const soft = skin({ roughness: 0.5, clearcoat: 0.4 })

/** Un modèle de la rue et son matériau : texture et normal map cuites si le fichier en a, sinon couleurs de sommets. */
export function useProp(name: string, near = false) {
  const { geo, map, normalMap } = useGlbSkin('cafe', name)
  const m = useMemo(
    () => (near
      ? skin({ map, normalMap, vertexColors: !map, roughness: 0.5, clearcoat: 0.4 })
      : outside(far(0xffffff, { map, normalMap, vertexColors: !map, roughness: 0.5 }), [0.6, 0.5, 0.85])),
    [map, normalMap, near],
  )
  return [geo, m] as const
}
