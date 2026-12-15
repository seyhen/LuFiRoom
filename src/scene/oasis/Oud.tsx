import { useRef } from 'react'
import { type Group } from 'three'
import { reduceMotion } from '../anim'
import { Part, cyl, type V3 } from '../parts'
import { Static } from '../Static'
import { useBeat } from '../objects/useBeat'
import { D } from './materials'
import { CLOTH, WOODY, useBaked } from './baked'

const SC = 1.9 // l'oud est agrandi : un jouet de la pièce, pas la taille réelle
const CUSHION_TOP = 0.2

/**
 * L'oud, objet « radio » de l'oasis : posé sur un long coussin d'ikat, le manche vers la gauche. Une caisse en poire (deux demi-coques
 * en douelles de deux bois, une table d'épicéa qui déborde, trois rosaces ajourées, un chevalet), un manche court à touche d'ébène
 * sans frettes avec son sillet d'os, un cheviller coudé en arrière et ses dix chevilles, six cordes ; à côté, une plume d'aigle
 * (le mizrab) sur le coussin et un petit coussin turquoise. Sur le kick : les cordes vibrent, des notes s'envolent. `position` est
 * le sol, au pied du coussin.
 */
export function Oud({ position, ry = 0 }: { position: V3; ry?: number }) {
  const strings = useRef<Group>(null!)
  const [oudGeo, oudMat] = useBaked('oud', WOODY, 1.1)
  const [cushionGeo, cushionMat] = useBaked('oudcushion', CLOTH)
  const { g, notes } = useBeat([position[0], position[1] + CUSHION_TOP, position[2]], 0.55, (on, _t, pulse) => {
    strings.current.scale.y = on && !reduceMotion ? 1 + pulse * 1.8 : 1
  }, 0.03, { vy: 0.4, dx: -0.1 })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={ry}>
        <Static>
          {/* le long coussin d'ikat, ses glands, un petit coussin turquoise calé derrière, la plume d'aigle : un seul modèle Blender */}
          <Part geo={cushionGeo} m={cushionMat} />
        </Static>
        {/* l'oud : couché sur le flanc, la table tournée vers la caméra, la coque posée sur le coussin (à plat et enfoncée, on ne voyait
            qu'un disque pâle, et la coque traversait le coussin). Point le plus bas de la coque inclinée : √(b²cos²θ + a²sin²θ) ≈ 0,23. */}
        <group position={[0.02, CUSHION_TOP + 0.215, -0.05]} rotation={[0.45, 0.1, 0]} scale={SC}>
          <Static>
            {/* l'instrument (modèle Blender `oud`) : deux coques en douelles, table, chevalet, manche, cheviller coudé et ses chevilles */}
            <Part geo={oudGeo} m={oudMat} />
            {/* trois rosaces : la grande au centre de la grande coque, deux petites côté manche */}
            <mesh material={D.rosette} position={[0.03, 0.0185, 0]} rotation-x={-Math.PI / 2} renderOrder={2}><planeGeometry args={[0.13, 0.13]} /></mesh>
            {[-0.052, 0.052].map((z) => <mesh key={z} material={D.rosette} position={[-0.125, 0.0185, z]} rotation-x={-Math.PI / 2} renderOrder={2}><planeGeometry args={[0.06, 0.06]} /></mesh>)}
          </Static>
          {/* les six cordes : du sillet au chevalet, elles vibrent sur le kick */}
          <group ref={strings} position={[0, 0.045, 0]}>
            {[-0.023, -0.0138, -0.0046, 0.0046, 0.0138, 0.023].map((z, i) => (
              <Part key={i} geo={cyl(0.0034, 0.0034, 0.62, 5)} m={D.string} p={[-0.16, -0.003, z]} rotation-z={Math.PI / 2 - 0.034} castShadow={false} />
            ))}
          </group>
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
