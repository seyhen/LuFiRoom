import { ExtrudeGeometry, Shape } from 'three'
import { TAU } from '../../math'
import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { B } from './materials'
import { useVerts } from './baked'
import { RUG, rugR } from './textures'

const shape = new Shape()
for (let i = 0; i <= 120; i++) {
  const t = (i / 120) * TAU, r = rugR(t)
  const x = Math.cos(t) * RUG.a * r, y = Math.sin(t) * RUG.b * r
  i ? shape.lineTo(x, y) : shape.moveTo(x, y)
}
const geo = new ExtrudeGeometry(shape, { depth: 0.03, bevelEnabled: true, bevelThickness: 0.02, bevelSize: 0.03, bevelSegments: 3, curveSegments: 1 })

// Le galon (deux boudins cousus et leurs pompons) est un modèle Blender : scripts/blender/bedroom/trim.py, `rug`.
preloadGlb('bedroom', ['rug'])

/** Tapis nuage au pied du lit : un galet crème bordé de menthe et de lilas, semé de gouttes de pluie, cerclé de pompons. */
export function Rug() {
  const rim = useVerts('rug')
  return (
    <group position={[0.2, 0.02, 1.05]}>
      <Part geo={geo} m={[B.rug, B.rugEdge]} rotation-x={-Math.PI / 2} castShadow={false} />
      <Part geo={rim} m={B.plush} castShadow={false} />
    </group>
  )
}
