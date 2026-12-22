import { Part, SPH, cyl, rbox } from '../parts'
import { L } from './materials'

const IN = -3.0
const HALF_PI = Math.PI / 2

/**
 * Les reliefs qui manquaient aux murs et au sol de la laverie : la corniche en gorge sous le chant, la goulotte électrique qui
 * court au mur de gauche puis au fond et remonte nourrir les néons (boîtes de dérivation aux deux montées), le split de
 * climatisation, l'interrupteur, le bloc « sortie » et la patère sont dans le modèle « wall » (Zones.tsx). Tout est de l'immobile aux
 * matières déjà là : zéro tracé de plus.
 */
export function WallTrim() {
  return (
    <group>
      {/* la corniche en gorge : une baguette sous le chant d'acier, au mur de gauche puis au mur du fond (elle s'arrête avant l'angle) */}
      <Part geo={rbox(0.07, 0.08, 6.0, 0.025)} m={L.frame} p={[IN + 0.035, 4.27, 0]} castShadow={false} />
      <Part geo={rbox(6.0, 0.08, 0.07, 0.025)} m={L.frame} p={[0.09, 4.27, IN + 0.035]} castShadow={false} />
      <Part geo={rbox(0.025, 0.025, 6.0, 0.01)} m={L.tileTrim} p={[IN + 0.01, 4.215, 0]} castShadow={false} />
      <Part geo={rbox(6.0, 0.025, 0.025, 0.01)} m={L.tileTrim} p={[0.09, 4.215, IN + 0.01]} castShadow={false} />

      {/* la goulotte : mur de gauche (z de -2,9 à 2,9), puis le fond jusqu'à la montée du néon de la vitrine */}
      <Part geo={rbox(0.05, 0.065, 5.8, 0.015)} m={L.frame} p={[IN + 0.03, 3.1, 0]} castShadow={false} />
      <Part geo={rbox(1.4, 0.065, 0.05, 0.015)} m={L.frame} p={[-2.2, 3.1, IN + 0.03]} castShadow={false} />
      {/* ses coudes, ses montées jusqu'aux néons, les boîtes de dérivation à leur pied */}
      {[-1.25, 1.1].map((z) => (
        <group key={z}>
          <Part geo={rbox(0.07, 0.12, 0.15, 0.02)} m={L.steel} p={[IN + 0.04, 3.1, z]} castShadow={false} />
          <Part geo={cyl(0.012, 0.012, 0.4, 8)} m={L.chrome} p={[IN + 0.035, 3.33, z]} castShadow={false} />
          {[-0.05, 0.05].map((dz) => (
            <Part key={dz} geo={SPH} m={L.steelDark} scale={0.008} p={[IN + 0.078, 3.1, z + dz]} castShadow={false} />
          ))}
        </group>
      ))}
      <Part geo={cyl(0.012, 0.012, 0.7, 8)} m={L.chrome} p={[-1.55, 3.45, IN + 0.035]} castShadow={false} />
      <Part geo={rbox(0.09, 0.09, 0.1, 0.02)} m={L.steel} p={[-1.55, 3.1, IN + 0.04]} castShadow={false} />
      <Part geo={cyl(0.012, 0.012, 0.15, 8)} m={L.chrome} p={[-1.47, 3.78, IN + 0.035]} rotation-z={HALF_PI} castShadow={false} />

    </group>
  )
}

