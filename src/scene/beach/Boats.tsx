import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { type Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { reduceMotion, useSquash } from '../anim'
import { LIVE } from '../Static'
import { Part } from './deco'
import { WATER, groundY } from './isle'
import { WICKER, preloadBeach, useBeachModel } from './models'

// Les deux barques viennent de Blender (scripts/blender/beach/rowboat.py et skiff.py, forme commune dans _boat.py) : coque à clins, intérieur
// de bois clair, liston, membrures, deux bancs, rames, dames de nage, seau et cordage lové. Repère de la coque (proue vers +x).
preloadBeach(['rowboat', 'skiff'])


const slope = (x: number, z: number, ry: number, dx: number) => groundY(x + Math.cos(ry) * dx, z - Math.sin(ry) * dx)

/** La barque tirée sur le sable, proue vers la mer, un peu de travers, penchée sur la pente de la plage. */
export function BeachedBoat({ at, ry }: { at: [number, number]; ry: number }) {
  const [geo, mat] = useBeachModel('rowboat', WICKER)
  const [x, z] = at, a = slope(x, z, ry, -0.8), b = slope(x, z, ry, 0.8)
  return (
    <group position={[x, (a + b) / 2 + 0.02, z]} rotation={[0.07, ry, -Math.atan2(b - a, 1.6)]}>
      <Part geo={geo} m={mat} p={[0, 0.02, 0]} />
    </group>
  )
}

/**
 * La barque au large, derrière le ponton : elle se balance doucement sur l'eau. Interactive (`skiff`) : le clapotis de l’eau contre la coque,
 * et quand il joue, elle tangue un peu plus (l'amplitude monte et descend en douceur, la phase s'additionne image après image).
 */
export function FloatBoat({ at, ry }: { at: [number, number]; ry: number }) {
  const [geo, mat] = useBeachModel('skiff', WICKER)
  const g = useRef<Group>(null!), root = useRef<Group>(null!)
  const rock = useRef({ amp: 0, phase: 0 })
  useSquash('skiff', root)
  useFrame(({ clock }, delta) => {
    const t = clock.elapsedTime, dt = Math.min(delta, 0.05), R = rock.current
    R.amp = approach(R.amp, isActive(useStore.getState(), 'skiff') && !reduceMotion ? 1 : 0, dt * 0.8)
    R.phase += dt * 1.9
    g.current.position.y = (reduceMotion ? 0 : Math.sin(t * 1.1) * 0.015 + Math.sin(R.phase) * 0.025 * R.amp)
    g.current.rotation.z = reduceMotion ? 0 : Math.sin(t * 0.9 + 1) * 0.03 + Math.sin(R.phase + 1) * 0.07 * R.amp
    g.current.rotation.x = reduceMotion ? 0 : Math.sin(t * 0.7) * 0.02
  })
  return (
    <group ref={root} position={[at[0], WATER - 0.08, at[1]]} rotation-y={ry} userData={{ id: 'skiff' }}>
      <group ref={g} userData={LIVE}>
        <Part geo={geo} m={mat} scale={0.85} />
      </group>
    </group>
  )
}
