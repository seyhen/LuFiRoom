import { Part, SPH, SPH_MID, cyl, orient, rbox, type V3 } from '../parts'
import { B } from './materials'
import { foldedTowel } from './soft'
import { RolledTowel } from './Towel'

const IN = -3.0
const HALF_PI = Math.PI / 2

/**
 * Une applique de laiton au mur de gauche : une platine ronde, un bras qui sort, une coupelle et un globe de verre dépoli qui luit
 * à peine. Une paire encadre le miroir du lavabo. `at` : le centre de la platine sur le mur.
 */
function Sconce({ at }: { at: V3 }) {
  return (
    <group position={at}>
      <Part geo={cyl(0.052, 0.056, 0.022, 18)} m={B.brass} p={[0.011, 0, 0]} rotation-z={HALF_PI} castShadow={false} />
      <Part geo={cyl(0.013, 0.013, 0.22, 10)} m={B.brass} p={[0.12, 0, 0]} rotation-z={HALF_PI} castShadow={false} />
      <Part geo={cyl(0.045, 0.028, 0.035, 14)} m={B.brass} p={[0.24, 0.0, 0]} castShadow={false} />
      <Part geo={SPH} m={B.lamp} scale={[0.058, 0.07, 0.058]} p={[0.24, 0.075, 0]} castShadow={false} />
      <Part geo={cyl(0.03, 0.036, 0.02, 14)} m={B.brass} p={[0.24, 0.138, 0]} castShadow={false} />
    </group>
  )
}

/** La paire d'appliques de part et d'autre du miroir, un anneau porte-serviette et sa serviette de main sur la faïence. */
export function SinkWall() {
  return (
    <group>
      <Sconce at={[IN + 0.005, 2.3, -1.58]} />
      <Sconce at={[IN + 0.005, 2.3, -0.12]} />
      {/* l'anneau de laiton scellé dans la faïence, la serviette de main pendue dedans */}
      <group position={[IN + 0.05, 1.22, -1.55]}>
        <Part geo={cyl(0.03, 0.034, 0.015, 14)} m={B.brass} p={[0.006, 0.0, 0]} rotation-z={HALF_PI} castShadow={false} />
        <Part geo={cyl(0.009, 0.009, 0.06, 8)} m={B.brass} p={[0.036, 0, 0]} rotation-z={HALF_PI} castShadow={false} />
        <Part m={B.brass} p={[0.07, -0.03, 0]} rotation-y={HALF_PI} castShadow={false}>
          <torusGeometry args={[0.07, 0.009, 8, 28]} />
        </Part>
        <Part geo={rbox(0.03, 0.4, 0.2, 0.012)} m={B.towelCream} p={[0.07, -0.19, 0.0]} />
        <Part geo={rbox(0.034, 0.045, 0.203, 0.01)} m={B.rail} p={[0.07, -0.34, 0]} castShadow={false} />
        <Part geo={rbox(0.034, 0.012, 0.203, 0.004)} m={B.rail} p={[0.07, -0.285, 0]} castShadow={false} />
      </group>
    </group>
  )
}

/**
 * L'étagère de chêne au-dessus du panier à linge, au mur de gauche : une planche sur deux consoles de laiton ; dessus, un pot de
 * sels de bain menthe, un pot rose, une éponge et son savon, une succulente dans son pot bleu, un pli de serviette pêche.
 */
