import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, SphereGeometry, type Group, type PointLight, type Sprite } from 'three'
import { TAU, smooth } from '../../math'
import { Part, noRay } from '../parts'
import { mood, useSquash } from '../anim'
import { glowTex } from '../textures'
import { B } from './materials'
import { V, useBeachGeo } from './models'

const dome = new SphereGeometry(0.3, 28, 12, 0, TAU, 0, Math.PI / 2)
const AT = [-1.25, 0, -2.55] as const

/**
 * Sur le tabouret de bois flotté (floorset.glb), une lampe à ventre de céramique et abat-jour de rotin : bascule jour / nuit, lumière de miel. Le pied
 * et l'armature viennent de Blender (scripts/blender/beach/lampbase.py) ; le dôme tressé, qui s'allume, reste ici.
 */
export function RattanLamp() {
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  const geo = useBeachGeo('lampbase')
  useSquash('lamp', g)
  useFrame(() => {
    const e = smooth(mood.night)
    light.current.intensity = e * 1.7 * Math.PI // × π : voir materials.ts
    B.lampShade.emissiveIntensity = e * 0.85
    glow.current.material.opacity = e * 0.7
  })
  return (
    <group position={AT}>
      <group ref={g} userData={{ id: 'lamp' }} position={[0, 0.56, 0]}>
        <Part geo={geo} m={V.deco} castShadow={false} />
        <Part geo={dome} m={B.lampShade} p={[0, 0.44, 0]} scale-y={0.75} />
        <pointLight ref={light} color={0xffb877} intensity={0} distance={8} decay={1.5} position={[0, 0.38, 0.2]} />
        <sprite ref={glow} scale={1.6} position={[0, 0.48, 0]} raycast={noRay}>
          <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
        </sprite>
      </group>
    </group>
  )
}
