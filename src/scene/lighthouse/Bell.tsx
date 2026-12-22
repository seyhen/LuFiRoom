import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { Part, SPH, cyl } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { L } from './materials'
import { IRON_M, useBaked } from './models'

/** La cloche : son pivot sur la potence, au mur du fond. */
export const BELL = { x: 2.68, y: 2.1, z: -2.72 }

/**
 * La cloche de bord, pendue à une potence de fer au mur (scripts/blender/lighthouse/bell.py : `bellbracket`, la potence à volute ;
 * `bell`, l'étrier, la cloche épaisse à filets et sa longe tressée) : elle se balance et sonne, le battant tape à chaque oscillation.
 * Elle s'agite quand on écoute la cloche de la bouée.
 */
export function Bell() {
  const g = useRef<Group>(null!), swing = useRef<Group>(null!), clapper = useRef<Group>(null!), on = useRef(0)
  const bracket = useBaked('bellbracket', IRON_M), bell = useBaked('bell', IRON_M)
  useSquash('bell', g)
  useFrame(({ clock }, delta) => {
    const t = clock.elapsedTime
    on.current = approach(on.current, isActive(useStore.getState(), 'bell') ? 1 : 0, Math.min(delta, 0.05) * 1.1)
    const k = reduceMotion ? 0 : on.current, a = 0.025 + k * 0.26
    swing.current.rotation.z = Math.sin(t * 2.3) * a
    clapper.current.rotation.z = Math.sin(t * 2.3 - 0.9) * (0.1 + k * 0.6)
  })
  return (
    <group ref={g} userData={{ id: 'bell' }} position={[BELL.x, BELL.y, BELL.z]}>
      <Part geo={bracket.geo} m={bracket.m} />
      <group ref={swing} position={[0, 0.17, 0.12]}>
        <Part geo={bell.geo} m={bell.m} />
        {/* le battant, qui frappe la lèvre */}
        <group ref={clapper} position={[0, -0.22, 0]}>
          <Part geo={cyl(0.008, 0.008, 0.34, 6)} m={L.iron} p={[0, -0.17, 0]} castShadow={false} />
          <Part geo={SPH} m={L.iron} scale={0.045} p={[0, -0.36, 0]} castShadow={false} />
        </group>
      </group>
    </group>
  )
}