export function HamperShelf() {
  const y = 1.95, x = IN + 0.12
  return (
    <group>
      <Part geo={rbox(0.24, 0.04, 0.96, 0.015)} m={B.woodLight} p={[x, y, -2.08]} />
      {[-2.5, -1.66].map((z) => (
        <group key={z}>
          <Part geo={rbox(0.02, 0.14, 0.035, 0.008)} m={B.brass} p={[IN + 0.012, y - 0.09, z]} castShadow={false} />
          <Part geo={rbox(0.2, 0.022, 0.035, 0.008)} m={B.brass} p={[IN + 0.11, y - 0.031, z]} castShadow={false} />
        </group>
      ))}
      {/* le pot de sels de bain : un corps de céramique menthe, son couvercle de bois et son bouton de laiton, une étiquette rose */}
      <group position={[x, y + 0.02, -2.45]}>
        <Part geo={cyl(0.058, 0.052, 0.16, 18)} m={B.ceramicMint} p={[0, 0.08, 0]} castShadow={false} />
        <Part geo={cyl(0.06, 0.06, 0.022, 18)} m={B.woodLight} p={[0, 0.171, 0]} castShadow={false} />
        <Part geo={SPH} m={B.brass} scale={0.014} p={[0, 0.194, 0]} castShadow={false} />
        <Part geo={rbox(0.006, 0.06, 0.07, 0.003)} m={B.rail} p={[0.054, 0.08, 0]} castShadow={false} />
      </group>
      <group position={[x, y + 0.02, -2.26]}>
        <Part geo={cyl(0.07, 0.064, 0.1, 18)} m={B.ceramicRose} p={[0, 0.05, 0]} castShadow={false} />
        <Part geo={cyl(0.072, 0.072, 0.02, 18)} m={B.woodLight} p={[0, 0.11, 0]} castShadow={false} />
        <Part geo={SPH} m={B.brass} scale={0.012} p={[0, 0.128, 0]} castShadow={false} />
      </group>
      {/* l'éponge naturelle et le savon de Marseille */}
      <Part geo={rbox(0.11, 0.05, 0.08, 0.022)} m={B.sponge} p={[x, y + 0.045, -2.07]} rotation-y={0.3} castShadow={false} />
      <Part geo={rbox(0.08, 0.03, 0.055, 0.012)} m={B.soap} p={[x + 0.02, y + 0.035, -1.97]} rotation-y={-0.2} castShadow={false} />
      {/* la succulente en pot bleu */}
      <group position={[x, y + 0.02, -1.82]}>
        <Part geo={cyl(0.06, 0.045, 0.085, 14)} m={B.ceramicBlue} p={[0, 0.042, 0]} castShadow={false} />
        <Part geo={cyl(0.05, 0.05, 0.01, 12)} m={B.soil} p={[0, 0.088, 0]} castShadow={false} />
        {Array.from({ length: 7 }, (_, i) => (
          <Part key={i} geo={SPH} m={B.succulent} scale={[0.026, 0.055, 0.02]} p={[Math.cos(i * 0.9) * 0.032, 0.125, Math.sin(i * 0.9) * 0.032]} rotation={[Math.sin(i * 0.9) * 0.7, 0, -Math.cos(i * 0.9) * 0.7]} castShadow={false} />
        ))}
      </group>
      <Part geo={foldedTowel('peach', 0.16, 0.14, 0.05)} m={B.soft} p={[x, y + 0.02, -1.7]} rotation-y={HALF_PI} castShadow={false} />
    </group>
  )
}

/**
 * Le tapis ovale tressé devant le lavabo : quatre boudins concentriques (rose, crème, sauge, pêche) aux hauteurs étagées, comme un
 * tapis de chiffons tressé. À plat sur le carrelage, sans arête commune.
 */
export function BraidedRug({ position }: { position: V3 }) {
  const rings: [number, number, typeof B.towelRose][] = [[0.5, 0.012, B.towelRose], [0.42, 0.017, B.towelCream], [0.34, 0.022, B.towelSage], [0.26, 0.027, B.towelPeach]]
  return (
    <group position={position} rotation-y={0.1}>
      {rings.map(([r, h, m]) => <Part key={r} geo={cyl(r, r, h, 40)} m={m} p={[0, h / 2, 0]} scale={[0.66, 1, 0.98]} castShadow={false} />)}
    </group>
  )
}

/**
 * Le chariot de bain à trois plateaux sur roulettes, au devant de la pièce : un cadre de laiton, trois plateaux de chêne ; en haut les
 * bombes de bain, la brosse, un flacon ; au milieu deux serviettes roulées et un panier de savons ; en bas les huiles et une loofah.
 */
