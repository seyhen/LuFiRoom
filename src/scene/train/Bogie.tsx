import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { reduceMotion } from '../anim'
import { far, skin } from '../materials'
import { LIVE } from '../Static'
import { Part } from '../parts'
import { car } from './out/materials'
import { sharedMat, useVcGlb } from './models'

// Un bogie de voiture-lits (bogie.py) : longerons, boîtes d'essieu, ressorts à lames et hélicoïdaux, traverse danseuse ; et ses deux
// essieux montés (wheelset.py), qui roulent sur les rails : ils tournent à la vitesse du défilement de la voie. Couleurs de sommets.

/** Le rayon d'une roue (au roulement), l'empattement du bogie. */
export const WHEEL_R = 0.3
const BASE = 1.0
/** Le dessus des rails (voir `out/Line.tsx`) : la roue s'y pose. */
const RAIL_TOP = -1.11
const AXLE_Y = RAIL_TOP + WHEEL_R

/** Le vernis du dedans (le bogie qu'on voit au bout de la voiture) ou celui du dehors (la voiture suivante, qui prend le fondu et la neige). */
const matOf = (outside: boolean) => outside
  ? sharedMat('train-bogie-out', () => car(far(0xffffff, { vertexColors: true, roughness: 0.45, clearcoat: 0.5 })))
  : sharedMat('train-bogie', () => skin({ vertexColors: true, roughness: 0.4, clearcoat: 0.6 }))

/** Un essieu monté. `spin` : il tourne avec le défilement. */
function Wheelset({ x, outside, spin, speed }: { x: number; outside: boolean; spin: boolean; speed: number }) {
  const g = useRef<Group>(null!)
  const geo = useVcGlb('train', 'wheelset')
  useFrame((_, dt) => {
    // le train roule vers +x : la roue tourne dans le sens horaire vue de +z
    if (spin && !reduceMotion) g.current.rotation.z -= (Math.min(dt, 0.05) * speed) / WHEEL_R
  })
  return (
    <group ref={g} position={[x, AXLE_Y, 0]} userData={spin ? LIVE : undefined}>
      <Part geo={geo} m={matOf(outside)} castShadow={false} />
    </group>
  )
}

/**
 * Un bogie centré en `x` sous la caisse, sur les deux files de rails (`RAILS` de TrainShell, celles du modèle). `spin` : les roues tournent
 * (le bogie qu'on voit, au bout de la voiture) ; `outside` : celui de la voiture suivante.
 */
export function Bogie({ x, spin = false, speed = 0, outside = false }: { x: number; spin?: boolean; speed?: number; outside?: boolean }) {
  const geo = useVcGlb('train', 'bogie')
  return (
    <group position={[x, 0, 0]}>
      {[-BASE / 2, BASE / 2].map((dx) => <Wheelset key={dx} x={dx} outside={outside} spin={spin} speed={speed} />)}
      <Part geo={geo} m={matOf(outside)} castShadow={false} />
    </group>
  )
}
