import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, Color, MeshBasicMaterial, type Sprite } from 'three'
import { smooth } from '../../math'
import { Part, cyl, noRay } from '../parts'
import { preloadGlb } from '../glb'
import { mood } from '../anim'
import { useProp } from './streetModels'
import { coldGlowTex } from './textures'

// Dehors, juste derrière la vitre (entre le mur, z = -3.32, et la vue peinte, z = -3.62) : un réverbère de fonte noire
// à lanterne, comme dans la vieille ville. Sa lumière est froide, pour que le dedans paraisse encore plus chaud.
// Vu de la caméra, ce qui est derrière le mur remonte et glisse vers la droite : il est donc placé plus à gauche et plus bas
// que là où on le voit, dans le battant droit.
const AT = [1.74, 0, -3.48] as const, H = 2.5
const glass = new MeshBasicMaterial({ color: 0xd8e2ea })
const DAY = new Color(0xc9d4de), NIGHT = new Color(0xf2f6ff)

preloadGlb('cafe', ['windowlamp'])

/** Réverbère de la rue, vu par la fenêtre. Allumé même le jour (il fait sombre sous la pluie), éclatant la nuit. */
export function StreetLamp() {
  const [LAMP, LAMPM] = useProp('windowlamp', true)
  const halo = useRef<Sprite>(null!), core = useRef<Sprite>(null!)
  useFrame(() => {
    const n = smooth(mood.night), wet = mood.rain
    glass.color.copy(DAY).lerp(NIGHT, Math.max(n, wet * 0.5))
    halo.current.material.opacity = 0.15 + wet * 0.1 + n * 0.6
    core.current.material.opacity = 0.2 + wet * 0.15 + n * 0.65
  })
  const [x, , z] = AT
  return (
    <group raycast={noRay}>
      {/* le fût, ses bagues, la barre d'échelle, les montants et le chapeau de la lanterne viennent de Blender (scripts/blender/cafe/streetlamp.py) */}
      <Part geo={LAMP} m={LAMPM} p={[x, 0, z]} castShadow={false} raycast={noRay} />
      {/* le verre de la lanterne : à lui, parce qu'il s'allume */}
      <mesh geometry={cyl(0.13, 0.08, 0.3, 4)} material={glass} position={[x, H + 0.23, z]} rotation-y={Math.PI / 4} raycast={noRay} />
      <sprite ref={halo} scale={2.4} position={[x, H + 0.23, z + 0.06]} raycast={noRay}>
        <spriteMaterial map={coldGlowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
      <sprite ref={core} scale={0.8} position={[x, H + 0.23, z + 0.08]} raycast={noRay}>
        <spriteMaterial map={coldGlowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}
