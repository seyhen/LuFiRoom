import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { MeshBasicMaterial, DoubleSide, type Group, type Mesh } from 'three'
import { useMemo } from 'react'
import { isActive, useStore } from '../../state/store'
import { reduceMotion, useSquash } from '../anim'
import { Part, cyl, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { G } from './materials'
import { useBaked } from './models'

const BH = 0.9, WATER = 0.76
// Le tonneau est un vrai fût : les douves bombent (0,38 au pied, 0,47 au ventre, 0,41 au bord), elles sont creusées de rainures
// verticales, et le bord se roule vers l'intérieur. `rAt(y)` : le rayon extérieur à la hauteur y.
const rAt = (y: number) => 0.385 + 0.085 * Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, (y + 0.06) / (BH + 0.12)))), 0.9) * (1 + 0.02 * y)
/**
 * Le tonneau d'eau de pluie, objet « gouttière » : un tonneau de chêne cerclé de fer, plein d'eau jusqu'au bord ; au-dessus, la
 * gouttière qui descend du chéneau le long du poteau, son coude et sa goulotte d'où tombe un filet. Quand le son joue, le filet est
 * plein, des ronds s'élargissent sur l'eau ; sinon il goutte à peine. Une louche de cuivre est accrochée au bord.
 * `position` est le pied du tonneau, collé au poteau d'angle.
 */
export function RainBarrel({ position }: { position: V3 }) {
  const [barrel, barrelM] = useBaked('barrel', { roughness: 0.6, clearcoat: 0.25 }, 1.25)
  const g = useRef<Group>(null!), stream = useRef<Mesh>(null!), rings = [useRef<Mesh>(null!), useRef<Mesh>(null!)], t = useRef(0)
  const mats = useMemo(() => [0, 1].map(() => new MeshBasicMaterial({ color: 0xeafaff, transparent: true, opacity: 0, depthWrite: false, side: DoubleSide })), [])
  useSquash('barrel', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), on = isActive(useStore.getState(), 'barrel')
    if (!reduceMotion) t.current += dt * (on ? 1 : 0.35)
    const k = on ? 1 : 0.3
    stream.current.scale.set(k, 1, k)
    const sm = stream.current.material as MeshBasicMaterial
    sm.opacity = on ? 0.75 : 0.35
    rings.forEach((r, i) => {
      const f = (t.current * 0.9 + i * 0.5) % 1
      r.current.scale.setScalar(0.04 + f * 0.3)
      mats[i].opacity = (1 - f) * (on ? 0.6 : 0.25)
    })
  })
  return (
    <group ref={g} userData={{ id: 'barrel' }} position={position}>
      <Static>
        {/* les douves, les cerceaux rivetés, la bonde, la louche, la gouttière et ses colliers (scripts/blender/greenhouse/barrel.py) */}
        <Part geo={barrel} m={barrelM} />
        {/* l'eau, un peu sous le bord */}
        <Part geo={cyl(rAt(WATER) - 0.027, rAt(WATER) - 0.027, 0.012, 40)} m={G.barrelWater} p={[0, WATER, 0]} castShadow={false} />
      </Static>
      {/* le filet : un fin cylindre d'eau, de la goulotte à la surface */}
      <mesh ref={stream} material={G.stream} position={[-0.02, (1.22 + WATER) / 2, -0.02]} userData={LIVE} raycast={() => {}}>
        <cylinderGeometry args={[0.013, 0.01, 1.22 - WATER, 8]} />
      </mesh>
      {rings.map((r, i) => (
        <mesh key={i} ref={r} material={mats[i]} position={[-0.02, WATER + 0.01, -0.02]} rotation-x={-Math.PI / 2} userData={LIVE} raycast={() => {}}>
          <ringGeometry args={[0.9, 1, 28]} />
        </mesh>
      ))}
    </group>
  )
}
