import { useEffect, useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, Float32BufferAttribute, type BufferGeometry, type MeshPhysicalMaterialParameters } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { preloadGlb, useGlb, useGlbSkin } from '../glb'
import { skin } from '../materials'
import { R } from './materials'

// Les modèles Blender du toit (scripts/blender/roof/*.py → public/models/roof/*.glb, voir docs/BLENDER.md). Deux familles :
// - les pièces maîtresses à texture cuite (bois, corten, tissu) : `useBaked`, un matériau chacune ;
// - tout le reste en couleurs de sommets (`useToy`), l'ombre des creux cuite dans les sommets : un seul matériau `R.toy` pour la terrasse,
//   un pour les petites tours (`R.city`), un pour le dehors (`O.toy`). `<Static>` en fait un tracé chacun.
const BAKED = ['sofa', 'watertower', 'planter', 'kettle', 'boombox', 'crate_radio', 'crate_wine', 'crate_stack', 'barrel', 'brazier']
const TOYS = [
  'plants', 'masonry', 'stairhead', 'roofside', 'rug', 'telescope', 'icetub', 'cooler', 'lantern', 'canstand', 'can', 'pole', 'lamppost',
  'adirondack_teal', 'adirondack_mustard', 'linerack', 'wash', 'skyline', 'skyline_far', 'distant', 'gear', 'fan', 'turbine', 'sax_legs', 'sax_body',
]
preloadGlb('roof', [...BAKED, ...TOYS, 'bulb', 'socket'])

/**
 * La géométrie d'un modèle cuit et son matériau (texture + normal map), libéré avec le composant. `lift` éclaircit la texture cuite : l'occlusion et
 * la matière cuites la rendent plus sombre que la couleur de la pièce (bois × 0,65 à 0,75, tissu × 0,85), on la remet à la teinte de la fiche
 * (voir docs/BLENDER.md, « Couleurs »).
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1) {
  const { geo, map, normalMap } = useGlbSkin('roof', name)
  const m = useMemo(() => skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.1, ...o }), [map, normalMap, lift]) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => m.dispose(), [m])
  return [geo, m] as const
}

/** Un modèle sans texture (couleurs de sommets), avec son propre matériau. */
export function useFlat(name: string, o: MeshPhysicalMaterialParameters = {}) {
  const geo = useGlb('roof', name)
  const m = useMemo(() => skin(o), []) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => m.dispose(), [m])
  return [geo, m] as const
}

const toys = new Map<BufferGeometry, BufferGeometry>()
/**
 * La géométrie d'un modèle en couleurs de sommets, prête pour `<Static>` : des UV vides (il ne fusionne que les maillages qui en ont) et des couleurs
 * RVB en flottants (le .glb compressé les porte en entiers à quatre composantes, d'où un échec de la fusion). Partagée : ne pas la transformer.
 */
export function useToy(name: string) {
  const src = useGlb('roof', name)
  let g = toys.get(src)
  if (!g) {
    g = src.clone()
    if (!g.attributes.uv) g.setAttribute('uv', new Float32BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2))
    const c = g.attributes.color
    if (c && (c.itemSize !== 3 || !(c.array instanceof Float32Array))) {
      const rgb = new Float32Array(c.count * 3)
      for (let i = 0; i < c.count; i++) { rgb[i * 3] = c.getX(i); rgb[i * 3 + 1] = c.getY(i); rgb[i * 3 + 2] = c.getZ(i) }
      g.setAttribute('color', new Float32BufferAttribute(rgb, 3))
    }
    toys.set(src, g)
  }
  return g
}

/** La nuit, les modèles luisent un peu de leur propre couleur : la guirlande n'éclaire qu'un côté, la caméra voit l'autre. */
export function ToyGlow() {
  useFrame(() => {
    const n = smooth(mood.night)
    R.toy.emissiveIntensity = 0.05 + n * 0.12
    R.city.emissiveIntensity = 0.03 + n * 0.1
  })
  return null
}
