import { DoubleSide } from 'three'
import { Candle } from '../objects/Candle'
import { Part, type V3 } from '../parts'
import { Static } from '../Static'
import { Steam } from '../objects/Steam'
import { useBaked, CERAMIC } from './baked'
import { B } from './materials'
import { TUB, tubWaterGeo } from './tubGeo'

/** Où est la baignoire dans la pièce : le centre du stade, au sol, collée au mur du fond (sa paroi arrière à 7 cm du soubassement). */
export const TUB_AT: V3 = [0.1, 0, -2.4]

/**
 * La baignoire à pieds de lion (un modèle Blender), collée au mur du fond sous la fenêtre : coque bleu givré, ventre cerclé d'un liseré de laiton, émail blanc
 * dedans, bord roulé, quatre pieds de lion (collerette, patte, boule, orteils), la bonde de laiton et son trop-plein, l'eau chaude à
 * 22 cm du bord ; en travers, le plateau de bain avec la tasse de thé, le livre, le savon et la succulente. La vapeur monte du bain.
 */
export function Tub() {
  // la coque, les pieds, le bord, le plateau et ce qu'il porte viennent de Blender (scripts/blender/bathroom/tub.py)
  const [geo, m] = useBaked('tub', { ...CERAMIC, side: DoubleSide }, 1.08)
  return (
    <group position={TUB_AT}>
      <Static>
        <Part geo={geo} m={m} />
        <mesh geometry={tubWaterGeo} material={B.water} position={[0, TUB.water, 0]} receiveShadow />
      </Static>
      {/* une bougie dans un bocal sur le rebord, côté mur : le halo suffit, pas de lumière */}
      <Candle position={[0.72, TUB.rim + 0.04, -TUB.az + 0.03]} height={0.07} radius={0.025} holder="jar" />
      {/* la vapeur de la tasse de thé */}
      <Steam at={[-0.02, TUB.rim + 0.06 + 0.17, -0.06]} every={1.6} />
    </group>
  )
}
