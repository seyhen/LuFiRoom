import { TAU } from '../../math'
import { Part, SPH, cyl, type V3 } from '../parts'
import { Fern } from '../nature/Fern'
import { Leaf } from '../nature/Leaf'
import { Rosette } from '../nature/Rosette'
import { Vines } from '../nature/Vines'
import { potGeo, turn } from './soft'
import { G } from './materials'

/**
 * Un pot de terre cuite tourné (`potGeo`) : pied, ventre qui s'évase, gros bourrelet du bord, la terre en petit monticule dedans,
 * et pour un grand pot sa soucoupe. `p` est le sol.
 */
export function Pot({ p, r = 0.16, h = 0.22 }: { p: V3; r?: number; h?: number; soil?: boolean }) {
  return (
    <group position={p}>
      <Part geo={potGeo(r, h, r > 0.15 ? 28 : 16)} m={G.terracotta} />
      {/* la terre, bombée jusqu'au ras du bord : les tiges y plantent leur pied */}
      <Part geo={SPH} m={G.soil} scale={[r * 0.94, h * 0.13, r * 0.94]} p={[0, h * 0.89, 0]} castShadow={false} />
      {r >= 0.15 && <Part geo={SAUCER} m={G.terracotta} scale={r / 0.3} p={[0, 0, 0]} castShadow={false} />}
    </group>
  )
}
// la soucoupe d'un grand pot (pour r = 0,3) : un plat bas à bord roulé
const SAUCER = turn([[0.001, 0], [0.26, 0], [0.31, 0.012], [0.355, 0.03], [0.365, 0.04], [0.352, 0.044], [0.34, 0.034], [0.3, 0.018], [0.001, 0.016]], 32)

/** Un palmier kentia : un faisceau de stipes fins qui montent d'un grand pot, et de longues palmes pennées qui retombent en arc. */
export function Palm({ position, s = 1 }: { position: V3; s?: number }) {
  return (
    <group position={position} scale={s}>
      <Pot p={[0, 0, 0]} r={0.3} h={0.42} />
      {Array.from({ length: 9 }, (_, i) => {
        const a = (i / 9) * TAU + 0.2, lean = 0.1 + (i % 3) * 0.1, h = 1.2 + (i % 4) * 0.28
        return (
          <group key={i} rotation-y={a}>
            <Part geo={cyl(0.012, 0.018, h, 5)} m={G.leafDark} p={[Math.sin(lean) * h * 0.5, 0.42 + h * 0.5, 0]} rotation-z={-lean} castShadow={false} />
            <group position={[Math.sin(lean) * h, 0.42 + h * Math.cos(lean), 0]}>
              <Leaf kind="pinnate" r={[-0.55, 0, 0]} w={0.22} l={1.0 + (i % 3) * 0.15} m={i % 2 ? G.palm : G.leaf} p={[0, 0, 0]} />
            </group>
          </group>
        )
      })}
    </group>
  )
}

/** Un monstera : une touffe de grandes feuilles fendues sur de longues tiges. */
export function Monstera({ position, s = 1 }: { position: V3; s?: number }) {
  return (
    <group position={position} scale={s}>
      <Pot p={[0, 0, 0]} r={0.22} h={0.3} />
      {Array.from({ length: 7 }, (_, i) => {
        const a = (i / 7) * TAU, lean = 0.3 + (i % 3) * 0.12, h = 0.5 + (i % 4) * 0.12
        return (
          <group key={i} rotation-y={a}>
            <Part geo={cyl(0.01, 0.014, h, 5)} m={G.leafDark} p={[Math.sin(lean) * h * 0.5, 0.3 + h * 0.5, 0]} rotation-z={-lean} castShadow={false} />
            <group position={[Math.sin(lean) * h, 0.3 + h * Math.cos(lean), 0]} rotation-y={0.4 + i * 0.3}>
              <Leaf kind="split" r={[-0.4, 0, 0]} w={0.2} l={0.4} m={G.monstera} />
            </group>
          </group>
        )
      })}
    </group>
  )
}

