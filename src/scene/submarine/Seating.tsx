import { PORT } from './SubShell'
import { Octopus } from './Creatures'
import { Banquette } from './Banquette'
import { TubChair } from './TubChair'

/**
 * Les sièges : une banquette de cuir capitonné sous le hublot (trois coussins, trois dossiers boutonnés, deux coussins sarcelle, un
 * poulpe en peluche et un rouleau de cartes) ; et un fauteuil crapaud lie-de-vin tourné vers la pièce, sur pieds de laiton.
 */
export function Seating() {
  return (
    <>
      {/* la banquette sous le hublot, un peu plus large que lui */}
      <group position={[PORT.x, 0, -2.58]}>
        <Banquette />
        {/* le poulpe, assis au bout (le rouleau de cartes est dans le modèle de la banquette) */}
        <group position={[0.98, 0.625, 0.0]} rotation-y={1.0}>
          <Octopus />
        </group>
      </group>
      {/* le fauteuil crapaud, tourné vers la caméra */}
      <group position={[1.95, 0, -0.9]} rotation-y={0.62}>
        <TubChair />
      </group>
    </>
  )
}
