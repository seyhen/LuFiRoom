import type { Material } from 'three'
import { Part, cyl, rbox, type V3 } from '../parts'
import { K } from './materials'
import { turn } from '../igloo/turned'

const GLASS = [K.bottleGreen, K.bottleBrown]
const CAPS = [K.red, K.yellow, K.brass]
const XS = [-0.26, -0.087, 0.087, 0.26], ZS = [-0.15, 0, 0.15]

// la bouteille de 33 cl d'un seul tour : fond creux, panse, épaule qui se resserre, long col, bague de la capsule
const BOTTLE = turn([[0, 0.006], [0.024, 0], [0.032, 0.007], [0.0345, 0.02], [0.0345, 0.128], [0.0325, 0.152], [0.026, 0.175], [0.018, 0.2], [0.0138, 0.222], [0.0136, 0.25], [0.0168, 0.255], [0.0168, 0.263], [0, 0.263]], 14)
/** Une bouteille de bière de 33 cl : corps tourné, étiquette, capsule. Haute de 0,29 pour tenir sous la caisse du dessus. */
function Bottle({ position, glass, cap, tilt = 0, rotation }: { position: V3; glass: Material; cap: Material; tilt?: number; rotation?: V3 }) {
  return (
    <group position={position} rotation-z={tilt} rotation={rotation}>
      <Part geo={BOTTLE} m={glass} castShadow={false} />
      <Part geo={cyl(0.0355, 0.0355, 0.05, 12)} m={K.cream} p={[0, 0.07, 0]} castShadow={false} />
      <Part geo={cyl(0.0185, 0.0165, 0.016, 12)} m={cap} p={[0, 0.268, 0]} castShadow={false} />
    </group>
  )
}

/**
 * Une caisse de bière en plastique : fond ajouré sur pieds, quatre montants, deux lattes par côté avec du jour entre elles, poignées
 * moulées aux extrémités, casiers de séparation, et jusqu'à douze bouteilles (vert ou brun) qui dépassent de leur capsule.
 * `empty` retire des bouteilles (un trou dans le plan 4 × 3 : une caisse qu'on a déjà entamée).
 */
export function BeerCrate({ position, rotation = 0, color, empty = [] }: { position: V3; rotation?: number; color: Material; empty?: number[] }) {
  return (
    <group position={position} rotation-y={rotation}>
      <Part geo={rbox(0.66, 0.02, 0.46, 0.008)} m={color} p={[0, 0.02, 0]} />
      {[-0.28, 0.28].flatMap((x) => [-0.18, 0.18].map((z) => <Part key={`${x}${z}`} geo={rbox(0.06, 0.02, 0.06, 0.008)} m={color} p={[x, 0.01, z]} castShadow={false} />))}
      {/* les quatre montants et les lattes : deux par côté, un jour de 3 cm entre elles */}
      {[-0.325, 0.325].flatMap((x) => [-0.225, 0.225].map((z) => <Part key={`p${x}${z}`} geo={rbox(0.05, 0.3, 0.05, 0.012)} m={color} p={[x, 0.15, z]} />))}
      {[0.08, 0.2].flatMap((y) => [-0.225, 0.225].map((z) => <Part key={`l${y}${z}`} geo={rbox(0.62, 0.07, 0.02, 0.008)} m={color} p={[0, y, z]} />))}
      {[0.08, 0.2].flatMap((y) => [-0.325, 0.325].map((x) => <Part key={`e${y}${x}`} geo={rbox(0.02, 0.07, 0.4, 0.008)} m={color} p={[x, y, 0]} />))}
      {[-0.337, 0.337].map((x) => (
        <Part key={x} geo={rbox(0.016, 0.05, 0.16, 0.01)} m={K.iron} p={[x, 0.255, 0]} castShadow={false} />
      ))}
      {/* les casiers : trois cloisons dans la longueur, deux dans la largeur */}
      {[-0.175, 0, 0.175].map((x) => (
        <Part key={x} geo={rbox(0.012, 0.18, 0.42, 0.004)} m={color} p={[x, 0.11, 0]} castShadow={false} />
      ))}
      {[-0.075, 0.075].map((z) => (
        <Part key={z} geo={rbox(0.62, 0.18, 0.012, 0.004)} m={color} p={[0, 0.11, z]} castShadow={false} />
      ))}
      {XS.flatMap((x, i) =>
        ZS.map((z, j) => {
          const n = i * 3 + j
          return empty.includes(n) ? null : <Bottle key={n} position={[x, 0.03, z]} glass={GLASS[(i + j) % 2 === 0 ? 0 : 1]} cap={CAPS[(i * 2 + j) % 3]} />
        }),
      )}
    </group>
  )
}

