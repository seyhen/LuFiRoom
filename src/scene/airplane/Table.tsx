import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { Steam } from '../objects/Steam'
import { Part, type V3 } from '../parts'
import { useBaked } from './baked'
import { Static } from '../Static'
import { A } from './materials'
import { ROW_X, SEAT_Z } from './layout'

/** Le dessus d'une tablette rabattue. */
export const TY = 0.995
const TABLE_X = 0.55 // le centre de la tablette devant le siège

/** La tablette tactile posée à plat avec la carte du vol, l'avion qui avance sur l'arc (très lentement). `position` : le dessus du plateau. */
export function Tablet({ position, ry = 0.28 }: { position: V3; ry?: number }) {
  const plane = useRef<Group>(null!)
  useFrame(({ clock }) => {
    // l'avion suit l'arc en pointillés de la carte (la courbe de Bézier de `mapTex`), de la gauche vers la droite, en deux heures
    const t = (clock.elapsedTime * 0.004) % 1, u = 1 - t
    const mx = u * u * 110 + 2 * u * t * 256 + t * t * 410, my = u * u * 200 + 2 * u * t * 20 + t * t * 160
    const dx = 2 * u * (256 - 110) + 2 * t * (410 - 256), dy = 2 * u * (20 - 200) + 2 * t * (160 - 20)
    plane.current.position.set((mx / 512 - 0.5) * 0.3, 0.0345, (my / 384 - 0.5) * 0.22)
    plane.current.rotation.y = -Math.atan2(dy, dx) + Math.PI / 2
  })
  return (
    <group position={position} rotation-y={ry}>
      {/* l'étui et la coque sont dans le modèle `meal` ; l'écran est un plan peint */}
      <mesh material={A.screen} position={[0, 0.0335, 0]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[0.3, 0.225]} />
      </mesh>
      {/* l'avion : un point, deux ailes, la queue */}
      <group ref={plane} position={[0, 0.0345, 0]}>
        <mesh material={A.planeIcon} rotation-x={-Math.PI / 2}>
          <planeGeometry args={[0.012, 0.03]} />
        </mesh>
        <mesh material={A.planeIcon} rotation-x={-Math.PI / 2} position={[0, 0, 0.002]}>
          <planeGeometry args={[0.034, 0.008]} />
        </mesh>
      </group>
    </group>
  )
}

/**
 * Les deux tablettes rabattues de la rangée 2, le plateau repas et la tablette tactile : un modèle Blender en coordonnées du monde
 * (scripts/blender/airplane/meal.py : plateau à compartiments, plat chaud sous son opercule à demi levé, salade, pain et beurre, crème,
 * serviette et couverts, gobelet d'eau, tasse de thé et son sachet ; l'étui et la coque de la tablette). La vapeur du thé reste ici.
 * `position` : le centre du siège du plateau, au sol.
 */
export function MealTray({ position }: { position: V3 }) {
  const [geo, m] = useBaked('meal', { roughness: 0.4, clearcoat: 0.55 })
  return (
    <>
      <Static>
        <Part geo={geo} m={m} />
      </Static>
      <Steam at={[position[0] + TABLE_X + 0.1, TY + 0.15, position[2] - 0.21]} every={1.1} />
    </>
  )
}

/** Les sièges qui portent une tablette rabattue : ceux du milieu et du couloir de la rangée 2. */
export const TABLE_SEATS: V3[] = [[ROW_X[1], 0, SEAT_Z.B], [ROW_X[1], 0, SEAT_Z.C]]
