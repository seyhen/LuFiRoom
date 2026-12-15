import { Part, cyl } from '../parts'
import { TAU } from '../../math'
import { L } from './materials'
import { WOOD_M, useBaked } from './models'

/** Le coffre de marin : son centre au sol. Le concertina est posé sur son couvercle (voir LighthouseScene). */
export const CHEST = { x: 2.45, z: 0.25, lid: 0.82 }

/** Le fret du fond : l'origine du modèle `cargo`, qui est en repère de la pièce (tonneau en 2,55 ; -2,35, cordage en 1,75 ; -2,45, caisses sous le hublot). */
const CARGO = { x: 2.15, z: -2.4 }

/**
 * Le coffre de marin (scripts/blender/lighthouse/seachest.py : planches, bandes de fer à rivets, cantonnières de laiton, fermoir, bride,
 * poignées de cordage, lettrage au pochoir) ; le fret du fond (scripts/blender/lighthouse/cargo.py : un tonneau cerclé de fer, un rouleau
 * de cordage de manille, deux caisses de pêche empilées sous le hublot) ; la lanterne de tempête posée sur le tonneau reste ici, avec son verre
 * qui s'allume.
 */
export function SeaChest() {
  const chest = useBaked('seachest', WOOD_M), cargo = useBaked('cargo', WOOD_M)
  return (
    <>
      <group position={[CHEST.x, 0, CHEST.z]} rotation-y={Math.PI / 2}>
        <Part geo={chest.geo} m={chest.m} />
      </group>
      <Part geo={cargo.geo} m={cargo.m} p={[CARGO.x, 0, CARGO.z]} />
      {/* la lanterne de tempête, posée sur le tonneau (le dessus est à 0,92) */}
      <group position={[2.55, 0.92, -2.35]}>
        <Part geo={cyl(0.1, 0.11, 0.03, 14)} m={L.iron} p={[0, 0.015, 0]} />
        <Part geo={cyl(0.075, 0.075, 0.22, 14)} m={L.glassWarm} p={[0, 0.14, 0]} castShadow={false} />
        {[0, 1, 2, 3].map((i) => {
          const a = (i / 4) * TAU + 0.4
          return <Part key={i} geo={cyl(0.007, 0.007, 0.24, 4)} m={L.iron} p={[Math.cos(a) * 0.08, 0.14, Math.sin(a) * 0.08]} castShadow={false} />
        })}
        <Part geo={cyl(0.09, 0.1, 0.03, 14)} m={L.iron} p={[0, 0.27, 0]} castShadow={false} />
        <Part m={L.iron} p={[0, 0.3, 0]} castShadow={false}>
          <torusGeometry args={[0.07, 0.01, 6, 14, Math.PI]} />
        </Part>
      </group>
    </>
  )
}
