import { useRef } from 'react'
import { LatheGeometry, Vector2 } from 'three'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach, lerp } from '../../math'
import { Part, noRay, rbox } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { L } from './materials'
import { WOOD_M, useBaked } from './models'

/** Le petit bureau du gardien, à l'avant gauche : son pied au sol. */
export const LOG = { x: -0.45, z: 2.45 }
const TOP = 0.64 // dessus du plateau
const PAGE = TOP + 0.054 // dessus des pages du journal
const ROWS = 4
const LEN = 0.2 // longueur d'une ligne écrite
const X0 = 0.04 // début des lignes de la page de droite
const rowZ = (i: number) => -0.12 + i * 0.075
const INK = { x: 0.36, z: -0.12 }
const ROW_T = 5.5 // secondes par ligne
const DS = 1.15 // le bureau est un peu plus grand que nature, pour se lire depuis la pièce
// le sablier : une double ampoule de verre (un seul tracé) ; le sable dedans
const hourglass = new LatheGeometry([[0.024, 0], [0.029, 0.008], [0.03, 0.018], [0.02, 0.032], [0.008, 0.043], [0.004, 0.05], [0.008, 0.057], [0.02, 0.068], [0.029, 0.082], [0.03, 0.092], [0.024, 0.1]].map(([r, y]) => new Vector2(r, y)), 16)

/**
 * Le journal de bord : un petit bureau de chêne, le journal ouvert, l'encrier et la plume d'oie (modèles Blender `logdesk` et `quill`). Quand le son joue, la plume
 * quitte l'encrier et écrit : une ligne d'encre avance sur la page de droite, puis la suivante. Il est seul dans l'angle avant gauche.
 */
export function LogDesk() {
  const g = useRef<Group>(null!), quill = useRef<Group>(null!), lines = useRef<(Group | null)[]>([])
  const st = useRef({ k: 0, row: 1, p: 1, hold: 0 })
  useSquash('quill', g)
  const desk = useBaked('logdesk', WOOD_M), quill_ = useBaked('quill', { roughness: 0.6, clearcoat: 0.1 })
  useFrame(({ clock }, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, on = isActive(useStore.getState(), 'quill'), t = clock.elapsedTime
    s.k = approach(s.k, on && s.hold <= 0 ? 1 : 0, dt * 1.6)
    if (on && !reduceMotion) {
      if (s.hold > 0) s.hold -= dt
      else {
        s.p += dt / ROW_T
        if (s.p >= 1) {
          s.p = 1
          s.hold = 1.2 // la plume revient à l'encrier une seconde, puis la ligne suivante
          if (s.row >= ROWS - 1) {
            s.row = 0
            s.p = 0
          } else {
            s.row++
            s.p = 0
          }
        }
      }
    }
    lines.current.forEach((l, i) => {
      if (!l) return
      const w = i < s.row ? 1 : i === s.row ? s.p : 0
      l.scale.x = Math.max(w, 0.001)
      l.visible = w > 0.004
    })
    // la plume : de l'encrier à la pointe de la ligne en cours, avec un petit tremblé d'écriture
    const wx = X0 + s.p * LEN, wz = rowZ(s.row), bob = reduceMotion || !on ? 0 : Math.sin(t * 9) * 0.004
    const k = s.k
    const q = quill.current
    q.position.set(lerp(INK.x, wx, k), lerp(PAGE + 0.07, PAGE + 0.012 + Math.abs(bob), k), lerp(INK.z, wz, k))
    // penchée vers le haut à gauche de l'écran (vers -x, +z) : vue de profil ; penchée vers la caméra, elle se lisait en raccourci
    q.rotation.set(lerp(0.15, 0.5, k), 0, lerp(0.2, 0.5, k))
  })
  return (
    <group ref={g} userData={{ id: 'quill' }} position={[LOG.x, 0, LOG.z]} rotation-y={0.3}>
     <group scale={DS}>
      {/* le bureau, le journal ouvert, l'encrier, la cire, le plumier et le pied du sablier : Blender (scripts/blender/lighthouse/logdesk.py) */}
      <Part geo={desk.geo} m={desk.m} />
      <mesh geometry={hourglass} material={L.glass} position={[-0.415, TOP + 0.015, -0.215]} scale={1.25} raycast={noRay} />
      {/* les lignes qu'écrit la plume, page de droite : on les agrandit une à une */}
      <group position={[-0.03, 0, 0.02]} rotation-y={-0.06}>
        {Array.from({ length: ROWS }, (_, i) => (
          <group key={i} ref={(r) => { lines.current[i] = r }} position={[X0 + 0.02, PAGE + 0.006, rowZ(i)]}>
            <Part geo={rbox(LEN, 0.004, 0.009, 0.002)} m={L.navyDark} p={[LEN / 2, 0, 0]} castShadow={false} />
          </group>
        ))}
      </group>
      {/* la plume d'oie : sa pointe à l'origine du groupe, le tuyau monte, les barbes en éventail */}
      <group ref={quill} position={[INK.x, TOP + 0.14, INK.z]} scale={1.2}>
       {/* tournée sur son axe pour que les barbes fassent face à la caméra (scripts/blender/lighthouse/quill.py) */}
       <group rotation-y={0.5}>
        <Part geo={quill_.geo} m={quill_.m} castShadow={false} />
       </group>
      </group>
     </group>
    </group>
  )
}
