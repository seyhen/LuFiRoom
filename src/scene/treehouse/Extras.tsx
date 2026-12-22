import { Part, noRay, type V3 } from '../parts'
import { T } from './materials'
import { CLOTH, WOOD, useBaked } from './baked'

// Le plancher de la cabane perchée : la souche qui sert de table, le bac d'aromates et son arrosoir au bord du devant, la
// lanterne-tempête, le coin pique-nique. Chacun est un modèle Blender (scripts/blender/treehouse/) ; seuls les verres restent ici.
// (Les fanions sont dans la charpente `frame`, le paillasson dans le coin des bottes `porch`, la suspension de lierre dans `herbs`.)

/**
 * Une souche de chêne qui fait table près du hamac : l'écorce, le dessus scié avec ses cernes, la mousse au bord, les racines. Dessus,
 * un mug de grès jaune, deux livres empilés et un bocal de marguerites.
 */
export function StumpTable({ position }: { position: V3 }) {
  const { geo, m } = useBaked('stump', WOOD, 1.06)
  return (
    <>
      <Part geo={geo} m={m} p={position} />
      {/* le verre du bocal de marguerites : transparent, il garde son matériau (le modèle porte l'eau, les tiges et les fleurs) */}
      <mesh material={T.jar} position={[position[0] + 0.07, position[1] + 0.352 + 0.004 + 0.045 * 1.15, position[2] - 0.09]} scale={1.15} raycast={noRay}>
        <cylinderGeometry args={[0.04, 0.04, 0.09, 16, 1, true]} />
      </mesh>
    </>
  )
}

/**
 * Le bac d'aromates au bord du devant (le modèle Blender `planter`) : quatre planches à poteaux d'angle, la terre, du basilic, du
 * thym en coussin, de la lavande, trois étiquettes ; à côté, l'arrosoir de zinc à bandeau vert, posé près d'une flaque.
 */
export function PlanterBox({ position }: { position: V3 }) {
  const { geo, m } = useBaked('planter', WOOD, 1.06)
  return <Part geo={geo} m={m} p={position} />
}

/** La lanterne-tempête (le modèle Blender `lantern`) : pied de fer, réservoir, chapeau ajouré, anse ; une boîte d'allumettes à son pied. Éteinte : la lumière est celle des bocaux. */
export function StormLantern({ position }: { position: V3 }) {
  const { geo, m } = useBaked('lantern', { roughness: 0.45, clearcoat: 0.5, sheen: 0 }, 1.06)
  return (
    <group position={position} scale={1.4}>
      <Part geo={geo} m={m} />
      <mesh material={T.jar} position={[0, 0.118, 0]} raycast={noRay}>
        <cylinderGeometry args={[0.036, 0.046, 0.12, 16, 1, true]} />
      </mesh>
    </group>
  )
}

/**
 * Le coin pique-nique, sur le plancher nu devant le hamac : un vieux quilt à carreaux et à bordure rayée, un panier d'osier à anse et
 * son couvercle relevé, un torchon à carreaux, une miche, deux pommes ; et le gobelet d'émail resté sur le quilt.
 */
export function Picnic({ position, ry = 0 }: { position: V3; ry?: number }) {
  const { geo, m } = useBaked('picnic', CLOTH, 1.04)
  return <Part geo={geo} m={m} p={position} rotation-y={ry} />
}
