import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, Color, type Mesh, type MeshBasicMaterial, type Sprite } from 'three'
import { smooth } from '../../math'
import { Part, noRay } from '../parts'
import { mood, reduceMotion } from '../anim'
import { glowTex } from '../textures'
import { LIVE } from '../Static'
import { K } from './materials'
import { useBaked } from './baked'

/** Le distributeur : son pied au sol, contre le mur de gauche, près de l'angle du fond. */
export const VENDING = { x: -2.55, z: -2.1 }
const day = new Color(0xb4b0c8), night = new Color(0xffffff)

/**
 * Un distributeur de boissons, vu de face : un caisson laqué, une vitrine de canettes éclairée de l'intérieur, un bandeau rose, le
 * bac, la fente de monnaie. Il bourdonne doucement : sa lumière froide se pose sur le pavé en face de lui, et vacille parfois.
 */
export function Vending() {
  const glow = useRef<Sprite>(null!), floor = useRef<Mesh>(null!)
  const [body, bodyM] = useBaked('vending', { roughness: 0.4, clearcoat: 0.6 })
  useFrame(({ clock }) => {
    const t = clock.elapsedTime, n = smooth(mood.night), f = reduceMotion ? 1 : 1 - Math.max(0, Math.sin(t * 2.3) - 0.97) * 14 * 0.25
    K.vending.color.copy(day).lerp(night, n).multiplyScalar(f)
    glow.current.material.opacity = (0.25 + 0.55 * n) * f
    ;(floor.current.material as MeshBasicMaterial).opacity = (0.2 + 0.55 * n) * f
  })
  return (
    <group position={[VENDING.x, 0, VENDING.z]} rotation-y={Math.PI / 2}>
      {/* le caisson, le cadre, le panneau de monnaie, les boutons et les canettes tombées : modèle Blender `vending` */}
      <Part geo={body} m={bodyM} />
      {/* la vitrine peinte, éclairée de l'intérieur, dans son cadre */}
      <mesh material={K.vending} position={[0, 1.02, 0.412]}>
        <planeGeometry args={[0.8, 1.6]} />
      </mesh>
      <sprite ref={glow} scale={[1.9, 2.8, 1]} position={[0, 1.0, 0.55]} raycast={noRay}>
        <spriteMaterial map={glowTex} color={0x9ad8ff} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.3} />
      </sprite>
      {/* le halo sur le pavé : une nappe froide qui s'étale devant */}
      <group userData={LIVE}>
        <mesh ref={floor} rotation-x={-Math.PI / 2} position={[0, 0.03, 1.0]} raycast={noRay}>
          <planeGeometry args={[2.2, 2.6]} />
          <meshBasicMaterial map={glowTex} color={0x7ac8ff} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.3} />
        </mesh>
      </group>
    </group>
  )
}
