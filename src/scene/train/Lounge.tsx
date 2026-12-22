import { Part, SPH, cyl } from '../parts'
import { Cat } from '../objects/Cat'
import { T } from './materials'
import { Garment } from '../objects/Garment'
import { Vessel } from '../igloo/Vessel'
import { useTrain } from './models'

/** Le tapis persan au milieu du compartiment : le dessin est peint, l'ourlet roulé et les glands tressés des deux bouts sont modélisés (rug.py). */
export function PersianRug() {
  const [rug, rugM] = useTrain('rug')
  return (
    <>
      <mesh material={T.persian} position={[0.15, 0.006, 0.25]} rotation-x={-Math.PI / 2} rotation-z={0.06} receiveShadow>
        <planeGeometry args={[2.3, 3.4]} />
      </mesh>
      <Part geo={rug} m={rugM} p={[0.15, 0, 0.25]} rotation-y={0.06} />
    </>
  )
}

/** Le guéridon de la partie d'échecs, entre le fauteuil et le pouf (chess.py) : la partie en cours, des lunettes ; le verre de cognac reste ici. */
export function ChessTable() {
  const [geo, m] = useTrain('chess', 'glossy')
  return (
    <group position={[1.75, 0, -0.35]} rotation-y={0.4}>
      <Part geo={geo} m={m} />
      <Part geo={SPH} m={T.tea} scale={[0.035, 0.025, 0.035]} p={[0.3, 0.665, 0.2]} castShadow={false} />
      <Part geo={SPH} m={T.glass} scale={[0.045, 0.045, 0.045]} p={[0.3, 0.685, 0.2]} castShadow={false} />
    </group>
  )
}

/** Une malle-cabine debout, grande ouverte comme une penderie (trunk.py) : tiroirs, laiton, étiquettes ; les cintres et vêtements restent ici. */
export function SteamerTrunk() {
  const [geo, m] = useTrain('trunk', 'glossy')
  return (
    <group position={[-1.2, 0, 2.55]} rotation-y={0.7}>
      <Part geo={geo} m={m} />
      {/* trois vêtements sur leurs cintres, vus de profil, serrés sur la tringle */}
      {([[-0.43, T.mustard, 'shirt'], [-0.31, T.teal, 'dress'], [-0.19, T.cream, 'shirt']] as const).map(([x, mm, kind], i) => (
        <Garment key={i} kind={kind} p={[x, 1.09, 0.12]} r={[0, 0.5 + i * 0.25, 0]} s={0.82} m={mm} hanger={T.mahoganyDark} />
      ))}
    </group>
  )
}

/** Le chat roux du voyage, roulé en boule dans son panier d'osier sur le tapis. */
export function CatBasket() {
  const [basket, basketM] = useTrain('basket')
  return (
    <>
      <group position={[-0.45, 0, 0.2]}>
        <Part geo={basket} m={basketM} />
      </group>
      <Cat position={[-0.5, 0.12, 0.16]} rotation={0.5} coat={{ fur: T.ginger, light: T.gingerLight, dark: T.gingerDark }} />
    </>
  )
}

/** Le vase de cristal de la commode (son bouquet de lilas et de marguerites est dans sideboard.py) et les boîtes à chapeaux. */
export function Flowers() {
  const [hats, hatsM] = useTrain('hatboxes')
  return (
    <>
      <group position={[-2.6, 0.772, 2.05]}>
        {/* le vase de cristal est ouvert, l'eau monte aux deux tiers, les tiges y plongent */}
        <Vessel p={[0, 0, 0]} rt={0.06} rb={0.05} h={0.22} m={T.glass} inner={T.glassIn} t={0.005} />
        <Part geo={cyl(0.052, 0.049, 0.14, 16)} m={T.water} p={[0, 0.075, 0]} castShadow={false} />
      </group>
      {/* les boîtes à chapeaux, dans l'angle du fond à droite, loin de la valise ouverte */}
      <group position={[2.55, 0, 2.5]}>
        <Part geo={hats} m={hatsM} />
      </group>
    </>
  )
}
