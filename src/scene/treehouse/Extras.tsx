import { useMemo } from 'react'
import { ExtrudeGeometry, Shape } from 'three'
import { rb } from './box'
import { SPH_MID as SPH } from '../igloo/spheres'
import { Part, cyl, noRay, orient, type V3 } from '../parts'
import { Leaf } from '../nature/Leaf'
import { Vines } from '../nature/Vines'
import { turn } from '../igloo/turned'
import { Vessel, innerR } from '../igloo/Vessel'
import { T } from './materials'
import { DECK, roofY } from './layout'

// Troisième passe sur l'intérieur de la cabane perchée : ce qui manquait au plancher nu (la souche qui sert de table, le bac d'aromates et
// l'arrosoir au bord du devant, la lanterne-tempête, le paillasson de l'échelle), les fanions de laine sur la main courante de corde,
// la suspension de lierre sous la panne du fond. Tout est dans le `<Static>` de la scène et reprend les matières de `T` : aucun tracé de plus.

/** Un fanion : un triangle de tissu, un peu épais pour prendre l'ombre. */
const PENNANT = (() => {
  const s = new Shape()
  s.moveTo(-0.075, 0).lineTo(0.075, 0).lineTo(0.012, -0.19).lineTo(-0.012, -0.19).closePath()
  return new ExtrudeGeometry(s, { depth: 0.01, bevelEnabled: false })
})()
const PENNANT_MATS = [T.cushion, T.cushion3, T.cushion2, T.linen, T.blanket]

/** Les fanions de la main courante de corde du devant : accrochés à la corde du haut, qui pend avec sa flèche (celle de `sagRope`). */
export function Bunting() {
  const flags = useMemo(() => {
    const out: { p: V3; ry: number; k: number }[] = []
    const run = (a: V3, b: V3, n: number, ry: number, skip: number[] = []) => {
      for (let i = 0; i < n; i++) {
        const u = (i + 0.5) / n
        if (skip.some((s) => Math.abs(a[0] + (b[0] - a[0]) * u - s) < 0.2)) continue
        out.push({ p: [a[0] + (b[0] - a[0]) * u, 0.86 - 0.09 * 4 * u * (1 - u) - 0.012, a[2] + (b[2] - a[2]) * u], ry, k: out.length })
      }
    }
    run([-3.0, 0, 2.9], [-0.05, 0, 2.9], 11, 0, [-0.05])
    run([-0.05, 0, 2.9], [2.9, 0, 2.9], 11, 0, [-0.05, 2.9])
    return out
  }, [])
  return (
    <>
      {flags.map((f) => (
        <Part key={f.k} geo={PENNANT} m={PENNANT_MATS[(f.k * 3) % 5]} p={[f.p[0], f.p[1], f.p[2] - 0.045]} rotation-y={f.ry} rotation-z={Math.sin(f.k * 2.1) * 0.05} castShadow={false} />
      ))}
    </>
  )
}

// la souche : une pièce tournée, élargie en pied, ses racines qui mordent le plancher
const STUMP = turn([[0, 0], [0.245, 0], [0.265, 0.025], [0.22, 0.1], [0.205, 0.24], [0.21, 0.32], [0.198, 0.345], [0, 0.345]], 24)

function Book({ w, d, h, m, ry = 0, p }: { w: number; d: number; h: number; m: typeof T.cover; ry?: number; p: V3 }) {
  return (
    <group position={p} rotation-y={ry}>
      <Part geo={rb(w - 0.012, h - 0.012, d - 0.01, 0.004)} m={T.paper} p={[0.006, h / 2, 0]} castShadow={false} />
      <Part geo={rb(w, 0.008, d, 0.003)} m={m} p={[0, 0.004, 0]} castShadow={false} />
      <Part geo={rb(w, 0.008, d, 0.003)} m={m} p={[0, h - 0.004, 0]} castShadow={false} />
      <Part geo={rb(0.012, h, d, 0.004)} m={m} p={[-w / 2 + 0.006, h / 2, 0]} castShadow={false} />
    </group>
  )
}

