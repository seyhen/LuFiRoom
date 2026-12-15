import { useRef } from 'react'
import type { Group } from 'three'
import { gummy, M } from '../materials'
import { SphereGeometry } from 'three'
import { TAU } from '../../math'
import { Part, cyl, rbox, type V3 } from '../parts'
import { preloadGlb } from '../glb'
import { useBar } from './barSkin'
import { reduceMotion } from '../anim'
import { useBeat } from '../objects/useBeat'
import { Static } from '../Static'

preloadGlb('cafe', ['jukebox'])

/** La vitre lumineuse : ambre pâle, qui s'allume quand la musique joue. */
// la vitre bombée qui recouvre le disque : un dôme de verre clair
const cap = new SphereGeometry(0.2, 32, 12, 0, TAU, 0, Math.PI / 2)
const dome = gummy(0xeaf6ff, { transparent: true, opacity: 0.22, roughness: 0.05, clearcoat: 1, depthWrite: false })
const glass = gummy(0xffe3a8, { emissive: 0xffa24a, emissiveIntensity: 0.12, roughness: 0.4 })

/**
 * Un petit jukebox de comptoir : coffre de noyer, arche lumineuse où le disque noir tourne, ornements de laiton, fente à pièces.
 * La vitre s'allume et le disque tourne quand la musique joue. C'est l'objet « radio » du café.
 */
export function Jukebox({ position }: { position: V3 }) {
  const [BODY, waxed] = useBar('jukebox') // le coffre vient de Blender (scripts/blender/cafe/jukebox.py)
  const disc = useRef<Group>(null!)
  const { g, notes } = useBeat(position, 0.95, (on, t, pulse) => {
    glass.emissiveIntensity = on ? 0.7 + pulse * 0.3 : 0.12
    if (on && !reduceMotion) disc.current.rotation.z = -t * 3
  })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position}>
        <group scale={1.1}>
        {/* le coffre en arche, ses perles de laiton, ses pilastres, la grille, les touches et le 45 tours viennent du modèle ; seules les vitres lumineuses restent ici */}
        <Static>
          <Part geo={BODY} m={waxed} />
          <Part geo={cyl(0.2, 0.2, 0.02, 28)} m={glass} p={[0, 0.47, 0.165]} rotation-x={Math.PI / 2} castShadow={false} />
          {/* la vitre basse, un peu moins haute : 4 cm d'air entre son bord et les touches */}
          <Part geo={rbox(0.38, 0.17, 0.02, 0.008)} m={glass} p={[0, 0.375, 0.165]} castShadow={false} />
        </Static>
        <group ref={disc} position={[0, 0.45, 0.185]}>
          <Part geo={cyl(0.12, 0.12, 0.01, 28)} m={M.ink} rotation-x={Math.PI / 2} castShadow={false} />
          <Part geo={cyl(0.04, 0.04, 0.014, 16)} m={M.red} rotation-x={Math.PI / 2} castShadow={false} />
          <Part geo={rbox(0.012, 0.07, 0.014, 0.004)} m={M.cream} p={[0.07, 0, 0]} castShadow={false} />
          <Part geo={cap} m={dome} p={[0, 0.47, 0.17]} rotation-x={Math.PI / 2} scale={[1, 0.3, 1]} castShadow={false} renderOrder={4} />
        </group>
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
