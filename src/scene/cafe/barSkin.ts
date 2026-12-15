import { useMemo } from 'react'
import { skin } from '../materials'
import { useGlbSkin } from '../glb'

// Les modèles Blender du côté bar (comptoir, machine, jukebox, horloge, ardoise) : couleur, veinage et relief sont cuits dans la texture du .glb.
/** Bois ciré, marbre, laiton posés dans un même modèle. */
const WAXED = { roughness: 0.5, clearcoat: 0.4, sheen: 0 }
/** Acier, laiton, laque : la machine à café et les pièces fines. */
const SHINY = { roughness: 0.32, clearcoat: 0.9, sheen: 0 }

/** La géométrie d'un modèle du bar et son matériau (texture cuite). */
export function useBar(name: string, finish: 'waxed' | 'shiny' = 'waxed') {
  const { geo, map, normalMap } = useGlbSkin('cafe', name)
  const mat = useMemo(() => skin({ map, normalMap, vertexColors: false, ...(finish === 'waxed' ? WAXED : SHINY) }), [map, normalMap, finish])
  return [geo, mat] as const
}
