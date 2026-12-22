import { BufferGeometry, Color, Float32BufferAttribute } from 'three'
import { seeded } from '../paint'
import type { V3 } from '../parts'

let tuft: BufferGeometry | undefined
/**
 * Une touffe d'oyat (l'herbe des dunes) : des lames qui partent en gerbe et se courbent vers l'extérieur, sombres au pied, paille au
 * bout. Hauteur 1, couleurs de sommets ; v (uv.y) = la hauteur, pour le vent.
 */
export function tuftGeo(): BufferGeometry {
  if (tuft) return tuft
  const r = seeded(11), pos: number[] = [], uv: number[] = [], col: number[] = []
  const base = new Color(0x6f8f4a), mid = new Color(0x9db35e), tip = new Color(0xe6d48c), c = new Color()
  const blades = 9
  for (let i = 0; i < blades; i++) {
    const a = (i / blades) * Math.PI * 2 + r() * 0.5, h = 0.7 + r() * 0.3, bend = 0.25 + r() * 0.35, w = 0.034
    const cx = Math.cos(a), cz = Math.sin(a), px = -cz, pz = cx
    const row = (t: number, ww: number): [V3, V3] => {
      const out = bend * t * t * h, up = h * t
      const x = cx * (0.03 + out), z = cz * (0.03 + out)
      return [[x - px * ww, up, z - pz * ww], [x + px * ww, up, z + pz * ww]]
    }
    const [a0, b0] = row(0, w), [a1, b1] = row(0.5, w * 0.8), [a2, b2] = row(0.85, w * 0.45)
    const [tp] = row(1, 0.002)
    const put = (p: V3, t: number) => { pos.push(...p); uv.push(0.5, t); c.copy(base).lerp(mid, Math.min(1, t * 1.6)).lerp(tip, Math.max(0, t * 2 - 1)); col.push(c.r, c.g, c.b) }
    // trois bandes : pied → milieu, milieu → haut, haut → pointe
    for (const [p, t] of [[a0, 0], [b0, 0], [a1, 0.5], [b0, 0], [b1, 0.5], [a1, 0.5], [a1, 0.5], [b1, 0.5], [a2, 0.85], [b1, 0.5], [b2, 0.85], [a2, 0.85], [a2, 0.85], [b2, 0.85], [tp, 1]] as [V3, number][]) put(p, t)
  }
  const g = new BufferGeometry()
  g.setAttribute('position', new Float32BufferAttribute(pos, 3))
  g.setAttribute('uv', new Float32BufferAttribute(uv, 2))
  g.setAttribute('color', new Float32BufferAttribute(col, 3))
  g.computeVertexNormals()
  return (tuft = g)
}