const DAISIES: [number, number, number, number][] = [[0.0, 0.13, 0.0, 0.0], [0.045, 0.1, 0.02, 0.3], [-0.04, 0.11, 0.025, -0.3], [0.02, 0.09, -0.045, 0.25], [-0.03, 0.095, -0.03, -0.25]]

/**
 * Une souche de chêne qui fait table près du hamac : l'écorce, le dessus scié avec ses cernes, la mousse au bord, les racines. Dessus,
 * un mug de grès jaune, deux livres empilés et un bocal de marguerites.
 */
export function StumpTable({ position }: { position: V3 }) {
  const top = 0.352
  return (
    <group position={position}>
      <Part geo={STUMP} m={T.bark} />
      {[0.4, 2.3, 4.2].map((a, i) => (
        <Part key={a} geo={SPH} m={T.bark} scale={[0.1, 0.035, 0.05]} p={[Math.cos(a) * 0.245, 0.02, Math.sin(a) * 0.245]} rotation-y={-a + (i - 1) * 0.1} castShadow={false} />
      ))}
      <Part geo={cyl(0.19, 0.19, 0.012, 24)} m={T.cut} p={[0, top - 0.002, 0]} castShadow={false} />
      {[0.05, 0.095, 0.14, 0.175].map((r, i) => (
        <Part key={r} m={i % 2 ? T.plank : T.plankDark} p={[0, top + 0.006, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[r, 0.0028, 4, 40]} />
        </Part>
      ))}
      <Part geo={SPH} m={T.moss} scale={[0.07, 0.012, 0.05]} p={[-0.12, top + 0.004, 0.09]} castShadow={false} />
      {/* le mug de grès, sa boisson (sous le bord), l'anse */}
      <group position={[0.05, top + 0.004, 0.07]} rotation-y={-0.6}>
        <Vessel p={[0, 0, 0]} rt={0.044} rb={0.038} h={0.09} m={T.cushion3} inner={T.terracottaIn} rim={T.cushion3} />
        <Part geo={cyl(innerR(0.044, 0.038, 0.09, 0.07), innerR(0.044, 0.038, 0.09, 0.07), 0.004, 20)} m={T.walnut} p={[0, 0.07, 0]} castShadow={false} />
        <Part m={T.cushion3} p={[0.042, 0.047, 0]} rotation-z={-Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.024, 0.0065, 6, 12, Math.PI]} />
        </Part>
      </group>
      {/* deux livres empilés */}
      <Book w={0.2} d={0.14} h={0.034} m={T.cover} ry={0.5} p={[-0.07, top + 0.006, -0.05]} />
      <Book w={0.17} d={0.12} h={0.026} m={T.blanket} ry={0.1} p={[-0.07, top + 0.04, -0.05]} />
      {/* le bocal de marguerites : l'eau, les tiges, les fleurs (un disque blanc, un cœur jaune) */}
      <group position={[0.07, top + 0.004, -0.09]} scale={1.15}>
        <mesh material={T.jar} position={[0, 0.045, 0]} raycast={noRay}>
          <cylinderGeometry args={[0.04, 0.04, 0.09, 16, 1, true]} />
        </mesh>
        <Part geo={cyl(0.04, 0.04, 0.008, 16)} m={T.lid} p={[0, 0.004, 0]} castShadow={false} />
        <Part geo={cyl(0.036, 0.036, 0.05, 14)} m={T.lemonade} p={[0, 0.03, 0]} castShadow={false} />
        {DAISIES.map(([x, y, z, tilt], i) => (
          <group key={i}>
            <Part geo={cyl(0.0025, 0.0025, y, 4)} m={T.stem} p={[x / 2, y / 2 + 0.02, z / 2]} rotation={[z / y, 0, -x / y]} castShadow={false} />
            <group position={[x, y + 0.02, z]} rotation={[tilt, 0, tilt * 0.5]}>
              <Part geo={cyl(0.026, 0.026, 0.004, 10)} m={T.linen} castShadow={false} />
              <Part geo={SPH} m={T.cushion3} scale={[0.011, 0.007, 0.011]} p={[0, 0.003, 0]} castShadow={false} />
            </group>
          </group>
        ))}
      </group>
    </group>
  )
}

