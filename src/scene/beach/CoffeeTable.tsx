import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { PointLight } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { Color } from 'three'
import { blob, box, ell } from '../blob'
import { Part, cyl, rbox } from '../parts'
import { skin } from '../materials'
import { pillow, soft, stripes, turned } from './soft'
import { Candle } from '../objects/Candle'
import { B } from './materials'
import { Vessel, innerR } from '../igloo/Vessel'
import { Scallop, Whelk } from './Corner'

// Le plateau de bois flotté : une dalle ovale, au bord un peu vivant (trois nœuds), veinée dans le sens de la longueur.
const wood = skin({ roughness: 0.62, clearcoat: 0.15, sheen: 0.1 })
const TOP = blob(
  [
    ell([0, 0, 0], [0.58, 0.04, 0.4], { color: 0xcdb99f }),
    ell([0.5, -0.005, 0.12], [0.1, 0.038, 0.1], { color: 0xcdb99f, k: 0.05 }),
    ell([-0.52, 0, -0.1], [0.09, 0.036, 0.1], { color: 0xcdb99f, k: 0.05 }),
    ell([0.1, 0, -0.38], [0.14, 0.036, 0.06], { color: 0xcdb99f, k: 0.05 }),
    ell([-0.15, 0.04, 0.12], [0.03, 0.012, 0.025], { op: 'sub', k: 0.02 }),
  ],
  { h: 0.016, k: 0.05, paint: (p, c) => c.lerp(new Color(0xa88f72), 0.35 * (0.5 + 0.5 * Math.sin(p.z * 46 + Math.sin(p.x * 9) * 2.5))) },
)
// Le pied de bois flotté, tourné à la main : un renflement en haut et en bas.
const LEG = turned([[0.001, 0], [0.04, 0], [0.052, 0.02], [0.038, 0.07], [0.032, 0.17], [0.036, 0.26], [0.052, 0.31], [0.04, 0.33], [0.001, 0.33]], 12)
// Le pouf de maille corail : rond, creusé sur le dessus, des coutures en quartiers et une ceinture.
const POUF = blob(
  [
    box([0, 0, 0], [0.29, 0.17, 0.29], 0.16, { color: 0xf08a76 }),
    ell([0, 0.01, 0], [0.3, 0.17, 0.3], { color: 0xf08a76, k: 0.06 }),
    ell([0, 0.185, 0], [0.07, 0.04, 0.07], { op: 'sub', k: 0.05 }),
  ],
  {
    h: 0.02,
    k: 0.05,
    paint: (p, c) => {
      const a = Math.atan2(p.z, p.x), seam = Math.abs(Math.sin(a * 3)) < 0.07 && p.y > 0.04, belt = Math.abs(p.y + 0.02) < 0.012
      return c.lerp(new Color(0xc9604e), seam || belt ? 0.7 : Math.max(0, Math.min(1, (-0.1 - p.y) / 0.08)) * 0.5)
    },
  },
)
const FLOOR = pillow(0.62, 0.16, 0.62, 0xa8dccb)
const FLOOR2 = pillow(0.5, 0.12, 0.5, 0xf6efe4, { paint: stripes('x', 0.06, 0x2f4a6b, 0xf6efe4), hq: 0.016 })

/** Une citronnade dans un grand verre, sa paille et sa rondelle. */
function Lemonade({ p }: { p: [number, number, number] }) {
  const [x, y, z] = p
  return (
    <>
      {/* le verre est ouvert : la citronnade s'arrête sous le bord, deux glaçons flottent dessus */}
      <Vessel p={[x, y, z]} rt={0.05} rb={0.045} h={0.17} m={B.glass} inner={B.glassIn} t={0.004} />
      <Part geo={cyl(innerR(0.05, 0.045, 0.17, 0.13, 0.004), innerR(0.05, 0.045, 0.17, 0, 0.004), 0.125, 16)} m={B.lemonade} p={[x, y + 0.0675, z]} castShadow={false} />
      {[[-0.015, 0.01], [0.018, -0.012]].map(([dx, dz], i) => (
        <Part key={i} geo={rbox(0.025, 0.02, 0.025, 0.006)} m={B.glass} p={[x + dx, y + 0.13, z + dz]} rotation-y={i} castShadow={false} />
      ))}
      <Part geo={cyl(0.006, 0.006, 0.22, 6)} m={B.coral} p={[x + 0.015, y + 0.17, z]} rotation-z={-0.25} castShadow={false} />
      <Part geo={cyl(0.03, 0.03, 0.008, 14)} m={B.butter} p={[x - 0.05, y + 0.165, z]} rotation-z={1.2} castShadow={false} />
    </>
  )
}

