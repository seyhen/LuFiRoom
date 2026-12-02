import { Batch, Part, SPH_LO, cyl, rbox, type Item } from '../parts'
import { K } from './materials'

// La frange, nouée par paquets de trois : chaque brin pend un peu de travers, un nœud serre le paquet contre le tapis.
const FRINGE: Item[] = [], KNOTS: Item[] = []
for (const s of [-1, 1]) {
  for (let g = 0; g < 14; g++) {
    const x = -0.78 + (g * 1.56) / 13
    KNOTS.push({ p: [x, 0.014, s * 1.33], s: [0.03, 0.022, 0.026] })
    for (let k = -1; k <= 1; k++) FRINGE.push({ p: [x + k * 0.016, 0.012, s * (1.4 + Math.abs(k) * 0.005)], s: [0.009, 0.15, 0.009], r: [Math.PI / 2 + s * 0.06, 0, k * 0.1] })
  }
}

/** Tapis de tartan devant la cheminée, frangé aux deux bouts : un galon bordeaux, un liseré marine, des franges nouées. */
export function TartanRug() {
  return (
    <group position={[-1.62, 0, 0.0]}>
      <Part geo={rbox(1.75, 0.03, 2.6, 0.015)} m={K.navy} p={[0, 0.015, 0]} />
      <mesh material={K.tartan} position={[0, 0.036, 0]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[1.72, 2.57]} />
      </mesh>
      {/* le galon de cuir bordeaux qui borde les deux longs côtés */}
      {[-1, 1].map((s) => (
        <Part key={s} geo={rbox(0.035, 0.012, 2.57, 0.005)} m={K.burgundy} p={[s * 0.855, 0.039, 0]} castShadow={false} />
      ))}
      <Batch geo={cyl(1, 1, 1, 5)} m={K.wool} items={FRINGE} />
      <Batch geo={SPH_LO} m={K.wool} items={KNOTS} />
    </group>
  )
}
