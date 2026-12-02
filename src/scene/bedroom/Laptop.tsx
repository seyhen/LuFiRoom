import { useFrame } from '@react-three/fiber'
import { AdditiveBlending } from 'three'
import { smooth } from '../../math'
import { M } from '../materials'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../parts'
import { mood } from '../anim'
import { glowTex } from '../textures'
import { B } from './materials'

/** Portable ouvert face à la chaise : l'écran (une radio lofi, soleil couchant) s'éclaire plus fort la nuit et teinte le bureau de bleu. */
export function Laptop({ position }: { position: V3 }) {
  useFrame(() => {
    B.screen.emissiveIntensity = 0.45 + smooth(mood.night) * 0.7
  })
  return (
    <group position={position}>
      {/* la base au chant arrondi, le clavier, le pavé tactile (un peu en creux) et la charnière */}
      <Part geo={rbox(0.8, 0.04, 0.56, 0.02)} m={B.laptop} p={[0, 0.02, 0]} />
      <mesh position={[0, 0.0415, -0.04]} rotation-x={-Math.PI / 2} material={B.keys} receiveShadow>
        <planeGeometry args={[0.7, 0.32]} />
      </mesh>
      <Part geo={rbox(0.26, 0.006, 0.13, 0.003)} m={B.lilac} p={[0, 0.041, 0.19]} castShadow={false} />
      <Part geo={cyl(0.018, 0.018, 0.62, 14)} m={B.lilacDeep} p={[0, 0.04, -0.265]} rotation-z={Math.PI / 2} castShadow={false} />
      <group position={[0, 0.04, -0.26]} rotation-x={-0.3}>
        <Part geo={rbox(0.8, 0.54, 0.035, 0.02)} m={B.laptop} p={[0, 0.27, 0]} />
        {/* le cadre noir de l'écran, l'écran, la caméra */}
        <Part geo={rbox(0.76, 0.5, 0.004, 0.002)} m={M.ink} p={[0, 0.275, 0.0185]} castShadow={false} />
        <mesh position={[0, 0.27, 0.0215]} material={B.screen}>
          <planeGeometry args={[0.72, 0.45]} />
        </mesh>
        <Part geo={SPH} m={M.plum} scale={0.008} p={[0, 0.512, 0.021]} castShadow={false} />
      </group>
      <sprite scale={1.7} position={[0, 0.42, 0.18]} raycast={noRay}>
        <spriteMaterial map={glowTex} color={0x9ab8ff} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.2} />
      </sprite>
    </group>
  )
}