/**
 * Deux caisses empilées contre le mur, la haute entamée, une bouteille debout à côté et une autre couchée sur le pavé, dans la
 * flaque de lumière du néon, avec leur capsule tombée.
 */
export function Crates() {
  return (
    <group position={[2.4, 0, -2.55]} rotation-y={0.18}>
      <BeerCrate position={[0, 0, 0]} color={K.red} />
      <BeerCrate position={[0.02, 0.3, 0.01]} rotation={0.08} color={K.yellow} empty={[1, 4, 7, 10]} />
      <Bottle position={[-0.52, 0, 0.22]} glass={K.bottleBrown} cap={K.red} />
      <Bottle position={[-0.66, 0.0345, 0.08]} rotation={[0, 0.9, -Math.PI / 2]} glass={K.bottleGreen} cap={K.yellow} />
      <Part geo={cyl(0.018, 0.018, 0.008, 10)} m={K.brass} p={[-0.4, 0.004, 0.32]} castShadow={false} />
      <KraftBox position={[-0.9, 0, -0.1]} ry={0.4} />
    </group>
  )
}

// le radis blanc (daïkon) : épaule ronde, flanc qui s'effile jusqu'à la radicelle
const DAIKON = turn([[0, 0], [0.01, 0.012], [0.026, 0.06], [0.036, 0.13], [0.034, 0.2], [0.022, 0.26], [0.01, 0.3], [0.004, 0.34], [0, 0.35]], 12)

/**
 * Le carton de radis du primeur, ouvert : quatre parois et un fond de carton, deux rabats ouverts vers l'extérieur, trois daïkon debout dedans, leurs fanes qui dépassent. Le pied du carton est au sol.
 */
function KraftBox({ position, ry }: { position: V3; ry: number }) {
  const W = 0.52, H = 0.2, D = 0.4, t = 0.012
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rbox(W, 0.012, D, 0.004)} m={K.kraft} p={[0, 0.006, 0]} />
      {[-1, 1].map((s) => <Part key={`f${s}`} geo={rbox(W, H, t, 0.004)} m={K.kraft} p={[0, H / 2, s * (D / 2 - t / 2)]} />)}
      {[-1, 1].map((s) => <Part key={`s${s}`} geo={rbox(t, H, D - 2 * t, 0.004)} m={K.kraft} p={[s * (W / 2 - t / 2), H / 2, 0]} />)}
      {/* le bandeau noir imprimé sur la paroi de devant */}
      <Part geo={rbox(W + 0.002, 0.04, t + 0.002, 0.003)} m={K.iron} p={[0, 0.06, D / 2 - t / 2]} castShadow={false} />
      {/* les rabats longs, relevés à l'extérieur, les rabats courts écartés */}
      {[-1, 1].map((s) => (
        <group key={s} position={[0, H, s * (D / 2)]} rotation-x={-s * 0.95}>
          <Part geo={rbox(W - 0.01, 0.006, D / 2 - 0.01, 0.002)} m={K.kraft} p={[0, 0, s * (D / 4)]} castShadow={false} />
        </group>
      ))}
      {[-1, 1].map((s) => (
        <group key={`e${s}`} position={[s * (W / 2), H, 0]} rotation-z={s * 0.5}>
          <Part geo={rbox(0.12, 0.006, D - 0.1, 0.002)} m={K.kraft} p={[s * 0.06, 0, 0]} castShadow={false} />
        </group>
      ))}
      {/* les radis : debout dans le carton, penchés, la racine en haut */}
      {[[-0.14, -0.08, 0.2, 0.1], [0.02, 0.06, -0.15, 0.14], [0.16, -0.06, 0.12, -0.2]].map(([x, z, rz, rx], i) => (
        <group key={i} position={[x, 0.03, z]} rotation={[rx, i, rz]}>
          <Part geo={DAIKON} m={K.leekWhite} p={[0, 0.0, 0]} castShadow={false} />
          {[-1, 0, 1].map((k) => (
            <Part key={k} geo={cyl(0.01, 0.014, 0.18, 6)} m={K.scallion} p={[k * 0.018, 0.35, k * 0.01]} rotation={[k * 0.35, 0, -k * 0.3]} castShadow={false} />
          ))}
        </group>
      ))}
    </group>
  )
}
