import { Part, SPH, cyl } from '../parts'
import { T } from './materials'
import { useTrain } from './models'

/** Le filet à bagages de laiton au-dessus de la fenêtre (les rails) ; ses bagages viennent de Blender (rackbags.py) : une grande valise de cuir, un vanity bleu canard, une boîte à chapeau. */
export function LuggageRack() {
  const [bags, bagsM] = useTrain('rackbags', 'glossy')
  return (
    <group position={[0.9, 3.8, -2.82]}>
      {[-0.12, 0.12].map((z) => (
        <Part key={z} geo={cyl(0.018, 0.018, 3.0, 10)} m={T.brass} p={[0, 0, z]} rotation-z={Math.PI / 2} castShadow={false} />
      ))}
      {[-1.4, -0.45, 0.45, 1.4].map((x) => (
        <group key={x}>
          <Part geo={cyl(0.012, 0.012, 0.26, 6)} m={T.brass} p={[x, 0, 0]} rotation-x={Math.PI / 2} castShadow={false} />
          <Part geo={cyl(0.014, 0.014, 0.3, 6)} m={T.brass} p={[x, 0.12, -0.12]} castShadow={false} />
        </group>
      ))}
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

/** Des pantoufles au pied de l'échelle. */
export function Slippers() {
  return (
    <>
      {[[-1.72, -1.2, 0.3], [-1.58, -1.02, 0.1]].map(([x, z, a], i) => (
        <group key={i} position={[x, 0.03, z]} rotation-y={a}>
          <Part geo={SPH} m={T.velvet} scale={[0.07, 0.03, 0.14]} />
          <Part geo={SPH} m={T.wool} scale={[0.065, 0.035, 0.07]} p={[0, 0.02, 0.06]} castShadow={false} />
        </group>
      ))}
    </>
  )
}
