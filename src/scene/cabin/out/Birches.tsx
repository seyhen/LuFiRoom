import { useMemo } from 'react'
import { CylinderGeometry } from 'three'
import { seeded } from '../../../math'
import { Batch, SPH_LO, orient, type Item, type V3 } from '../../parts'
import { O } from './materials'
import { snowY } from './ground'

// Des bouleaux nus pris dans l'hiver : un tronc clair et mince qui s'effile, des branches fines qui montent, de la neige sur les
// fourches et le long du tronc, des marques sombres. Ils cassent la masse verte des sapins avec une silhouette claire et aérée.

const STICK = new CylinderGeometry(0.5, 0.5, 1, 6)
STICK.translate(0, 0.5, 0)
const TRUNK = new CylinderGeometry(0.62, 1, 1, 8)
TRUNK.translate(0, 0.5, 0)

/** [x, z, hauteur] */
export const BIRCHES: [number, number, number][] = [
  [-6.3, -6.3, 3.4], [-3.5, -7.2, 2.9], [-9.0, 1.7, 3.1], [4.9, -7.5, 3.0], [8.4, -7.0, 3.4], [-8.4, -4.9, 2.7], [10.6, 0.6, 2.8],
]

function build() {
  const r = seeded(33), trunks: Item[] = [], twigs: Item[] = [], snow: Item[] = [], marks: Item[] = []
  for (const [x, z, h] of BIRCHES) {
    const y0 = snowY(x, z) - 0.05, rad = 0.075 + h * 0.012, lean = (r() - 0.5) * 0.08
    trunks.push({ p: [x, y0, z], s: [rad, h, rad], r: [lean, 0, lean * 0.6] })
    // quelques marques sombres sur l'écorce
    for (let k = 0; k < 5; k++) { const my = y0 + h * (0.12 + k * 0.17 + r() * 0.05); marks.push({ p: [x + rad * 0.5, my, z + rad * 0.5], s: [rad * 1.2, 0.035, rad * 1.2], r: [0, Math.PI / 4, 0] }) }
    snow.push({ p: [x, y0 + 0.02, z], s: [rad * 2.8, 0.14, rad * 2.8] })
    // des branches qui montent en s'écartant, étagées dans le haut du tronc, avec leurs rameaux
    const n = 6 + ((r() * 3) | 0)
    for (let i = 0; i < n; i++) {
      const a = r() * 6.28 + i * 2.4, t = 0.42 + (i / n) * 0.55, base: V3 = [x + lean * h * t, y0 + h * t, z + lean * h * t * 0.6]
      const len = (0.5 + r() * 0.5) * h * 0.36 * (1.15 - t * 0.6), up = 0.55 + r() * 0.5
      const dir: V3 = [Math.cos(a) * 0.9, up, Math.sin(a) * 0.9]
      twigs.push({ p: base, s: [0.032 - t * 0.01, len, 0.032 - t * 0.01], r: orient(dir) })
      const m = Math.hypot(...dir), tip: V3 = [base[0] + (dir[0] / m) * len, base[1] + (dir[1] / m) * len, base[2] + (dir[2] / m) * len]
      for (const s of [-1, 1]) {
        const d2: V3 = [dir[0] + s * 0.9 * Math.sin(a), dir[1] * 0.9 + 0.2, dir[2] - s * 0.9 * Math.cos(a)]
        twigs.push({ p: [base[0] + (dir[0] / m) * len * 0.55, base[1] + (dir[1] / m) * len * 0.55, base[2] + (dir[2] / m) * len * 0.55], s: [0.018, len * 0.5, 0.018], r: orient(d2) })
      }
      // la neige posée sur la fourche : un petit coussin allongé
      snow.push({ p: [base[0] + (dir[0] / m) * len * 0.3, base[1] + (dir[1] / m) * len * 0.3 + 0.03, base[2] + (dir[2] / m) * len * 0.3], s: [0.1, 0.05, 0.1] })
      snow.push({ p: [tip[0], tip[1] + 0.02, tip[2]], s: [0.07, 0.035, 0.07] })
    }
  }
  return { trunks, twigs, snow, marks }
}

export function Birches() {
  const b = useMemo(build, [])
  return (
    <>
      <Batch geo={TRUNK} m={O.birch} items={b.trunks} />
      <Batch geo={STICK} m={O.twig} items={b.twigs} />
      <Batch geo={SPH_LO} m={O.snowCap} items={b.snow} />
      <Batch geo={STICK} m={O.coal} items={b.marks} />
    </>
  )
}
