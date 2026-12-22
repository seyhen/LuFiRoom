import { Part } from '../parts'
import { Steam } from '../objects/Steam'
import { ClubChair } from './ClubChair'
import { RUG, RopeRug } from './RopeRug'
import { WOOD_M, useBaked } from './models'

export { RUG }

/** Le guéridon : son pied au sol (le mug est à (0,12 ; 0,07) du pied, son café à 0,55 de haut). */
const TABLE = { x: 1.75, z: 1.55 }

/**
 * Le coin lecture : un tapis rond de cordage cousu en spirale, un fauteuil club de cuir cognac capitonné tourné vers le poêle, une
 * couverture rayée jetée sur l'accoudoir, et le guéridon (scripts/blender/lighthouse/gueridon.py : pieds galbés, plateau de laiton à
 * galerie, le livre du soir et les lunettes, le mug et son café, la pipe et son cendrier de coquillage). La vapeur du mug reste ici.
 */
export function Reading() {
  const { geo, m } = useBaked('gueridon', WOOD_M)
  return (
    <>
      <RopeRug />
      {/* le fauteuil, tourné vers la pièce (et le poêle, en diagonale) : on le voit de face, pas de dos */}
      <group position={[0.55, 0, 0.65]} rotation-y={0.55}>
        <ClubChair />
      </group>
      <group position={[TABLE.x, 0, TABLE.z]}>
        <Part geo={geo} m={m} />
        <Steam at={[0.12, 0.58, 0.07]} every={0.8} />
      </group>
    </>
  )
}
