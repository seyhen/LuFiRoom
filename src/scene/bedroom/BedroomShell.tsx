import { useFrame } from '@react-three/fiber'
import { smooth } from '../../math'
import { M } from '../materials'
import { Part, backWall, rbox, worldUV } from '../parts'
import { mood } from '../anim'
import { preloadGlb } from '../glb'
import { B } from './materials'
import { useVerts } from './baked'

preloadGlb('bedroom', ['trim'])

/**
 * Socle, parquet clair, murs (papier peint étoilé et boiseries menthe ; fresque et étoiles qui brillent dans le noir à gauche),
 * boiseries en relief.
 */
export function BedroomShell() {
  const trim = useVerts('trim')
  useFrame(() => {
    B.mural.emissiveIntensity = smooth(mood.night) * 0.95
  })
  return (
    <>
      <Part geo={rbox(6.86, 0.55, 6.86, 0.2)} m={M.base} p={[-0.07, -0.44, -0.07]} />
      <Part geo={worldUV(rbox(6.54, 0.24, 6.54, 0.08), 2.4, 'z')} m={B.floor} p={[-0.07, -0.12, -0.07]} />
      <Part geo={backWall} m={[B.wallBack, B.wallEdge]} p={[0, 0, -3.26]} />
      <Part geo={rbox(0.34, 4.35, 6.54, 0.08)} m={M.wallLeft} p={[-3.17, 2.125, -0.07]} />
      <mesh rotation-y={Math.PI / 2} position={[-2.995, 2.125, -0.07]} material={B.mural} receiveShadow>
        <planeGeometry args={[6.54, 4.35]} />
      </mesh>
      {/* corniche en dentelle de nuage, lisses, plinthes, pilastre, encadrement et appui de la fenêtre (scripts/blender/bedroom/trim.py) */}
      <Part geo={trim} m={B.plush} castShadow={false} />
    </>
  )
}
