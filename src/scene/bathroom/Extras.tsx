import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { B } from './materials'
import { TERRY, WOODY, useBaked } from './baked'

const IN = -3.0
const HALF_PI = Math.PI / 2

/**
 * Le mur de gauche autour du lavabo : la paire d'appliques de laiton, l'anneau porte-serviette et sa serviette de main, l'étagère de chêne
 * au-dessus du panier à linge et ses pots (un modèle Blender, sinkwall.py, dans le repère du monde). Le globe de verre dépoli de chaque
 * applique, qui luit à peine, reste ici.
 */
export function SinkWall() {
  const [geo, m] = useBaked('sinkwall', WOODY, 1.08)
  return (
    <group>
      <Part geo={geo} m={m} castShadow={false} />
      {[-1.58, -0.12].map((z) => <Part key={z} geo={SPH} m={B.lamp} scale={[0.058, 0.07, 0.058]} p={[IN + 0.245, 2.375, z]} castShadow={false} />)}
    </group>
  )
}

/** Le chariot de bain à trois plateaux sur roulettes, au devant de la pièce, et tout ce qu'il porte : un modèle Blender (cart.py). */
export function BathCart({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('cart', WOODY, 1.08)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/**
 * Ce qui est accroché aux murs (un modèle Blender, walldeco.py, dans le repère du monde) : les cadres des six gravures, le miroir soleil
 * de rotin, le rail à crochets (brosse, loofah, bouquet séché), les deux guirlandes de fanions. Le verre du miroir reste ici.
 */
export function WallDeco() {
  const [geo, m] = useBaked('walldeco', WOODY, 1.08)
  return (
    <group>
      <Part geo={geo} m={m} castShadow={false} />
      <Part geo={cyl(0.26, 0.26, 0.016, 36)} m={B.mirror} p={[2.7, 2.7, -2.968]} rotation-x={HALF_PI} castShadow={false} />
    </group>
  )
}

/** Les tapis tressés (devant le lavabo, sous le baquet du capybara) et le pèse-personne : un modèle Blender (floor.py), dans le repère du monde. */
export function FloorDeco() {
  const [geo, m] = useBaked('floor', TERRY, 1.1)
  return <Part geo={geo} m={m} castShadow={false} />
}

/** La moulure à tableaux : une baguette rose qui court sous la corniche sur les deux murs (l'angle s'arrête avant la baguette de l'autre mur). */
export function PictureRail() {
  return (
    <group>
      <Part geo={rbox(0.034, 0.045, 6.2, 0.014)} m={B.rail} p={[IN + 0.017, 3.82, 0.1]} castShadow={false} />
      <Part geo={rbox(6.166, 0.045, 0.034, 0.014)} m={B.rail} p={[0.117, 3.82, IN + 0.017]} castShadow={false} />
      <Part geo={rbox(0.05, 0.025, 6.2, 0.01)} m={B.trim} p={[IN + 0.025, 3.775, 0.1]} castShadow={false} />
      <Part geo={rbox(6.15, 0.025, 0.05, 0.01)} m={B.trim} p={[0.125, 3.775, IN + 0.025]} castShadow={false} />
    </group>
  )
}

/**
 * La frise de carreaux sur les deux bords ouverts du sol : un listel de menthe et un filet rose, comme une bordure de mosaïque qui
 * encadre la pièce du côté de la caméra. Un carré d'angle à peine plus haut, pour ne pas partager le dessus des deux listels.
 */
export function FloorBorder() {
  return (
    <group>
      <Part geo={rbox(5.95, 0.008, 0.07, 0.003)} m={B.ceramicMint} p={[-0.025, 0.007, 3.0]} castShadow={false} />
      <Part geo={rbox(5.95, 0.008, 0.024, 0.003)} m={B.rail} p={[-0.025, 0.007, 2.92]} castShadow={false} />
      <Part geo={rbox(0.07, 0.008, 5.95, 0.003)} m={B.ceramicMint} p={[3.0, 0.007, -0.025]} castShadow={false} />
      <Part geo={rbox(0.024, 0.008, 5.95, 0.003)} m={B.rail} p={[2.92, 0.007, -0.025]} castShadow={false} />
      <Part geo={rbox(0.09, 0.01, 0.09, 0.004)} m={B.ceramicMint} p={[3.0, 0.0075, 3.0]} castShadow={false} />
    </group>
  )
}