// les feuilles du citronnier : une spirale dorée sur une demi-sphère aplatie, chacune tournée vers l'extérieur et un peu relevée
const CROWN = Array.from({ length: 84 }, (_, i) => {
  const t = (i + 0.5) / 84, ph = i * 2.39996, ct = 1 - 1.55 * t, st = Math.sqrt(1 - ct * ct), r = 0.34 + 0.2 * ((i * 7) % 5) / 4
  const x = r * st * Math.cos(ph), y = 1.18 + r * ct * 0.85 - 0.05, z = r * st * Math.sin(ph)
  return { p: [x, y, z] as V3, ry: Math.atan2(x, z) + (((i * 5) % 7) - 3) * 0.08, tilt: Math.asin(Math.max(-1, Math.min(1, ct * 0.85))) * 0.8 - 0.15 + ((i * 3) % 4) * 0.06, w: 0.052, l: 0.15 + (i % 3) * 0.02, dark: i % 3 === 0 }
})
const COPPER = turn([[0.001, 0], [0.21, 0], [0.245, 0.02], [0.285, 0.12], [0.3, 0.24], [0.285, 0.36], [0.292, 0.41], [0.31, 0.43], [0.305, 0.445], [0.285, 0.44], [0.27, 0.4], [0.268, 0.34]], 36)
/** Un citronnier en pot : un tronc grêle, un houppier rond, des citrons jaunes, un grand pot de cuivre. */
export function LemonTree({ position }: { position: V3 }) {
  return (
    <group position={position}>
      {/* le grand pot de cuivre martelé : pied, ventre, col, lèvre roulée, deux filets ; la terre en monticule */}
      <Part geo={COPPER} m={G.horn} />
      {[0.1, 0.28].map((y) => (
        <Part key={y} m={G.ironDark} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[y < 0.2 ? 0.265 : 0.292, 0.008, 6, 36]} />
        </Part>
      ))}
      <Part geo={SPH} m={G.soil} scale={[0.27, 0.05, 0.27]} p={[0, 0.37, 0]} castShadow={false} />
      <Part geo={cyl(0.03, 0.045, 1.0, 8)} m={G.lacquer} p={[0, 0.8, 0]} />
      <Part geo={cyl(0.015, 0.02, 0.4, 6)} m={G.lacquer} p={[0.12, 1.2, 0]} rotation-z={-0.8} castShadow={false} />
      <Part geo={cyl(0.015, 0.02, 0.4, 6)} m={G.lacquer} p={[-0.12, 1.15, 0.05]} rotation-z={0.8} castShadow={false} />
      {/* le houppier : de vraies feuilles ovales qui rayonnent en couronne autour des branches, plus serrées au cœur */}
      {CROWN.map(({ p, ry, tilt, w, l, dark }, i) => (
        <group key={i} position={p} rotation-y={ry}>
          <Leaf kind="ovate" r={[-tilt, 0, 0]} w={w} l={l} m={dark ? G.leafDark : G.leaf} />
        </group>
      ))}
      {[[0.3, 1.15, 0.38], [-0.28, 1.35, 0.3], [0.1, 1.6, 0.4], [-0.4, 1.1, -0.1], [0.4, 1.4, -0.25]].map(([x, y, z], i) => (
        <Part key={i} geo={SPH} m={G.lemon} scale={[0.07, 0.085, 0.07]} p={[x, y, z]} castShadow={false} />
      ))}
    </group>
  )
}

/** Une fougère de Boston dans un pot, sur son socle de bois : un pied de fougère qui retombe de tous côtés. */
export function FernStand({ position, h = 0.7 }: { position: V3; h?: number }) {
  return (
    <group position={position}>
      {/* le piédestal tourné : socle évasé, boule, fût qui s'affine, collerette, plateau creusé */}
      <Part geo={pedestal(h)} m={G.woodDark} />
      <Pot p={[0, h + 0.013, 0]} r={0.15} h={0.2} />
      <Fern p={[0, h + 0.213, 0]} size={0.55} n={9} m={G.fernM} m2={G.leafLight} />
    </group>
  )
}
const pedestals = new Map<number, ReturnType<typeof turn>>()
function pedestal(h: number) {
  let g = pedestals.get(h)
  if (!g) {
    g = turn([[0.001, 0], [0.15, 0], [0.16, 0.015], [0.13, 0.04], [0.06, 0.07], [0.075, 0.1], [0.085, 0.13], [0.06, 0.16], [0.032, 0.2], [0.03, h * 0.5], [0.04, h * 0.7], [0.07, h * 0.8], [0.04, h * 0.86], [0.04, h * 0.9], [0.09, h * 0.93], [0.2, h * 0.975], [0.215, h], [0.205, h + 0.015], [0.19, h + 0.018], [0.001, h + 0.012]], 28)
    pedestals.set(h, g)
  }
  return g
}

