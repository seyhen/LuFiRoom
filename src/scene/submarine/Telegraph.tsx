import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { Part, SPH, cyl, rbox } from '../parts'
import { useBaked, METAL } from './baked'
import { mood, reduceMotion, useSquash } from '../anim'
import { smooth } from '../../math'
import { DOT, S } from './materials'
import { LIVE, Static } from '../Static'

/** Le télégraphe de machines : son pied au sol, devant la droite de la pièce. */
export const TELEGRAPH = { x: 2.5, z: 1.8, head: 1.38 }
const FULL = -1.5 // « AVANT TOUTE » : trois crans de 0,5 rad vers la droite du cadran

/**
 * Le télégraphe de machines (scripts/blender/submarine/telegraph.py : socle, fût, tambour, timbre, chiffon) : un fût de laiton sur un socle de fonte, un grand cadran émaillé (STOP en haut, AVANT à droite,
 * ARRIÈRE à gauche) et sa poignée. Quand on lance la machine, la poignée plonge sur AVANT TOUTE et l'aiguille de réponse la suit,
 * un peu en retard, en tremblant comme le reste du bateau.
 */
export function Telegraph() {
  const g = useRef<Group>(null!), order = useRef<Group>(null!), answer = useRef<Group>(null!), head = useRef<Group>(null!)
  const o = useRef({ a: 0, v: 0 }), r = useRef(0)
  useSquash('telegraph', g)
  const model = useBaked('telegraph', METAL)
  useFrame(({ clock }, delta) => {
    const dt = Math.min(delta, 0.05), t = clock.elapsedTime, on = isActive(useStore.getState(), 'telegraph')
    // la poignée est un ressort amorti (elle dépasse un peu son cran), la réponse un fil qui suit
    const s = o.current
    s.v += ((on ? FULL : 0) - s.a) * 70 * dt - s.v * 9 * dt
    s.a += s.v * dt
    r.current += (s.a - r.current) * Math.min(1, dt * 2.2)
    order.current.rotation.z = s.a
    answer.current.rotation.z = r.current
    head.current.position.x = reduceMotion ? 0 : on ? Math.sin(t * 43) * 0.0035 : 0
    // la nuit, la lampe du cadran s'allume : le cadran reste lisible
    S.telegraph.emissiveIntensity = 0.08 + smooth(mood.night) * 0.5
  })
  return (
    <group ref={g} userData={{ id: 'telegraph' }} position={[TELEGRAPH.x, 0, TELEGRAPH.z]} rotation-y={0.8}>
      <Static>
      <Part geo={model.geo} m={model.m} />
      <group ref={head} position={[0, TELEGRAPH.head, 0]} userData={LIVE}>
        <Static>
        {/* la face émaillée et la vitre (le tambour, la lunette et le timbre sont dans le modèle) */}
        <mesh material={S.telegraph} position={[0, 0, 0.106]}>
          <circleGeometry args={[0.37, 48]} />
        </mesh>
        <Part geo={cyl(0.37, 0.37, 0.008, 40)} m={S.glass} p={[0, 0, 0.16]} rotation-x={Math.PI / 2} castShadow={false} />
        {/* l'aiguille de réponse (laiton, fine) sous la poignée d'ordre (rouge, large) */}
        <group ref={answer} position={[0, 0, 0.115]} userData={LIVE}>
          <Part geo={rbox(0.026, 0.3, 0.01, 0.006)} m={S.brass} p={[0, 0.15, 0]} castShadow={false} />
          <Part geo={DOT} m={S.brass} scale={[0.026, 0.04, 0.012]} p={[0, 0.32, 0]} castShadow={false} />
        </group>
        <group ref={order} position={[0, 0, 0.135]} userData={LIVE}>
          {/* la poignée d'ordre : une barre fine qui laisse lire le cran, et sa prise au-delà du cadran, sur la lunette */}
          <Part geo={rbox(0.026, 0.4, 0.014, 0.008)} m={S.red} p={[0, 0.2, 0]} castShadow={false} />
          <Part geo={SPH} m={S.red} scale={[0.045, 0.055, 0.03]} p={[0, 0.43, 0.035]} castShadow={false} />
        </group>
        <Part geo={DOT} m={S.brass} scale={0.04} p={[0, 0, 0.15]} castShadow={false} />
        </Static>
      </group>
      </Static>
    </group>
  )
}
