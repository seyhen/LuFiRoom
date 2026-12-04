import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { Garment } from '../objects/Garment'
import { Rosette } from '../nature/Rosette'
import { Vessel } from '../igloo/Vessel'
import { blob, box, ell } from '../blob'
import { L } from './materials'
import { foldedTowel, turn } from './soft'

const IN = -3.0
const HALF_PI = Math.PI / 2

/**
 * Les reliefs qui manquaient aux murs et au sol de la laverie : la corniche en gorge sous le chant, la goulotte électrique qui
 * court au mur de gauche puis au fond et remonte nourrir les néons (boîtes de dérivation aux deux montées), le split de
 * climatisation au-dessus des séchoirs, l'interrupteur et les prises du fond, le bloc « sortie » au-dessus de la porte, la
 * patère aux vêtements de pluie. Tout est de l'immobile aux matières déjà là : zéro tracé de plus.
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

      {/* le split de climatisation, dans l'angle au-dessus des séchoirs : coque blanche, fente de soufflage, voyant, bavette basse */}
      <group position={[-2.05, 3.72, IN + 0.12]}>
        <Part geo={rbox(1.05, 0.3, 0.22, 0.09)} m={L.frame} />
        <Part geo={rbox(0.9, 0.035, 0.16, 0.012)} m={L.frameDark} p={[0, -0.1, 0.025]} castShadow={false} />
        <Part geo={rbox(0.84, 0.02, 0.1, 0.008)} m={L.frame} p={[0, -0.135, 0.07]} rotation-x={0.45} castShadow={false} />
        <Part geo={rbox(0.5, 0.012, 0.012, 0.004)} m={L.steelDark} p={[-0.17, 0.07, 0.112]} castShadow={false} />
        <Part geo={SPH} m={L.coral} scale={0.011} p={[0.4, 0.06, 0.112]} castShadow={false} />
        <Part geo={SPH} m={L.coral} scale={0.008} p={[0.36, 0.06, 0.112]} castShadow={false} />
      </group>
      {/* sa gaine de condensat qui descend le long du mur du fond, jusqu'à la bouche de ventilation du séchoir */}
      <Part geo={cyl(0.012, 0.012, 0.9, 8)} m={L.steel} p={[-1.57, 3.2, IN + 0.03]} castShadow={false} />

      {/* l'interrupteur double et les deux prises, sur le pan de mur entre les séchoirs et la vitrine */}
      <group position={[-1.72, 1.2, IN + 0.012]}>
        <Part geo={rbox(0.095, 0.15, 0.014, 0.006)} m={L.frame} castShadow={false} />
        {[-0.035, 0.035].map((y) => (
          <Part key={y} geo={rbox(0.04, 0.05, 0.012, 0.005)} m={L.paper} p={[0, y, 0.011]} castShadow={false} />
        ))}
      </group>
      <group position={[-1.72, 0.95, IN + 0.012]}>
        <Part geo={rbox(0.095, 0.095, 0.014, 0.006)} m={L.frame} castShadow={false} />
        {[-0.022, 0.022].map((x) => (
          <Part key={x} geo={cyl(0.012, 0.012, 0.012, 10)} m={L.steelDark} p={[x, 0, 0.012]} rotation-x={HALF_PI} castShadow={false} />
        ))}
      </group>

      {/* le bloc « sortie » au-dessus de la porte : caisson blanc, face verte lumineuse, le petit bonhomme qui court (des formes, pas de texte) */}
      <group position={[1.75, 3.86, IN + 0.05]}>
        <Part geo={rbox(0.56, 0.22, 0.08, 0.03)} m={L.frame} />
        <Part geo={rbox(0.5, 0.16, 0.012, 0.012)} m={L.mintCloth} p={[0, 0, 0.042]} castShadow={false} />
        <Part geo={SPH} m={L.white} scale={0.017} p={[-0.07, 0.04, 0.052]} castShadow={false} />
        <Part geo={rbox(0.03, 0.08, 0.008, 0.004)} m={L.white} p={[-0.07, -0.012, 0.05]} rotation-z={-0.35} castShadow={false} />
        <Part geo={rbox(0.1, 0.015, 0.008, 0.004)} m={L.white} p={[0.0, -0.01, 0.05]} rotation-z={0.15} castShadow={false} />
        <Part geo={rbox(0.14, 0.02, 0.008, 0.006)} m={L.white} p={[0.12, 0.0, 0.05]} castShadow={false} />
        <Part geo={rbox(0.045, 0.02, 0.008, 0.006)} m={L.white} p={[0.2, 0.0, 0.05]} rotation-z={0.7} castShadow={false} />
        <Part geo={rbox(0.045, 0.02, 0.008, 0.006)} m={L.white} p={[0.2, 0.0, 0.05]} rotation-z={-0.7} castShadow={false} />
        {/* la tige qui le tient au mur */}
        <Part geo={cyl(0.008, 0.008, 0.1, 8)} m={L.chrome} p={[0, 0.16, -0.01]} castShadow={false} />
      </group>

      {/* la patère de gauche, au-dessus de la sansevieria : une planche, trois chevilles, l'imperméable jaune et le manteau lilas */}
      <group position={[IN, 1.95, 2.2]}>
        <Part geo={rbox(0.04, 0.09, 0.78, 0.015)} m={L.wood} p={[0.02, 0, 0]} castShadow={false} />
        {[-0.28, 0, 0.28].map((z) => (
          <group key={z} position={[0.06, -0.005, z]}>
            <Part geo={cyl(0.012, 0.012, 0.09, 8)} m={L.chrome} rotation-z={HALF_PI} castShadow={false} />
            <Part geo={SPH} m={L.chrome} scale={0.02} p={[0.05, 0, 0]} castShadow={false} />
          </group>
        ))}
        <group position={[0.1, -0.025, -0.28]} rotation-y={HALF_PI}>
          <Garment kind="shirt" s={0.74} m={L.yellow}>
            {[0.1, 0.2, 0.3, 0.4].map((y) => (
              <Part key={y} geo={SPH} m={L.frameDark} scale={0.011} p={[0, -y, 0.062]} castShadow={false} />
            ))}
          </Garment>
        </group>
        <group position={[0.1, -0.025, 0.28]} rotation-y={HALF_PI}>
          <Garment kind="coat" s={0.66} m={L.mintCloth} />
        </group>
      </group>
    </group>
  )
}

