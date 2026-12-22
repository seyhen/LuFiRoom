import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Group, type PointLight, type Sprite } from 'three'
import { smooth } from '../../math'
import { Part, SPH, noRay } from '../parts'
import { mood, useSquash } from '../anim'
import { glowTex } from '../textures'
import { A } from './materials'
import { useAtelierModel } from './models'
import { useShape } from './shape'

const AT: [number, number, number] = [0.2, 0, -2.05]
// Positif : le plateau regarde la pièce (vers +z) et l'auget à crayons est au bord bas. Négatif, on ne voyait que son dos.
const TILT = 0.62

/** La lampe d'architecte, posée sur le bureau : deux bras, deux ressorts, une tête qui éclaire (le bras part vers -x, `rotationY` π le retourne). Jour / nuit. */
export function DraftLamp({ position, rotationY = 0 }: { position: [number, number, number]; rotationY?: number }) {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  useFrame(() => {
    const e = smooth(mood.night)
    light.current.intensity = e * 1.35 * Math.PI // × π : voir materials.ts
    A.bulb.emissiveIntensity = 0.3 + e * 1.3
    glow.current.material.opacity = e * 0.7
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={position} rotation-y={rotationY}>
      {/* socle rond, deux bras à ressorts, cloche émaillée : un modèle de Blender (props.py) ; l'ampoule est sous la cloche */}
      <Part geo={useShape('lamp')} m={A.prop} />
      <mesh geometry={SPH} material={A.bulb} scale={0.05} position={[-0.703, 0.205, 0]} />
      <pointLight ref={light} color={0xffc98a} intensity={0} distance={6} decay={1.6} position={[-0.95, 0.3, -0.4]} />
      <sprite ref={glow} scale={1.1} position={[-0.7, 0.2, 0.05]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/** La table à dessin inclinée, de face : le modèle de Blender (piètement, plateau, règle, équerre, crayons, desserte du pot à crayons) et le croquis d'immeuble peint dessus. */
export function DraftingTable() {
  const model = useAtelierModel('drafting')
  return (
    <group position={AT}>
      <Part geo={model.geo} m={model.m} />
      {/* le croquis, sur le plateau incliné (le scotch qui le tient est dans le modèle) */}
      <group position={[0, 1.0, 0]} rotation-x={TILT}>
        <mesh material={A.sketch} position={[-0.05, 0.022, 0.02]} rotation-x={-Math.PI / 2} receiveShadow>
          <planeGeometry args={[0.84, 0.6]} />
        </mesh>
      </group>
    </group>
  )
}

/** Le tabouret d'atelier réglable, devant la table : le modèle de Blender (assise de cuir piquée, colonne tournée, quatre pieds, repose-pieds). */
export function Stool() {
  const model = useAtelierModel('stool')
  return (
    <group position={[0.25, 0, -1.2]}>
      <Part geo={model.geo} m={model.m} />
    </group>
  )
}
