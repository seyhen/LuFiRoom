import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Mesh } from 'three'
import { rand } from '../../math'
import { Part, noRay } from '../parts'
import { reduceMotion, useParticles } from '../anim'
import { mistTex } from '../textures'
import { LIVE } from '../Static'
import { O } from './materials'
import { leafTex } from './textures'
import { preloadGlb } from '../glb'
import { STONE, useBaked } from './baked'

/** Le bassin : une ellipse de centre (CX, CZ). */
export const POOL = { cx: 0.75, cz: -0.75, rx: 1.55, rz: 1.3, y: 0.05 }

// La bordure de rochers (gros et moussus au fond, bas devant, la marche plate, les galets, la mousse) et le plateau de saké qui flotte
// sont un modèle Blender (scripts/blender/onsen/poolrim.py, même tirage que l'ancien code). L'eau, les rides, la vapeur et les feuilles restent ici.
preloadGlb('onsen', ['poolrim'])

/** La vapeur qui monte du bassin, et des feuilles d'érable qui flottent en tournant doucement. */
function SteamAndLeaves() {
  const steam = useParticles(), since = useRef(0), floats = useRef<Group[]>([])
  useFrame(({ clock }, delta) => {
    const dt = Math.min(delta, 0.05), t = clock.elapsedTime
    since.current += dt
    if (!reduceMotion && since.current > 0.35) {
      since.current = 0
      // Un brouillard plutôt qu'une fumée : de petits nuages doux qui montent lentement du bassin entier, assez clairsemés pour qu'on
      // voie les macaques au travers (et pour tenir le budget de tracés : une quinzaine de nuages à la fois).
      const a = rand(0, Math.PI * 2), k = Math.sqrt(Math.random())
      steam.emit(mistTex, POOL.cx + Math.cos(a) * POOL.rx * 0.8 * k, POOL.y + 0.5, POOL.cz + Math.sin(a) * POOL.rz * 0.8 * k, { size: rand(0.45, 0.75), life: 5, vy: 0.17, sway: 0.14, grow: 0.8, peak: 0.5, soft: true })
    }
    if (!reduceMotion) floats.current.forEach((f, i) => { f.rotation.y = t * 0.1 * (i % 2 ? 1 : -1) + i; f.position.y = POOL.y + 0.012 + Math.sin(t * 1.3 + i) * 0.006 })
  })
  return (
    <>
      <group ref={steam.group} />
      {[[0.2, -0.3], [1.5, -1.3], [0.9, 0.2], [-0.1, -1.4]].map(([x, z], i) => (
        <group key={i} ref={(el) => void (el && (floats.current[i] = el))} userData={LIVE} position={[x, POOL.y + 0.012, z]}>
          <mesh rotation-x={-Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[0.16, 0.16]} />
            <meshBasicMaterial map={leafTex} transparent alphaTest={0.4} />
          </mesh>
        </group>
      ))}
    </>
  )
}

/** Le bassin d'eau chaude, laiteuse et turquoise, cerné de rochers moussus ; un plateau de saké qui flotte. */
export function Pool() {
  const ripples = useRef<Mesh>(null!)
  useFrame((_, delta) => {
    if (reduceMotion) return
    const map = O.ripples.map!
    map.offset.x = (map.offset.x + Math.min(delta, 0.05) * 0.012) % 1
    map.offset.y = (map.offset.y + Math.min(delta, 0.05) * 0.008) % 1
  })
  const { cx, cz, rx, rz, y } = POOL
  const { geo: rim, m: rimM } = useBaked('poolrim', STONE)
  return (
    <>
      <mesh material={O.water} position={[cx, y, cz]} rotation-x={-Math.PI / 2} scale={[rx, rz, 1]} receiveShadow>
        <circleGeometry args={[1, 40]} />
      </mesh>
      <mesh ref={ripples} userData={LIVE} material={O.ripples} position={[cx, y + 0.004, cz]} rotation-x={-Math.PI / 2} scale={[rx, rz, 1]} raycast={noRay}>
        <circleGeometry args={[0.97, 40]} />
      </mesh>
      <Part geo={rim} m={rimM} />
      <SteamAndLeaves />
    </>
  )
}
