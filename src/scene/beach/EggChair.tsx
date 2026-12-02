import { SphereGeometry, DoubleSide, Color } from 'three'
import { blob, box, ell } from '../blob'
import { Batch, Part, SPH, cyl, type Item } from '../parts'
import { B } from './materials'
import { pillow, soft, stripes, turned } from './soft'

// La coque : une sphère ouverte sur le devant (on retire un quartier, tourné vers +z).
const shell = new SphereGeometry(0.55, 32, 20, Math.PI * 0.32, Math.PI * 1.36, 0, Math.PI * 0.82)
const shellMat = B.rattan.clone()
shellMat.side = DoubleSide

// Le socle : un disque bombé de bois, avec un liseré et un pied qui s'évase.
const FOOT = turned([[0.001, 0], [0.4, 0], [0.46, 0.015], [0.47, 0.04], [0.44, 0.07], [0.2, 0.09], [0.07, 0.12], [0.05, 0.2], [0.001, 0.2]], 28)

// Le coussin d'assise : rond et creusé en son milieu, un liseré roulé tout autour ; le dossier rayé marine et crème.
const SEAT = blob(
  [
    ell([0, 0, 0], [0.42, 0.12, 0.4], { color: 0xf7f1e6 }),
    ell([0, 0.1, 0], [0.18, 0.05, 0.18], { op: 'sub', k: 0.08 }),
  ],
  { h: 0.02, k: 0.06, paint: (p, c) => c.lerp(new Color(0xdccfb8), Math.max(0, Math.min(1, (-0.03 - p.y) / 0.08)) * 0.6) },
)
const BACK = pillow(0.5, 0.45, 0.16, 0xf6efe4, { paint: stripes('x', 0.07, 0x2f4a6b, 0xf6efe4), hq: 0.016 })
const SMALL = pillow(0.26, 0.26, 0.12, 0xf6d071, { hq: 0.016 })
const PLAID = blob(
  [
    box([0, 0, 0], [0.18, 0.02, 0.26], 0.018, { color: 0xa8dccb }),
    box([-0.17, -0.1, 0.04], [0.02, 0.12, 0.2], 0.018, { color: 0xa8dccb, k: 0.05 }),
  ],
  { h: 0.016, k: 0.04, paint: (p, c) => (Math.abs(p.x - 0.1) < 0.012 ? c.set(0xfff4e6) : c) },
)
const TASSELS: Item[] = [-0.12, -0.04, 0.04, 0.12, 0.2].map((z) => ({ p: [-0.17, -0.235, z], s: [0.012, 0.045, 0.012], c: 0xf08a76 }))

/** Fauteuil-œuf en rotin suspendu à son pied courbe, un gros coussin et un plaid : on s'y love face à la mer. */
export function EggChair() {
  return (
    <group position={[2.35, 0, 2.3]} rotation-y={0.6}>
      {/* le pied : un socle bombé, un mât et un arc qui monte et revient au-dessus */}
      <Part geo={FOOT} m={B.wood} p={[0, 0, -0.1]} />
      <Part geo={cyl(0.035, 0.04, 1.95, 10)} m={B.wood} p={[0, 1.0, -0.62]} rotation-x={0.12} />
      <Part geo={cyl(0.05, 0.05, 0.08, 12)} m={B.cane} p={[0, 0.22, -0.64]} rotation-x={0.12} castShadow={false} />
      <Part m={B.wood} p={[0, 1.95, -0.32]} rotation-y={Math.PI / 2}>
        <torusGeometry args={[0.3, 0.035, 8, 16, Math.PI / 1.5]} />
      </Part>
      <Part geo={SPH} m={B.cane} scale={0.05} p={[0, 1.92, -0.03]} castShadow={false} />
      <Part geo={cyl(0.006, 0.006, 0.3, 4)} m={B.ink} p={[0, 1.88, -0.02]} castShadow={false} />
      {/* la coque, son coussin, le plaid */}
      <group position={[0, 1.05, 0]}>
        <mesh geometry={shell} material={shellMat} scale={[1, 1.25, 1]} rotation-y={Math.PI / 2} castShadow receiveShadow />
        <Part geo={SEAT} m={soft} p={[0, -0.4, 0]} castShadow={false} />
        <Part geo={BACK} m={soft} p={[0, -0.12, -0.3]} rotation-x={-0.2} castShadow={false} />
        <Part geo={SMALL} m={soft} p={[0.2, -0.24, -0.12]} rotation={[0.1, -0.5, 0.2]} castShadow={false} />
        <group position={[-0.12, -0.255, 0.12]} rotation={[0.08, 0.4, -0.1]}>
          <Part geo={PLAID} m={soft} castShadow={false} />
          <Batch geo={SPH} m={B.coral} items={TASSELS} />
        </group>
      </group>
    </group>
  )
}
