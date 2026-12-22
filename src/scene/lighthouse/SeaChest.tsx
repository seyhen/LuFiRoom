import { Part } from '../parts'
import { WOOD_M, useBaked } from './models'

/** Le coffre de marin : son centre au sol. Le concertina est posé sur son couvercle (voir LighthouseScene). */
export const CHEST = { x: 2.45, z: 0.25, lid: 0.82 }

/** Le fret du fond : l'origine du modèle `cargo`, qui est en repère de la pièce (tonneau en 2,55 ; -2,35, cordage en 1,75 ; -2,45, caisses sous le hublot). */
const CARGO = { x: 2.15, z: -2.4 }

/**
 * Le coffre de marin (scripts/blender/lighthouse/seachest.py : planches, bandes de fer à rivets, cantonnières de laiton, fermoir, bride,
 * poignées de cordage, lettrage au pochoir) ; le fret du fond (scripts/blender/lighthouse/cargo.py : un tonneau cerclé de fer, un rouleau
 * de cordage de manille, deux caisses de pêche empilées sous le hublot) ; la lanterne de tempête posée sur le tonneau est
 * dans le modèle `floor` (son verre dans WallDecor).
 */
export function SeaChest() {
  const chest = useBaked('seachest', WOOD_M), cargo = useBaked('cargo', WOOD_M)
  return (
    <>
      <group position={[CHEST.x, 0, CHEST.z]} rotation-y={Math.PI / 2}>
        <Part geo={chest.geo} m={chest.m} />
      </group>
      <Part geo={cargo.geo} m={cargo.m} p={[CARGO.x, 0, CARGO.z]} />
    </>
  )
}
