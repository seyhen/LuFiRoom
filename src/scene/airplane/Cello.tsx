import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { BufferGeometry, Group } from 'three'
import { rand, smooth } from '../../math'
import { isActive, useStore } from '../../state/store'
import { mood, reduceMotion, useParticles, useSquash } from '../anim'
import { Part, cyl, orient, type V3 } from '../parts'
import { nightGlow, useBaked } from './baked'
import { Static } from '../Static'
import { noteTexA, noteTexB } from '../textures'
import { A } from './materials'

// Les points d'attache des cordes sur le modèle (cello.py) : le cordier, le haut du chevalet, le sillet.
const TAIL_Y = 0.2, TAIL_Z = 0.136
const BRIDGE_Y = 0.4, BRIDGE_Z = 0.167
const NUT_Y = 1.335, NUT_Z = 0.094
const STRING_X = [-0.021, -0.007, 0.007, 0.021]

/** Un fil entre deux points (une corde) : un cylindre fin couché dans leur direction. */
const wire = (a: V3, b: V3): { p: V3; r: V3; len: number } => {
  const d: V3 = [b[0] - a[0], b[1] - a[1], b[2] - a[2]]
  return { p: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2], r: orient(d), len: Math.hypot(...d) }
}

/**
 * Le violoncelle du siège voisin, objet « berceuse » : un instrument qui voyage dans sa propre place, calé contre le dossier et sanglé.
 * Un modèle Blender (scripts/blender/airplane/cello.py : caisse aux hanches rondes en érable roux verni, table d'épicéa et filet, ouïes
 * en f, chevalet, cordier, pique, manche, touche d'ébène, cheviller et volute, sangle et boucles, archet, étiquette « TYO »). Les quatre
 * cordes restent ici : quand la berceuse joue, elles s'allument à chaque note, la caisse rougeoie et des notes s'envolent des ouïes.
 * `position` : le point de la pique sur l'assise.
 */
export function Cello({ position }: { position: V3 }) {
  const g = useRef<Group>(null!)
  const puffs = useParticles()
  const [geo, m] = useBaked('cello', { roughness: 0.3, clearcoat: 0.9, clearcoatRoughness: 0.2 }, 1.05, false)
  const st = useRef({ seen: useStore.getState().pulses.lullaby ?? 0, at: -10, flip: false })
  useSquash('cello', g)
  useFrame(({ clock }) => {
    const s = useStore.getState(), t = clock.elapsedTime, b = st.current, on = isActive(s, 'cello')
    const p = s.pulses.lullaby ?? 0
    if (p !== b.seen) {
      b.seen = p
      b.at = t
      if (on && !reduceMotion) {
        b.flip = !b.flip
        puffs.emit(b.flip ? noteTexA : noteTexB, position[0] + 0.2 + rand(-0.05, 0.05), position[1] + 0.9, position[2] + rand(-0.15, 0.15), { size: 0.18, life: 2.6, vy: 0.3, sway: 0.14 })
      }
    }
    const k = on ? Math.exp(-(t - b.at) * 1.4) : 0
    A.string.emissiveIntensity = k * 0.9
    m.emissiveIntensity = nightGlow(smooth(mood.night)) + 0.05 + k * 0.2
  })
  // les segments de corde, calculés une fois
  const segs = useMemo(() => STRING_X.map((x) => ({ long: wire([x * 1.1, BRIDGE_Y, BRIDGE_Z], [x * 0.75, NUT_Y, NUT_Z]), short: wire([x * 0.9, TAIL_Y, TAIL_Z], [x * 1.1, BRIDGE_Y, BRIDGE_Z]) })), [])
  const geoFor = (len: number): BufferGeometry => cyl(0.0045, 0.0045, len, 5)
  return (
    <>
      <group ref={g} userData={{ id: 'cello' }} position={position} rotation-z={0.13}>
        <group rotation-y={Math.PI / 2}>
          <Static>
            <Part geo={geo} m={m} />
            {/* les cordes : des fils d'acier fin ; elles vibrent quand la berceuse joue (leur matériau s'allume : il est partagé, elles restent fusionnées) */}
            {segs.map(({ long, short }, i) => (
              <group key={i}>
                <Part geo={geoFor(long.len)} m={A.string} p={long.p} rotation={long.r} castShadow={false} />
                <Part geo={geoFor(short.len)} m={A.string} p={short.p} rotation={short.r} castShadow={false} />
              </group>
            ))}
          </Static>
        </group>
      </group>
      <group ref={puffs.group} />
    </>
  )
}
