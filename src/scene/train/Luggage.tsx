import { Part } from '../parts'
import { useTrain } from './models'

/** Le filet à bagages de laiton au-dessus de la fenêtre et ses bagages (rackbags.py) : tringles, consoles, cordes, une grande valise de cuir, un vanity bleu canard, une boîte à chapeau. */
export function LuggageRack() {
  const [bags, bagsM] = useTrain('rackbags', 'glossy')
  return (
    <group position={[0.9, 3.8, -2.82]}>
      <Part geo={bags} m={bagsM} />
    </group>
  )
}

export { ClubChair } from './Seats'

/** La valise ouverte sur son porte-bagages pliant : couvercle doublé, pulls pliés, écharpe, appareil photo, carte (opensuitcase.py). */
export function OpenSuitcase() {
  const [geo, m] = useTrain('opensuitcase', 'glossy')
  return (
    <group position={[1.4, 0, 1.95]} rotation-y={-0.5}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** Le chariot de thé du wagon-restaurant, oublié là : théière d'argent, tasses, biscuits (trolley.py). */
export function TeaTrolley() {
  const [geo, m] = useTrain('trolley', 'glossy')
  return (
    <group position={[2.85, 0, -0.5]} rotation-y={-1.2}>
      <Part geo={geo} m={m} />
    </group>
  )
}
