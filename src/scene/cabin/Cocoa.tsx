import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { rand } from '../../math'
import { Part, noRay } from '../parts'
import { reduceMotion, useParticles } from '../anim'
import { wispTex, wispTexes } from '../textures'
import { useBaked } from './models'

// Le mug est à (0,4 ; 0,12) du pied de la table, sur son plateau (y = 0,62).
const TABLE: [number, number, number] = [2.0, 0, -0.65]
const P = [2.4, 0.62, -0.53] as const

/**
 * La table d'appoint et ce qu'elle porte (scripts/blender/cabin/tabletop.py) : pied ventru à trois griffes, gros mug de chocolat aux guimauves
 * et au sucre d'orge sur son napperon, pain d'épice, orange piquée de clous de girofle, cannelle. À poser dans le `<Static>`.
 */
export function SideTable() {
  const [geo, m] = useBaked('tabletop', { roughness: 0.45, clearcoat: 0.45 })
  return <Part geo={geo} m={m} p={TABLE} />
}

/** Le chocolat fume en grosses volutes douces. */
export function CocoaSteam() {
  const steam = useParticles(), since = useRef(0)
  useFrame((_, delta) => {
    if (reduceMotion) return
    since.current += Math.min(delta, 0.05)
    if (since.current > 0.4) {
      since.current = 0
      steam.emit(wispTexes, P[0] + rand(-0.04, 0.04), P[1] + 0.4, P[2] + rand(-0.03, 0.03), { size: 0.42, life: 3.4, vy: 0.2, sway: 0.08, grow: 0.8, peak: 0.85, soft: true })
    }
  })
  const still = useMemo(() => [[0, 0.62, 0.5, 0.9], [0.03, 0.95, 0.42, 0.55]], [])
  return (
    <>
      <group ref={steam.group} />
      {reduceMotion &&
        still.map(([dx, dy, s, o], i) => (
          <sprite key={i} scale={s} position={[P[0] + dx, P[1] + dy, P[2]]} raycast={noRay}>
            <spriteMaterial map={wispTex} transparent depthWrite={false} opacity={o} />
          </sprite>
        ))}
    </>
  )
}
