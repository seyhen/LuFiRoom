import { TAU } from '../../math'
import { Garment } from '../objects/Garment'
import { Candle } from '../objects/Candle'
import { Color } from 'three'
import { Part, SPH, cyl, rbox, type V3 } from '../parts'
import { Vines } from '../nature/Vines'
import { B } from './materials'
import { blob, box, cone, ell } from '../blob'
import { foldedTowel, turn } from './soft'
import { RolledTowel, Towel } from './Towel'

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
const PEDESTAL = turn([[0.001, 0], [0.17, 0], [0.2, 0.012], [0.195, 0.035], [0.13, 0.075], [0.1, 0.16], [0.085, 0.3], [0.092, 0.45], [0.12, 0.6], [0.15, 0.7], [0.15, 0.755]], 32)
const CREAM = 0xfdf8f2
const VASQUE = blob(
  [
    box([0.2, 0.82, 0], [0.23, 0.075, 0.33], 0.07, { color: CREAM }),
    box([-0.015, 0.97, 0], [0.02, 0.08, 0.33], 0.018, { color: CREAM, k: 0.03 }),
    ell([0.22, 0.935, 0], [0.19, 0.105, 0.265], { op: 'sub', k: 0.05 }),
    // un trop-plein : une petite encoche dans le bord du fond
    ell([0.34, 0.9, 0], [0.04, 0.02, 0.02], { op: 'sub', k: 0.015 }),
  ],
  { h: 0.022, k: 0.04, pad: 0.04, paint: (p, c) => { if (p.y < 0.76) c.multiplyScalar(0.94); return c } },
)

