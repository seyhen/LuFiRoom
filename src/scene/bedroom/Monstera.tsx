import { ExtrudeGeometry, LatheGeometry, Path, Shape, Vector2 } from 'three'
import { TAU } from '../../math'
import { M } from '../materials'
import { Batch, Part, SPH, cyl, orient, type Item, type V3 } from '../parts'
import { B } from './materials'

// Une feuille de monstera : un cœur long, percé de trous (pointe vers +y, face vers +z).
const leaf = (() => {
  const s = new Shape()
  s.moveTo(0, 0.02)
  s.bezierCurveTo(-0.06, 0, -0.3, 0.02, -0.3, 0.26)
  s.bezierCurveTo(-0.3, 0.46, -0.12, 0.58, 0, 0.66)
  s.bezierCurveTo(0.12, 0.58, 0.3, 0.46, 0.3, 0.26)
  s.bezierCurveTo(0.3, 0.02, 0.06, 0, 0, 0.02)
  for (const [x, y, rx, ry, a] of [[-0.15, 0.25, 0.05, 0.022, 0.5], [0.15, 0.25, 0.05, 0.022, -0.5], [-0.14, 0.42, 0.045, 0.02, 0.7], [0.14, 0.42, 0.045, 0.02, -0.7], [-0.05, 0.52, 0.025, 0.014, 0.9], [0.05, 0.52, 0.025, 0.014, -0.9]]) {
    const h = new Path()
    h.absellipse(x, y, rx, ry, 0, TAU, false, a)
    s.holes.push(h)
  }
  return new ExtrudeGeometry(s, { depth: 0.012, bevelEnabled: true, bevelThickness: 0.008, bevelSize: 0.008, bevelSegments: 2, curveSegments: 12 })
})()

const BASE: V3 = [0, 0.5, 0]
const GREENS = [0x3f9f78, 0x2f8a68, 0x58b58c, 0x3f9f78, 0x4aa885, 0x2f8a68, 0x58b58c]
const stems: Item[] = [], leaves: Item[] = []
GREENS.forEach((c, k) => {
  const phi = (k / GREENS.length) * TAU + 0.3, th = 0.28 + 0.2 * (k % 3), len = 0.46 + 0.14 * (k % 4)
  const d: V3 = [Math.sin(th) * Math.cos(phi), Math.cos(th), Math.sin(th) * Math.sin(phi)]
  const e: V3 = [BASE[0] + d[0] * len, BASE[1] + d[1] * len, BASE[2] + d[2] * len]
  stems.push({ p: [(BASE[0] + e[0]) / 2, (BASE[1] + e[1]) / 2, (BASE[2] + e[2]) / 2], s: [0.02, len, 0.02], r: orient(d), c: 0x58a07a })
  const t2 = th + 0.55 + 0.1 * (k % 2)
  const ld: V3 = [Math.sin(t2) * Math.cos(phi), Math.cos(t2), Math.sin(t2) * Math.sin(phi)]
  leaves.push({ p: e, s: 0.95 + 0.25 * ((k * 7) % 3) * 0.5, r: orient(ld), c })
})

// Le pot : un galbe tourné (pied étroit, ventre, col qui s'évase en lèvre roulée), crème, une bande rose au ventre, posé sur sa
// soucoupe. On voit la terre dedans, un peu sous la lèvre, avec deux galets.
const POT_PROFILE = new LatheGeometry(
  [[0.17, 0], [0.2, 0.02], [0.27, 0.16], [0.29, 0.3], [0.28, 0.4], [0.3, 0.45], [0.32, 0.47], [0.31, 0.49], [0.29, 0.48], [0.27, 0.45], [0.26, 0.3], [0.2, 0.06]].map(([x, y]) => new Vector2(x, y)),
  40,
)
POT_PROFILE.computeVertexNormals()

/** Monstera dans un pot crème galbé à bande rose, sur sa soucoupe, dans le coin. */
export function Monstera({ position = [-2.5, 0, 2.45] }: { position?: V3 }) {
  return (
    <group position={position}>
      <Part geo={cyl(0.27, 0.25, 0.04, 40)} m={B.blush} p={[0, 0.02, 0]} />
      <Part m={B.blush} p={[0, 0.04, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.26, 0.015, 8, 40]} />
      </Part>
      <Part geo={POT_PROFILE} m={M.cream} p={[0, 0.04, 0]} />
      <Part m={B.blush} p={[0, 0.3, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.288, 0.018, 8, 40]} />
      </Part>
      <Part geo={cyl(0.26, 0.24, 0.03, 32)} m={B.soil} p={[0, 0.47, 0]} castShadow={false} />
      {[[0.12, 0.08], [-0.1, -0.12]].map(([x, z], i) => (
        <Part key={i} geo={SPH} m={M.cream} scale={[0.035, 0.02, 0.028]} p={[x, 0.49, z]} rotation-y={i * 1.3} castShadow={false} />
      ))}
      <Batch geo={cyl(1, 1, 1, 6)} m={B.trim} items={stems} />
      <Batch geo={leaf} m={B.trim} items={leaves} shadow />
    </group>
  )
}
