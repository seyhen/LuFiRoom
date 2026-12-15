import { Garment } from '../objects/Garment'
import { Candle } from '../objects/Candle'
import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { Vines } from '../nature/Vines'
import { B } from './materials'
import { blob, box } from '../blob'
import { Towel } from './Towel'
import { CERAMIC, TERRY, WICKER, WOODY, useBaked } from './baked'

/** Une gravure encadrée sur le mur du fond (le papier est à z = -3, le cadre déborde de 4 cm). `p` : le centre. */
export function Print({ p, w, h, m, side = 'back' }: { p: V3; w: number; h: number; m: typeof B.printA; side?: 'back' | 'left' }) {
  return (
    <group position={p} rotation-y={side === 'left' ? Math.PI / 2 : 0}>
      <Part geo={rbox(w + 0.07, h + 0.07, 0.04, 0.012)} m={B.woodLight} castShadow={false} />
      <Part geo={rbox(w + 0.03, h + 0.03, 0.056, 0.008)} m={B.trim} castShadow={false} />
      <mesh material={m} position={[0, 0, 0.0335]} raycast={() => {}}>
        <planeGeometry args={[w, h]} />
      </mesh>
    </group>
  )
}

/** Le sèche-serviettes à barreaux, vissé au mur du fond : deux montants de chrome, cinq barreaux, des serviettes jetées dessus. */
export function TowelLadder({ position }: { position: V3 }) {
  const bars = [0.52, 0.84, 1.16, 1.48, 1.8]
  return (
    <group position={position}>
      {[-0.23, 0.23].map((x) => (
        <group key={x}>
          <Part geo={cyl(0.017, 0.017, 1.78, 10)} m={B.chrome} p={[x, 1.16, 0]} castShadow={false} />
          {[0.3, 2.0].map((y) => <Part key={y} geo={cyl(0.024, 0.024, 0.09, 10)} m={B.chrome} p={[x, y, -0.045]} rotation-x={Math.PI / 2} castShadow={false} />)}
        </group>
      ))}
      {bars.map((y) => <Part key={y} geo={cyl(0.013, 0.013, 0.46, 8)} m={B.chrome} p={[0, y, 0]} rotation-z={Math.PI / 2} castShadow={false} />)}
      <Towel position={[0, 1.8, 0]} width={0.4} drop={0.66} m={B.towelCream} hem={B.rail} bar={0.013} />
      <Towel position={[-0.02, 1.16, 0]} width={0.4} drop={0.5} m={B.towelSage} hem={B.trim} bar={0.013} />
      <Towel position={[0.0, 0.84, 0]} width={0.34} drop={0.3} m={B.towelPeach} hem={B.trim} bar={0.013} />
    </group>
  )
}

/** La robe de chambre en éponge crème, pendue à une patère de laiton : col châle, ceinture rose, deux poches. `position` : la platine de la patère, sur le mur du fond (z = -3). */
export function Robe({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {/* la patère : une platine contre le mur (z = 0), un fût, un bouton ; la robe pend au fût */}
      <Part geo={cyl(0.04, 0.045, 0.02, 14)} m={B.brass} p={[0, 0, 0.01]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={cyl(0.012, 0.012, 0.13, 8)} m={B.brass} p={[0, 0, 0.075]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={SPH} m={B.brass} scale={0.022} p={[0, 0, 0.15]} castShadow={false} />
      <Garment kind="coat" p={[0, 0.0, 0.17]} s={[1.08, 1.12, 1]} m={B.robe}>
        <Part geo={rbox(0.34, 0.034, 0.012, 0.006)} m={B.rail} p={[0, -0.4, 0.045]} castShadow={false} />
        <Part geo={rbox(0.05, 0.3, 0.012, 0.006)} m={B.trim} p={[-0.07, -0.16, 0.052]} rotation-z={0.3} castShadow={false} />
        <Part geo={rbox(0.05, 0.3, 0.012, 0.006)} m={B.trim} p={[0.07, -0.16, 0.052]} rotation-z={-0.3} castShadow={false} />
        {[-0.115, 0.115].map((x) => <Part key={x} geo={rbox(0.09, 0.08, 0.01, 0.005)} m={B.trim} p={[x, -0.55, 0.05]} castShadow={false} />)}
      </Garment>
    </group>
  )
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
 * un bocal de cotons et un pot de bougie, un pothos qui retombe du haut. `position` : le pied, au centre.
 */
export function ShelfUnit({ position }: { position: V3 }) {
  // le bois, les serviettes roulées et pliées, le savon, le coton et le pot viennent de Blender (shelf.py)
  const [geo, m] = useBaked('shelf', WOODY, 1.1)
  const ys = [0.22, 0.62, 1.02, 1.42]
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
      {/* le verre du bocal de cotons, une bougie dans son verre */}
      <Part geo={cyl(0.06, 0.06, 0.15, 16)} m={B.jar} p={[-0.2, 1.11, 0.0]} castShadow={false} />
      <Candle position={[0.18, 1.045, 0.0]} height={0.09} radius={0.035} holder="jar" />
      {/* le haut : un pothos, qui retombe devant l'étagère */}
      <group position={[0, ys[3] + 0.017, 0]}>
        <Vines p={[0, 0.12, 0]} strands={[[0.09, 0.13, 0.62], [-0.07, 0.14, 0.46], [0.14, 0.1, 0.78], [-0.13, 0.1, 0.36], [0.02, 0.15, 0.55]]} m={B.leaf} m2={B.leafLight} size={0.075} crown={9} seed={4} />
      </group>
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

const SCALE = blob([box([0, 0.022, 0], [0.17, 0.022, 0.17], 0.021, { color: 0xbfe3d2 }), box([0, 0.012, 0], [0.175, 0.012, 0.175], 0.012, { color: 0xa9d4c0, k: 0.02 })], { h: 0.018, k: 0.02, pad: 0.03 })
/** Le pèse-personne : une caisse aux coins ronds en porcelaine menthe, un plateau de verre dépoli, un écran de chiffres, deux plages antidérapantes, quatre plots de caoutchouc. */
export function BathScale({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={SCALE} m={B.glaze} />
      <Part geo={rbox(0.3, 0.012, 0.3, 0.02)} m={B.scaleGlass} p={[0, 0.046, 0]} castShadow={false} />
      {/* les deux plages de pied, un petit écran rond et son trait, deux piles de chiffres */}
      {[-0.07, 0.07].map((x) => <Part key={x} geo={rbox(0.095, 0.004, 0.18, 0.012)} m={B.towelCream} p={[x, 0.054, -0.02]} castShadow={false} />)}
      <Part geo={rbox(0.12, 0.005, 0.04, 0.012)} m={B.ink} p={[0, 0.0545, 0.125]} castShadow={false} />
      <Part geo={rbox(0.07, 0.006, 0.01, 0.004)} m={B.ceramicRose} p={[0, 0.058, 0.125]} castShadow={false} />
      {/* un pied de chaque coin : quatre petits plots de caoutchouc */}
      {[-1, 1].flatMap((sx) => [-1, 1].map((sz) => <Part key={`${sx}${sz}`} geo={cyl(0.02, 0.02, 0.012, 8)} m={B.ink} p={[sx * 0.13, 0.004, sz * 0.13]} castShadow={false} />))}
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
