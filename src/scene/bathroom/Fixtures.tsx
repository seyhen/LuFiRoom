import { Candle } from '../objects/Candle'
import { Part, cyl, type V3 } from '../parts'
import { B } from './materials'
import { CERAMIC, TERRY, WICKER, WOODY, useBaked } from './baked'

/** Le papier d'une gravure (son cadre est dans le modèle walldeco) : un plan à 3,35 cm devant le mur. `p` : le centre. */
export function Print({ p, w, h, m, side = 'back' }: { p: V3; w: number; h: number; m: typeof B.printA; side?: 'back' | 'left' }) {
  return (
    <group position={p} rotation-y={side === 'left' ? Math.PI / 2 : 0}>
      <mesh material={m} position={[0, 0, 0.0335]} raycast={() => {}}>
        <planeGeometry args={[w, h]} />
      </mesh>
    </group>
  )
}

/**
 * Le mur du fond à gauche de la baignoire (un modèle Blender, backwall.py, dans le repère du monde) : le sèche-serviettes à barreaux de
 * chrome et ses trois serviettes jetées, la robe de chambre en éponge crème pendue à sa patère (col châle, ceinture rose, poches).
 */
export function BackWall() {
  const [geo, m] = useBaked('backwall', TERRY, 1.08)
  return <Part geo={geo} m={m} />
}

// Le lavabo : la colonne tournée (pied, bulbe, fût, chapiteau) et une vasque d'une seule peau, un gros bloc de porcelaine aux bords
// épais creusé d'une cuvette, son dosseret contre le mur.
/** Le lavabo sur colonne (un modèle Blender : colonne, vasque, robinets, gobelet, flacon, cadre de laiton), contre le mur de gauche (la vasque regarde +x) ; le verre du miroir reste ici. */
export function Sink({ position }: { position: V3 }) {
  const [geo, m] = useBaked('sink', CERAMIC, 1.08)
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
      {/* le verre du miroir ovale, dans son cadre de laiton */}
      <Part geo={cyl(0.36, 0.36, 0.014, 40)} m={B.mirror} p={[0.04, 2.1, 0]} rotation-z={Math.PI / 2} scale={[1.4, 1, 1]} castShadow={false} />
    </group>
  )
}

/** Le panier à linge en osier (un modèle Blender), à couvercle un peu de travers, un coin de serviette qui dépasse. */
export function Hamper({ position }: { position: V3 }) {
  const [geo, m] = useBaked('hamper', WICKER, 1.12)
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/**
 * L'étagère d'angle en chêne clair contre le mur du fond, à droite de la fenêtre : serviettes roulées, une pile pliée avec son savon,
 * un bocal de cotons et un pot de bougie, un pothos qui retombe du haut (tout le modèle shelf.py). `position` : le pied, au centre.
 */
export function ShelfUnit({ position }: { position: V3 }) {
  // le bois, les serviettes roulées et pliées, le savon, le coton et le pot viennent de Blender (shelf.py)
  const [geo, m] = useBaked('shelf', WOODY, 1.1)
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
      {/* le verre du bocal de cotons, une bougie dans son verre */}
      <Part geo={cyl(0.06, 0.06, 0.15, 16)} m={B.jar} p={[-0.2, 1.11, 0.0]} castShadow={false} />
      <Candle position={[0.18, 1.045, 0.0]} height={0.09} radius={0.035} holder="jar" />
    </group>
  )
}

/** Le tapis de bain devant la baignoire (des côtes roses et crème en relief, des franges) et une paire de chaussons moelleux : un modèle Blender. */
export function BathMat({ position, ry = 0.05 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('bathmat', TERRY, 1.12)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={m} castShadow={false} />
    </group>
  )
}

/** Un panier d'osier de serviettes roulées, au sol (un modèle Blender : fût évasé, jonc de bois, anses de corde). */
export function TowelBasket({ position }: { position: V3 }) {
  const [geo, m] = useBaked('basket', WICKER, 1.12)
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
    </group>
  )
}


/** Un tabouret rond de rotin, posé sur trois pieds tournés (un modèle Blender) ; dessus, une serviette pliée. `top` : la hauteur du dessus de la serviette. */
export const STOOL_TOP = 0.52
export function Stool({ position, s = 1 }: { position: V3; s?: number }) {
  const [geo, m] = useBaked('stool', WOODY, 1.1)
  return (
    <group position={position} scale={s}>
      <Part geo={geo} m={m} />
    </group>
  )
}
