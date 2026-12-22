import { useEffect, useMemo } from 'react'
import { Color, NoColorSpace, type MeshPhysicalMaterialParameters } from 'three'
import { useFrame } from '@react-three/fiber'
import { smooth } from '../../math'
import { mood } from '../anim'
import { preloadGlb, useGlbSkin } from '../glb'
import { skin } from '../materials'

// Les modèles Blender de l'avion (scripts/blender/airplane/*.py → public/models/airplane/*.glb, voir docs/BLENDER.md) : la forme et la
// texture cuite viennent du modèle, le matériau gummy du moteur. `lift` remet à la teinte de la fiche une texture cuite plus sombre.
// Ce qui bouge, s'allume ou joue un son (soufflante, cordes, lentille, vapeur, oiseau qui chante, avion de la carte) reste dans le TSX.
export const MODELS = ['bench3', 'bench2', 'belongings', 'galley', 'meal', 'luggage', 'flank', 'port', 'psu', 'headphones', 'cello', 'ocarina', 'scarf', 'carrier'] as const
export type Model = (typeof MODELS)[number] | 'engine'
preloadGlb('airplane', [...MODELS, 'engine'])

/**
 * Un modèle aux textures cuites : sa géométrie et sa matière gummy. La nuit, la lampe de lecture n'éclaire que les faces tournées vers
 * elle : une lueur de la couleur du modèle (sa texture en `emissiveMap`) monte avec la nuit (comme `useNightGlow` de `glb.ts`). `glow = false` : le composant
 * règle lui-même `emissiveIntensity` (un objet qui s'allume en musique additionne sa pulsation à la lueur de nuit : voir `nightGlow`).
 */
export function useBaked(name: Model, o: MeshPhysicalMaterialParameters = {}, lift = 1, glow = true) {
  const { geo, map, normalMap } = useGlbSkin('airplane', name)
  const m = useMemo(() => {
    // pas de gestion des couleurs dans le moteur : l'image cuite est en hex bruts
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    return skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), sheen: 0, emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.03, ...o })
  }, [map, normalMap, lift]) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => m.dispose(), [m])
  useFrame(() => {
    if (glow) m.emissiveIntensity = nightGlow(smooth(mood.night))
  })
  return [geo, m] as const
}

/** La lueur de nuit d'un modèle dont le composant règle lui-même l'émission (`useBaked(…, glow = false)`) : à ajouter à sa pulsation. */
export const nightGlow = (n: number) => 0.03 + n * 0.2
