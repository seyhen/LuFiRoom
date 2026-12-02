import { Batch, Part, cyl, type Item, type V3 } from '../parts'
import { turned } from './soft'
import { C } from './materials'

// Entre la cheminée et le coffre, sous la couronne. Bûches debout : x, z, inclinaisons.
const LOGS = [
  [-0.1, -0.06, 0.12, 0.18],
  [0.09, -0.1, -0.1, -0.15],
  [0, 0.1, 0.2, 0.05],
  [0.14, 0.08, 0.05, -0.28],
]
const R = 0.075, HALF = 0.36
// Écorce, puis le bout du haut en bois clair (une rondelle posée au bout de chaque bûche, suivant son inclinaison).
const BARK: Item[] = LOGS.map(([x, z, rx, rz]) => ({ p: [x, 0.42, z], s: [R, 2 * HALF, R], r: [rx, 0, rz] }))
const ENDS: Item[] = LOGS.map(([x, z, rx, rz]): Item => {
  // l'axe de la bûche, tourné comme elle (rotation X puis Z, ordre XYZ de three) : (0, 1, 0) → ...
  const ax: V3 = [-Math.sin(rz), Math.cos(rz) * Math.cos(rx), Math.cos(rz) * Math.sin(rx)]
  return { p: [x + ax[0] * HALF, 0.42 + ax[1] * HALF, z + ax[2] * HALF], s: [R * 0.92, 0.012, R * 0.92], r: [rx, 0, rz] }
})

// Le panier d'osier, tourné d'une pièce : le fond, le ventre tressé, le bord roulé, puis la paroi intérieure qui redescend (on voit dedans).
const SHELL = turned([[0.001, 0], [0.25, 0], [0.29, 0.03], [0.33, 0.14], [0.355, 0.28], [0.36, 0.37], [0.385, 0.4], [0.392, 0.425], [0.368, 0.44], [0.34, 0.425], [0.335, 0.36], [0.3, 0.1], [0.001, 0.06]], 32)

/** Panier en osier plein de bûches, à côté du feu : écorce striée, cernes au bout coupé. */
export function LogBasket() {
  return (
    <group position={[-0.28, 0, -2.52]}>
      <Part geo={SHELL} m={C.wicker} />
      {/* deux rangs de cordon de bois autour du ventre, deux anses de corde */}
      {[[0.1, 0.337], [0.24, 0.372]].map(([y, r]) => (
        <Part key={y} m={C.beam} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[r, 0.012, 6, 32]} />
        </Part>
      ))}
      {[-1, 1].map((sd) => (
        <Part key={sd} m={C.cut} p={[sd * 0.4, 0.32, 0]} castShadow={false}>
          <torusGeometry args={[0.06, 0.015, 6, 14]} />
        </Part>
      ))}
      <Batch geo={cyl(1, 1, 1, 14)} m={C.bark} items={BARK} shadow />
      <Batch geo={cyl(1, 1, 1, 18)} m={C.rings} items={ENDS} />
    </group>
  )
}