export function BathCart({ position, ry = 0 }: { position: V3; ry?: number }) {
  const ys = [0.14, 0.47, 0.8]
  return (
    <group position={position} rotation-y={ry}>
      {[-1, 1].flatMap((sx) => [-1, 1].map((sz) => (
        <group key={`${sx}${sz}`} position={[sx * 0.25, 0, sz * 0.15]}>
          <Part geo={cyl(0.013, 0.013, 0.9, 8)} m={B.brass} p={[0, 0.5, 0]} />
          <Part geo={cyl(0.03, 0.03, 0.022, 12)} m={B.ink} p={[0, 0.034, 0]} rotation-x={HALF_PI} castShadow={false} />
          <Part geo={rbox(0.02, 0.04, 0.04, 0.008)} m={B.brass} p={[0, 0.07, 0]} castShadow={false} />
          <Part geo={SPH} m={B.brass} scale={0.02} p={[0, 0.96, 0]} castShadow={false} />
        </group>
      )))}
      {ys.map((y) => <Part key={y} geo={rbox(0.56, 0.026, 0.36, 0.01)} m={B.woodLight} p={[0, y, 0]} />)}
      {/* la poignée : une barre qui relie les deux montants du côté droit */}
      <Part geo={cyl(0.011, 0.011, 0.3, 8)} m={B.brass} p={[0.25, 0.9, 0]} rotation-x={HALF_PI} castShadow={false} />
      {/* un rebord de laiton à l'arrière du plateau du haut */}
      <Part geo={rbox(0.012, 0.05, 0.34, 0.004)} m={B.brass} p={[-0.27, 0.84, 0]} castShadow={false} />
      {/* en haut : trois bombes de bain, la brosse à manche de bois, un flacon d'huile */}
      {[[-0.14, -0.08, B.ceramicRose], [-0.06, 0.07, B.ceramicMint], [0.04, -0.1, B.soap]].map(([x, z, m], i) => (
        <Part key={i} geo={SPH_MID} m={m as typeof B.soap} scale={0.04} p={[x as number, ys[2] + 0.052, z as number]} castShadow={false} />
      ))}
      <group position={[0.08, ys[2] + 0.02, 0.07]} rotation-y={0.5}>
        <Part geo={cyl(0.01, 0.01, 0.2, 8)} m={B.woodLight} p={[0.0, 0.012, 0.0]} rotation-z={HALF_PI} castShadow={false} />
        <Part geo={rbox(0.07, 0.03, 0.05, 0.012)} m={B.wickerSmall} p={[0.12, 0.02, 0]} castShadow={false} />
      </group>
      <group position={[0.2, ys[2] + 0.0135, -0.09]}>
        <Part geo={cyl(0.028, 0.028, 0.1, 14)} m={B.bottleSage} p={[0, 0.05, 0]} castShadow={false} />
        <Part geo={SPH} m={B.bottleSage} scale={[0.028, 0.016, 0.028]} p={[0, 0.1, 0]} castShadow={false} />
        <Part geo={cyl(0.011, 0.011, 0.03, 8)} m={B.bottleCap} p={[0, 0.125, 0]} castShadow={false} />
      </group>
      {/* au milieu : deux serviettes roulées, un panier de savons */}
      <RolledTowel p={[-0.12, ys[1] + 0.075, 0.0]} r={0.055} len={0.3} m={B.towelRose} rotY={HALF_PI + 0.1} />
      <RolledTowel p={[-0.12, ys[1] + 0.075 + 0.1, 0.0]} r={0.05} len={0.28} m={B.towelCream} rotY={HALF_PI - 0.08} />
      <group position={[0.12, ys[1] + 0.0135, 0.0]}>
        <Part geo={cyl(0.09, 0.075, 0.07, 18)} m={B.wickerSmall} p={[0, 0.035, 0]} castShadow={false} />
        {[[-0.03, 0.02, B.soap], [0.035, -0.02, B.soapGreen], [0.0, 0.045, B.sponge]].map(([x, z, m], i) => (
          <Part key={i} geo={rbox(0.06, 0.035, 0.04, 0.014)} m={m as typeof B.soap} p={[x as number, 0.08, z as number]} rotation-y={i} castShadow={false} />
        ))}
      </group>
      {/* en bas : trois flacons d'huile, une loofah */}
      {[[-0.18, B.bottleRose, 0.09], [-0.09, B.bottleBlue, 0.12], [0.0, B.bottleSage, 0.1]].map(([x, m, h], i) => (
        <group key={i} position={[x as number, ys[0] + 0.0135, -0.05 + (i % 2) * 0.05]}>
          <Part geo={cyl(0.03, 0.03, h as number, 14)} m={m as typeof B.bottleRose} p={[0, (h as number) / 2, 0]} castShadow={false} />
          <Part geo={cyl(0.012, 0.012, 0.03, 8)} m={B.bottleCap} p={[0, (h as number) + 0.015, 0]} castShadow={false} />
        </group>
      ))}
      <Part geo={cyl(0.04, 0.04, 0.2, 14)} m={B.sponge} p={[0.15, ys[0] + 0.05, 0.02]} rotation-z={HALF_PI} rotation-y={0.3} castShadow={false} />
    </group>
  )
}

