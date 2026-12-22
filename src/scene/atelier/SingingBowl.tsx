import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, MeshBasicMaterial, type Group, type Mesh } from 'three'
import { approach } from '../../math'
import { isActive, useStore } from '../../state/store'
import { Part } from '../parts'
import { LIVE } from '../Static'
import { reduceMotion, useSquash } from '../anim'
import { A } from './materials'
import { useShape } from './shape'

const TOP = 0.202 // le dessus du coussin
const H = 0.1 // la hauteur du bol
const RINGS = [0, 1, 2].map(() => new MeshBasicMaterial({ color: 0xffd27a, transparent: true, depthWrite: false, opacity: 0, blending: AdditiveBlending }))
const PERIOD = 3.2 // secondes qu'un rond met à s'élargir et s'éteindre

/**
 * Le bol chantant sur son zafu (coussin rond) au milieu du tapis : un bol de laiton, un maillet de bois à tête de feutre posé à côté,
 * des galets empilés. Quand le son joue, le bol vibre à peine et des ronds de lumière s'élargissent autour de son bord, l'un après
 * l'autre. Phase cumulée image après image : rien ne saute à l'arrêt.
 */
export function SingingBowl({ position }: { position: [number, number, number] }) {
  const g = useRef<Group>(null!), bowl = useRef<Group>(null!), rings = useRef<(Mesh | null)[]>([])
  const st = useRef({ phase: 0, amp: 0 })
  useSquash('bowl', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current
    s.amp = approach(s.amp, isActive(useStore.getState(), 'bowl') && !reduceMotion ? 1 : 0, dt * 1.5)
    s.phase += dt * s.amp
    bowl.current.scale.setScalar(1 + 0.012 * s.amp * Math.sin(s.phase * 11))
    RINGS.forEach((m, i) => {
      const k = (s.phase / PERIOD + i / RINGS.length) % 1
      const r = rings.current[i]
      if (r) r.scale.setScalar(1 + 0.9 * k)
      m.opacity = 0.9 * s.amp * (1 - k) ** 1.5 * Math.min(1, k * 8)
    })
  })
  return (
    <group ref={g} userData={{ id: 'bowl' }} position={position}>
      {/* le zafu plissé, le maillet, les galets ; puis le bol de laiton, qui vibre (Blender : props.py) */}
      <Part geo={useShape('zafu')} m={A.prop} />
      <group ref={bowl} position={[0, TOP + 0.011, 0]}>
        <Part geo={useShape('singbowl')} m={A.bowl} />
        {RINGS.map((m, i) => (
          <mesh key={i} ref={(r) => { rings.current[i] = r }} material={m} position={[0, H + 0.005, 0]} rotation-x={Math.PI / 2} userData={LIVE} renderOrder={2}>
            <torusGeometry args={[0.16, 0.007, 6, 40]} />
          </mesh>
        ))}
      </group>
    </group>
  )
}
