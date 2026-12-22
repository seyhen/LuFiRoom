import { useEffect, useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { preloadGlb, useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'
import { A } from './materials'
import { SHAPES } from './shape'

// Les modèles faits dans Blender pour l'atelier (scripts/blender/atelier/*.py → public/models/atelier/*.glb, voir docs/BLENDER.md). Deux familles :
// - les gros meubles portent leurs couleurs et leur matière dans une texture cuite (`useAtelierModel`) ; ici on ne choisit que le vernis ;
// - tout le reste (mur de gauche, coin lecture, verrière, objets, toits de Paris) est en couleurs de sommets, l'ombre cuite dedans
//   (`useShape`) : ces modèles partagent un matériau dedans (`A.prop`) et un dehors (`O.prop`), donc un tracé chacun.
// Ce qui bouge reste en TSX.
const LOOK = {
  easel: { roughness: 0.62, clearcoat: 0.15 },
  drafting: { roughness: 0.55, clearcoat: 0.25 },
  stool: { roughness: 0.5, clearcoat: 0.35 },
  // velours : la couleur luit très doucement, la lune ne le fait pas virer (comme `A.prop`)
  armchair: { roughness: 0.85, clearcoat: 0.05, sheen: 0.6, sheenRoughness: 0.55, emissiveIntensity: 0.1 },
  dressform: { roughness: 0.82, clearcoat: 0.04 },
  bookcase: { roughness: 0.6, clearcoat: 0.15 },
  planchest: { roughness: 0.55, clearcoat: 0.2 },
  ficus: { roughness: 0.42, clearcoat: 0.5 },
  canvasrack: { roughness: 0.7, clearcoat: 0.1 },
  kitchen: { roughness: 0.5, clearcoat: 0.35 },
  sideboard: { roughness: 0.55, clearcoat: 0.2 },
  turntable: { roughness: 0.45, clearcoat: 0.4 },
  desk: { roughness: 0.5, clearcoat: 0.3 },
} satisfies Record<string, MeshPhysicalMaterialParameters>

export type AtelierModel = keyof typeof LOOK

preloadGlb('atelier', [...Object.keys(LOOK), ...SHAPES])

/** L'occlusion et le motif cuits assombrissent la couleur de la fiche : un peu de gain la ramène. */
const LIFT = new Color(1.12, 1.12, 1.12)

/** La forme d'un modèle de l'atelier et son matériau gummy à texture cuite. */
export function useAtelierModel(name: AtelierModel) {
  const t = useGlbSkin('atelier', name)
  const m = useMemo(() => {
    const look: MeshPhysicalMaterialParameters = LOOK[name]
    // le cuit est en hex bruts, comme les couleurs de sommets : décodé comme du sRGB il sortait trop sombre et saturé (buffet sauge vert bouteille)
    if (t.map && t.map.colorSpace !== NoColorSpace) {
      t.map.colorSpace = NoColorSpace
      t.map.needsUpdate = true
    }
    return skin({ map: t.map, normalMap: t.normalMap, vertexColors: false, color: LIFT, sheen: 0, emissive: 0xffffff, emissiveMap: t.map, ...look })
  }, [t, name])
  useEffect(() => () => m.dispose(), [m])
  // de nuit la lampe de la table n'éclaire pas la face des meubles du devant (commode, coffre à plans) : ils gardent leur couleur
  const base = (LOOK[name] as MeshPhysicalMaterialParameters).emissiveIntensity ?? 0.02
  useNightGlow(m, base, 0.14)
  return { geo: t.geo, m }
}

/** La nuit, les objets luisent de leur propre couleur (les lampes ne les éclairent que d'un côté) ; le rotin du lustre et l'abat-jour, de leur lampe. */
export function PropGlow() {
  useFrame(() => {
    const n = smooth(mood.night)
    A.prop.emissiveIntensity = 0.05 + n * 0.13
    A.rattan.emissiveIntensity = 0.05 + n * 0.75
    A.abatjour.emissiveIntensity = 0.06 + n * 0.5
  })
  return null
}