/**
 * Le miroir de rotin en soleil, au mur du fond, à droite de la fenêtre : un verre rond, deux anneaux de rotin, seize rayons de
 * rotin tressé autour, et une ficelle qui le suspend à un clou de laiton.
 */
export function SunburstMirror({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={cyl(0.26, 0.26, 0.016, 36)} m={B.mirror} p={[0, 0, 0.02]} rotation-x={HALF_PI} castShadow={false} />
      <Part m={B.wickerSmall} p={[0, 0, 0.02]} castShadow={false}>
        <torusGeometry args={[0.285, 0.026, 8, 40]} />
      </Part>
      <Part m={B.woodLight} p={[0, 0, 0.026]} castShadow={false}>
        <torusGeometry args={[0.32, 0.014, 8, 40]} />
      </Part>
      {Array.from({ length: 16 }, (_, i) => (
        <group key={i} rotation-z={(i / 16) * Math.PI * 2}>
          <Part geo={rbox(0.034, i % 2 ? 0.1 : 0.15, 0.022, 0.01)} m={B.wickerSmall} p={[0, 0.35 + (i % 2 ? 0.0 : 0.025), 0.016]} castShadow={false} />
        </group>
      ))}
      <Part geo={cyl(0.003, 0.003, 0.22, 4)} m={B.cloth} p={[-0.05, 0.47, 0.012]} rotation-z={0.5} castShadow={false} />
      <Part geo={cyl(0.003, 0.003, 0.22, 4)} m={B.cloth} p={[0.05, 0.47, 0.012]} rotation-z={-0.5} castShadow={false} />
      <Part geo={SPH} m={B.brass} scale={0.014} p={[0, 0.575, 0.012]} castShadow={false} />
    </group>
  )
}

/**
 * Le rail à crochets de laiton au mur du fond, au-dessus du robinet : une barre de chêne, la brosse de dos à long manche, une
 * loofah pendue à sa ficelle, un bouquet d'eucalyptus et de fleurs séchées la tête en bas.
 */