// un pied de parapluie : le fût d'inox ajouré (rainures), le bac d'égouttage
const STAND = turn([[0.001, 0], [0.12, 0], [0.128, 0.012], [0.12, 0.02]], 24)

/** Un parapluie replié, poignée en crosse en haut, la toile roulée sous la sangle (dans le repère du pied, debout). */
function Umbrella({ m, h = 0.72, lean = 0, ry = 0, at }: { m: typeof L.coral; h?: number; lean?: number; ry?: number; at: V3 }) {
  return (
    <group position={at} rotation={[0, ry, lean]}>
      <Part geo={cyl(0.005, 0.005, h, 6)} m={L.chrome} p={[0, h / 2, 0]} castShadow={false} />
      <Part geo={cyl(0.034, 0.005, h * 0.62, 12)} m={m} p={[0, h * 0.46, 0]} />
      <Part geo={rbox(0.075, 0.025, 0.075, 0.012)} m={L.frameDark} p={[0, h * 0.4, 0]} castShadow={false} />
      <Part geo={cyl(0.013, 0.013, 0.1, 8)} m={L.woodDark} p={[0, h + 0.04, 0]} castShadow={false} />
      <Part m={L.woodDark} p={[0.03, h + 0.09, 0]} castShadow={false}>
        <torusGeometry args={[0.03, 0.011, 8, 14, Math.PI]} />
      </Part>
    </group>
  )
}

