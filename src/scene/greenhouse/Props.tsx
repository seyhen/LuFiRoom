import { Color } from 'three'
import { Part, cyl, noRay, rbox, type V3 } from '../parts'
import { blob, box, ell } from '../blob'
import { useBaked } from './models'
import { Fern } from '../nature/Fern'
import { Rosette } from '../nature/Rosette'
import { Leaf } from '../nature/Leaf'
import { G } from './materials'
import { Orchid, Succulents } from './Plants'

// le sac de terreau éventré : une toile kraft affaissée, le haut roulé, la terre qui déborde par terre
const KRAFT = 0xb88e5c
const SACK = blob(
  [
    box([0, 0.13, 0], [0.18, 0.13, 0.1], 0.07, { color: KRAFT }),
    ell([0, 0.25, 0], [0.16, 0.04, 0.085], { color: 0xc59a66, k: 0.04 }),
    ell([0, 0.285, 0], [0.12, 0.05, 0.05], { op: 'sub', k: 0.03 }),
    ell([0, 0.26, 0.01], [0.115, 0.04, 0.05], { color: 0x4e3a2c, k: 0.03 }),
    // la terre qui s'est répandue devant, en tas
    ell([0.13, 0.025, 0.14], [0.13, 0.03, 0.09], { color: 0x4e3a2c, k: 0.05 }),
    ell([0.2, 0.02, 0.2], [0.06, 0.02, 0.05], { color: 0x5e4636, k: 0.03 }),
  ],
  {
    h: 0.014,
    k: 0.04,
    paint: (p, c) => {
      // l'étiquette verte imprimée sur le flanc +x, et un liseré
      if (p.x > 0.1 && p.y > 0.08 && p.y < 0.19 && Math.abs(p.z) < 0.075 && c.r > 0.5) c.lerp(new Color(0x3f7a5e), 0.75)
      if (p.x > 0.1 && p.y > 0.115 && p.y < 0.145 && Math.abs(p.z) < 0.05 && c.g > 0.4 && c.r < 0.6) c.lerp(new Color(0xf4ecd8), 0.7)
      return c
    },
  },
)

/**
 * La paillasse de rempotage le long du mur du fond : le plateau de planches, les pieds, la tablette basse, les piles de pots, le
 * plateau de semis, la pelle, le plantoir, l'arrosoir de laiton et l'étagère haute viennent de Blender (scripts/blender/greenhouse/bench.py) ;
 * restent ici le sac de terreau éventré, la fougère du pot qu'on rempote, les pousses, les orchidées et les succulentes.
 * `position` est le milieu du pied de la paillasse, face à +z.
 */
export function PottingBench({ position }: { position: V3 }) {
  const top = 0.86
  const [geo, m] = useBaked('bench', { roughness: 0.6, clearcoat: 0.15 }, 1.25)
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
      <Part geo={SACK} m={G.soft} p={[0.5, 0.24, -0.04]} rotation-y={0.2} />
      <Fern p={[-0.55, top + 0.2, -0.05]} size={0.3} n={7} m={G.fernM} m2={G.leafLight} />
      {/* les pousses des alvéoles : deux petites feuilles en croix */}
      {Array.from({ length: 12 }, (_, i) => {
        const x = 0.15 + (i % 4) * 0.095 - 0.14 + 0.01, z = -0.08 + (Math.floor(i / 4) - 1) * 0.08
        return (
          <group key={i} position={[x, top + 0.072, z]} rotation-y={i * 1.3}>
            <Leaf kind="ovate" r={[-0.9, 0, 0]} w={0.014} l={0.04} m={G.leafLight} />
            <Leaf kind="ovate" r={[-0.9, Math.PI, 0]} w={0.014} l={0.04} m={G.leaf} />
          </group>
        )
      })}
      <Orchid position={[-0.5, 1.72, -0.2]} />
      <Orchid position={[0.05, 1.72, -0.2]} pink={false} />
      <Succulents position={[0.45, 1.72, -0.2]} />
    </group>
  )
}

/**
 * Un présentoir à trois gradins de pots fleuris contre le mur de gauche : les gradins montent vers le mur. La charpente et les pots
 * viennent de Blender (scripts/blender/greenhouse/plantstand.py), les rosettes, orchidées et fougères restent ici.
 * `position` est le milieu du pied du gradin du milieu, face à +x.
 */
export function PlantStand({ position }: { position: V3 }) {
  const [geo, m] = useBaked('plantstand', { roughness: 0.6, clearcoat: 0.15 }, 1.25)
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
      {[-0.45, -0.15, 0.15, 0.45].map((z, k) => <Rosette key={`ra${k}`} p={[0, 0.5, z]} size={0.11} n={10} kind="round" m={G.leafLight} m2={G.leaf} />)}
      {[-0.4, 0, 0.4].map((z, k) => <Orchid key={`o${k}`} position={[-0.12, 0.84, z]} pink={k % 2 === 0} />)}
      {[-0.25, 0.25].map((z, k) => <Fern key={`f${k}`} p={[-0.24, 1.23, z]} size={0.28} n={7} m={G.fernM} m2={G.leafLight} />)}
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
 * Le tapis de la lecture : un rectangle tissé crème, vert et rouille, posé sur un liseré épais de laine rouille, avec ses franges
 * crème aux deux bouts.
 */
const FRINGE = Array.from({ length: 22 }, (_, i) => -0.8 + i * (1.6 / 21))
export function Rug({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={[position[0], 0, position[2]]} rotation-y={ry}>
      <Part geo={rbox(2.34, 0.024, 1.74, 0.012)} m={G.cushion2} p={[0, 0.012, 0]} castShadow={false} />
      <mesh material={G.rug} position={[0, 0.0255, 0]} rotation={[-Math.PI / 2, 0, 0]} receiveShadow raycast={noRay}>
        <planeGeometry args={[2.3, 1.7]} />
      </mesh>
      {[-1, 1].flatMap((sx) => FRINGE.map((z, i) => (
        <Part key={`${sx}${i}`} geo={cyl(0.0055, 0.0045, 0.11, 5)} m={G.cream} p={[sx * 1.2, 0.012, z + (i % 2) * 0.004]} rotation={[0, 0, Math.PI / 2 + sx * 0.06 * ((i % 3) - 1)]} castShadow={false} />
      )))}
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

/** Des feuilles tombées sur le carrelage, près du palmier : trois grandes feuilles et deux pétales. */
export function FallenLeaves({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {[0, 1, 2].map((i) => (
        <group key={i} position={[i * 0.22 - 0.2, 0.012, (i % 2) * 0.18]} rotation-y={i * 2}>
          <Leaf kind="ovate" r={[-0.05, 0, 0]} w={0.07} l={0.2} m={i % 2 ? G.leafLight : G.leaf} />
        </group>
      ))}
    </group>
  )
}