/**
 * Le bac d'aromates au bord du devant : quatre planches à coins de poteau, la terre, du basilic, du thym en coussin, de la lavande,
 * trois piquets d'étiquette en bois.
 */
export function PlanterBox({ position }: { position: V3 }) {
  const W = 0.66, D = 0.27, H = 0.2
  return (
    <group position={position}>
      <Part geo={rb(W, H - 0.05, 0.022, 0.006)} m={T.plank} p={[0, 0.125, D / 2 - 0.011]} />
      <Part geo={rb(W, H - 0.05, 0.022, 0.006)} m={T.plankDark} p={[0, 0.125, -D / 2 + 0.011]} />
      <Part geo={rb(0.022, H - 0.05, D, 0.006)} m={T.plank} p={[W / 2 - 0.011, 0.125, 0]} />
      <Part geo={rb(0.022, H - 0.05, D, 0.006)} m={T.plankDark} p={[-W / 2 + 0.011, 0.125, 0]} />
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => (
        <Part key={`${sx}${sz}`} geo={rb(0.04, H + 0.02, 0.04, 0.01)} m={T.beam} p={[sx * (W / 2 - 0.01), (H + 0.02) / 2, sz * (D / 2 - 0.01)]} />
      ))}
      <Part geo={rb(W - 0.04, 0.012, D - 0.04, 0.004)} m={T.beam} p={[0, 0.02, 0]} castShadow={false} />
      <Part geo={rb(W - 0.05, 0.02, D - 0.05, 0.006)} m={T.soil} p={[0, H - 0.03, 0]} castShadow={false} />
      {/* le basilic : des feuilles ovales en rosette */}
      <group position={[-0.2, H - 0.02, 0]}>
        {Array.from({ length: 9 }, (_, i) => (
          <group key={i} rotation-y={i * 2.4}>
            <Leaf kind="ovate" p={[0, 0, 0.012]} r={[-0.9 - (i % 3) * 0.2, 0, 0]} w={0.04} l={0.1 - (i % 3) * 0.015} m={T.leaf} />
          </group>
        ))}
        <Leaf kind="ovate" p={[0, 0.02, 0]} r={[-1.4, 0, 0]} w={0.025} l={0.06} m={T.leafLight} />
      </group>
      {/* le thym : un coussin dense, de petites sphères */}
      <group position={[0.02, H - 0.025, 0.01]}>
        {[[0, 0, 0, 0.07], [0.06, 0.01, 0.03, 0.05], [-0.05, 0.005, -0.04, 0.05], [0.03, 0.01, -0.05, 0.045]].map(([x, y, z, r], i) => (
          <Part key={i} geo={SPH} m={i % 2 ? T.fern : T.leafLight} scale={[r, r * 0.6, r]} p={[x, y + r * 0.35, z]} castShadow={false} />
        ))}
      </group>
      {/* la lavande : six tiges fines, l'épi violet au bout */}
      <group position={[0.24, H - 0.02, 0]}>
        {Array.from({ length: 6 }, (_, i) => {
          const a = i * 1.1, d = 0.035 + (i % 2) * 0.02, h = 0.2 + (i % 3) * 0.04
          return (
            <group key={i} position={[Math.cos(a) * d, 0, Math.sin(a) * d]} rotation={[Math.sin(a) * 0.22, 0, -Math.cos(a) * 0.22]}>
              <Part geo={cyl(0.0035, 0.0035, h, 4)} m={T.stem} p={[0, h / 2, 0]} castShadow={false} />
              <Part geo={SPH} m={T.lavender} scale={[0.011, 0.04, 0.011]} p={[0, h + 0.015, 0]} castShadow={false} />
            </group>
          )
        })}
      </group>
      {/* trois piquets d'étiquette, plantés dans la terre côté caméra */}
      {[-0.2, 0.02, 0.24].map((x, i) => (
        <group key={x} position={[x, H - 0.02, D / 2 - 0.05]} rotation-y={0.1 * (i - 1)}>
          <Part geo={rb(0.012, 0.11, 0.006, 0.002)} m={T.plank} p={[0, 0.04, 0]} castShadow={false} />
          <Part geo={rb(0.06, 0.04, 0.008, 0.003)} m={T.paper} p={[0, 0.1, 0]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}

// l'arrosoir : la panse tournée en zinc, le bec long, la pomme, l'anse
const CAN = turn([[0, 0], [0.085, 0], [0.095, 0.012], [0.095, 0.15], [0.088, 0.17], [0.07, 0.172], [0.07, 0.16]], 24)
/** Un arrosoir de zinc posé près du bac : un bec qui monte, une pomme percée, une anse arrondie, un bandeau de peinture. */
export function WateringCan({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={CAN} m={T.chrome} />
      <Part geo={cyl(0.07, 0.07, 0.01, 20)} m={T.terracottaIn} p={[0, 0.162, 0]} castShadow={false} />
      <Part m={T.cushion2} p={[0, 0.1, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.0965, 0.007, 5, 28]} />
      </Part>
      <Part m={T.chrome} p={[0, 0.17, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.079, 0.009, 6, 28]} />
      </Part>
      {/* le bec, qui part bas de la panse vers l'avant et monte ; la pomme au bout */}
      <group position={[0.07, 0.06, 0]} rotation-z={-0.85}>
        <Part geo={cyl(0.012, 0.022, 0.24, 10)} m={T.chrome} p={[0, 0.12, 0]} />
        <Part geo={cyl(0.04, 0.014, 0.035, 14)} m={T.chrome} p={[0, 0.255, 0]} castShadow={false} />
        <Part geo={cyl(0.037, 0.037, 0.004, 14)} m={T.iron} p={[0, 0.275, 0]} castShadow={false} />
      </group>
      {/* l'anse de dessus et la poignée arrière */}
      <Part m={T.chrome} p={[0, 0.165, 0]} castShadow={false}>
        <torusGeometry args={[0.07, 0.009, 6, 24, Math.PI]} />
      </Part>
      <Part m={T.chrome} p={[-0.095, 0.095, 0]} rotation-z={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.06, 0.009, 6, 20, Math.PI]} />
      </Part>
    </group>
  )
}

/** La lanterne-tempête : le pied de fer, le globe de verre ouvert, la mèche, le chapeau ajouré, l'anse. Éteinte : le jour comme le soir (la lumière est celle des bocaux). */
export function StormLantern({ position }: { position: V3 }) {
  return (
    <group position={position} scale={1.4}>
      <Part geo={cyl(0.055, 0.06, 0.03, 18)} m={T.iron} p={[0, 0.015, 0]} />
      <Part geo={cyl(0.03, 0.045, 0.02, 14)} m={T.cushion} p={[0, 0.04, 0]} castShadow={false} />
      <mesh material={T.jar} position={[0, 0.115, 0]} raycast={noRay}>
        <cylinderGeometry args={[0.035, 0.045, 0.13, 16, 1, true]} />
      </mesh>
      <Part geo={cyl(0.006, 0.006, 0.07, 6)} m={T.wax} p={[0, 0.085, 0]} castShadow={false} />
      <Part geo={cyl(0.004, 0.0, 0.025, 6)} m={T.flame} p={[0, 0.13, 0]} castShadow={false} />
      <Part geo={cyl(0.03, 0.05, 0.03, 18)} m={T.iron} p={[0, 0.195, 0]} castShadow={false} />
      <Part geo={cyl(0.012, 0.03, 0.025, 14)} m={T.iron} p={[0, 0.22, 0]} castShadow={false} />
      <Part m={T.iron} p={[0, 0.2, 0]} castShadow={false}>
        <torusGeometry args={[0.052, 0.005, 5, 20, Math.PI]} />
      </Part>
      {[-1, 1].map((s) => <Part key={s} geo={cyl(0.003, 0.003, 0.13, 4)} m={T.iron} p={[s * 0.043, 0.115, 0]} castShadow={false} />)}
    </group>
  )
}

/** Le paillasson de coco au pied de l'échelle de corde : fibres, bordure, trois rayures de laine, une paire de sabots au bord. */
export function DoorMat({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={rb(0.7, 0.02, 0.96, 0.008)} m={T.twine} p={[0, 0.011, 0]} castShadow={false} />
      <Part geo={rb(0.62, 0.012, 0.88, 0.006)} m={T.rope} p={[0, 0.019, 0]} castShadow={false} />
      {[-0.28, 0, 0.28].map((z, i) => (
        <Part key={z} geo={rb(0.5, 0.006, 0.05, 0.002)} m={i === 1 ? T.cushion : T.cushion2} p={[0, 0.026, z]} castShadow={false} />
      ))}
    </group>
  )
}

/** La suspension du fond : un pot de terre cuite pendu à la panne arrière par trois cordons de chanvre, un anneau de laiton, du lierre qui retombe. */
export function HangingPlanter({ x }: { x: number }) {
  const z = DECK.z0 + 0.1, beamBottom = roofY(-3.0) - 0.08 - 0.07, ringY = beamBottom - 0.2, rimY = ringY - 0.5
  const cords = useMemo(() => [0, 2.1, 4.2].map((a) => {
    const top: V3 = [0, ringY, 0], bot: V3 = [Math.cos(a) * 0.15, rimY, Math.sin(a) * 0.15]
    const d: V3 = [bot[0] - top[0], bot[1] - top[1], bot[2] - top[2]]
    return { p: [bot[0] / 2, (top[1] + bot[1]) / 2, bot[2] / 2] as V3, rot: orient(d), len: Math.hypot(...d) }
  }), [ringY, rimY])
  return (
    <group position={[x, 0, z]}>
      <Part geo={cyl(0.008, 0.008, ringY < beamBottom ? beamBottom - ringY : 0.1, 4)} m={T.twine} p={[0, (beamBottom + ringY) / 2, 0]} castShadow={false} />
      <Part m={T.brass} p={[0, ringY, 0]} castShadow={false}>
        <torusGeometry args={[0.03, 0.007, 6, 16]} />
      </Part>
      {cords.map((c, i) => <Part key={i} geo={cyl(0.006, 0.006, c.len, 4)} m={T.twine} p={c.p} rotation={c.rot} castShadow={false} />)}
      {/* le pot : une panse de terre cuite, un liseré moutarde, la terre et ce qui déborde */}
      <group position={[0, rimY - 0.19, 0]}>
        <Part geo={POT} m={T.terracotta} />
        <Part m={T.cushion3} p={[0, 0.168, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.152, 0.007, 6, 28]} />
        </Part>
        <Part geo={cyl(0.15, 0.15, 0.012, 20)} m={T.soil} p={[0, 0.19, 0]} castShadow={false} />
        <Vines p={[0, 0.2, 0]} strands={[[0.12, 0.04, 0.55], [-0.1, 0.09, 0.4], [0.02, -0.12, 0.62], [-0.06, -0.1, 0.32]]} m={T.leaf} m2={T.leafLight} size={0.085} crown={7} seed={5} />
      </group>
    </group>
  )
}
const POT = turn([[0, 0], [0.09, 0], [0.12, 0.04], [0.155, 0.12], [0.162, 0.185], [0.172, 0.2], [0.16, 0.208], [0.145, 0.2]], 28)

const HAMPER = turn([[0, 0.004], [0.12, 0.004], [0.145, 0.04], [0.15, 0.12], [0.155, 0.16], [0.148, 0.164], [0.14, 0.16]], 28)
const HAMPER_IN = turn([[0.14, 0.158], [0.142, 0.12], [0.138, 0.04], [0.115, 0.015], [0.0001, 0.015]], 28)

/**
 * Le coin pique-nique, sur le plancher nu devant le hamac : un vieux quilt à carreaux et à bordure rayée, un panier d'osier à anse et
 * son couvercle relevé, un torchon à carreaux, une miche, deux pommes ; et le gobelet d'émail resté sur le quilt.
 */
export function Picnic({ position, ry = 0 }: { position: V3; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rb(1.0, 0.02, 0.74, 0.01)} m={T.clothCheck} p={[0, 0.011, 0]} castShadow={false} />
      <Part geo={rb(0.92, 0.012, 0.66, 0.006)} m={T.cloth} p={[0, 0.02, 0]} castShadow={false} />
      {/* les carreaux : des bandes qui se croisent, en deux teintes */}
      {[-0.3, -0.1, 0.1, 0.3].map((x) => <Part key={x} geo={rb(0.07, 0.004, 0.66, 0.001)} m={T.clothCheck} p={[x, 0.027, 0]} castShadow={false} />)}
      {[-0.2, 0, 0.2].map((z) => <Part key={z} geo={rb(0.92, 0.004, 0.07, 0.001)} m={T.clothCheck} p={[0, 0.0275, z]} castShadow={false} />)}
      <group position={[-0.12, 0.028, -0.04]} rotation-y={0.4}>
        <Part geo={HAMPER} m={T.chestLight} />
        <Part geo={HAMPER_IN} m={T.terracottaIn} castShadow={false} />
        {Array.from({ length: 16 }, (_, i) => {
          const a = (i / 16) * Math.PI * 2
          return <Part key={i} geo={cyl(0.005, 0.005, 0.12, 4)} m={T.plankDark} p={[Math.cos(a) * 0.15, 0.08, Math.sin(a) * 0.15]} castShadow={false} />
        })}
        {[0.05, 0.1, 0.145].map((y, k) => (
          <Part key={y} m={k % 2 ? T.plankDark : T.beam} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.145 + y * 0.03, 0.007, 5, 28]} />
          </Part>
        ))}
        <Part m={T.beam} p={[0, 0.162, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.15, 0.011, 6, 28]} />
        </Part>
        {/* le torchon qui dépasse, la miche, deux pommes */}
        <Part geo={rb(0.2, 0.012, 0.16, 0.005)} m={T.clothCheck} p={[0.02, 0.17, 0.0]} rotation={[0.1, 0.3, 0.15]} castShadow={false} />
        <Part geo={SPH} m={T.cushion3} scale={[0.1, 0.045, 0.045]} p={[-0.02, 0.19, -0.02]} rotation-y={0.5} castShadow={false} />
        <Part geo={SPH} m={T.blanket} scale={0.036} p={[0.07, 0.19, 0.06]} castShadow={false} />
        <Part geo={SPH} m={T.cushion2} scale={0.034} p={[0.1, 0.185, -0.03]} castShadow={false} />
        {/* l'anse : un arceau de rotin, couché sur le côté */}
        <Part m={T.chestLight} p={[0, 0.16, 0]} rotation-z={0.9} castShadow={false}>
          <torusGeometry args={[0.15, 0.012, 6, 24, Math.PI]} />
        </Part>
      </group>
      {/* le gobelet d'émail bleu */}
      <Vessel p={[0.28, 0.028, 0.12]} rt={0.036} rb={0.032} h={0.07} m={T.lens} inner={T.terracottaIn} rim={T.chrome} />
    </group>
  )
}
