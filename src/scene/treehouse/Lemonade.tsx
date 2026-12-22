import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach, rand } from '../../math'
import { rb } from './box'
import { SPH_MID as SPH } from '../igloo/spheres'
import { Part, cyl, noRay, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { reduceMotion, useSquash } from '../anim'
import { T } from './materials'
import { CLOTH, useBaked } from './baked'

const TOP = 0.4 // le dessus de la caisse retournée (nappe comprise)
const P = { x: -0.06, z: 0.0, r: 0.1, h: 0.27, fill: 0.2 } // le pichet ; `fill` : la hauteur de la citronnade
const GLASS = { r: 0.048, h: 0.11 }

/** Un verre (ou le pichet) : la paroi ouverte, son fond épais, son bord. Transparent, il ne masque pas la citronnade. */
function Glassware({ p, r, h }: { p: V3; r: number; h: number }) {
  return (
    <group position={p}>
      <mesh material={T.pitcher} position={[0, h / 2, 0]} raycast={noRay} renderOrder={3}>
        <cylinderGeometry args={[r, r * 0.92, h, 24, 1, true]} />
      </mesh>
      <mesh material={T.pitcher} position={[0, 0.008, 0]} raycast={noRay} renderOrder={3}>
        <cylinderGeometry args={[r * 0.92, r * 0.92, 0.016, 24]} />
      </mesh>
      <mesh material={T.pitcher} position={[0, h, 0]} rotation-x={Math.PI / 2} raycast={noRay} renderOrder={3}>
        <torusGeometry args={[r - 0.002, 0.004, 6, 24]} />
      </mesh>
    </group>
  )
}

/**
 * La citronnade, sur une caisse à pommes retournée en guise de table, au devant de la cabane, sous une nappe à carreaux : le pichet
 * de verre (la citronnade trouble, des glaçons, des rondelles de citron, un brin de menthe), deux verres dont un entamé avec sa paille,
 * un demi-citron sur une petite planche et son couteau. C'est l'objet « les glaçons » : quand le son joue, des bulles montent dans
 * le pichet, et à chaque tintement qu'on entend un glaçon bouge et se cogne au verre.
 */
export function Lemonade({ position, ry = 0 }: { position: V3; ry?: number }) {
  const g = useRef<Group>(null!), cubes = useRef<Group[]>([]), bubbles = useRef<Mesh[]>([])
  const st = useRef({ seen: 0, knock: 0, who: 0, on: 0 })
  const bub = useMemo(() => Array.from({ length: 9 }, () => ({ x: rand(-0.06, 0.06), z: rand(-0.06, 0.06), y: rand(0, 1), sp: rand(0.15, 0.3) })), [])
  useSquash('lemonade', g)
  const { geo, m } = useBaked('lemonade', CLOTH, 1.05)
  const ICE: V3[] = [[0.03, 0, 0.02], [-0.035, 0, 0.01], [0.0, 0, -0.04]]
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, store = useStore.getState(), on = isActive(store, 'lemonade')
    const n = 0
    if (n !== s.seen) {
      s.seen = n
      if (on && !reduceMotion) { s.knock = 1; s.who = (s.who + 1) % ICE.length }
    }
    s.knock = Math.max(0, s.knock - dt * 2.2)
    s.on = approach(s.on, on ? 1 : 0, dt)
    cubes.current.forEach((c, i) => {
      const k = i === s.who ? s.knock : 0
      c.position.y = TOP + P.fill - 0.012 + Math.sin(k * Math.PI * 3) * 0.012 * k
      c.rotation.set(0.3 + i, i * 1.3 + k * 0.4, 0.2 + Math.sin(k * 9) * 0.15 * k)
    })
    bubbles.current.forEach((m, i) => {
      const b = bub[i]
      if (!reduceMotion) b.y += dt * b.sp
      if (b.y > 1) b.y = 0
      m.visible = s.on > 0.05
      m.position.set(P.x + b.x, TOP + 0.02 + b.y * (P.fill - 0.03), P.z + b.z)
      m.scale.setScalar(0.006 * s.on * (0.6 + b.y * 0.6))
    })
  })
  return (
    <group ref={g} userData={{ id: 'lemonade' }} position={position} rotation-y={ry}>
      <Static>
        {/* la caisse à pommes, la nappe à carreaux qui retombe, la planchette et le demi-citron, le couteau, les rondelles, la menthe,
            la paille, un citron et un torchon au pied : le modèle Blender `lemonade` */}
        <Part geo={geo} m={m} />
        {/* la citronnade dans le pichet et les verres (trouble, translucide : on y voit les rondelles et les bulles) */}
        <Part geo={cyl(P.r - 0.008, P.r * 0.92 - 0.008, P.fill, 24)} m={T.lemonade} p={[P.x, TOP + 0.016 + P.fill / 2, P.z]} castShadow={false} />
        <Part geo={cyl(GLASS.r - 0.006, GLASS.r * 0.92 - 0.006, 0.08, 20)} m={T.lemonade} p={[0.17, TOP + 0.016 + 0.04, 0.1]} castShadow={false} />
        <Part geo={cyl(GLASS.r - 0.006, GLASS.r * 0.92 - 0.006, 0.045, 20)} m={T.lemonade} p={[0.15, TOP + 0.016 + 0.0225, -0.11]} castShadow={false} />
        {/* le bec et l'anse du pichet */}
        <mesh material={T.pitcher} position={[P.x + P.r + 0.012, TOP + P.h - 0.02, P.z]} rotation-z={-0.6} raycast={noRay} renderOrder={3}>
          <cylinderGeometry args={[0.02, 0.04, 0.05, 12, 1, true]} />
        </mesh>
        <mesh material={T.pitcher} position={[P.x - P.r - 0.03, TOP + 0.15, P.z]} raycast={noRay} renderOrder={3}>
          <torusGeometry args={[0.06, 0.012, 8, 16]} />
        </mesh>
      </Static>
      {/* le verre (dessiné après ce qu'il contient) */}
      <Glassware p={[P.x, TOP, P.z]} r={P.r} h={P.h} />
      <Glassware p={[0.17, TOP, 0.1]} r={GLASS.r} h={GLASS.h} />
      <Glassware p={[0.15, TOP, -0.11]} r={GLASS.r} h={GLASS.h} />
      {/* les glaçons qui flottent, et les bulles */}
      <group userData={LIVE}>
        {ICE.map((c, i) => (
          <group key={i} ref={(o) => o && (cubes.current[i] = o)} position={[P.x + c[0], TOP + P.fill, P.z + c[2]]}>
            <mesh geometry={rb(0.045, 0.04, 0.045, 0.012)} material={T.ice} />
          </group>
        ))}
        {bub.map((_, i) => <mesh key={i} ref={(m) => m && (bubbles.current[i] = m)} geometry={SPH} material={T.bubble} raycast={noRay} renderOrder={2} />)}
      </group>
    </group>
  )
}
