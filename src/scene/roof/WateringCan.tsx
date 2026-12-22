import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { gummy } from '../materials'
import { Part, SPH_LO } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { R } from './materials'
import { useToy } from './models'

/** L'arrosoir sur sa caisse, devant la jardinière de lavande : son pied au sol. */
export const CAN = { x: -0.5, z: -2.11, crate: 0.4, face: 0.9 }
const POT = { soil: 0.49 } // la terre de la jardinière de lavande (voir Planters)
const water = gummy(0xcfeaff, { roughness: 0.1, clearcoat: 1, transparent: true, opacity: 0.8, depthWrite: false })
const DROPS = 7
const TILT = 0.38 // rad : de combien il s'incline pour verser

/**
 * L'arrosoir de zinc, posé sur une caisse devant la jardinière de lavande (modèles Blender : can.py, et `canstand` de props.py). Quand le son
 * joue, il s'incline vers la jardinière, et un filet d'eau tombe de la pomme dans la terre ; il se redresse en s'arrêtant.
 */
export function WateringCan() {
  const g = useRef<Group>(null!), tilt = useRef<Group>(null!), drops = useRef<(Mesh | null)[]>([]), st = useRef({ k: 0, t: 0 })
  const can = useToy('can'), stand = useToy('canstand')
  useSquash('watering', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, on = isActive(useStore.getState(), 'watering')
    s.k = approach(s.k, on ? 1 : 0, dt * 0.9)
    tilt.current.rotation.z = -TILT * s.k
    if (!reduceMotion) s.t += dt * (0.9 + s.k * 0.4)
    // le bout de la pomme (0.6, 0.4) tourné autour du centre du corps (0, 0.13) : dans le repère du bec (+x), relatif au dessus de la caisse
    const c = Math.cos(TILT * s.k), sn = Math.sin(TILT * s.k), rx = 0.6, ry = 0.27
    const lx = rx * c + ry * sn, ly = 0.13 - rx * sn + ry * c
    const fall = Math.max(0.05, CAN.crate + ly - POT.soil)
    drops.current.forEach((d, i) => {
      if (!d) return
      const f = (s.t * 1.7 + i / DROPS) % 1
      d.visible = s.k > 0.55
      d.position.set(lx, ly - f * fall, 0)
      d.scale.set(0.02, 0.06 * (0.5 + f), 0.02)
    })
  })
  return (
    <group ref={g} userData={{ id: 'watering' }} position={[CAN.x, 0, CAN.z]} rotation-y={0.4}>
      <Part geo={stand} m={R.toy} />
      {/* le groupe qui se tourne vers le pot (le bec vers +x), puis s'incline autour du centre du corps */}
      <group position={[0, CAN.crate, 0]} rotation-y={CAN.face - 0.4}>
        <group ref={tilt} position={[0, 0.13, 0]}>
          <Part geo={can} m={R.toy} p={[0, -0.13, 0]} />
        </group>
        {/* le filet d'eau : de petites gouttes étirées qui tombent de la pomme dans la terre de la jardinière */}
        {Array.from({ length: DROPS }, (_, i) => (
          <mesh key={i} ref={(m) => { drops.current[i] = m }} geometry={SPH_LO} material={water} visible={false} />
        ))}
      </group>
    </group>
  )
}
