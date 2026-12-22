import { useRef } from 'react'
import type { Group } from 'three'
import { reduceMotion } from '../anim'
import { useBeat } from '../objects/useBeat'
import { Part, rbox, type V3 } from '../parts'
import { Static } from '../Static'
import { B } from './materials'
import { WOODY, useBaked } from './baked'

const N = 9
/** La longueur de chaque lame : la plus longue au milieu, comme sur un vrai kalimba (les graves au centre, les aigus aux bords). */
const LEN = Array.from({ length: N }, (_, i) => 0.14 + 0.085 * (1 - Math.abs(i - (N - 1) / 2) / ((N - 1) / 2)))

/**
 * Le kalimba, objet « radio » de la salle de bain : un piano à pouces de noyer, posé sur une serviette pliée, sur un tabouret.
 * Une caisse creuse (table, fond, trou de résonance rond cerclé de bois sombre), un chevalet de laiton, une barre de maintien et neuf lames d'acier clair de
 * longueurs différentes qui sortent du chevalet. Sur le kick, les lames tremblent chacune à son tour et des notes s'envolent. Près du tabouret,
 * un petit sac de toile rose pour le ranger, posé au sol (dans le modèle du tabouret). `position` : le dessus de la serviette, sous l'instrument.
 */
export function Kalimba({ position, ry = 0 }: { position: V3; ry?: number }) {
  const tines = useRef<Group[]>([])
  const [geo, m] = useBaked('kalimba', WOODY, 1.08)
  const { g, notes } = useBeat(position, 0.5, (on, t, pulse) => {
    tines.current.forEach((tn, i) => {
      // un frémissement qui court d'une lame à l'autre ; au repos, rien ne bouge
      tn.rotation.z = on && !reduceMotion ? Math.sin(t * 52 + i * 1.9) * pulse * 0.07 : 0
    })
  }, 0.04, { vy: 0.4, dx: 0.0, dz: 0.0 })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={ry}>
       <group scale={1.75}>
        {/* la caisse, la table, le trou de résonance, le chevalet, la barre et le cordon : un modèle Blender (kalimba.py) */}
        <Static>
          <Part geo={geo} m={m} />
        </Static>
        {/* les lames : chacune tourne autour de son appui sur le chevalet, pour trembler */}
        {LEN.map((len, i) => (
          <group key={i} ref={(o) => void (o && (tines.current[i] = o))} position={[-0.09, 0.106, (i - (N - 1) / 2) * 0.0245]}>
            <Part geo={rbox(len, 0.007, 0.0135, 0.003)} m={B.tine} p={[len / 2 - 0.02, 0, 0]} castShadow={false} />
            <Part geo={rbox(0.022, 0.009, 0.0145, 0.004)} m={B.tine} p={[len - 0.02 + 0.006, 0, 0]} castShadow={false} />
          </group>
        ))}
       </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
