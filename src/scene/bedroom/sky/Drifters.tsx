import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { reduceMotion } from '../../anim'
import { preloadGlb } from '../../glb'
import { Part } from '../../parts'
import { useVerts } from '../baked'
import { S } from './layout'
import { K } from './materials'

// De petits nuages qui passent lentement au fond du ciel, de gauche à droite, et reviennent de l'autre côté hors de l'écran :
// le ciel vit sans qu'on le remarque. Immobiles avec `prefers-reduced-motion`.
preloadGlb('bedroom', ['puff'])
const DRIFT = [
  { sy: 8.2, dz: -8, s: 0.55, speed: 0.11, x0: -6 },
  { sy: 6.4, dz: -9, s: 0.42, speed: 0.08, x0: 4 },
  { sy: 9.6, dz: -10, s: 0.36, speed: 0.06, x0: 11 },
  { sy: 5.2, dz: -9, s: 0.32, speed: 0.07, x0: -13 },
]
const SPAN = 32 // de -16 à +16 à l'écran : la boucle se fait toujours hors du cadre, même sur grand écran

export function Drifters() {
  const puff = useVerts('puff')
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
          <Part geo={puff} m={K.cloud} castShadow={false} receiveShadow={false} />
        </group>
      ))}
    </>
  )
}
