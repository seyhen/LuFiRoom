import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { reduceMotion } from '../../anim'
import { noRay, type V3 } from '../../parts'
import { useShape } from '../shape'
import { O } from './props'

// Les nuages de Paris derrière les toits : de gros cumulus au ventre plat et bleuté, dessus clair, d'une seule peau
// (des bouffées fondues ensemble dans Blender, beings.py : on ne voit plus les boules se couper). Ils glissent lentement vers la droite de l'écran et reviennent hors cadre.

const R2 = Math.SQRT1_2

export interface CloudSpec { p: V3; s: number; shape: 'cloud_a' | 'cloud_b' | 'cloud_c'; speed: number }
const U = 17

/** Des cumulus qui glissent vers la droite de l'écran (axe x − z). `p` est leur place de départ ; ils bouclent entre −17 et 17. */
export function Clouds({ list }: { list: CloudSpec[] }) {
  const g = useRef<(Group | null)[]>([]), off = useRef(list.map(() => 0))
  const geos = { cloud_a: useShape('cloud_a'), cloud_b: useShape('cloud_b'), cloud_c: useShape('cloud_c') }
  useFrame((_, dt) => {
    list.forEach((c, i) => {
      if (!reduceMotion) off.current[i] += Math.min(dt, 0.05) * c.speed
      const u0 = (c.p[0] - c.p[2]) * R2, span = 2 * U
      const u = ((((u0 + off.current[i] + U) % span) + span) % span) - U, d = u - u0
      g.current[i]?.position.set(c.p[0] + d * R2, c.p[1], c.p[2] - d * R2)
    })
  })
  return (
    <>
      {list.map((c, i) => (
        <group key={i} ref={(o) => void (g.current[i] = o)} position={c.p} rotation-y={Math.PI / 4} scale={c.s}>
          <mesh geometry={geos[c.shape]} material={O.cloud} raycast={noRay} />
        </group>
      ))}
    </>
  )
}
