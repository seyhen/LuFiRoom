import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Group, type PointLight, type Sprite } from 'three'
import { glowTex } from '../textures'
import { smooth } from '../../math'
import { mood, useSquash } from '../anim'
import { Part, noRay, type V3 } from '../parts'
import { Static } from '../Static'
import { G } from './materials'
import { useBaked } from './models'

/**
 * La lanterne de jardin : un pied de fonte à trois griffes, une colonne cannelée, une cage de laiton et de verre où brûle une
 * bougie, un toit en chapeau chinois et son anneau. Objet « jour / nuit » : le soir, la flamme s'allume, un halo doré et une lumière
 * chaude éclairent le fauteuil et la table de lecture. `position` est le sol.
 */
export function Lantern({ position }: { position: V3 }) {
  const [geo, m] = useBaked('lantern', { roughness: 0.35, clearcoat: 0.6 }, 1.2)
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  useFrame(() => {
    const e = smooth(mood.night)
    light.current.intensity = (0.25 + e * 1.8) * Math.PI
    G.lanternGlass.emissiveIntensity = 0.1 + e * 1.1
    glow.current.material.opacity = 0.2 + e * 0.65
  })
  return (
    <group ref={g} userData={{ id: 'lamp' }} position={position}>
      <Static>
        {/* le pied à griffes, la colonne cannelée, la cage de laiton, le toit en pavillon, la bougie (scripts/blender/greenhouse/lantern.py) */}
        <Part geo={geo} m={m} />
      </Static>
      {/* les vitres de la cage : un verre doré qui s'allume le soir */}
      <mesh material={G.lanternGlass} position={[0, 1.34, 0]} raycast={noRay}>
        <boxGeometry args={[0.22, 0.34, 0.22]} />
      </mesh>
      <sprite ref={glow} position={[0, 1.34, 0]} scale={1.8} raycast={noRay}>
        <spriteMaterial map={glowTex} transparent depthWrite={false} blending={AdditiveBlending} opacity={0.2} />
      </sprite>
      <pointLight ref={light} color={0xffc070} intensity={0} distance={7.5} decay={1.4} position={[0, 1.34, 0]} />
    </group>
  )
}
