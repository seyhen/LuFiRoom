import { useRef } from 'react'
import type { Group } from 'three'
import { Part, cyl, type V3 } from '../parts'
import { reduceMotion } from '../anim'
import { useBeat } from '../objects/useBeat'
import { B } from './materials'
import { WOODY, preloadBeach, useBeachModel } from './models'

const STRINGS = [-0.016, -0.005, 0.005, 0.016] as const
// du chevalet (y 0,17, z 0,064) au sillet (y 1,02, z 0,036)
const STRING_LEN = 0.85, STRING_TILT = Math.atan2(0.064 - 0.036, 0.85)

preloadBeach(['ukulele'])

/**
 * Un ukulélé debout sur un petit support de bois flotté, sur la caisse : corps de bois miel en huit, rosace, quatre cordes qui
 * vibrent quand la musique joue, un ruban corail noué à la tête. C'est l'objet « radio » de la plage. Le corps, le manche, la tête
 * et le ruban viennent de Blender (scripts/blender/beach/ukulele.py) ; les cordes, qui bougent, restent ici.
 */
export function Ukulele({ position }: { position: V3 }) {
  const strings = useRef<Group[]>([])
  const [geo, mat] = useBeachModel('ukulele', WOODY)
  const { g, notes } = useBeat(position, 1.2, (on, t) => {
    strings.current.forEach((c, i) => (c.position.x = STRINGS[i] + (on && !reduceMotion ? Math.sin(t * (53 + i * 8)) * 0.004 : 0)))
  })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={Math.PI / 4}>
        <group scale={1.3}>
          <Part geo={geo} m={mat} />
          {/* les quatre cordes, du chevalet au sillet */}
          {STRINGS.map((x, i) => (
            <group key={x} ref={(el) => void (el && (strings.current[i] = el))} position={[x, 0, 0]}>
              <Part geo={cyl(0.0025, 0.0025, STRING_LEN, 4)} m={B.linen} p={[0, 0.6, 0.05]} rotation-x={-STRING_TILT} castShadow={false} />
            </group>
          ))}
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
