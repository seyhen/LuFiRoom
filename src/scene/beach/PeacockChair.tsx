import { CircleGeometry, CylinderGeometry, DoubleSide, Color } from 'three'
import { blob, ell } from '../blob'
import { Batch, Part, SPH, cyl, type Item } from '../parts'
import { B } from './materials'
import { pillow, soft, stripes, turned } from './soft'

// Le dossier en éventail : un disque de rotin dont le bas est coupé à hauteur d'assise, et sa bordure roulée.
const R = 0.6, CUT = 0.28
const fan = new CircleGeometry(R, 40, -CUT, Math.PI + CUT * 2)
// Les accoudoirs : un bandeau de rotin qui enveloppe l'arrière de l'assise.
const arms = new CylinderGeometry(0.44, 0.44, 0.2, 28, 1, true, Math.PI / 2, Math.PI)
const wicker = B.rattan.clone()
wicker.side = DoubleSide

// Le pied en sablier, tourné : trois renflements tressés, comme un vrai tabouret de rotin.
const BASE = turned([[0.001, 0], [0.34, 0], [0.37, 0.02], [0.34, 0.05], [0.24, 0.1], [0.17, 0.18], [0.15, 0.26], [0.19, 0.34], [0.3, 0.42], [0.38, 0.5], [0.39, 0.55], [0.001, 0.55]], 32)
// L'assise : un coussin rond de lin, creusé au milieu, avec son liseré ; le coussin de dos rayé corail.
const SEAT = blob(
  [
    ell([0, 0, 0], [0.37, 0.07, 0.37], { color: 0xf7f1e6 }),
    ell([0, 0.06, 0], [0.17, 0.04, 0.17], { op: 'sub', k: 0.07 }),
  ],
  { h: 0.02, k: 0.05, paint: (p, c) => c.lerp(new Color(0xdccfb8), Math.max(0, Math.min(1, (-0.02 - p.y) / 0.05)) * 0.6) },
)
const BACK = pillow(0.38, 0.3, 0.13, 0xf6efe4, { paint: stripes('x', 0.06, 0xf08a76, 0xf6efe4), hq: 0.016 })
// Les picots d'osier autour de l'éventail : des perles de cane le long du bord.
const BEADS: Item[] = Array.from({ length: 21 }, (_, i) => {
  const a = -CUT + (i / 20) * (Math.PI + CUT * 2)
  return { p: [Math.cos(a) * (R + 0.01), Math.sin(a) * (R + 0.01), 0], s: [0.034, 0.034, 0.034] }
})

/** Fauteuil « paon » en rotin dans le coin : pied en sablier, assise de lin, grand dossier en éventail et un coussin corail. */
export function PeacockChair() {
  return (
    <group position={[-2.2, 0, -2.2]} rotation-y={Math.PI / 4}>
      {/* le pied en sablier */}
      <Part geo={BASE} m={B.rattan} />
      <Part geo={cyl(0.4, 0.4, 0.05, 28)} m={B.cane} p={[0, 0.575, 0]} />
      <Part geo={SEAT} m={soft} p={[0, 0.66, 0.02]} castShadow={false} />
      {/* les accoudoirs, derrière et sur les côtés de l'assise */}
      <mesh geometry={arms} material={wicker} position={[0, 0.7, 0]} castShadow receiveShadow />
      <Part m={B.cane} p={[0, 0.8, 0]} rotation-x={-Math.PI / 2}>
        <torusGeometry args={[0.44, 0.03, 8, 28, Math.PI]} />
      </Part>
      {/* le dossier, juste derrière les accoudoirs */}
      <group position={[0, 0.78, -0.45]} rotation-x={-0.12}>
        <mesh geometry={fan} material={wicker} castShadow receiveShadow />
        <Part m={B.cane} rotation-z={-CUT}>
          <torusGeometry args={[R, 0.035, 8, 40, Math.PI + CUT * 2]} />
        </Part>
        <Batch geo={SPH} m={B.cane} items={BEADS} />
      </group>
      {/* le coussin, posé sur l'assise et incliné vers le dossier */}
      <Part geo={BACK} m={soft} p={[0.04, 0.88, -0.2]} rotation={[-0.32, 0, 0.08]} castShadow={false} />
    </group>
  )
}
