import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Mesh } from 'three'
import { clamp, lerp, smooth } from '../../math'
import { Part, rbox, type V3 } from '../parts'
import { Static } from '../Static'
import { Steam } from '../objects/Steam'
import { I } from './materials'
import { useBaked, GLOSSY, WOODY } from './models'

const TOP = 0.32 // le dessus de la caisse
const MUG = { x: 0.12, z: 0.04 }
const LIFT = 0.8, FLOW = 2.4, DOWN = 0.6 // le geste, en secondes : lever, verser, reposer (au repos : t grand)

/**
 * Le thermos de cacao, sur une petite caisse de bois au devant de la pièce, à côté d'un quart émaillé blanc cerclé de bleu.
 * Quand le son joue, à chaque fois qu'on entend le cacao couler (le compteur `pulses.cocoa`, avancé par le canal audio), le thermos
 * se lève, se penche au-dessus du quart, un filet de cacao coule et le quart se remplit ; puis il se repose. Le quart fume.
 */
export function Thermos({ position }: { position: V3 }) {
  const [geo, m] = useBaked('cocoa', WOODY)
  const [flaskGeo, flaskM] = useBaked('flask', GLOSSY)
  const g = useRef<Group>(null!), flask = useRef<Group>(null!), stream = useRef<Mesh>(null!), level = useRef<Group>(null!)
  const st = useRef({ t: 99, fill: 0.75, on: 0 })
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current
    s.t += dt
    const t = s.t, end = LIFT + FLOW
    const k = smooth(clamp(t / LIFT, 0, 1)) * (1 - smooth(clamp((t - end) / DOWN, 0, 1)))
    flask.current.position.set(lerp(-0.12, MUG.x - 0.13, k), TOP + 0.135 + 0.26 * k, lerp(-0.02, MUG.z, k))
    flask.current.rotation.z = -1.85 * k
    const pouring = t > LIFT && t < end
    stream.current.visible = pouring
    if (pouring) s.fill = Math.min(0.95, s.fill + dt * 0.1)
    else s.fill = Math.max(0.6, s.fill - dt * 0.004) // on boit, lentement
    // le quart est ouvert (Vessel) : le cacao reste haut, sinon le bord de devant le cache
    level.current.position.y = TOP + 0.025 + 0.09 * s.fill
  })
  return (
    <group ref={g} position={position} rotation-y={-0.5} scale={1.3}>
      <Static>
        {/* le modèle Blender (cocoa.py) : la caisse à claire-voie, le quart émaillé ouvert, la boîte de cacao, la cuillère, le bouchon-gobelet */}
        <Part geo={geo} m={m} />
        {/* le pochoir de l'expédition sur la face avant, entre les tasseaux */}
        <mesh material={I.stencil} position={[0, 0.15, 0.218]}>
          <planeGeometry args={[0.38, 0.19]} />
        </mesh>
      </Static>
      {/* le cacao dans le quart, qui monte quand on verse */}
      <group ref={level} position={[MUG.x, TOP + 0.07, MUG.z]}>
        <mesh material={I.cocoa}>
          <cylinderGeometry args={[0.054, 0.054, 0.006, 24]} />
        </mesh>
        {/* deux guimauves qui flottent */}
        <Part geo={rbox(0.028, 0.02, 0.028, 0.009)} m={I.marsh} p={[0.02, 0.008, 0.012]} rotation-y={0.5} castShadow={false} />
        <Part geo={rbox(0.026, 0.02, 0.026, 0.009)} m={I.marsh} p={[-0.018, 0.008, -0.014]} rotation-y={1.1} castShadow={false} />
      </group>
      {/* le thermos (flask.py) : son corps d'émail vert, le bandeau rouille et son étiquette, le bec, les bagues et l'anse gainée */}
      <group ref={flask} position={[-0.12, TOP + 0.135, -0.02]}>
        <Part geo={flaskGeo} m={flaskM} />
      </group>
      {/* le filet de cacao, du bec au quart, pendant qu'on verse */}
      <mesh ref={stream} material={I.cocoa} position={[MUG.x + 0.02, TOP + 0.225, MUG.z]} visible={false}>
        <cylinderGeometry args={[0.007, 0.009, 0.24, 8]} />
      </mesh>
      <Steam at={[MUG.x, TOP + 0.15, MUG.z]} every={1.4} />
    </group>
  )
}