/** Une orchidée en pot : deux feuilles larges, une hampe arquée et ses fleurs. */
export function Orchid({ position, pink = true }: { position: V3; pink?: boolean }) {
  const f = pink ? G.orchid : G.orchid2
  return (
    <group position={position}>
      <Pot p={[0, 0, 0]} r={0.07} h={0.1} soil={false} />
      <Leaf kind="ovate" r={[-0.6, 0.3, 0]} w={0.04} l={0.14} m={G.leaf} p={[0, 0.1, 0]} />
      <Leaf kind="ovate" r={[-0.6, 2.9, 0]} w={0.04} l={0.14} m={G.leaf} p={[0, 0.1, 0]} />
      <Part geo={cyl(0.004, 0.004, 0.3, 5)} m={G.leafDark} p={[0.02, 0.25, 0]} rotation-z={-0.2} castShadow={false} />
      {[0.18, 0.25, 0.32].map((y, i) => <Part key={i} geo={SPH} m={f} scale={[0.028, 0.02, 0.012]} p={[0.04 + i * 0.012, y, 0.012]} rotation-z={i} castShadow={false} />)}
    </group>
  )
}

const BASKET = turn([[0.001, -0.15], [0.05, -0.15], [0.1, -0.13], [0.15, -0.075], [0.178, -0.012], [0.19, 0.0], [0.186, 0.012], [0.172, 0.006], [0.15, -0.012]], 28)
/** Une suspension : un panier de fer en forme de coupe, accroché à trois chaînes, plein de plantes retombantes. */
export function HangingBasket({ position, drop = 0.6, seed = 1, kind = 'vines' }: { position: V3; drop?: number; seed?: number; kind?: 'vines' | 'fern' }) {
  return (
    <group position={position}>
      {[0, 1, 2].map((i) => (
        <group key={i} rotation-y={(i / 3) * TAU}>
          <Part geo={cyl(0.004, 0.004, drop, 4)} m={G.brass} p={[0.05, -drop / 2, 0]} rotation-z={0.12} castShadow={false} />
        </group>
      ))}
      <Part geo={SPH} m={G.brass} scale={0.025} castShadow={false} />
      <group position={[0, -drop, 0]}>
        <Part geo={BASKET} m={G.ironDark} />
        <Part geo={cyl(0.15, 0.15, 0.012, 18)} m={G.soil} p={[0, -0.003, 0]} castShadow={false} />
        {kind === 'vines'
          ? <Vines p={[0, 0, 0]} strands={[[0.1, 0.05, 0.6], [-0.1, 0.08, 0.45], [0.02, -0.11, 0.7], [-0.06, -0.09, 0.35]]} m={G.leaf} m2={G.leafLight} size={0.07} seed={seed} />
          : <Fern p={[0, 0.02, 0]} size={0.45} n={8} m={G.fernM} m2={G.leafLight} />}
      </group>
    </group>
  )
}

/** Une touffe de succulentes dans un petit pot : trois rosettes de tailles différentes. */
export function Succulents({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Pot p={[0, 0, 0]} r={0.09} h={0.1} />
      <Rosette p={[0, 0.11, 0]} size={0.07} n={10} m={G.succulent} />
      <Pot p={[0.22, 0, 0.05]} r={0.07} h={0.08} />
      <Rosette p={[0.22, 0.09, 0.05]} size={0.05} n={9} m={G.succulent} m2={G.leafLight} />
    </group>
  )
}
