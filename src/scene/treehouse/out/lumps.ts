import { BufferAttribute, Color, SphereGeometry, type BufferGeometry } from 'three'
import { mergeGeometries, mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js'
import type { V3 } from '../../parts'

// Des masses molles pour le lointain (collines, houppiers) : une sphère dont le rayon varie avec la direction (grosses bosses, pas du
// bruit), au pied aplati et à moitié enfoncé, dont les sommets portent la couleur (pied sombre, dessus clair). Fusionnées en un seul
// maillage par plan : un tracé pour toute une chaîne de collines et sa forêt.

export interface Lump {
  /** Le centre, les demi-tailles. */
  p: V3
  s: V3
  seed: number
  /** Couleur du pied, du sommet (hex). */
  low: number
  high: number
  /** Un second lobe qui s'y adosse (houppier à deux ou trois masses). */
  flat?: number
}

const A = new Color(), B = new Color()

/** Le rayon relatif dans la direction (x, y, z) : de gros lobes, un sommet qui n'est pas au milieu. */
const radius = (x: number, y: number, z: number, k: number) =>
  1 + 0.2 * Math.sin(x * 2.3 + k) * Math.cos(z * 2.1 + k * 1.7) + 0.13 * Math.sin(y * 3.4 + x * 2.9 - z * 1.3 + k * 2.3)

function lumpGeo(l: Lump): BufferGeometry {
  const g = new SphereGeometry(1, 18, 12)
  g.deleteAttribute('uv'); g.deleteAttribute('normal')
  const pos = g.getAttribute('position') as BufferAttribute, col = new Float32Array(pos.count * 3), cut = -(l.flat ?? 0.22)
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i), r = radius(x, y, z, l.seed)
    const yy = Math.max(cut, y * r)
    pos.setXYZ(i, l.p[0] + x * r * l.s[0], l.p[1] + yy * l.s[1], l.p[2] + z * r * l.s[2])
    const t = Math.min(1, Math.max(0, (yy - cut) / (1 - cut) + (Math.sin(x * 5 + z * 4 + l.seed) * 0.08)))
    A.setHex(l.low).lerp(B.setHex(l.high), t * t * 0.7 + t * 0.3)
    col[i * 3] = A.r; col[i * 3 + 1] = A.g; col[i * 3 + 2] = A.b
  }
  g.setAttribute('color', new BufferAttribute(col, 3))
  const m = mergeVertices(g, 1e-4)
  m.computeVertexNormals()
  return m
}

/** Fusionne des masses en un seul maillage à couleurs de sommets. */
export function lumps(list: Lump[]): BufferGeometry {
  return mergeGeometries(list.map(lumpGeo))
}
