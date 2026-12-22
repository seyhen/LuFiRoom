import { useLayoutEffect, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, Object3D, type InstancedMesh } from 'three'
import { approach, clamp, smooth } from '../../math'
import { gummy } from '../materials'
import { Part, SPH_MID, noRay } from '../parts'
import { reduceMotion } from '../anim'
import { useBaked } from './baked'

/** L'étal de fruits du marchand, devant la carriole : son pied au sol. */
export const STALL = { x: 1.1, z: 2.0, top: 0.66 }
const bead = gummy(0xffffff, { roughness: 0.4, clearcoat: 0.7 })
// le soroban : sept tiges verticales, une boule du ciel (5) au-dessus de la barre et quatre boules de terre (1) dessous
const RODS = 7, BEADS = 5
const ROD_X = (r: number) => (r - 3) * 0.06
const STEP = 0.0235 // l'écart entre deux boules
const HEAVEN = { rest: 0.117, active: 0.063 }
const EARTH_ACTIVE = 0.017 // la boule de terre voisine de la barre, quand elle est remontée
const EARTH_REST = -0.0465 // et au repos, tout en bas
const colorOf = (i: number) => (i === 0 ? 0xd6334f : 0xf0e2bc)

/**
 * L'étal de fruits : un petit comptoir de bois, deux cagettes de mandarines, de pommes et de poires, et le soroban du marchand,
 * appuyé contre un tasseau. Du décor : les boules du soroban restent là où elles sont.
 */
export function FruitStall() {
  const beads = useRef<InstancedMesh>(null!), st = useRef({ k: 0, ph: 0 })
  useLayoutEffect(() => {
    const c = new Color()
    for (let r = 0; r < RODS; r++) for (let i = 0; i < BEADS; i++) beads.current.setColorAt(r * BEADS + i, c.setHex(colorOf(i)))
    if (beads.current.instanceColor) beads.current.instanceColor.needsUpdate = true
  }, [])
  const [geo, m] = useBaked('fruitstall', { roughness: 0.45, clearcoat: 0.5 })
  const dummy = useRef(new Object3D())
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, on = false
    s.k = approach(s.k, on ? 1 : 0, dt * 2)
    if (!reduceMotion) s.ph += dt * 0.9 * s.k // la phase s'ajoute image après image
    const d = dummy.current
    for (let r = 0; r < RODS; r++) {
      // la boule du ciel descend vers la barre, les boules de terre y montent l'une après l'autre : un compte qu'on refait, décalé d'une tige à l'autre
      const h = smooth(clamp(Math.sin(s.ph * 0.55 + r * 2.1) * 1.6 + 0.4, 0, 1))
      const e = (Math.sin(s.ph * 0.9 + r * 1.35) * 0.5 + 0.5) * (BEADS - 1 + 0.4)
      for (let i = 0; i < BEADS; i++) {
        const y = i === 0
          ? HEAVEN.rest + (HEAVEN.active - HEAVEN.rest) * h
          : EARTH_REST - (i - 1) * STEP + (EARTH_ACTIVE - EARTH_REST) * smooth(clamp(e - (i - 1), 0, 1))
        d.position.set(ROD_X(r), y, 0)
        d.scale.set(0.0235, 0.0125, 0.0235)
        d.updateMatrix()
        beads.current.setMatrixAt(r * BEADS + i, d.matrix)
      }
    }
    beads.current.instanceMatrix.needsUpdate = true
  })
  return (
    <group position={[STALL.x, 0, STALL.z]} rotation-y={0.25}>
      {/* le comptoir, les cagettes et leurs fruits, le cadre du soroban, le carnet, les sacs kraft : modèle Blender `fruitstall` */}
      <Part geo={geo} m={m} />
      {/* les boules du soroban : un seul tracé, repositionnées à chaque image */}
      <group position={[-0.27, STALL.top + 0.175, -0.05]} rotation-x={-0.2}>
        <instancedMesh ref={beads} args={[SPH_MID, bead, RODS * BEADS]} raycast={noRay} castShadow />
      </group>
    </group>
  )
}
