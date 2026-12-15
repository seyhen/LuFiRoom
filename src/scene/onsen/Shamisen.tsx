import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { rand } from '../../math'
import { Part, cyl, type V3 } from '../parts'
import { Static } from '../Static'
import { preloadGlb } from '../glb'
import { WOOD, useBaked } from './baked'
import { reduceMotion, useParticles, useSquash } from '../anim'
import { noteTexA, noteTexB } from '../textures'
import { gummy } from '../materials'

const silk = gummy(0xf2c84a, { roughness: 0.4, clearcoat: 0.5 })

// Le corps, le manche et la tête sont un modèle Blender (scripts/blender/onsen/shamisen.py) ; les cordes, qui vibrent, restent ici.
preloadGlb('onsen', ['shamisen'])

// écartées de 18 mm (rayon 7 mm dans le groupe à l'échelle 1,3 : 9 mm dans la pièce), de soie jaune pour se détacher de la peau
const STRINGS = [-0.018, 0, 0.018] as const

/**
 * Un shamisen debout sur son petit support, sur l'engawa, la peau tournée vers la pièce. C'est l'objet « radio » de l'onsen :
 * les trois cordes vibrent quand la musique joue, des notes s'envolent sur le rythme et l'instrument rebondit.
 */
export function Shamisen({ position }: { position: V3 }) {
  const { geo, m } = useBaked('shamisen', WOOD)
  const [px, py, pz] = position
  const g = useRef<Group>(null!), strings = useRef<Group[]>([])
  const notes = useParticles()
  const beat = useRef({ seen: useStore.getState().kicks, at: -10, flip: false })
  useFrame(({ clock }) => {
    const s = useStore.getState(), on = isActive(s, 'radio'), t = clock.elapsedTime, b = beat.current
    if (s.kicks !== b.seen) {
      b.seen = s.kicks
      b.at = t
      if (on) {
        b.flip = !b.flip
        // les notes partent au-dessus de la tête de l'instrument (1,65 de haut) et un peu derrière : elles ne le cachent plus
        notes.emit(b.flip ? noteTexA : noteTexB, px + rand(-0.3, 0.3), py + 1.85, pz + rand(-0.2, 0.05), { size: 0.26, life: 2.6, vy: 0.55, sway: 0.12 })
      }
    }
    strings.current.forEach((c, i) => {
      c.position.x = STRINGS[i] + (on && !reduceMotion ? Math.sin(t * (47 + i * 9)) * 0.004 : 0)
    })
  })
  useSquash('radio', g, (t) => (isActive(useStore.getState(), 'radio') ? Math.exp(-(t - beat.current.at) * 9) * 0.04 : 0))
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={Math.PI / 4}>
       <group scale={1.3}>
       <Static>
        <Part geo={geo} m={m} />
       </Static>
        {/* les trois cordes, du chevalet à la tête */}
        {STRINGS.map((x, i) => (
          <group key={x} ref={(el) => void (el && (strings.current[i] = el))} position={[x, 0, 0]}>
            <Part geo={cyl(0.006, 0.006, 1.0, 6)} m={silk} p={[0, 0.7, 0.066]} rotation-x={-0.07} castShadow={false} />
          </group>
        ))}
       </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