/** Le lavabo sur colonne, contre le mur de gauche (le dos de la vasque touche le mur, la vasque regarde +x) : colonne de porcelaine, vasque, robinets, miroir ovale. */
export function Sink({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {/* la colonne tournée, la vasque d'une seule peau, la bonde */}
      <Part geo={PEDESTAL} m={B.ceramic} p={[0.14, 0, 0]} />
      <Part geo={VASQUE} m={B.glaze} />
      <Part geo={cyl(0.024, 0.02, 0.012, 14)} m={B.chrome} p={[0.22, 0.836, 0]} castShadow={false} />
      {/* le mélangeur : un col, un bec, deux manettes en croix */}
      <Part geo={cyl(0.016, 0.02, 0.12, 12)} m={B.brass} p={[0.02, 0.97, 0]} castShadow={false} />
      <Part geo={cyl(0.011, 0.011, 0.13, 8)} m={B.brass} p={[0.085, 1.03, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      <Part geo={cyl(0.016, 0.012, 0.03, 8)} m={B.brass} p={[0.15, 1.015, 0]} castShadow={false} />
      {[-0.13, 0.13].map((z, i) => (
        <group key={z} position={[0.04, 0.92, z]}>
          <Part geo={cyl(0.012, 0.012, 0.05, 8)} m={B.brass} castShadow={false} />
          <Part geo={rbox(0.05, 0.014, 0.014, 0.005)} m={B.chrome} p={[0, 0.03, 0]} castShadow={false} />
          <Part geo={cyl(0.017, 0.017, 0.012, 12)} m={i ? B.ceramicBlue : B.ceramicRose} p={[0, 0.038, 0]} castShadow={false} />
        </group>
      ))}
      {/* sur le rebord : le gobelet aux deux brosses à dents, le flacon de savon liquide */}
      <group position={[0.34, 0.9, -0.275]}>
        <Part geo={cyl(0.04, 0.034, 0.1, 14)} m={B.ceramicBlue} p={[0, 0.05, 0]} castShadow={false} />
        {[[-0.012, 0.1], [0.014, -0.15]].map(([x, tilt], i) => (
          <group key={i} position={[x, 0.05, 0]} rotation-z={tilt}>
            <Part geo={cyl(0.006, 0.006, 0.14, 6)} m={i ? B.rail : B.bottleSage} p={[0, 0.06, 0]} castShadow={false} />
            <Part geo={rbox(0.016, 0.03, 0.014, 0.005)} m={B.trim} p={[0, 0.14, 0]} castShadow={false} />
          </group>
        ))}
      </group>
      <group position={[0.34, 0.9, 0.275]}>
        <Part geo={cyl(0.03, 0.03, 0.1, 14)} m={B.bottleRose} p={[0, 0.05, 0]} castShadow={false} />
        <Part geo={cyl(0.008, 0.008, 0.045, 8)} m={B.bottleCap} p={[0, 0.12, 0]} castShadow={false} />
        <Part geo={rbox(0.045, 0.014, 0.012, 0.005)} m={B.bottleCap} p={[0.015, 0.145, 0]} castShadow={false} />
      </group>
      {/* le miroir ovale : un verre et un cadre de laiton, accroché au mur */}
      <group position={[0.04, 2.1, 0]}>
        <Part geo={cyl(0.36, 0.36, 0.014, 40)} m={B.mirror} rotation-z={Math.PI / 2} scale={[1.4, 1, 1]} castShadow={false} />
        <Part m={B.brass} p={[0.012, 0, 0]} rotation-y={Math.PI / 2} scale={[1, 1.4, 1]} castShadow={false}>
          <torusGeometry args={[0.36, 0.022, 8, 44]} />
        </Part>
      </group>
    </group>
  )
}

// Le panier à linge : un fût d'osier tourné qui s'évase, le couvercle de bois bombé, un pli de serviette qui sort en dépassant le bord
const HAMPER = turn([[0.001, 0], [0.205, 0], [0.232, 0.012], [0.245, 0.15], [0.262, 0.35], [0.275, 0.55], [0.278, 0.612]], 28)
const BAND = (y: number, r: number) => turn([[r - 0.004, y - 0.02], [r + 0.01, y - 0.016], [r + 0.012, y], [r + 0.01, y + 0.016], [r - 0.004, y + 0.02]], 28)
const BANDS = [[0.2, 0.243], [0.4, 0.266], [0.6, 0.277]].map(([y, r]) => BAND(y, r))
const LID = turn([[0.001, 0.0], [0.285, 0.0], [0.298, 0.012], [0.296, 0.03], [0.24, 0.05], [0.14, 0.066], [0.001, 0.072]], 28)
const HAMPER_TOWEL = blob(
  [
    cone([0.17, -0.03, 0.02], [0.272, 0.0, 0.03], 0.034, 0.03, { color: 0xf2b99a }),
    cone([0.272, 0.0, 0.03], [0.302, -0.13, 0.035], 0.03, 0.03, { color: 0xf2b99a, k: 0.03 }),
    ell([0.305, -0.16, 0.035], [0.028, 0.06, 0.1], { color: 0xf2b99a, k: 0.03 }),
  ],
  { h: 0.02, k: 0.03, paint: (p, c) => { if (p.y < -0.17) c.lerp(new Color(0xfdf1e2), 0.8); return c } },
)
/** Le panier à linge en osier, à couvercle un peu de travers, un coin de serviette qui dépasse. */
export function Hamper({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={HAMPER} m={B.wickerBig} />
      {BANDS.map((g, i) => <Part key={i} geo={g} m={B.woodDark} castShadow={false} />)}
      <Part geo={cyl(0.235, 0.235, 0.012, 22)} m={B.woodDark} p={[0, 0.006, 0]} castShadow={false} />
      {/* les deux poignées de corde, de chaque côté */}
      {[-1, 1].map((sg) => (
        <Part key={sg} m={B.cloth} p={[0, 0.5, sg * 0.275]} rotation-y={sg > 0 ? 0 : Math.PI} castShadow={false}>
          <torusGeometry args={[0.04, 0.009, 6, 14]} />
        </Part>
      ))}
      <group position={[-0.02, 0.612, -0.01]} rotation={[-0.06, 0, 0.1]}>
        <Part geo={LID} m={B.wood} castShadow={false} />
        <Part geo={SPH} m={B.woodDark} scale={[0.04, 0.03, 0.04]} p={[0, 0.082, 0]} castShadow={false} />
      </group>
      <Part geo={HAMPER_TOWEL} m={B.soft} p={[0, 0.612, 0]} castShadow={false} />
    </group>
  )
}

/**
 * L'étagère d'angle en chêne clair contre le mur du fond, à droite de la fenêtre : serviettes roulées, une pile pliée avec son savon,
 * un bocal de cotons et un pot de bougie, un pothos qui retombe du haut. `position` : le pied, au centre.
 */
export function ShelfUnit({ position }: { position: V3 }) {
  const w = 0.74, d = 0.3, ys = [0.22, 0.62, 1.02, 1.42]
  return (
    <group position={position}>
      {[-w / 2, w / 2].map((x) => <Part key={x} geo={rbox(0.035, 1.46, d, 0.012)} m={B.woodLight} p={[x, 0.73, 0]} />)}
      {ys.map((y) => <Part key={y} geo={rbox(w, 0.032, d, 0.012)} m={B.wood} p={[0, y, 0]} castShadow={false} />)}
      <Part geo={rbox(w, 0.03, 0.025, 0.01)} m={B.woodDark} p={[0, 0.06, d / 2 - 0.02]} castShadow={false} />
      {/* du bas : un panier de serviettes roulées */}
      <RolledTowel p={[-0.2, 0.298, 0]} m={B.towelRose} />
      <RolledTowel p={[0.0, 0.298, 0]} m={B.towelCream} />
      <RolledTowel p={[0.2, 0.298, 0]} m={B.towelSage} />
      {/* une pile pliée, et un savon sur sa soucoupe */}
      <Part geo={foldedTowel('sage', 0.32, 0.22, 0.066)} m={B.soft} p={[-0.17, 0.638, 0]} castShadow={false} />
      <Part geo={foldedTowel('cream', 0.31, 0.21, 0.066)} m={B.soft} p={[-0.17, 0.703, 0.005]} rotation-y={0.05} castShadow={false} />
      <Part geo={foldedTowel('rose', 0.3, 0.2, 0.06)} m={B.soft} p={[-0.17, 0.768, 0]} rotation-y={-0.04} castShadow={false} />
      <Part geo={cyl(0.07, 0.06, 0.014, 16)} m={B.ceramic} p={[0.2, 0.645, 0.0]} castShadow={false} />
      <Part geo={rbox(0.09, 0.03, 0.055, 0.014)} m={B.soap} p={[0.2, 0.672, 0.0]} castShadow={false} />
      {/* un bocal de cotons, une bougie dans son verre */}
      <Part geo={cyl(0.06, 0.06, 0.15, 16)} m={B.jar} p={[-0.2, 1.1, 0.0]} castShadow={false} />
      {[0, 1, 2, 3, 4, 5].map((i) => <Part key={i} geo={SPH} m={B.towelCream} scale={0.026} p={[Math.cos(i * 1.7) * 0.03, 1.058 + i * 0.016, Math.sin(i * 1.7) * 0.03]} castShadow={false} />)}
      <Part geo={cyl(0.063, 0.063, 0.012, 16)} m={B.woodDark} p={[-0.2, 1.185, 0.0]} castShadow={false} />
      <Candle position={[0.18, 1.036, 0.0]} height={0.09} radius={0.035} holder="jar" />
      {/* le haut : un pothos, qui retombe devant l'étagère */}
      <group position={[0, ys[3] + 0.016, 0]}>
        <Part geo={cyl(0.1, 0.075, 0.12, 18)} m={B.ceramicRose} p={[0, 0.06, 0]} />
        <Part geo={cyl(0.092, 0.092, 0.012, 16)} m={B.soil} p={[0, 0.118, 0]} castShadow={false} />
        <Vines p={[0, 0.12, 0]} strands={[[0.09, 0.13, 0.62], [-0.07, 0.14, 0.46], [0.14, 0.1, 0.78], [-0.13, 0.1, 0.36], [0.02, 0.15, 0.55]]} m={B.leaf} m2={B.leafLight} size={0.075} crown={9} seed={4} />
      </group>
    </group>
  )
}

// Le tapis de bain : un matelas d'éponge d'une seule peau, ses côtes roses et crème en relief, son liseré ; des franges à chaque bout
const MAT = blob(
  [
    box([0, 0.012, 0], [0.56, 0.012, 0.29], 0.012, { color: 0xf4ead8 }),
    ...Array.from({ length: 7 }, (_, i) => cone([-0.51, 0.022, -0.21 + i * 0.07], [0.51, 0.022, -0.21 + i * 0.07], 0.024, 0.024, { color: i % 2 ? 0xf4ead8 : 0xeeb0bd, k: 0.03 })),
  ],
  { h: 0.02, k: 0.03, pad: 0.03 },
)
// un chausson d'une seule peau (repère : la pointe vers +x) : semelle rose foncé, dessus bombé, talon, ouverture bordée de fourrure, pompon
const SLIPPER = blob(
  [
    ell([0, 0.026, 0], [0.17, 0.026, 0.07], { color: 0xe496a6, k: 0.02 }),
    ell([0.05, 0.06, 0], [0.12, 0.058, 0.072], { color: 0xf2bcc6, k: 0.04 }),
    ell([-0.1, 0.052, 0], [0.075, 0.048, 0.068], { color: 0xf2bcc6, k: 0.04 }),
    ell([-0.045, 0.1, 0], [0.085, 0.05, 0.05], { op: 'sub', k: 0.025 }),
    ell([0.085, 0.118, 0], [0.042, 0.038, 0.042], { color: 0xfffaf4, k: 0.015 }),
  ],
  {
    h: 0.015,
    k: 0.03,
    paint: (p, c) => {
      const e = Math.hypot((p.x + 0.045) / 0.105, p.z / 0.07)
      if (p.y > 0.08 && e < 1.02 && e > 0.6) c.lerp(new Color(0xfffaf4), 0.85)
      return c
    },
  },
)
/** Le tapis de bain devant la baignoire (des côtes roses et crème en relief, des franges) et une paire de chaussons moelleux. */
export function BathMat({ position, ry = 0.05 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={MAT} m={B.soft} castShadow={false} />
      {[-0.54, 0.54].flatMap((x) => Array.from({ length: 7 }, (_, i) => (
        <Part key={`${x}${i}`} geo={cyl(0.004, 0.004, 0.05, 5)} m={B.towelCream} p={[x * 1.075, 0.012, -0.24 + i * 0.08]} rotation-z={Math.PI / 2} castShadow={false} />
      )))}
      {/* les chaussons, sur le tapis */}
      {[-0.16, 0.16].map((z) => (
        <Part key={z} geo={SLIPPER} m={B.soft} p={[0.15, 0.036, z]} rotation-y={-0.3 + z} castShadow={false} />
      ))}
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

const BASKET = turn([[0.001, 0], [0.2, 0], [0.222, 0.012], [0.238, 0.12], [0.262, 0.3], [0.272, 0.342]], 26)
const RIM = turn([[0.255, 0.318], [0.283, 0.322], [0.289, 0.342], [0.283, 0.364], [0.262, 0.366]], 26)
/** Un panier d'osier de serviettes roulées, au sol (fût évasé tourné, jonc de bois au bord, deux anses de corde). */
export function TowelBasket({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={BASKET} m={B.wickerSmall} />
      <Part geo={RIM} m={B.woodDark} castShadow={false} />
      <RolledTowel p={[-0.1, 0.4, 0.0]} r={0.065} len={0.3} m={B.towelPeach} rotY={0.4} />
      <RolledTowel p={[0.1, 0.4, 0.0]} r={0.065} len={0.3} m={B.towelRose} rotY={-0.5} />
      <RolledTowel p={[0.0, 0.51, 0.0]} r={0.06} len={0.28} m={B.towelCream} rotY={0.1} />
      {/* les deux anses de corde */}
      {[-1, 1].map((sg) => (
        <Part key={sg} m={B.cloth} p={[sg * 0.268, 0.27, 0]} rotation-y={sg * Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.04, 0.009, 6, 14]} />
        </Part>
      ))}
    </group>
  )
}

const STOOL_SEAT = turn([[0.001, 0.43], [0.21, 0.43], [0.24, 0.44], [0.255, 0.458], [0.25, 0.48], [0.22, 0.486], [0.001, 0.482]], 30)
const STOOL_WEAVE = turn([[0.19, 0.36], [0.236, 0.375], [0.246, 0.4], [0.24, 0.426], [0.19, 0.432]], 30)
// un pied tourné : fin au milieu, renflé en haut et au pied
const STOOL_LEG = turn([[0.001, 0], [0.017, 0], [0.022, 0.025], [0.017, 0.11], [0.015, 0.22], [0.02, 0.33], [0.03, 0.4], [0.034, 0.435], [0.001, 0.44]], 12)
/** Un tabouret rond de rotin, posé sur trois pieds tournés ; dessus, une serviette pliée. `top` : la hauteur du dessus de la serviette. */
export const STOOL_TOP = 0.52
export function Stool({ position, s = 1 }: { position: V3; s?: number }) {
  return (
    <group position={position} scale={s}>
      <Part geo={STOOL_SEAT} m={B.woodLight} />
      <Part geo={STOOL_WEAVE} m={B.wickerSmall} castShadow={false} />
      {[0, 1, 2].map((i) => {
        const a = (i / 3) * TAU + 0.5
        return (
          <group key={i} position={[Math.cos(a) * 0.19, 0, Math.sin(a) * 0.19]} rotation={[-Math.sin(a) * 0.09, 0, Math.cos(a) * 0.09]}>
            <Part geo={STOOL_LEG} m={B.wood} castShadow={false} />
          </group>
        )
      })}
      <Part m={B.wood} p={[0, 0.2, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.172, 0.012, 6, 28]} />
      </Part>
      {/* le pli de serviette où repose l'instrument : une éponge épaisse, pliée en trois */}
      <Part geo={foldedTowel('rose', 0.44, 0.3, 0.034)} m={B.soft} p={[0, 0.484, 0]} rotation-y={0.2} castShadow={false} />
    </group>
  )
}
