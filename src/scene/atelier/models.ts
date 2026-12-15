import { useEffect, useMemo } from 'react'
import type { MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'

// Les modèles faits dans Blender pour l'atelier (scripts/blender/atelier/*.py → public/models/atelier/*.glb, voir docs/BLENDER.md).
// Chacun porte ses couleurs et sa matière dans une texture cuite ; ici on ne choisit que le vernis. Ce qui bouge reste en TSX.
const LOOK = {
  easel: { roughness: 0.62, clearcoat: 0.15 },
  drafting: { roughness: 0.55, clearcoat: 0.25 },
  stool: { roughness: 0.5, clearcoat: 0.35 },
  // velours : la couleur luit très doucement, la lune ne le fait pas virer (comme `A.plush`)
  armchair: { roughness: 0.85, clearcoat: 0.05, sheen: 0.6, sheenRoughness: 0.55, emissiveIntensity: 0.1 },
  dressform: { roughness: 0.82, clearcoat: 0.04 },
  bookcase: { roughness: 0.6, clearcoat: 0.15 },
  planchest: { roughness: 0.55, clearcoat: 0.2 },
  ficus: { roughness: 0.42, clearcoat: 0.5 },
  canvasrack: { roughness: 0.7, clearcoat: 0.1 },
  kitchen: { roughness: 0.5, clearcoat: 0.35 },
  sideboard: { roughness: 0.55, clearcoat: 0.2 },
  turntable: { roughness: 0.45, clearcoat: 0.4 },
} satisfies Record<string, MeshPhysicalMaterialParameters>

export type AtelierModel = keyof typeof LOOK
preloadGlb('atelier', Object.keys(LOOK))

/** La forme d'un modèle de l'atelier et son matériau gummy à texture cuite. */
export function useAtelierModel(name: AtelierModel) {
  const t = useGlbSkin('atelier', name)
  const m = useMemo(() => {
    const look: MeshPhysicalMaterialParameters = LOOK[name]
    return skin({ map: t.map, normalMap: t.normalMap, vertexColors: false, sheen: 0, emissive: 0xffffff, emissiveMap: t.map, ...look })
  }, [t, name])
  useEffect(() => () => m.dispose(), [m])
  // de nuit la lampe de la table n'éclaire pas la face des meubles du devant (commode, coffre à plans) : ils gardent leur couleur
  const base = (LOOK[name] as MeshPhysicalMaterialParameters).emissiveIntensity ?? 0.02
  useNightGlow(m, base, 0.16)
  return { geo: t.geo, m }
}
