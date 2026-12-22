import { Color, NoColorSpace, type MeshPhysicalMaterial, type MeshPhysicalMaterialParameters } from 'three'
import { preloadGlb, useGlbSkin } from '../glb'
import { skin } from '../materials'

// Les modèles Blender de la laverie (scripts/blender/laundromat/*.py → public/models/laundromat/*.glb, voir docs/BLENDER.md). Le modèle
// donne la forme et la texture cuite ; le matériau gummy reste celui du moteur. Un matériau par modèle, partagé entre toutes ses
// instances (cinq lave-linge = un seul tracé une fois fusionnés par <Static>). Les petits objets d'un même coin sont réunis en un modèle
// « zone » posé dans le repère de la pièce (floor, back, rail, wall : voir Zones.tsx), un tracé pour tout le coin.
const NAMES = ['washer', 'washeropen', 'dryerstack', 'foldtable', 'changer', 'boombox', 'counter', 'lamp', 'floor', 'back', 'rail', 'wall']
preloadGlb('laundromat', NAMES)

const mats = new Map<string, MeshPhysicalMaterial>()

/**
 * La géométrie d'un modèle cuit et son matériau (partagé). `lift` éclaircit la texture : l'occlusion cuite la rend un peu plus sombre
 * que la couleur de la fiche ; l'émission de sa propre couleur (`glow`) l'empêche de virer au bleu la nuit, comme `L.soft`.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1, glow = 0.08) {
  const { geo, map, normalMap } = useGlbSkin('laundromat', name)
  let m = mats.get(name)
  if (!m) {
    // le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts : sans cela le GPU le décode comme du sRGB (plus sombre, plus saturé)
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    m = skin({ map, normalMap, vertexColors: !map, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, emissiveIntensity: glow, ...o }) as MeshPhysicalMaterial
    mats.set(name, m)
  }
  return { geo, m }
}

/** Réglages de matière. */
export const ENAMEL = { roughness: 0.32, clearcoat: 0.8, clearcoatRoughness: 0.2, sheen: 0 } as const
export const PLASTIC = { roughness: 0.3, clearcoat: 0.8, clearcoatRoughness: 0.2, sheen: 0 } as const
export const SOFT = { roughness: 0.86, clearcoat: 0.05, sheen: 0.5 } as const
