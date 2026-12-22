import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Group, type PointLight, type Sprite } from 'three'
import { smooth } from '../../math'
import { mood, useSquash } from '../anim'
import { preloadGlb } from '../glb'
import { skin } from '../materials'
import { Part, noRay, type V3 } from '../parts'
import { glowTex } from '../textures'
import { useVerts } from './baked'
import { B, vertexGlow } from './materials'

preloadGlb('bedroom', ['lamp_base', 'lamp_cap'])
// le chapeau s'allume de sa propre couleur, ses pois restent crème
const cap = vertexGlow(skin({ roughness: 0.4, clearcoat: 0.5, sheen: 0, emissive: 0xffffff, emissiveIntensity: 0.05 }))

/**
 * La lampe champignon de la table de chevet (modelée dans Blender, scripts/blender/bedroom/lamp.py : pied ventru, jupe, petit champignon
 * voisin, chapeau à pois) : bascule jour / nuit, éclaire la pièce la nuit. Mêmes réglages de lumière que la lampe partagée (objects/Lamp).
 */
export function MushroomLamp({ position }: { position: V3 }) {
  const base = useVerts('lamp_base'), hat = useVerts('lamp_cap')
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  useFrame(() => {
    const e = smooth(mood.night)
    light.current.intensity = e * 1.8 * Math.PI // × π : voir materials.ts
    cap.emissiveIntensity = 0.05 + e * 0.55
    glow.current.material.opacity = e * 0.5
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={position}>
      <Part geo={base} m={B.vinyl} />
      <Part geo={hat} m={cap} />
      <pointLight ref={light} color={0xffb070} intensity={0} distance={9} decay={1.5} position={[0, 0.28, 0.15]} />
      <sprite ref={glow} scale={1.9} position={[0, 0.4, 0]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}