/**
 * Le porte-parapluies à gauche de la porte, côté mur : une cuve d'inox ajourée sur son bac d'égouttage, trois parapluies encore
 * mouillés (corail, ciel, jaune), la flaque que laisse le bac et la piste des pas mouillés qui vient du paillasson.
 */
export function Umbrellas({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={STAND} m={L.steelDark} p={[0, 0.005, 0]} castShadow={false} />
      <Vessel p={[0, 0.02, 0]} rt={0.1} rb={0.09} h={0.5} m={L.steel} inner={L.steelDark} t={0.012} />
      {[0.14, 0.27, 0.4].map((y) => (
        <Part key={y} m={L.chrome} p={[0, y, 0]} rotation-x={HALF_PI} castShadow={false}>
          <torusGeometry args={[0.1 - (0.4 - y) * 0.03, 0.006, 6, 24]} />
        </Part>
      ))}
      {/* les rainures de la cuve : trois fentes sombres par face visible */}
      {[-0.045, 0, 0.045].map((a) => (
        <Part key={a} geo={rbox(0.008, 0.2, 0.03, 0.003)} m={L.frameDark} p={[0.0 + Math.sin(a * 6) * 0.09 + 0.04, 0.26, 0.09 * Math.cos(a * 6) * 0.95 + a * 0.4]} castShadow={false} />
      ))}
      <Umbrella at={[-0.02, 0.1, 0.0]} m={L.coral} h={0.78} lean={-0.12} ry={0.4} />
      <Umbrella at={[0.03, 0.1, 0.03]} m={L.sky} h={0.7} lean={0.1} ry={1.2} />
      <Umbrella at={[0.0, 0.1, -0.04]} m={L.yellow} h={0.62} lean={0.2} ry={2.2} />
    </group>
  )
}

/**
 * La bouche d'évacuation du sol, à mi-pièce : un disque d'inox, sa couronne, les fentes de la grille ; et le tapis antifatigue de
 * caoutchouc noir au pied des machines, avec son rebord biseauté et ses picots.
 */
export function FloorBits() {
  return (
    <group>
      <group position={[-0.62, 0, 1.4]}>
        <Part geo={cyl(0.14, 0.14, 0.014, 28)} m={L.steelDark} p={[0, 0.01, 0]} castShadow={false} />
        <Part geo={cyl(0.115, 0.115, 0.016, 28)} m={L.steel} p={[0, 0.011, 0]} castShadow={false} />
        {[-0.06, -0.02, 0.02, 0.06].map((z) => (
          <Part key={z} geo={rbox(0.17 * Math.sqrt(1 - (z / 0.115) ** 2) * 1.1, 0.01, 0.014, 0.004)} m={L.frameDark} p={[0, 0.0195, z]} castShadow={false} />
        ))}
      </group>
      {/* le tapis : un plateau noir, son bourrelet de bord, une rangée de losanges clairs en creux */}
      <group position={[-1.72, 0, 0.5]}>
        <Part geo={rbox(0.74, 0.02, 1.9, 0.008)} m={L.rubber} p={[0, 0.01, 0]} castShadow={false} />
        <Part geo={rbox(0.62, 0.012, 1.78, 0.006)} m={L.frameDark} p={[0, 0.0235, 0]} castShadow={false} />
        {[-0.8, -0.4, 0, 0.4, 0.8].map((z) => (
          <Part key={z} geo={rbox(0.36, 0.006, 0.14, 0.003)} m={L.rubber} p={[0, 0.0315, z]} castShadow={false} />
        ))}
      </group>
    </group>
  )
}

/**
 * Le portant du pressing, au bord droit de la pièce : un cadre de tube chromé sur roulettes, la barre où six pièces attendent leur
 * client (chemises, robes, un manteau), un ticket de papier à chaque cintre, la traverse du bas avec une paire de souliers.
 */