/** Tapis de jute rond, table basse en bois flotté : un bol de coquillages, deux citronnades, un livre, une bougie. */
export function CoffeeTable() {
  return (
    <>
      <mesh material={B.jute} position={[0.35, 0.012, 0.05]} rotation-x={-Math.PI / 2} receiveShadow>
        <circleGeometry args={[1.3, 48]} />
      </mesh>
      {/* le bord du tapis, roulé en cordon, et un rang de jute plus sombre en dedans */}
      <Part m={B.jute} p={[0.35, 0.02, 0.05]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[1.29, 0.022, 6, 64]} />
      </Part>
      <Part m={B.rope} p={[0.35, 0.016, 0.05]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[1.05, 0.012, 5, 64]} />
      </Part>
      <group position={[0.35, 0, 0.05]}>
        <Part geo={TOP} m={wood} p={[0, 0.36, 0]} />
        {[[-0.32, -0.18], [0.32, -0.18], [-0.3, 0.2], [0.3, 0.2]].map(([x, z]) => (
          <Part key={`${x}${z}`} geo={LEG} m={B.driftwood} p={[x, 0.03, z]} rotation={[-z * 0.3, 0, x * 0.25]} />
        ))}
        {/* l'entretoise de corde qui relie les pieds, un peu au-dessus du sol */}
        <Part m={B.rope} p={[0, 0.12, 0]} rotation-x={Math.PI / 2} scale={[0.5, 0.34, 1]} castShadow={false}>
          <torusGeometry args={[1, 0.025, 6, 28]} />
        </Part>
        {/* le bol de coquillages */}
        <Vessel p={[-0.18, 0.4, -0.05]} rt={0.17} rb={0.11} h={0.08} m={B.turquoise} inner={B.turquoise} t={0.012} />
        <Part geo={cyl(0.1, 0.1, 0.012, 20)} m={B.sand} p={[-0.18, 0.418, -0.05]} castShadow={false} />
        <Scallop p={[-0.24, 0.425, -0.06]} rot={0.6} />
        <Scallop p={[-0.12, 0.43, -0.03]} m={B.shellPink} s={0.9} rot={-0.8} />
        <Whelk p={[-0.17, 0.445, -0.13]} rot={1.2} />
        <Scallop p={[-0.17, 0.43, 0.04]} m={B.shellPink} s={0.8} rot={2.4} />
        <Candle position={[-0.38, 0.4, 0.12]} holder="jar" height={0.1} radius={0.035} />
        <Lemonade p={[0.18, 0.4, -0.12]} />
        <Lemonade p={[0.3, 0.4, 0.06]} />
        {/* le livre, et des lunettes de soleil posées dessus */}
        <Part geo={rbox(0.26, 0.04, 0.19, 0.01)} m={B.navy} p={[0.02, 0.42, 0.14]} rotation-y={0.35} />
        {/* les lunettes de soleil : deux verres, le pont, les deux branches repliées dessous */}
        <group position={[0.02, 0.452, 0.14]} rotation-y={0.35}>
          {[-1, 1].map((s) => (
            <group key={s}>
              <Part geo={cyl(0.038, 0.038, 0.01, 18)} m={B.ink} p={[s * 0.045, 0, 0]} scale={[1, 1, 0.85]} castShadow={false} />
              <Part m={B.coral} p={[s * 0.045, 0.002, 0]} rotation-x={Math.PI / 2} scale={[1, 0.85, 1]} castShadow={false}>
                <torusGeometry args={[0.039, 0.005, 5, 18]} />
              </Part>
              <Part geo={rbox(0.008, 0.006, 0.075, 0.003)} m={B.coral} p={[s * 0.07, 0.012, -0.035]} rotation-y={-s * 0.5} castShadow={false} />
            </group>
          ))}
          <Part m={B.coral} p={[0, 0.006, -0.012]} castShadow={false}>
            <torusGeometry args={[0.012, 0.004, 5, 10, Math.PI]} />
          </Part>
        </group>
      </group>
      <CandleGlow />
      {/* un pouf corail, un gros coussin de sol */}
      <Part geo={POUF} m={soft} p={[0.2, 0.17, 1.6]} rotation-y={0.3} />
      <Part geo={FLOOR} m={soft} p={[-0.75, 0.08, 1.0]} rotation-y={0.4} castShadow={false} />
      <Part geo={FLOOR2} m={soft} p={[-0.72, 0.215, 0.98]} rotation-y={0.25} castShadow={false} />
    </>
  )
}

/** La lueur des bougies sur la table basse, le soir : une flaque de lumière dorée au milieu de la pièce. */
function CandleGlow() {
  const l = useRef<PointLight>(null!)
  useFrame(({ clock }) => void (l.current.intensity = smooth(mood.night) * (1.1 + Math.sin(clock.elapsedTime * 7) * 0.06) * Math.PI)) // × π : voir materials.ts
  return <pointLight ref={l} color={0xffb36a} intensity={0} distance={6.5} decay={1.4} position={[0.1, 0.9, 0.15]} />
}
