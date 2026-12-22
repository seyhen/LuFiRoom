import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Mesh, Texture } from 'three'
import { isActive, useStore } from '../../state/store'
import { reduceMotion, useSquash } from '../anim'
import { Part, rbox, worldUV, type V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { BathSteam } from './BathSteam'
import { B } from './materials'
import { CERAMIC, METAL, useBaked } from './baked'

/** Où est la douche : un bac carré dans l'angle de gauche, le long du mur de gauche (x = -3), entre z = 0,4 et z = 1,9. */
const TRAY = { x0: -2.92, x1: -1.5, z0: 0.4, z1: 1.9, h: 0.08 }
/** L'axe de la pomme : au milieu du bac, la tête à 2,5 de haut. */
export const HEAD: V3 = [-2.3, 2.5, 1.15]

/**
 * Le bac et les murs de la douche à l'italienne (le décor immobile) : un bac de porcelaine blanche avec sa bonde de chrome et son
 * caillebotis de chêne, le mur de zellige rose jusqu'à 2,7 m avec une tablette (flacons, savon), le mitigeur à levier et la douchette sur
 * son support, un écran de verre sur le côté de la caméra dans un cadre de chrome, une raclette accrochée à l'écran et une serviette
 * posée sur sa barre.
 */
export function ShowerStall() {
  const { x0, x1, z0, z1, h } = TRAY, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, w = x1 - x0, d = z1 - z0
  const [geo, m] = useBaked('shower_stall', CERAMIC, 1.06)
  return (
    <>
      {/* le mur de zellige, plus épais que la plinthe et les carreaux qu'il recouvre (sa face est à -2,90 ; à -2,92 elle était à 5 mm de celle de la plinthe : coplanaire) */}
      <Part geo={worldUV(rbox(0.1, 2.7, d - 0.04, 0.012), 0.8)} m={B.zellige} p={[-2.95, 1.35, cz]} />
      <Part geo={rbox(0.12, 0.05, d, 0.015)} m={B.trim} p={[-2.94, 2.72, cz]} castShadow={false} />
      {/* le bac, le caillebotis, la tablette et ses flacons, le mitigeur, la douchette et son flexible, le cadre de l'écran, la poignée,
          la raclette et la serviette : un modèle Blender (shower_stall.py), dans le repère du monde */}
      <Part geo={geo} m={m} />
      <mesh material={B.screen} position={[cx, (2.0 + h + 0.04) / 2, z1 + 0.02]} raycast={() => {}} renderOrder={2}>
        <boxGeometry args={[w - 0.1, 2.0 - h - 0.1, 0.012]} />
      </mesh>
    </>
  )
}

/**
 * La pomme de douche à effet pluie, objet « douche » : un bras de chrome qui sort du mur à 2,5 m, une large tête ronde (bord, joint de
 * laiton, capot bombé). Quand le son joue, une nappe de pluie fine en tombe sur le caillebotis (un cône ouvert dont la texture défile),
 * la vapeur monte du bac et la buée gagne la fenêtre. `position` est la tête ; le bras part vers le mur de gauche (-x).
 */
export function Shower() {
  const g = useRef<Group>(null!), rainA = useRef<Mesh>(null!), rainB = useRef<Mesh>(null!)
  useSquash('shower', g)
  const [headGeo, headM] = useBaked('shower_head', METAL, 1.05)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), on = isActive(useStore.getState(), 'shower')
    ;(B.rain.map as Texture).offset.y -= reduceMotion ? 0 : dt * 2.4
    rainA.current.visible = on
    rainB.current.visible = on
  })
  const drop = HEAD[1] - 0.09 - TRAY.h - 0.04 // la hauteur de la nappe : de la tête au caillebotis
  return (
    <>
      <group ref={g} userData={{ id: 'shower' }} position={HEAD}>
        {/* le bras, la rotule et la tête (capot, joint de laiton, plaque de buses) : un modèle Blender (shower_head.py) */}
        <Static>
          <Part geo={headGeo} m={headM} />
        </Static>
        {/* la pluie : deux nappes ouvertes, l'une dans l'autre, la texture de filets qui défile vers le bas */}
        <mesh ref={rainA} material={B.rain} position={[0, -0.09 - drop / 2, 0]} userData={LIVE} raycast={() => {}} renderOrder={5}>
          <cylinderGeometry args={[0.17, 0.215, drop, 28, 1, true]} />
        </mesh>
        <mesh ref={rainB} material={B.rain} position={[0, -0.09 - drop / 2, 0]} rotation-y={1.3} scale={[0.82, 1, 0.82]} userData={LIVE} raycast={() => {}} renderOrder={5}>
          <cylinderGeometry args={[0.17, 0.215, drop, 24, 1, true]} />
        </mesh>
      </group>
      <BathSteam at={[HEAD[0], TRAY.h + 0.2, HEAD[2]]} every={1.5} only={['shower']} size={0.55} spread={0.3} />
    </>
  )
}
