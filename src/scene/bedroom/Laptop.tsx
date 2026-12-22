import { useFrame } from '@react-three/fiber'
import { AdditiveBlending } from 'three'
import { smooth } from '../../math'
import { noRay, type V3 } from '../parts'
import { mood } from '../anim'
import { glowTex } from '../textures'
import { B } from './materials'

/** L'écran du portable (la coque et les touches sont dans le modèle deskset, voir Desk) : portable ouvert face à la chaise : l'écran (une radio lofi, soleil couchant) s'éclaire plus fort la nuit et teinte le bureau de bleu. */
export function Laptop({ position }: { position: V3 }) {
  useFrame(() => {
    B.screen.emissiveIntensity = 0.45 + smooth(mood.night) * 0.7
  })
  return (
    <group position={position}>
      <group position={[0, 0.04, -0.26]} rotation-x={-0.3}>
        <mesh position={[0, 0.278, 0.0225]} material={B.screen}>
          <planeGeometry args={[0.72, 0.45]} />
        </mesh>
      </group>
      <sprite scale={1.7} position={[0, 0.42, 0.18]} raycast={noRay}>
        <spriteMaterial map={glowTex} color={0x9ab8ff} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.2} />
      </sprite>
    </group>
  )
}
