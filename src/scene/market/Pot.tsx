import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Group, type Mesh, type MeshBasicMaterial } from 'three'
import { isActive, useStore } from '../../state/store'
import { TAU, approach } from '../../math'
import { Part, noRay, type V3 } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { Steam } from '../objects/Steam'
import { useBaked } from './baked'
import { ringTex } from './textures'

const H = 0.44
/** Le bouillon : 4 cm sous le bord (pied du faitout à 0,07) ; les ronds des bulles flottent 8 mm au-dessus. */
const BROTH = H - 0.04
const BUBBLES = 4

/**
 * La marmite de bouillon, sur son réchaud : un grand faitout d'acier plein à ras bord d'un bouillon doré, deux anses, un couvercle
 * appuyé contre sa panse et une louche posée en travers. Quand elle frémit, des bulles crèvent la surface et une vapeur épaisse
 * monte ; au repos elle fume à peine.
 */
export function Pot({ position }: { position: V3 }) {
  const g = useRef<Group>(null!), bubbles = useRef<Mesh[]>([]), k = useRef(0)
  const on = useStore((s) => isActive(s, 'pot'))
  useSquash('pot', g)
  const [geo, m] = useBaked('pot', { roughness: 0.35, clearcoat: 0.7 })
  useFrame(({ clock }, delta) => {
    const t = clock.elapsedTime
    k.current = approach(k.current, isActive(useStore.getState(), 'pot') ? 1 : 0.15, Math.min(delta, 0.05) * 1.2)
    bubbles.current.forEach((b, i) => {
      const p = reduceMotion ? 0.5 : (t * (0.35 + (i % 3) * 0.12) + i * 0.37) % 1 // phase linéaire en t : fréquence fixe par bulle
      const a = (i / BUBBLES) * TAU + i * 0.8, r = 0.04 + ((i * 53) % 17) * 0.011
      b.position.set(Math.cos(a) * r, BROTH + 0.018, Math.sin(a) * r)
      b.scale.setScalar(0.03 + p * 0.1)
      ;(b.material as MeshBasicMaterial).opacity = Math.sin(Math.PI * p) * 0.55 * k.current
    })
  })
  return (
    <group ref={g} userData={{ id: 'pot' }} position={position}>
      {/* le réchaud, le faitout ouvert et son bouillon, les anses, le couvercle debout, la louche, le tuyau de gaz : modèle Blender `pot` */}
      <Part geo={geo} m={m} />
      {/* les bulles qui crèvent la surface */}
      <group position={[0, 0.07, 0]}>
        {Array.from({ length: BUBBLES }, (_, i) => (
          <mesh key={i} ref={(el) => void (el && (bubbles.current[i] = el))} rotation-x={-Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[1, 1]} />
            <meshBasicMaterial map={ringTex} color={0xffe6b0} transparent depthWrite={false} opacity={0} blending={AdditiveBlending} />
          </mesh>
        ))}
      </group>
      <Steam at={[0, H + 0.2, 0]} every={on ? 0.9 : 1.8} />
    </group>
  )
}
