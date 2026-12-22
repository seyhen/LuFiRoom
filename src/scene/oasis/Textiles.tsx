import { Part, type V3 } from '../parts'
import { D } from './materials'
import { CLOTH, LEATHERY, useBaked } from './baked'

/** Le grand tapis (3,2 × 2,4) et le petit tapis de prière (0,95 × 1,4), à plat sur le sable : la frange est découpée par la transparence. */
export function Rugs() {
  return (
    <>
      <mesh material={D.rugBig} position={[-1.0, 0.012, 0.5]} rotation-x={-Math.PI / 2} receiveShadow raycast={() => {}}>
        <planeGeometry args={[3.2, 2.4]} />
      </mesh>
      <mesh material={D.rugSmall} position={[1.25, 0.012, 2.2]} rotation={[-Math.PI / 2, 0, -0.3]} receiveShadow raycast={() => {}}>
        <planeGeometry args={[0.95, 1.42]} />
      </mesh>
    </>
  )
}

/**
 * Un coussin de sol carré (modèle Blender `cushion_a` : bandes d'ikat, ou `cushion_b` : turquoise à fleurs) : le corps rembourré aux quatre
 * oreilles, le bouton creusé, quatre glands aux coins. `s` : l'échelle (0,62 : la taille du modèle).
 */
export function Cushion({ position, ry = 0, s = 0.62, m = D.cushionA, tilt = 0 }: { position: V3; ry?: number; s?: number; m?: typeof D.cushionA; tilt?: number }) {
  const k = s / 0.62
  const [geo, mat] = useBaked(m === D.cushionB ? 'cushion_b' : 'cushion_a', CLOTH)
  return (
    <group position={position} rotation={[tilt, ry, 0]}>
      <Part geo={geo} m={mat} scale={[k, 1, k]} />
    </group>
  )
}

/** Un traversin (modèle Blender `bolster`) : un long boudin turquoise à fleurs, deux bouts froncés terre cuite, ligatures et glands, couché sur le sol. */
export function Bolster({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, mat] = useBaked('bolster', CLOTH)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={mat} />
    </group>
  )
}

/** Le pouf de cuir et la paire de babouches posée à 1 m sur le petit tapis (modèle Blender `pouf` : corps galbé à pans, bandeau brodé de chevrons, liserés, dessus matelassé et son bouton ; babouches à pointe relevée, empeigne brodée). `position` est le pied du pouf. */
export function Pouf({ position }: { position: V3 }) {
  const [geo, mat] = useBaked('pouf', LEATHERY, 1.08)
  return <Part geo={geo} m={mat} p={position} />
}
