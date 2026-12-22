import { MeshBasicMaterial } from 'three'
import { Part, noRay, type V3 } from '../parts'
import { CLOTH, GLAZE, WOOD, useBaked } from './baked'
import { T } from './materials'
import { labelTex } from './textures'
import { DECK } from './layout'

/** Les coussins du tapis (modèle Blender `cushions`, dans le repère du tapis) : le gros coussin capitonné aux glands, le pouf vert et le coussin moutarde jeté dessus. */
function Cushions() {
  const { geo, m } = useBaked('cushions', CLOTH, 1.04)
  return <Part geo={geo} m={m} />
}

/**
 * Le tapis tressé rond, au milieu du plancher, avec sa tresse en relief au bord, et les deux coussins de sol posés dessus : le gros
 * coussin terracotta capitonné aux quatre glands, le pouf vert et le coussin moutarde jeté dessus (le modèle Blender `cushions`).
 */
export function Lounge() {
  return (
    <>
      <mesh material={T.rug} position={[0.15, 0.008, 0.45]} rotation-x={-Math.PI / 2} receiveShadow>
        <circleGeometry args={[1.3, 48]} />
      </mesh>
      {/* la tresse du bord : deux cordons de laine roulés, l'un clair, l'autre terracotta */}
      {[[1.27, T.cushion3, 0.03], [1.205, T.blanket, 0.024]].map(([r, m, t]) => (
        <Part key={r as number} m={m as typeof T.rug} p={[0.15, 0.016, 0.45]} rotation-x={Math.PI / 2} scale={[1, 1, 0.5]} castShadow={false}>
          <torusGeometry args={[r as number, t as number, 6, 72]} />
        </Part>
      ))}
      <Cushions />
    </>
  )
}

/**
 * Le coin du naturaliste, sur le tapis (le modèle Blender `kit`) : le carnet ouvert, son crayon taillé et ses copeaux, la loupe, les
 * jumelles sur leur courroie, la boîte d'aquarelle ouverte et un pinceau, un gland et une plume de geai. Les pages peintes (une feuille
 * de chêne aquarellée, des notes) restent un plan, posé juste au-dessus des cahiers.
 */
export function NaturalistKit({ position, ry = 0 }: { position: V3; ry?: number }) {
  const { geo, m } = useBaked('kit', CLOTH, 1.06)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={m} />
      <mesh material={T.page} position={[0, 0.037, 0]} rotation-x={-Math.PI / 2} receiveShadow raycast={noRay}>
        <planeGeometry args={[0.43, 0.27]} />
      </mesh>
    </group>
  )
}

/**
 * Ce qui pend et sèche sous le toit (le modèle Blender `herbs`, en repère de la pièce) : les bottes de lavande, d'achillée et d'origan
 * sous la panne avant, le contenu et les couvercles des bocaux de tisane du fond, la suspension de lierre sous la panne du fond.
 */
export function DryingHerbs() {
  const { geo, m } = useBaked('herbs', CLOTH, 1.04)
  return <Part geo={geo} m={m} />
}

const LABELS = ['tilleul', 'menthe', 'sureau'].map((t) => new MeshBasicMaterial({ map: labelTex(t) }))

/** Le verre et les étiquettes des trois bocaux de tisane sur la main courante du fond (leur contenu et leurs couvercles sont dans `herbs`). */
export function HerbJars() {
  const y = 0.92, z = DECK.z0 + 0.08
  return (
    <>
      {[0.5, 0.82, 1.14].map((x, i) => (
        <group key={x} position={[x, y, z]} scale={i === 1 ? 1.5 : 1.35}>
          <mesh material={T.jar} position={[0, 0.085, 0]} raycast={noRay}>
            <cylinderGeometry args={[0.05, 0.05, 0.146, 16, 1, true]} />
          </mesh>
          <mesh material={LABELS[i]} position={[0, 0.075, 0.052]} raycast={noRay}>
            <planeGeometry args={[0.07, 0.035]} />
          </mesh>
        </group>
      ))}
    </>
  )
}

/** La fougère dans son pot de terre cuite et sa soucoupe, au coin du fond à droite : le modèle Blender `fernpot` (pot galbé à liseré, mousse, onze frondes découpées en pennes). */
export function FernPot({ position }: { position: V3 }) {
  const { geo, m } = useBaked('fernpot', GLAZE, 1.04)
  return <Part geo={geo} m={m} p={position} />
}

/** Le panier de pommes de pin et de glands, près de l'échelle (le modèle Blender `basket`) : osier tressé, bord roulé, anse ficelée. */
export function ConeBasket({ position }: { position: V3 }) {
  const { geo, m } = useBaked('basket', WOOD, 1.06)
  return <Part geo={geo} m={m} p={position} />
}

/**
 * Le coin de l'échelle (le modèle Blender `porch`, dans le repère des bottes) : les bottes de caoutchouc vert, l'une debout avec sa
 * chaussette de laine, l'autre couchée, de la boue sèche sur les semelles ; le paillasson de coco à rayures et une paire de sabots.
 */
export function Boots({ position }: { position: V3 }) {
  const { geo, m } = useBaked('porch', { roughness: 0.45, clearcoat: 0.5, sheen: 0 }, 1.06)
  return <Part geo={geo} m={m} p={position} />
}

/**
 * La caisse couchée sur le flanc qui sert d'étagère, près du tronc : son ouverture tournée vers la cabane, des livres debout et un
 * guide des oiseaux couché, et dessus une tasse émaillée et une pomme de pin.
 */
export function BookCrate({ position, ry = 0 }: { position: V3; ry?: number }) {
  const { geo, m } = useBaked('bookcrate', WOOD, 1.08)
  return <Part geo={geo} m={m} p={position} rotation-y={ry} />
}

/**
 * La longue-vue du naturaliste, sur son trépied de bois, au coin de devant à gauche, braquée vers la forêt (le modèle Blender
 * `telescope`) : tube de laiton et gaine de cuir, pare-soleil, oculaire, rotule ; le capuchon qui pend, l'étui couché au pied.
 */
export function Telescope({ position, ry = 0 }: { position: V3; ry?: number }) {
  const { geo, m } = useBaked('telescope', { roughness: 0.4, clearcoat: 0.6, sheen: 0 }, 1.06)
  return <Part geo={geo} m={m} p={position} rotation-y={ry} />
}
