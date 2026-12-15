import { Part } from '../parts'
import { preloadGlb } from '../glb'
import { K } from './materials'
import { CLOTH, useBaked } from './decorMat'

// Le tapis vient de Blender (scripts/blender/cafe/tartan_rug.py) : une dalle de laine épaisse (5 cm) aux bords ronds, les galons de cuir bordeaux
// sur les quatre côtés, la frange nouée par paquets de trois (chaque brin un peu de travers) et une pelote qui a roulé. Le tartan, lui,
// reste peint sur un plan posé dessus.
preloadGlb('cafe', ['rug'])

/** Tapis de tartan devant la cheminée, frangé aux deux bouts : un galon bordeaux, un liseré marine, des franges nouées, une pelote de laine. */
export function TartanRug() {
  const [RUG, cloth] = useBaked('rug', CLOTH)
  return (
    <group position={[-1.62, 0, 0.0]}>
      <Part geo={RUG} m={cloth} />
      <mesh material={K.tartan} position={[0, 0.058, 0]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[1.72, 2.57]} />
      </mesh>
    </group>
  )
}
