import { Part } from '../parts'
import { useBaked } from './baked'

/**
 * Deux caisses de bière empilées contre le mur (modèle Blender `crates`), la haute entamée, une bouteille debout à côté et une autre
 * couchée sur le pavé avec sa capsule tombée, et le carton de radis du primeur, ouvert, trois daïkon dedans, dans la flaque de lumière du néon.
 */
export function Crates() {
  const [geo, m] = useBaked('crates')
  return (
    <group position={[2.4, 0, -2.55]} rotation-y={0.18}>
      <Part geo={geo} m={m} />
    </group>
  )
}
