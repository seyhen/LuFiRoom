import { useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, Float32BufferAttribute, NoColorSpace, type BufferGeometry, type MeshPhysicalMaterial, type MeshPhysicalMaterialParameters } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { preloadGlb, useGlb, useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'
import { G } from './materials'

// Les modèles Blender de la serre (scripts/blender/greenhouse/*.py → public/models/greenhouse/*.glb, voir docs/BLENDER.md). Deux familles :
// les objets à texture cuite (bois, laiton, osier : `useBaked`), et les plantes en couleurs de sommets, qui partagent toutes `G.plant`
// (`usePlant`) : un seul tracé pour toute la verdure.
export const BAKED = ['bench', 'plantstand', 'chair', 'odds', 'rattan', 'barrow', 'phonograph', 'horn', 'musicbox', 'reading', 'pond', 'barrel', 'lantern', 'aviary', 'backwall', 'leftwall', 'boots', 'crate', 'ladder']
export const PLANTS = ['palm', 'monstera', 'lemontree', 'fernstand', 'basket', 'basket_fern', 'bench_plants', 'stand_plants', 'pond_plants', 'frog', 'rug']
/** Le mobilier du parc (le dehors) : couleurs de sommets aussi, posé avec `M.crown` (out/mats.ts), fusionné avec les arbres et les haies. */
export const PARK = ['park_fountain', 'park_bandstand', 'park_lamp', 'park_bench', 'park_urn', 'park_balustrade', 'park_arch']
preloadGlb('greenhouse', [...BAKED, ...PLANTS, ...PARK])

// Un matériau par modèle, partagé par toutes ses copies (deux palmiers = un tracé, `<Static>` fusionne par matériau) et gardé en cache
// pour la vie de l'application, comme ceux de materials.ts : ni fuite au retour dans la pièce, ni matériau refait.
const mats = new Map<string, MeshPhysicalMaterial>()

/**
 * La géométrie d'un modèle cuit et son matériau (texture + normal map). `lift` éclaircit la texture cuite (l'occlusion et la matière
 * cuites la rendent plus sombre que la couleur de la fiche) ; le cuit est en hex bruts comme les couleurs de sommets, donc l'image n'est
 * pas décodée comme du sRGB (le moteur n'a pas de gestion des couleurs). La nuit, il luit de sa propre texture (`useNightGlow`).
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1) {
  const { geo, map, normalMap } = useGlbSkin('greenhouse', name)
  const m = useMemo(() => {
    let m = mats.get(name)
    if (!m) {
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      m = skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.1, ...o })
      mats.set(name, m)
    }
    return m
  }, [name, map, normalMap]) // eslint-disable-line react-hooks/exhaustive-deps
  useNightGlow(m, 0.08, 0.16)
  return [geo, m] as const
}

const plants = new Map<BufferGeometry, BufferGeometry>()
/**
 * La géométrie d'un modèle de plante (couleurs de sommets), à poser avec `G.plant`. Une copie qui porte des UV vides : `<Static>` ne
 * fusionne que les maillages qui en ont, et toutes les plantes de la pièce tiennent ainsi en un seul tracé.
 */
export function usePlant(name: string) {
  const src = useGlb('greenhouse', name)
  let g = plants.get(src)
  if (!g) {
    g = src.clone()
    if (!g.attributes.uv) g.setAttribute('uv', new Float32BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2))
    // le glTF peut porter des couleurs RGBA (et normalisées en entiers) : `<Static>` les fusionne avec des maillages du code en RGB, d'où
    // un échec de mergeGeometries ; on les ramène à trois flottants
    const c = g.attributes.color
    if (c && (c.itemSize !== 3 || !(c.array instanceof Float32Array))) {
      const rgb = new Float32Array(c.count * 3)
      for (let i = 0; i < c.count; i++) { rgb[i * 3] = c.getX(i); rgb[i * 3 + 1] = c.getY(i); rgb[i * 3 + 2] = c.getZ(i) }
      g.setAttribute('color', new Float32BufferAttribute(rgb, 3))
    }
    plants.set(src, g)
  }
  return g
}

/** La verdure luit un peu plus de sa couleur la nuit (la lanterne ne l'éclaire que d'un côté). */
export function PlantGlow() {
  useFrame(() => void (G.plant.emissiveIntensity = 0.06 + smooth(mood.night) * 0.14))
  return null
}
