import { useMemo, useRef } from 'react'
import type { Group } from 'three'
import { Part, cyl, rbox, type V3 } from '../parts'
import { useBaked, LEATHER, WOODY } from './baked'
import { reduceMotion } from '../anim'
import { useBeat } from '../objects/useBeat'
import { LIVE, Static } from '../Static'
import { S } from './materials'

/** L'orgue : le centre de son coffre au sol, contre le mur de gauche. */
export const ORGAN = { x: -2.62, z: 0.5 }
const PIPES = 13
const KEYS = 14
const KEY_Y = 0.937 // le dessous d'une touche au repos : posée sur la barre de feutre (dessus à 0,936), à 2,7 cm au-dessus du pupitre
const KEY_PIVOT = 0.31 // les touches basculent autour de leur talon (x du pupitre), seul le nez descend : jamais dans le bois

/**
 * L'orgue du capitaine (scripts/blender/submarine/organ.py : coffre, panneaux, pédalier, pieds des tuyaux, pupitre, registres, bougeoir) : un coffre d'acajou contre la paroi, treize tuyaux de laiton en éventail qui montent vers la corniche,
 * un clavier d'ivoire et ses registres, un tabouret de cuir. Joué, les tuyaux rougeoient chacun à leur tour, quelques touches
 * s'enfoncent, le coffre rebondit sur chaque kick et des notes s'échappent. C'est l'objet « radio » du sous-marin.
 */
export function Organ({ position }: { position: V3 }) {
  const keys = useRef<Group[]>([])
  const organ = useBaked('organ', WOODY), stool = useBaked('stool', LEATHER)
  const mats = useMemo(() => [S.pipeGlow, S.pipeGlow.clone(), S.pipeGlow.clone()], [])
  const { g, notes } = useBeat(position, 1.3, (on, t, pulse) => {
    mats.forEach((m, i) => {
      m.emissiveIntensity = on && !reduceMotion ? Math.max(0, 0.1 + pulse * 0.5 + Math.sin(t * 2.3 + i * 2.1) * 0.35) : on ? 0.25 : 0
    })
    keys.current.forEach((k, i) => {
      const dip = on && !reduceMotion ? Math.max(0, Math.sin(t * 3.1 + i * 2.4)) ** 7 * 0.022 + (i % 5 === 0 ? pulse * 0.016 : 0) : 0
      k.rotation.z = -dip * 1.4 // nez enfoncé de 2 cm au plus
    })
  }, 0.03)
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={[ORGAN.x, 0, ORGAN.z]}>
        <Static>
        <Part geo={organ.geo} m={organ.m} />
        {/* le corps des tuyaux (le pied, la bouche et la bague sont dans le modèle) : ils rougeoient chacun à leur tour */}
        {Array.from({ length: PIPES }, (_, i) => {
          const u = 1 - Math.abs(i - (PIPES - 1) / 2) / ((PIPES - 1) / 2 + 1), h = 0.6 + Math.pow(u, 0.9) * 1.65, r = 0.062 + u * 0.03
          const z = (i - (PIPES - 1) / 2) * 0.235, m = mats[i % 3]
          return <Part key={i} geo={cyl(r, r, h, 18)} m={m} p={[-0.12, 1.32 + h / 2, z]} />
        })}
        {Array.from({ length: KEYS }, (_, i) => (
          <group key={i} ref={(el) => void (el && (keys.current[i] = el))} userData={LIVE} position={[KEY_PIVOT, KEY_Y, (i - (KEYS - 1) / 2) * 0.11]}>
            <Part geo={rbox(0.38, 0.045, 0.1, 0.012)} m={S.cream} p={[0.19, 0.0225, 0]} castShadow={false} />
            {[1, 3, 4, 6, 8, 9, 11].includes(i) && <Part geo={rbox(0.2, 0.05, 0.062, 0.01)} m={S.iron} p={[0.11, 0.0625, 0.055]} castShadow={false} />}
          </group>
        ))}
        </Static>
      </group>
      <group ref={notes.group} />
      {/* le tabouret de cuir devant le clavier (scripts/blender/submarine/stool.py) */}
      <Part geo={stool.geo} m={stool.m} p={[ORGAN.x + 1.15, 0, ORGAN.z + 0.06]} />
    </>
  )
}
