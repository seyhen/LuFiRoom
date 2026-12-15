import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { Part } from '../parts'
import { useSquash } from '../anim'
import { Flames } from '../objects/Flames'
import { Steam } from '../objects/Steam'
import { L } from './materials'
import { IRON_M, useBaked } from './models'

/** Le poêle : son centre au sol. Le tuyau monte jusqu'au haut du mur et sort de la pièce. */
export const STOVE = { x: -2.2, z: -2.35 }

/**
 * Le poêle à bois du gardien, modelé dans Blender (scripts/blender/lighthouse/stove.py) : un ventre de fonte à côtes sur quatre pieds et un
 * socle de brique, une porte à cadre, un long tuyau qui monte sous le plafond, la bouilloire émaillée qui chante dessus, trois bûches de
 * bouleau. Ici restent le mica qui rougeoie, les flammes et la vapeur : on l'allume, le feu gronde, la vitre luit, la vapeur monte.
 */
export function Stove() {
  const g = useRef<Group>(null!), steam = useRef<Group>(null!)
  const { geo, m } = useBaked('stove', IRON_M)
  useSquash('stove', g)
  useFrame(() => void (steam.current.visible = isActive(useStore.getState(), 'stove')))
  return (
    <group ref={g} userData={{ id: 'stove' }} position={[STOVE.x, 0, STOVE.z]}>
      <Part geo={geo} m={m} />
      {/* le mica : il brille de la lueur du feu */}
      <mesh material={L.ember} position={[0, 0.5, 0.375]}>
        <planeGeometry args={[0.28, 0.2]} />
      </mesh>
      <group ref={steam}>
        <Steam at={[0.4, 1.33, 0.08]} every={0.45} />
      </group>
      <Flames
        id="stove"
        position={[0, 0.34, 0.1]}
        size={0.45}
        light={{ at: [0, 0.6, 0.8], intensity: 1.5, distance: 7 }}
        glow={{ at: [0, 0.5, 0.6], scale: 1.7 }}
        onFrame={(k, t) => (L.ember.emissiveIntensity = 0.12 + k * (1.4 + Math.sin(t * 2.6) * 0.25))}
      />
    </group>
  )
}
