import { CatmullRomCurve3, ExtrudeGeometry, Shape, TubeGeometry, Vector3 } from 'three'
import { TAU } from '../../math'
import { Part } from '../parts'
import { B } from './materials'
import { RUG, rugR } from './textures'

const shape = new Shape()
for (let i = 0; i <= 120; i++) {
  const t = (i / 120) * TAU, r = rugR(t)
  const x = Math.cos(t) * RUG.a * r, y = Math.sin(t) * RUG.b * r
  i ? shape.lineTo(x, y) : shape.moveTo(x, y)
}
const geo = new ExtrudeGeometry(shape, { depth: 0.03, bevelEnabled: true, bevelThickness: 0.02, bevelSize: 0.03, bevelSegments: 3, curveSegments: 1 })

// Le galon : un boudin lilas qui court tout autour, un peu en dedans du bord, et donne au tapis son épaisseur moelleuse.
const rim = new TubeGeometry(
  new CatmullRomCurve3(Array.from({ length: 72 }, (_, i) => {
    const t = (i / 72) * TAU, r = rugR(t) * 0.975
    return new Vector3(Math.cos(t) * RUG.a * r, Math.sin(t) * RUG.b * r, 0.045)
  }), true),
  180, 0.036, 8, true,
)

/** Tapis nuage au pied du lit : un galet crème bordé de menthe et de lilas, semé de gouttes de pluie. */
export function Rug() {
  return (
    <group position={[0.2, 0.02, 1.05]} rotation-x={-Math.PI / 2}>
      <Part geo={geo} m={[B.rug, B.rugEdge]} castShadow={false} />
      <Part geo={rim} m={B.rugEdge} castShadow={false} />
    </group>
  )
}
