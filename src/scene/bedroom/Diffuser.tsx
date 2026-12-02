import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { LatheGeometry, Vector2, type Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach, rand } from '../../math'
import { M, gummy } from '../materials'
import { Part, SPH, cyl } from '../parts'
import { reduceMotion, useParticles, useSquash } from '../anim'
import { Static } from '../Static'
import { mistTex } from '../textures'
import { B } from './materials'

// Le pot de céramique, tourné : un pied étroit, un ventre rond, une épaule qui se resserre sous le couvercle. Le couvercle : un dôme
// menthe à lèvre roulée.
const PROFILE: [number, number][] = [[0.07, 0.02], [0.1, 0.04], [0.122, 0.08], [0.127, 0.11], [0.12, 0.15], [0.1, 0.18], [0.075, 0.2], [0.07, 0.205]]
const profileR = (y: number) => {
  for (let i = 1; i < PROFILE.length; i++) if (y <= PROFILE[i][1]) {
    const [r0, y0] = PROFILE[i - 1], [r1, y1] = PROFILE[i]
    return r0 + ((y - y0) / (y1 - y0)) * (r1 - r0)
  }
  return PROFILE[PROFILE.length - 1][0]
}
const BODY = new LatheGeometry([[0.0001, 0.02], ...PROFILE].map(([r, y]) => new Vector2(r, y)), 40)
BODY.computeVertexNormals()
const LID = new LatheGeometry([[0.082, 0.2], [0.086, 0.208], [0.08, 0.222], [0.06, 0.238], [0.032, 0.246], [0.0001, 0.248]].map(([r, y]) => new Vector2(r, y)), 40)
LID.computeVertexNormals()

/** Le diffuseur d'huiles : son pied, posé sur le tabouret du coin lecture (voir ReadingNook). */
export const DIFFUSER = { x: 2.72, y: 0.525, z: 0.42 }
const led = gummy(0xffd0e8, { emissive: 0xff9ccd, emissiveIntensity: 0.1 })

/**
 * Le diffuseur d'huiles essentielles : un pot de céramique lilas, un couvercle menthe percé, un anneau de lumière rose à sa base.
 * Quand le son joue, l'anneau s'éclaire et une colonne de brume douce monte du couvercle, s'étale et se dissout. Il prend la place
 * des livres sur le tabouret : la bougie reste sur le bord, à un pas.
 */
export function Diffuser() {
  const g = useRef<Group>(null!), mist = useParticles(), st = useRef({ k: 0, since: 0 })
  useSquash('mist', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, on = isActive(useStore.getState(), 'mist')
    s.k = approach(s.k, on ? 1 : 0, dt * 0.9)
    led.emissiveIntensity = 0.1 + s.k * 0.9
    if (!on || reduceMotion) return
    s.since += dt
    if (s.since > 0.3) {
      s.since = 0
      mist.emit(mistTex, rand(-0.015, 0.015), 0.4, rand(-0.012, 0.012), { size: 0.28, life: 4.2, vy: 0.2, sway: 0.06, grow: 2.2, peak: 1, soft: true })
    }
  })
  return (
    <group ref={g} userData={{ id: 'mist' }} position={[DIFFUSER.x, DIFFUSER.y, DIFFUSER.z]}>
      <group scale={1.45}>
      <Static>
        <Part geo={cyl(0.09, 0.095, 0.02, 32)} m={B.birch} p={[0, 0.01, 0]} />
        <Part geo={BODY} m={B.lilac} />
        {/* trois cannelures en relief autour du ventre, et le couvercle en dôme percé de sa buse */}
        {[0.08, 0.11, 0.14].map((y) => (
          <Part key={y} m={B.lilacDeep} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[profileR(y) + 0.002, 0.004, 6, 40]} />
          </Part>
        ))}
        <Part geo={LID} m={B.mintSoft} />
        <Part geo={cyl(0.026, 0.03, 0.022, 20)} m={M.plum} p={[0, 0.248, 0]} castShadow={false} />
        <Part geo={SPH} m={B.blush} scale={0.022} p={[0.115, 0.14, 0.04]} castShadow={false} />
      </Static>
      {/* l'anneau de lumière douce, autour du pot */}
      <Part m={led} p={[0, 0.045, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.1, 0.012, 8, 28]} />
      </Part>
      </group>
      {/* la brume monte du couvercle, dans le repère du pot */}
      <group ref={mist.group} />
    </group>
  )
}
