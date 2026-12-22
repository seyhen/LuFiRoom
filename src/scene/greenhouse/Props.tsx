import { Part, noRay, type V3 } from '../parts'
import { useBaked, usePlant } from './models'
import { G } from './materials'

/**
 * La paillasse de rempotage le long du mur du fond : le plateau de planches, les pieds, la tablette basse, les piles de pots, le
 * plateau de semis, la pelle, le plantoir, l'arrosoir de laiton et l'étagère haute viennent de Blender (scripts/blender/greenhouse/bench.py) ;
 * le sac de terreau éventré, la fougère qu'on rempote, les pousses, les orchidées et les succulentes sont en couleurs de sommets (bench_plants.py).
 * `position` est le milieu du pied de la paillasse, face à +z.
 */
export function PottingBench({ position }: { position: V3 }) {
  const [geo, m] = useBaked('bench', { roughness: 0.6, clearcoat: 0.15 }, 1.25)
  const plants = usePlant('bench_plants')
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
      <Part geo={plants} m={G.plant} />
    </group>
  )
}

/**
 * Un présentoir à trois gradins de pots fleuris contre le mur de gauche : les gradins montent vers le mur. La charpente et les pots
 * viennent de Blender (plantstand.py), les rosettes, orchidées et fougères aussi (stand_plants.py).
 * `position` est le milieu du pied du gradin du milieu, face à +x.
 */
export function PlantStand({ position }: { position: V3 }) {
  const [geo, m] = useBaked('plantstand', { roughness: 0.6, clearcoat: 0.15 }, 1.25)
  const plants = usePlant('stand_plants')
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
      <Part geo={plants} m={G.plant} />
    </group>
  )
}

/**
 * Un fauteuil d'osier à haut dossier en coquille, un coussin crème, un coussin rouille dans le dos, un plaid vert rayé plié sur l'accoudoir :
 * tout vient de Blender (scripts/blender/greenhouse/chair.py). `position` est le sol, face à +z.
 */
export function WickerChair({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('chair', { roughness: 0.8, clearcoat: 0.05, sheen: 0.3 }, 1.3)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/**
 * Le tapis de la lecture : la trame tissée crème, vert et rouille (texture peinte), posée sur un liseré épais de laine rouille, avec
 * ses glands crème aux deux bouts (scripts/blender/greenhouse/rug.py).
 */
export function Rug({ position, ry = 0 }: { position: V3; ry?: number }) {
  const geo = usePlant('rug')
  return (
    <group position={[position[0], 0, position[2]]} rotation-y={ry}>
      <Part geo={geo} m={G.plant} castShadow={false} />
      <mesh material={G.rug} position={[0, 0.0255, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow raycast={noRay}>
        <planeGeometry args={[2.3, 1.7]} />
      </mesh>
    </group>
  )
}

/** Le coin des outils : la pile de pots, le seau de zinc et sa truelle, le râteau, la fourche, le petit arrosoir et le terreau renversé (scripts/blender/greenhouse/odds.py). */
export function Odds({ position }: { position: V3 }) {
  const [geo, m] = useBaked('odds', { roughness: 0.55, clearcoat: 0.3 }, 1.25)
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** Une brouette de jardinier, cuve verte, roue pleine, brancards de bois, chargée de terreau et de pots (scripts/blender/greenhouse/barrow.py). Le sol, la roue devant (+z). */
export function Barrow({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('barrow', { roughness: 0.5, clearcoat: 0.35 }, 1.25)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={m} />
    </group>
  )
}
