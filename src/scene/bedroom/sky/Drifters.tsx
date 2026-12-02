import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { SphereGeometry, type Group } from 'three'
import { reduceMotion } from '../../anim'
import { Batch, type Item } from '../../parts'
import { cloudBumps } from './clouds'
import { S } from './layout'
import { K } from './materials'

// De petits nuages qui passent lentement au fond du ciel, de gauche à droite, et reviennent de l'autre côté hors de l'écran :
// le ciel vit sans qu'on le remarque. Chacun : trois boules (un ventre, deux bosses). Immobiles avec `prefers-reduced-motion`.
const BALL = new SphereGeometry(1, 20, 14), BUMP = new SphereGeometry(1, 12, 9)
const PUFF: Item[] = [[0, 0, 1, 0.62], [-0.75, -0.12, 0.66, 0.5], [0.72, -0.15, 0.6, 0.45]].map(([x, y, r, ry]) => ({ p: [x, y, 0], s: [r, ry, r * 0.8], c: 0xf3edf8 }))
const BUMPS = cloudBumps(PUFF)
const DRIFT = [
  { sy: 8.2, dz: -8, s: 0.55, speed: 0.11, x0: -6 },
  { sy: 6.4, dz: -9, s: 0.42, speed: 0.08, x0: 4 },
  { sy: 9.6, dz: -10, s: 0.36, speed: 0.06, x0: 11 },
  { sy: 5.2, dz: -9, s: 0.32, speed: 0.07, x0: -13 },
]
const SPAN = 32 // de -16 à +16 à l'écran : la boucle se fait toujours hors du cadre, même sur grand écran

export function Drifters() {
  const g = useRef<(Group | null)[]>([]), x = useRef(DRIFT.map((d) => d.x0))
  useFrame((_, dt) => {
    DRIFT.forEach((d, i) => {
      if (!reduceMotion) x.current[i] += Math.min(dt, 0.05) * d.speed
      const sx = ((((x.current[i] + 16) % SPAN) + SPAN) % SPAN) - 16
      g.current[i]?.position.set(...S(sx, d.sy, d.dz))
    })
  })
  return (
    <>
      {DRIFT.map((d, i) => (
        <group key={i} ref={(o) => void (g.current[i] = o)} position={S(d.x0, d.sy, d.dz)} rotation-y={Math.PI / 4} scale={d.s}>
          <Batch geo={BALL} m={K.cloud} items={PUFF} />
          <Batch geo={BUMP} m={K.cloud} items={BUMPS} />
        </group>
      ))}
    </>
  )
}
