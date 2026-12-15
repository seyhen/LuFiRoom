import { useRef } from 'react'
import type { Group } from 'three'
import { M } from '../materials'
import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { useBeat } from '../objects/useBeat'
import { approach } from '../../math'
import { R } from './materials'
import { useBaked } from './models'

/**
 * Un boombox des années 80, posé sur sa caisse : coque moutarde (modèle Blender), deux gros haut-parleurs qui battent sur le rythme, la fenêtre
 * de la cassette dont les bobines tournent, une poignée. C'est l'objet « radio » du toit.
 */
export function Boombox({ position }: { position: V3 }) {
  const [geo, body] = useBaked('boombox', { roughness: 0.45, clearcoat: 0.35 }, 1.2)
  const cones = useRef<Group[]>([]), reels = useRef<Group[]>([]), spin = useRef({ a: 0, v: 0, last: -1 })
  const { g, notes } = useBeat(position, 0.9, (on, t, pulse) => {
    cones.current.forEach((c) => c.scale.setScalar(1 + (on ? pulse * 0.22 : 0)))
    // les bobines : leur angle s'additionne image après image et leur vitesse monte ou retombe en douceur (pas de saut à l'allumage)
    const s = spin.current, dt = s.last < 0 ? 0 : Math.min(t - s.last, 0.05)
    s.last = t
    s.v = approach(s.v, on ? 3 : 0, dt * 4)
    s.a -= s.v * dt
    reels.current.forEach((r) => (r.rotation.z = s.a))
  }, 0.03)
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position}>
        {/* la coque, les cadres, la cassette, les touches, la poignée et l'antenne viennent de Blender (scripts/blender/roof/boombox.py) */}
        <Part geo={geo} m={body} />
        {/* les deux cônes qui battent sur le rythme, dans leurs cadres */}
        {[-0.31, 0.31].map((x, i) => (
          <group key={x} position={[x, 0.22, 0.155]}>
            <group ref={(el) => void (el && (cones.current[i] = el))}>
              <Part geo={cyl(0.085, 0.085, 0.04, 22)} m={M.ink} rotation-x={Math.PI / 2} p={[0, 0, 0.012]} castShadow={false} />
              <Part geo={SPH} m={R.steel} scale={0.03} p={[0, 0, 0.034]} castShadow={false} />
            </group>
          </group>
        ))}
        {/* les deux bobines de la cassette, derrière la vitre */}
        {[-0.055, 0.055].map((x, i) => (
          <group key={x} ref={(el) => void (el && (reels.current[i] = el))} position={[x, 0.3, 0.182]}>
            <Part geo={cyl(0.035, 0.035, 0.008, 12)} m={R.cushion} rotation-x={Math.PI / 2} castShadow={false} />
            <Part geo={rbox(0.05, 0.01, 0.01, 0.003)} m={R.rust} castShadow={false} />
          </group>
        ))}
      </group>
      <group ref={notes.group} />
    </>
  )
}
