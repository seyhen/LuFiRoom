import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { DoubleSide, MeshBasicMaterial, type Group, type Mesh } from 'three'
import { useStore } from '../../state/store'
import { reduceMotion, useSquash } from '../anim'
import { Part, SPH, cyl, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { G } from './materials'
import { useBaked, usePlant } from './models'

const R = 1.05, WATER = 0.2
const FROG = { x: 0.55, z: -0.15 } // la grenouille chanteuse est sur le nénuphar de droite

/**
 * La grenouille : le corps rond, la tête large, deux gros yeux saillants, les pattes arrière repliées, la gorge qui gonfle quand
 * le chœur chante (`pulses.frogs`) et le corps qui se soulève un peu.
 */
function Frog({ p, ry = 0 }: { p: V3; ry?: number }) {
  const frog = usePlant('frog')
  const throat = useRef<Group>(null!), body = useRef<Group>(null!), st = useRef({ seen: useStore.getState().pulses.frogs ?? 0, song: 0 })
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, store = useStore.getState()
    const n = store.pulses.frogs ?? 0
    if (n !== s.seen) {
      s.seen = n
      if (store.on.frogs && !reduceMotion) s.song = 1
    }
    s.song = Math.max(0, s.song - dt * 1.4)
    const h = Math.sin(Math.min(1, s.song * 1.3) * Math.PI) * (s.song > 0 ? 1 : 0)
    throat.current.scale.setScalar(0.55 + h * 0.75)
    body.current.position.y = h * 0.012
  })
  return (
    <group position={p} rotation-y={ry} userData={LIVE}>
      <group ref={body}>
        {/* le corps, la tête, les yeux, les pattes (scripts/blender/greenhouse/frog.py) ; la gorge gonfle à part */}
        <Part geo={frog} m={G.plant} castShadow={false} />
        {/* la gorge : un sac clair sous le menton */}
        <group ref={throat} position={[0.098, 0.032, 0]}>
          <Part geo={SPH} m={G.frogBelly} scale={[0.04, 0.04, 0.045]} castShadow={false} />
        </group>
      </group>
    </group>
  )
}

/** Un rond dans l'eau qui s'élargit et s'efface, à chaque chant. */
function Ripple({ p }: { p: V3 }) {
  const ring = useRef<Mesh>(null!), mat = useMemo(() => new MeshBasicMaterial({ color: 0xeafaff, transparent: true, opacity: 0, depthWrite: false, side: DoubleSide }), []), st = useRef({ seen: useStore.getState().pulses.frogs ?? 0, t: 9 })
  useFrame((_, delta) => {
    const s = st.current, n = useStore.getState().pulses.frogs ?? 0
    if (n !== s.seen) {
      s.seen = n
      if (useStore.getState().on.frogs && !reduceMotion) s.t = 0
    }
    s.t += Math.min(delta, 0.05)
    const k = Math.min(1, s.t / 1.6)
    ring.current.visible = k < 1
    ring.current.scale.setScalar(0.06 + k * 0.55)
    mat.opacity = (1 - k) * 0.55
  })
  return (
    <mesh ref={ring} material={mat} position={p} rotation-x={-Math.PI / 2} raycast={() => {}} visible={false}>
      <ringGeometry args={[0.92, 1, 40]} />
    </mesh>
  )
}

/**
 * Le bassin de la serre, objet « grenouilles » : une margelle de pierre, l'eau verte et profonde, des nénuphars (deux en fleur), une
 * grenouille qui chante sur l'un d'eux, des roseaux et des massettes, des pierres moussues au bord. Quand le chœur chante, la
 * grenouille gonfle sa gorge et un rond s'élargit autour d'elle.
 */
export function Pond({ position }: { position: V3 }) {
  const g = useRef<Group>(null!)
  const [basin, basinM] = useBaked('pond', { roughness: 0.75, clearcoat: 0.1 }, 1.25)
  const plants = usePlant('pond_plants')
  useSquash('pond', g)
  return (
    <group ref={g} userData={{ id: 'pond' }} position={position}>
      <Static>
        {/* la cuve de pierre, sa margelle, ses pierres moussues (pond.py) ; nénuphars, lotus, massettes, roseaux (pond_plants.py) */}
        <Part geo={basin} m={basinM} />
        <Part geo={plants} m={G.plant} />
        {/* l'eau, sous le bord */}
        <Part geo={cyl(R - 0.06, R - 0.06, 0.012, 48)} m={G.pond} p={[0, WATER, 0]} castShadow={false} />
      </Static>
      <Frog p={[FROG.x, WATER + 0.02, FROG.z]} ry={-0.4} />
      <Ripple p={[FROG.x, WATER + 0.018, FROG.z]} />
    </group>
  )
}
