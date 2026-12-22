import { Float32BufferAttribute, type BufferGeometry } from 'three'
import { useGlb } from '../glb'

// Les modèles en couleurs de sommets de l'atelier et de ses toits. À part de models.ts, qui précharge tout : la laverie emprunte des immeubles
// aux toits de l'atelier (out/Haussmann.tsx) et ne doit charger que ceux-là.
export const SHAPES = [
  'leftwall', 'nook', 'bay', 'beams', 'rug', 'kettle', 'lamp', 'keyboard', 'zafu', 'singbowl', 'lampshade', 'pendant', 'cat',
  'dormer', 'chimney2', 'chimney3', 'chimney4', 'chimney5', 'chimney6', 'antenna', 'watertower', 'skylight', 'staircage', 'laundry', 'roofgarden', 'dish',
  'geranium', 'winframe', 'player_legs', 'player_top', 'box_bass', 'box_treble', 'bistro', 'pigeon', 'bird_body', 'bird_wing', 'balloon',
  'cloud_a', 'cloud_b', 'cloud_c',
] as const
export type AtelierShape = (typeof SHAPES)[number]

const shapes = new Map<BufferGeometry, BufferGeometry>()
/**
 * La géométrie d'un modèle en couleurs de sommets, à poser avec `A.prop` (dedans) ou `O.prop` (dehors). Couleurs ramenées à trois flottants et
 * UV vides : `<Static>` peut ainsi tout fusionner en un seul maillage. Partagée : ne pas la transformer sur place.
 */
export function useShape(name: AtelierShape) {
  const src = useGlb('atelier', name)
  let g = shapes.get(src)
  if (!g) {
    g = src.clone()
    if (!g.attributes.uv) g.setAttribute('uv', new Float32BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2))
    const c = g.attributes.color
    if (c && (c.itemSize !== 3 || !(c.array instanceof Float32Array))) {
      const rgb = new Float32Array(c.count * 3)
      for (let i = 0; i < c.count; i++) { rgb[i * 3] = c.getX(i); rgb[i * 3 + 1] = c.getY(i); rgb[i * 3 + 2] = c.getZ(i) }
      g.setAttribute('color', new Float32BufferAttribute(rgb, 3))
    }
    shapes.set(src, g)
  }
  return g
}
