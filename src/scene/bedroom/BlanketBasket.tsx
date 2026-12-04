import { Color, LatheGeometry, Vector2 } from 'three'
import { gummy } from '../materials'
import { B } from './materials'
import { Batch, Part, cyl, SPH_MID } from '../parts'
import { blob, box, ell } from '../blob'

// Un panier d'osier tressé dans le coin de devant à gauche, avec une couverture de laine tricotée qui déborde et trois pelotes de laine
// (rose, menthe, beurre) à côté, une aiguille plantée. Le sol de ce coin n'avait rien.
const wicker = gummy(0xd9a066, { roughness: 0.85, clearcoat: 0.05 })
const wickerDark = gummy(0xb8824a, { roughness: 0.85, clearcoat: 0.05 })
const BASKET = new LatheGeometry(
  [[0.001, 0], [0.22, 0], [0.25, 0.02], [0.3, 0.2], [0.33, 0.38], [0.34, 0.41], [0.32, 0.42], [0.3, 0.4], [0.28, 0.2], [0.001, 0.04]].map(([r, y]) => new Vector2(r, y)),
  36,
)
BASKET.computeVertexNormals()
// le tressage : des lanières horizontales qui suivent le galbe, en relief (un tore aplati par rang)
const RINGS = [0.07, 0.14, 0.21, 0.28, 0.35].map((y) => ({ y, r: 0.22 + (0.34 - 0.22) * (y / 0.41) + 0.012 }))
const knit = new Color(0xf6c3d3), knit2 = new Color(0xfffaf4)
const BLANKET = blob(
  [
    box([0, 0.0, 0], [0.26, 0.05, 0.26], 0.04, { color: 0xf6c3d3, k: 0.05 }),
    ell([0.12, -0.04, 0.16], [0.14, 0.05, 0.1], { color: 0xf6c3d3, k: 0.05 }),
    ell([-0.15, -0.1, 0.08], [0.08, 0.13, 0.12], { color: 0xf6c3d3, k: 0.05 }),
  ],
  { h: 0.02, k: 0.05, paint: (p, c) => c.copy(Math.floor((p.x + p.z + 4) / 0.07) % 2 ? knit : knit2).lerp(knit, 0.45) },
)
const YARN = [{ c: 0xf6aec6, p: [0.55, 0.075, 0.18] }, { c: 0x9fdcb8, p: [0.62, 0.065, -0.1] }, { c: 0xf6d071, p: [0.46, 0.06, -0.3] }].map(({ c, p }) => ({ m: gummy(c, { roughness: 0.9, clearcoat: 0.02 }), p: p as [number, number, number] }))

/** Panier d'osier, couverture tricotée, pelotes de laine. */
export function BlanketBasket() {
  return (
    <group position={[-1.1, 0, 2.55]}>
      <Part geo={BASKET} m={wicker} />
      {RINGS.map(({ y, r }) => (
        <Part key={y} m={wickerDark} p={[0, y + 0.015, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[r, 0.012, 6, 36]} />
        </Part>
      ))}
      <Part m={wickerDark} p={[0, 0.415, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.325, 0.02, 8, 36]} />
      </Part>
      {/* la couverture : elle remplit le panier et retombe sur le bord */}
      <Part geo={BLANKET} m={B.plush} p={[0, 0.46, 0]} />
      {/* les pelotes : un galet rond et des fils enroulés */}
      {YARN.map(({ m, p }, i) => (
        <group key={i} position={p}>
          <Part geo={SPH_MID} m={m} scale={0.1 - i * 0.008} />
          <Part m={m} rotation={[0.9, 0.4 * i, 0.2]} scale={1} castShadow={false}>
            <torusGeometry args={[0.1 - i * 0.008, 0.006, 5, 24]} />
          </Part>
        </group>
      ))}
      <Batch geo={cyl(1, 1, 1, 6)} m={wickerDark} items={[{ p: [0.62, 0.17, -0.1], s: [0.008, 0.34, 0.008], r: [0.3, 0, 0.5], c: 0xd8ad85 }]} />
    </group>
  )
}