const KINDS = ['shirt', 'dress', 'coat', 'shirt', 'dress', 'shirt'] as const
const TINTS = [L.sky, L.coral, L.mintCloth, L.white, L.butter, L.yellow]
export function PressingRail({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {[-1, 1].map((s) => (
        <group key={s} position={[0, 0, s * 0.62]}>
          <Part geo={rbox(0.5, 0.03, 0.045, 0.012)} m={L.chrome} p={[0, 0.07, 0]} castShadow={false} />
          <Part geo={cyl(0.015, 0.015, 1.45, 10)} m={L.chrome} p={[0, 0.8, 0]} />
          {[-1, 1].map((sx) => (
            <group key={sx}>
              <Part geo={cyl(0.035, 0.035, 0.025, 12)} m={L.rubber} p={[sx * 0.22, 0.04, 0]} rotation-x={HALF_PI} castShadow={false} />
              <Part geo={rbox(0.03, 0.04, 0.045, 0.01)} m={L.chrome} p={[sx * 0.22, 0.075, 0]} castShadow={false} />
            </group>
          ))}
        </group>
      ))}
      <Part geo={cyl(0.017, 0.017, 1.3, 10)} m={L.chrome} p={[0, 1.5, 0]} rotation-x={HALF_PI} castShadow={false} />
      <Part geo={cyl(0.012, 0.012, 1.3, 8)} m={L.chrome} p={[0, 0.3, 0]} rotation-x={HALF_PI} castShadow={false} />
      <group position={[0, 1.5, 0]} rotation-y={HALF_PI}>
        {KINDS.map((k, i) => (
          <group key={i} position={[-0.52 + i * 0.208, 0, 0]}>
            <Garment kind={k} s={k === 'coat' ? 0.72 : 0.78} m={TINTS[i]} hanger={L.white} r={[0, (i % 2 ? 0.1 : -0.08), 0]}>
              <Part geo={rbox(0.05, 0.07, 0.006, 0.002)} m={L.paper} p={[0.07, -0.09, 0.06]} rotation-z={0.1} castShadow={false} />
            </Garment>
          </group>
        ))}
      </group>
      {/* la paire de souliers laissée sur la traverse */}
      <group position={[0.02, 0.32, 0.18]}>
        {[-0.06, 0.06].map((z) => (
          <group key={z} position={[0, 0, z]}>
            <Part geo={SPH} m={L.woodDark} scale={[0.1, 0.03, 0.045]} p={[0, 0.03, 0]} castShadow={false} />
            <Part geo={SPH} m={L.woodDark} scale={[0.045, 0.045, 0.04]} p={[-0.07, 0.04, 0]} castShadow={false} />
            <Part geo={rbox(0.2, 0.012, 0.08, 0.005)} m={L.rubber} p={[0.01, 0.006, 0]} castShadow={false} />
          </group>
        ))}
      </group>
    </group>
  )
}

const POT = blob(
  [
    box([0, 0.04, 0], [0.065, 0.04, 0.065], 0.03, { color: 0xe8705a }),
    ell([0, 0.085, 0], [0.058, 0.012, 0.058], { color: 0x5a4030, k: 0.02 }),
  ],
  { h: 0.012, k: 0.02 },
)
/**
 * Ce qu'on a posé sur les lave-linge : une pile de trois serviettes pliées (pli vers la rue) et la boîte de feuilles anti-statique
 * sur le n° 3, un pot de terre cuite et sa succulente à côté du bidon du n° 1.
 */