export function HookRail({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={rbox(0.56, 0.05, 0.03, 0.012)} m={B.woodLight} castShadow={false} />
      {[-0.2, 0, 0.2].map((x) => (
        <group key={x} position={[x, -0.005, 0.025]}>
          <Part geo={cyl(0.01, 0.01, 0.05, 8)} m={B.brass} rotation-x={HALF_PI} castShadow={false} />
          <Part geo={SPH} m={B.brass} scale={0.017} p={[0, 0, 0.03]} castShadow={false} />
        </group>
      ))}
      {/* la brosse de dos : un long manche de chêne, une tête de fibres, un lien de cuir */}
      <group position={[-0.2, -0.03, 0.05]}>
        <Part geo={cyl(0.011, 0.011, 0.36, 8)} m={B.woodLight} p={[0, -0.18, 0]} castShadow={false} />
        <Part geo={rbox(0.07, 0.11, 0.035, 0.016)} m={B.wickerSmall} p={[0, -0.4, 0]} castShadow={false} />
        <Part geo={rbox(0.045, 0.012, 0.012, 0.004)} m={B.woodDark} p={[0, -0.34, 0.0]} castShadow={false} />
      </group>
      {/* la loofah */}
      <group position={[0, -0.03, 0.05]}>
        <Part geo={cyl(0.003, 0.003, 0.1, 4)} m={B.cloth} p={[0, -0.05, 0]} castShadow={false} />
        <Part geo={cyl(0.04, 0.04, 0.2, 14)} m={B.sponge} p={[0, -0.2, 0]} castShadow={false} />
        <Part geo={SPH} m={B.sponge} scale={[0.04, 0.025, 0.04]} p={[0, -0.3, 0]} castShadow={false} />
      </group>
      {/* le bouquet séché, tête en bas : tiges d'eucalyptus, quatre fleurs de statice, un ruban */}
      <group position={[0.2, -0.03, 0.05]}>
        {[-0.03, 0, 0.03].map((dx, i) => <Part key={i} geo={cyl(0.004, 0.004, 0.32 + i * 0.03, 5)} m={B.leafDark} p={[dx, -0.16 - i * 0.015, 0]} rotation-z={dx * 3} castShadow={false} />)}
        {[[-0.045, -0.3, B.ceramicRose], [0.0, -0.36, B.sponge], [0.045, -0.31, B.ceramicBlue], [0.015, -0.27, B.soap]].map(([x, y, m], i) => (
          <Part key={i} geo={SPH_MID} m={m as typeof B.soap} scale={[0.02, 0.026, 0.02]} p={[x as number, y as number, 0.006]} castShadow={false} />
        ))}
        {[-0.05, 0.0, 0.05].map((dx, i) => <Part key={`l${i}`} geo={SPH} m={B.succulent} scale={[0.026, 0.05, 0.012]} p={[dx * 1.4, -0.24 - i * 0.02, 0.014]} rotation-z={dx * 4} castShadow={false} />)}
        <Part geo={rbox(0.07, 0.016, 0.02, 0.006)} m={B.rail} p={[0, -0.07, 0.006]} castShadow={false} />
      </group>
    </group>
  )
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
 * Une guirlande de fanions de tissu (rose, menthe, crème, bleu) pendue en chaînette entre deux clous : une ficelle en dix-huit brins,
 * neuf fanions triangulaires. `axis` : le mur qui la porte (x : mur du fond, z : mur de gauche).
 */
export function Bunting({ a, b, y, sag, axis }: { a: number; b: number; y: number; sag: number; axis: 'x' | 'z' }) {
  const N = 18, mats = [B.rail, B.ceramicMint, B.trim, B.ceramicBlue, B.soap]
  const pt = (j: number): V3 => {
    const t = j / N, u = a + (b - a) * t, yy = y - sag * 4 * t * (1 - t)
    return axis === 'x' ? [u, yy, IN + 0.03] : [IN + 0.03, yy, u]
  }
  return (
    <group>
      {Array.from({ length: N }, (_, j) => {
        const p0 = pt(j), p1 = pt(j + 1), d: V3 = [p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]]
        return <Part key={j} geo={cyl(0.0035, 0.0035, Math.hypot(...d), 4)} m={B.cloth} p={[(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, (p0[2] + p1[2]) / 2]} rotation={orient(d)} castShadow={false} />
      })}
      {Array.from({ length: 9 }, (_, i) => {
        const p = pt(1 + i * 2)
        return (
          <group key={i} position={[p[0], p[1] - 0.04, p[2] + 0.008]} rotation-y={axis === 'z' ? HALF_PI : 0}>
            <Part geo={cyl(0.075, 0.075, 0.01, 3)} m={mats[i % mats.length]} rotation-x={HALF_PI} castShadow={false} />
          </group>
        )
      })}
      {[0, N].map((j) => <Part key={j} geo={SPH} m={B.brass} scale={0.014} p={pt(j)} castShadow={false} />)}
    </group>
  )
}

/** Le tapis rond de chiffons sous le baquet du capybara : quatre boudins concentriques aux hauteurs étagées. */
export function RoundRug({ position }: { position: V3 }) {
  const rings: [number, number, typeof B.towelRose][] = [[0.86, 0.012, B.towelRose], [0.76, 0.017, B.towelCream], [0.66, 0.022, B.towelSage], [0.56, 0.027, B.towelPeach]]
  return (
    <group position={position}>
      {rings.map(([r, h, m]) => <Part key={r} geo={cyl(r, r, h, 48)} m={m} p={[0, h / 2, 0]} castShadow={false} />)}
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
