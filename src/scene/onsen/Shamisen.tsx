import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { rand } from '../../math'
import { ExtrudeGeometry, Path, Shape, type BufferGeometry } from 'three'
import { Part, cyl, rbox, rrPath, type V3 } from '../parts'
import { Static } from '../Static'
import { lathe } from './turned'
import { reduceMotion, useParticles, useSquash } from '../anim'
import { noteTexA, noteTexB } from '../textures'
import { O } from './materials'
import { gummy } from '../materials'

const silk = gummy(0xf2c84a, { roughness: 0.4, clearcoat: 0.5 })

// Le corps (dō) : un cadre carré à coins ronds en cèdre sombre, creux, tendu devant d'une peau claire ; l'extrusion est biseautée pour que
// le chant soit rond. Le cadre est creusé de 26 cm de côté, la peau le recouvre d'un millimètre.
const ring = (() => {
  const sh = rrPath(new Shape(), -0.15, -0.15, 0.3, 0.3, 0.05)
  sh.holes.push(rrPath(new Path(), -0.126, -0.126, 0.252, 0.252, 0.04))
  const g = new ExtrudeGeometry(sh, { depth: 0.1, bevelEnabled: true, bevelThickness: 0.012, bevelSize: 0.01, bevelSegments: 2, curveSegments: 6 })
  g.translate(0, 0, -0.05)
  return g
})()
const skinFront = (() => {
  const g = new ExtrudeGeometry(rrPath(new Shape(), -0.133, -0.133, 0.266, 0.266, 0.042), { depth: 0.006, bevelEnabled: true, bevelThickness: 0.004, bevelSize: 0.003, bevelSegments: 2, curveSegments: 6 })
  g.translate(0, 0, 0.062)
  return g
})()
// la plaque de cuir sombre où frappe le plectre (bachi-gawa) : un croissant bas sur la peau
const patch = (() => {
  const sh = new Shape()
  sh.moveTo(-0.07, -0.05)
  sh.quadraticCurveTo(0, -0.1, 0.07, -0.05)
  sh.quadraticCurveTo(0.04, 0.02, 0, 0.03)
  sh.quadraticCurveTo(-0.04, 0.02, -0.07, -0.05)
  const g = new ExtrudeGeometry(sh, { depth: 0.002, bevelEnabled: true, bevelThickness: 0.001, bevelSize: 0.002, bevelSegments: 1, curveSegments: 8 })
  g.translate(0, -0.03, 0.0675)
  return g
})()
// le plectre (bachi) : une grande feuille de ginkgo d'ivoire à bord de laque
const bachi = (() => {
  const sh = new Shape()
  sh.moveTo(0, 0)
  sh.lineTo(-0.028, 0.07)
  sh.quadraticCurveTo(-0.09, 0.15, 0, 0.17)
  sh.quadraticCurveTo(0.09, 0.15, 0.028, 0.07)
  sh.lineTo(0, 0)
  const g = new ExtrudeGeometry(sh, { depth: 0.008, bevelEnabled: true, bevelThickness: 0.003, bevelSize: 0.003, bevelSegments: 2, curveSegments: 10 })
  g.rotateX(-Math.PI / 2)
  return g
})()
// le manche (sao) : un long fuseau plat à dos rond, plus gros au corps ; une cheville tournée (ivoire, bout renflé) ; le chevalet
const NECK: BufferGeometry = lathe([[0.034, 0], [0.032, 0.3], [0.027, 0.6], [0.024, 0.9]], 14)
NECK.scale(1, 1, 0.8)
const PEG = lathe([[0.007, 0], [0.01, 0.035], [0.014, 0.06], [0.022, 0.085], [0.024, 0.11], [0.012, 0.125], [0.0, 0.13]], 10)

// écartées de 18 mm (rayon 7 mm dans le groupe à l'échelle 1,3 : 9 mm dans la pièce), de soie jaune pour se détacher de la peau
const STRINGS = [-0.018, 0, 0.018] as const

/**
 * Un shamisen debout sur son petit support, sur l'engawa, la peau tournée vers la pièce. C'est l'objet « radio » de l'onsen :
 * les trois cordes vibrent quand la musique joue, des notes s'envolent sur le rythme et l'instrument rebondit.
 */
export function Shamisen({ position }: { position: V3 }) {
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
        {/* le support : une dalle de hinoki et deux patins arrondis, le plectre d'ivoire posé dessus */}
        <Part geo={rbox(0.38, 0.03, 0.22, 0.014)} m={O.hinoki} p={[0, 0.03, 0]} />
        {[-0.14, 0.14].map((x) => (
          <Part key={x} geo={rbox(0.07, 0.03, 0.2, 0.012)} m={O.hinoki} p={[x, 0.0075, 0]} castShadow={false} />
        ))}
        <Part geo={bachi} m={O.paper} p={[0.14, 0.047, 0.03]} rotation-y={0.5} castShadow={false} />
        {/* la caisse : le cadre de cèdre (son chant rond), la peau tendue devant, la plaque du plectre, les deux chevilles du bas */}
        <Part geo={ring} m={O.cedar} p={[0, 0.2, 0]} />
        <Part geo={skinFront} m={O.paper} p={[0, 0.2, 0]} castShadow={false} />
        <Part geo={patch} m={O.deck} p={[0, 0.2, 0]} castShadow={false} />
        {/* le chevalet : une barre d'ivoire sur deux pieds */}
        <Part geo={rbox(0.1, 0.014, 0.03, 0.006)} m={O.ceramic} p={[0, 0.2, 0.087]} castShadow={false} />
        {[-0.035, 0.035].map((x) => (
          <Part key={x} geo={rbox(0.014, 0.03, 0.026, 0.005)} m={O.ceramic} p={[x, 0.185, 0.077]} castShadow={false} />
        ))}
        {/* le manche : fuseau de bois rouge, sillet noir en haut du corps, et la tête recourbée avec ses trois chevilles */}
        <Part geo={NECK} m={O.deck} p={[0, 0.34, -0.006]} />
        <Part geo={rbox(0.065, 0.02, 0.05, 0.008)} m={O.ink} p={[0, 0.35, 0.016]} castShadow={false} />
        <group position={[0, 1.215, -0.012]} rotation-x={-0.35}>
          <Part geo={rbox(0.07, 0.17, 0.055, 0.022)} m={O.deck} p={[0, 0.02, 0]} />
          {[[-0.05, 1], [0, -1], [0.05, 1]].map(([y, s]) => (
            <Part key={y} geo={PEG} m={O.ceramic} p={[s * 0.035, y, 0]} rotation-z={-s * Math.PI / 2} castShadow={false} />
          ))}
          {/* le bout du manche, retourné, avec son petit chapeau de laiton */}
          <Part geo={rbox(0.05, 0.05, 0.045, 0.018)} m={O.deck} p={[0, 0.105, -0.01]} rotation-x={0.4} castShadow={false} />
        </group>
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
