import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { rand } from '../../math'
import { useParticles, useSquash } from '../anim'
import { preloadGlb } from '../glb'
import { M } from '../materials'
import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { noteTexA, noteTexB } from '../textures'
import { useVerts } from './baked'
import { B } from './materials'

preloadGlb('bedroom', ['radio'])

/**
 * La radio du bureau : la coque menthe, la façade crème, le haut-parleur en fleur et la poignée viennent de Blender
 * (scripts/blender/bedroom/radio.py). Ici, ce qui vit : le cadran éclairé, l'aiguille, l'antenne qui bouge, une note qui s'envole et une
 * pulsation à chaque kick.
 */
export function Radio({ position }: { position: V3 }) {
  const [px, py, pz] = position, body = useVerts('radio')
  const g = useRef<Group>(null!), needle = useRef<Mesh>(null!), antenna = useRef<Group>(null!)
  const notes = useParticles()
  const beat = useRef({ seen: useStore.getState().kicks, at: -10, flip: false })
  useFrame(({ clock }) => {
    const s = useStore.getState(), on = isActive(s, 'radio'), t = clock.elapsedTime, b = beat.current
    if (s.kicks !== b.seen) {
      b.seen = s.kicks
      b.at = t
      if (on) {
        b.flip = !b.flip
        notes.emit(b.flip ? noteTexA : noteTexB, px + rand(-0.3, 0.3), py + 0.7, pz + 0.15, { size: 0.26, life: 2.6, vy: 0.55, sway: 0.12 })
      }
    }
    M.dial.emissiveIntensity = on ? 0.9 : 0.08
    needle.current.position.x = 0.1 + (on ? 0.1 + Math.sin(t * 0.3) * 0.02 : 0)
    antenna.current.rotation.z = 0.35 + (on ? Math.sin(t * 3.1) * 0.05 : 0)
  })
  useSquash('radio', g, (t) => (isActive(useStore.getState(), 'radio') ? Math.exp(-(t - beat.current.at) * 9) * 0.05 : 0))
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position}>
        <Part geo={body} m={B.vinyl} />
        {/* le cadran lumineux, dans sa collerette, et l'aiguille */}
        <Part geo={rbox(0.295, 0.115, 0.03, 0.014)} m={M.dial} p={[0.175, 0.345, 0.185]} castShadow={false} />
        <mesh ref={needle} geometry={rbox(0.014, 0.088, 0.014, 0.005)} material={M.red} position={[0.1, 0.345, 0.205]} />
        <group ref={antenna} position={[-0.3, 0.47, -0.09]} rotation-z={0.35}>
          <Part geo={cyl(0.012, 0.014, 0.62, 8)} m={M.plum} p={[0, 0.31, 0]} />
          <Part geo={SPH} m={M.pink} scale={0.04} p={[0, 0.63, 0]} />
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
