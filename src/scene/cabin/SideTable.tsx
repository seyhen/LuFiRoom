import { LatheGeometry, Vector2 } from 'three'
import { M } from '../materials'
import { Part, SPH, cyl } from '../parts'

// Le pied tourné : un fût ventru entre deux renflements, sur un socle en forme de cloche.
const LEG = new LatheGeometry([[0.001, 0], [0.26, 0.0], [0.28, 0.02], [0.25, 0.05], [0.12, 0.08], [0.075, 0.14], [0.06, 0.2], [0.09, 0.27], [0.085, 0.34], [0.06, 0.4], [0.07, 0.48], [0.16, 0.53], [0.001, 0.53]].map(([r, y]) => new Vector2(r, y)), 32)
LEG.computeVertexNormals()

/** Table ronde à côté du fauteuil : plateau au chant roulé, pied tourné ; la lampe et le chocolat chaud sont posés dessus (voir CabinScene). */
export function SideTable() {
  return (
    <>
      <Part geo={cyl(0.64, 0.66, 0.06, 56)} m={M.toffeeLight} p={[2.0, 0.59, -0.65]} />
      <Part m={M.toffeeLight} p={[2.0, 0.59, -0.65]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.655, 0.03, 8, 56]} />
      </Part>
      <Part geo={LEG} m={M.toffee} p={[2.0, 0, -0.65]} />
      <Part geo={SPH} m={M.toffee} scale={[0.17, 0.03, 0.17]} p={[2.0, 0.545, -0.65]} castShadow={false} />
    </>
  )
}