export function MachineTops({ top }: { top: number }) {
  return (
    <group>
      {[[0xf28a78, 0xfff2e8, 0.0], [0x8cc6ee, 0xffffff, 0.05], [0xf6d77a, 0xe88a5a, 0.1]].map(([a, b, y], i) => (
        <Part key={i} geo={foldedTowel(a, b, 0.4, 0.3)} m={L.soft} p={[-2.69 + i * 0.012, top + y, 0.55]} rotation-y={(i - 1) * 0.12} castShadow={false} />
      ))}
      <group position={[-2.82, top, 0.15]} rotation-y={0.3}>
        <Part geo={rbox(0.13, 0.17, 0.07, 0.015)} m={L.coral} p={[0, 0.085, 0]} castShadow={false} />
        <Part geo={rbox(0.08, 0.012, 0.073, 0.004)} m={L.white} p={[0, 0.17, 0]} castShadow={false} />
        <Part geo={rbox(0.1, 0.06, 0.004, 0.002)} m={L.white} p={[0, 0.09, 0.037]} castShadow={false} />
      </group>
      <group position={[-2.8, top, -1.2]}>
        <Part geo={POT} m={L.soft} castShadow={false} />
        <Rosette p={[0, 0.085, 0]} size={0.26} n={9} kind="lance" rise={1.1} m={L.leaf} m2={L.leafEdge} />
      </group>
    </group>
  )
}

/**
 * Une affiche de cinéma au mur de gauche, entre les séchoirs et les tarifs : cadre de bois sombre, papier crème, un soleil corail
 * qui se lève sur trois collines (menthe, bleu, corail), une bande de titre. Elle remplit l'aplat de plâtre au-dessus de l'extincteur.
 */
export function Poster({ at }: { at: V3 }) {
  return (
    <group position={at}>
      <Part geo={rbox(0.03, 0.66, 0.48, 0.012)} m={L.woodDark} castShadow={false} />
      <Part geo={rbox(0.012, 0.6, 0.42, 0.005)} m={L.paper} p={[0.014, 0, 0]} castShadow={false} />
      <Part geo={cyl(0.1, 0.1, 0.01, 24)} m={L.coral} p={[0.024, 0.09, 0]} rotation-z={HALF_PI} castShadow={false} />
      <Part geo={rbox(0.01, 0.16, 0.42, 0.004)} m={L.mintPaint} p={[0.022, -0.1, 0]} />
      <Part geo={rbox(0.01, 0.08, 0.42, 0.004)} m={L.capBlue} p={[0.026, -0.18, 0]} castShadow={false} />
      <Part geo={rbox(0.01, 0.05, 0.3, 0.004)} m={L.ink} p={[0.024, 0.23, 0]} castShadow={false} />
      <Part geo={rbox(0.01, 0.02, 0.2, 0.003)} m={L.ink} p={[0.024, -0.255, 0]} castShadow={false} />
    </group>
  )
}

/**
 * Le panier à linge en plastique bleu posé au sol, devant la table : cuve ouverte (parois, fond, bord), deux poignées, le linge qui
 * déborde (une serviette, une chemise, une paire de chaussettes roulées).
 */
export function LaundryBasket({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Vessel p={[0, 0.02, 0]} rt={0.3} rb={0.25} h={0.3} m={L.basket} inner={L.basket} t={0.014} />
      <Part geo={rbox(0.5, 0.025, 0.4, 0.01)} m={L.basket} p={[0, 0.0125, 0]} castShadow={false} />
      {[-1, 1].map((s) => <Part key={s} geo={rbox(0.14, 0.03, 0.02, 0.008)} m={L.frame} p={[0, 0.3, s * 0.268]} castShadow={false} />)}
      <Part geo={SPH} m={L.coral} scale={[0.24, 0.085, 0.18]} p={[-0.02, 0.26, 0.0]} />
      <Part geo={SPH} m={L.sky} scale={[0.17, 0.06, 0.13]} p={[0.07, 0.31, 0.05]} rotation-y={0.6} />
      <Part geo={SPH} m={L.white} scale={[0.12, 0.05, 0.1]} p={[-0.1, 0.32, -0.06]} rotation-y={-0.4} />
      <Part geo={cyl(0.03, 0.03, 0.12, 10)} m={L.butter} p={[0.2, 0.25, 0.22]} rotation={[0.3, 0, 1.2]} />
    </group>
  )
}
