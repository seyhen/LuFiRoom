import { Part, type V3 } from '../parts'
import { D } from './materials'
import { CLAY, CLOTH, WOODY, useBaked } from './baked'

/** Le coffre d'acacia (modèle Blender `chest` : caisson aux lattes, couvercle en voûte, cerclages de laiton, serrure, poignées, plaid plié et lampe à huile dessus). `position` est le sol. */
export function Chest({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, mat] = useBaked('chest', WOODY)
  return (
    <group position={position} rotation-y={ry}>
      <mesh geometry={geo} material={mat} castShadow receiveShadow />
    </group>
  )
}

/** Le tissage du kilim accroché au mur de gauche (texture peinte) ; sa tringle, ses pommeaux et ses glands sont dans le modèle `leftwall`. `ry` le tourne vers l'intérieur (π/2 : il regarde +x). */
export function WallKilim({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <mesh material={D.kilim} position={position} rotation-y={ry} receiveShadow raycast={() => {}}>
      <planeGeometry args={[1.0, 0.9]} />
    </mesh>
  )
}

/** Le sol sous l'auvent, au fond à gauche (modèle Blender `jarcorner`) : deux amphores (la petite bouchée d'un chiffon), la jarre à grain peinte, son couvercle de vannerie, un bol renversé. */
export function JarCorner() {
  const [geo, mat] = useBaked('jarcorner', CLAY, 1.08)
  return <Part geo={geo} m={mat} p={[-2.2, 0, -2.2]} />
}

/** Le coin avant droit (modèle Blender `frontcorner`) : le sac de grain ficelé et son grain renversé, l'écope, le panier de dattes, deux sacoches rayées, un rouleau de corde. */
export function FrontCorner() {
  const [geo, mat] = useBaked('frontcorner', CLOTH, 1.08)
  return <Part geo={geo} m={mat} p={[2.4, 0, 2.15]} />
}
