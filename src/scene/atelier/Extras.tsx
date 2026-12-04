import { useFrame } from '@react-three/fiber'
import { BoxGeometry, DoubleSide, LatheGeometry, TorusGeometry, Vector2 } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { gummy } from '../materials'
import { Part, SPH, cyl, rbox } from '../parts'
import { A } from './materials'

// Ce qui habille l'atelier sans être un objet qu'on touche : des plinthes à talon, un meuble à plans devant (jarre de pinceaux, boîte
// d'aquarelle, dessins roulés), et un lustre de rotin accroché à la poutre du fond, devant la verrière.

const BOX = new BoxGeometry(1, 1, 1)
const lathe = (pts: [number, number][], seg = 22) => new LatheGeometry(pts.map(([x, y]) => new Vector2(x, y)), seg)
const ring = new TorusGeometry(1, 0.04, 6, 36)
// pendant : coupole de rotin, bord roulé (profil vu de côté, ouvert dessous)
const DOME = lathe([[0.03, 0.26], [0.1, 0.255], [0.2, 0.2], [0.27, 0.11], [0.3, 0.03], [0.305, 0.0], [0.29, 0.0], [0.285, 0.025], [0.255, 0.1], [0.19, 0.18], [0.1, 0.235], [0.03, 0.24]], 28)
// jarre de grès : pied, ventre, épaule, col, lèvre ; vue du dedans par la face arrière du cylindre intérieur
const JAR = lathe([[0.001, 0], [0.05, 0], [0.056, 0.01], [0.062, 0.07], [0.05, 0.13], [0.04, 0.15], [0.044, 0.16], [0.04, 0.162], [0.034, 0.155], [0.034, 0.02], [0.001, 0.018]], 18)
const rattan = gummy(0xc9a26a, { roughness: 0.85, clearcoat: 0.05, side: DoubleSide, emissive: 0xffa85a, emissiveIntensity: 0 })
const rattanLit = gummy(0xf3e3b8, { roughness: 0.8, emissive: 0xffc07a, emissiveIntensity: 0.3, side: DoubleSide })
const stoneware = gummy(0xe8dcc6, { roughness: 0.55, clearcoat: 0.5 })
const pan = [0xc7703e, 0x2c4a6e, 0x9db59a, 0xd9a441, 0xe0586e, 0x5a9a68].map((c) => gummy(c, { roughness: 0.4, clearcoat: 0.7 }))

/** Plinthes à talon (une planche haute, un cordon dessus) le long des murs du fond et de gauche, par-dessus la plinthe plate de la coque. */
export function Baseboards() {
  return (
    <>
      <Part geo={BOX} m={A.white} scale={[0.065, 0.22, 6.08]} p={[-2.9625, 0.11, 0.05]} castShadow={false} />
      <Part geo={BOX} m={A.white} scale={[0.085, 0.032, 6.08]} p={[-2.9525, 0.236, 0.05]} castShadow={false} />
      <Part geo={BOX} m={A.white} scale={[6.2, 0.22, 0.065]} p={[0.1, 0.11, -2.9625]} castShadow={false} />
      <Part geo={BOX} m={A.white} scale={[6.2, 0.032, 0.085]} p={[0.1, 0.236, -2.9525]} castShadow={false} />
    </>
  )
}

/**
 * Le meuble à plans : cinq tiroirs larges de chêne, poignées de laiton et étiquettes, un plateau où l'on pose la jarre de pinceaux,
 * un bloc de papier, la boîte d'aquarelle ouverte, un verre d'eau trouble et trois dessins roulés ficelés. Face à +z.
 */
export function PlanChest() {
  return (
    <group position={[1.3, 0, 2.62]} rotation-y={0.08}>
      <Part geo={rbox(0.84, 0.06, 0.5, 0.015)} m={A.oakDark} p={[0, 0.03, 0]} />
      <Part geo={rbox(0.9, 0.6, 0.54, 0.025)} m={A.oak} p={[0, 0.36, 0]} />
      <Part geo={rbox(0.96, 0.045, 0.6, 0.02)} m={A.oakDark} p={[0, 0.685, 0]} />
      {[0, 1, 2, 3, 4].map((i) => {
        const y = 0.12 + i * 0.113
        return (
          <group key={i} position={[0, y, 0.27]}>
            <Part geo={rbox(0.82, 0.098, 0.022, 0.01)} m={i % 2 ? A.oak : A.oakDark} castShadow={false} />
            <Part geo={rbox(0.2, 0.012, 0.016, 0.005)} m={A.brass} p={[0, 0.008, 0.016]} castShadow={false} />
            <Part geo={rbox(0.1, 0.04, 0.006, 0.003)} m={A.paper} p={[-0.24, 0.0, 0.014]} castShadow={false} />
            <Part geo={rbox(0.1, 0.04, 0.006, 0.003)} m={A.paper} p={[0.24, 0.0, 0.014]} castShadow={false} />
          </group>
        )
      })}
      {/* la jarre de pinceaux : grès, poils en gerbe */}
      <group position={[-0.3, 0.708, -0.06]}>
        <Part geo={JAR} m={stoneware} />
        <Part m={A.glazeIn} castShadow={false}>
          <cylinderGeometry args={[0.034, 0.034, 0.14, 14, 1, true]} />
        </Part>
        {[[-0.015, 0.01, 0.25, 0.1], [0.012, -0.012, 0.3, -0.08], [0.0, 0.02, 0.26, 0.02], [0.02, 0.016, 0.28, -0.2], [-0.02, -0.01, 0.22, 0.2]].map(([x, z, h, t], i) => (
          <group key={i} position={[x, 0.1, z]} rotation-z={t}>
            <Part geo={cyl(0.0045, 0.0045, h, 5)} m={i % 2 ? A.oak : A.terracotta} p={[0, h / 2 - 0.04, 0]} castShadow={false} />
            <Part geo={cyl(0.006, 0.003, 0.05, 6)} m={i % 2 ? A.ink : A.baguette} p={[0, h - 0.015, 0]} castShadow={false} />
          </group>
        ))}
      </group>
      {/* le bloc de papier à grain, une feuille qui dépasse */}
      <group position={[0.02, 0.708, 0.05]} rotation-y={-0.2}>
        <Part geo={rbox(0.3, 0.06, 0.22, 0.006)} m={A.paper} p={[0, 0.03, 0]} />
        <Part geo={rbox(0.31, 0.012, 0.23, 0.005)} m={A.terracotta} p={[0, 0.006, 0]} castShadow={false} />
        <Part geo={rbox(0.26, 0.004, 0.2, 0.002)} m={A.white} p={[0.03, 0.062, 0.015]} rotation-y={0.12} castShadow={false} />
      </group>
      {/* la boîte d'aquarelle : fond de tôle, six godets, couvercle relevé, pinceau en travers */}
      <group position={[0.29, 0.708, 0.14]} rotation-y={0.35}>
        <Part geo={rbox(0.24, 0.025, 0.14, 0.008)} m={A.steel} p={[0, 0.0125, 0]} castShadow={false} />
        {pan.map((m, i) => (
          <Part key={i} geo={rbox(0.05, 0.012, 0.04, 0.005)} m={m} p={[-0.075 + (i % 3) * 0.075, 0.03, -0.03 + Math.floor(i / 3) * 0.06]} castShadow={false} />
        ))}
        <group position={[0, 0.025, -0.07]} rotation-x={-1.25}>
          <Part geo={rbox(0.24, 0.012, 0.14, 0.006)} m={A.steel} p={[0, 0, -0.07]} castShadow={false} />
        </group>
        <Part geo={cyl(0.004, 0.004, 0.17, 5)} m={A.oak} p={[0.02, 0.045, 0.08]} rotation-z={Math.PI / 2} rotation-y={0.4} castShadow={false} />
      </group>
      {/* le verre d'eau des rinçages, trouble et bleuté */}
      <group position={[0.34, 0.708, -0.15]}>
        <Part geo={cyl(0.035, 0.03, 0.09, 14)} m={A.glass} />
        <Part geo={cyl(0.031, 0.027, 0.055, 14)} m={A.tea} p={[0, -0.01, 0]} castShadow={false} />
      </group>
      {/* trois dessins roulés, ficelés d'un ruban, couchés en pile */}
      <group position={[-0.05, 0.708, -0.17]} rotation-y={0.2}>
        {[[-0.03, 0.022, A.paper], [0.03, 0.022, A.white], [0.0, 0.062, A.cream]].map(([x, y, m], i) => (
          <group key={i}>
            <Part geo={cyl(0.022, 0.022, 0.42, 14)} m={m as typeof A.paper} p={[x as number, y as number, 0]} rotation-x={Math.PI / 2} />
            <Part geo={cyl(0.0235, 0.0235, 0.02, 14)} m={A.terracotta} p={[x as number, y as number, 0.1]} rotation-x={Math.PI / 2} castShadow={false} />
          </group>
        ))}
      </group>
    </group>
  )
}

/** Un lustre de rotin accroché à la sablière du fond : un cordon de toile, la rosace de laiton, la coupole tressée qui luit le soir. */
export function Pendant() {
  // le soir, la lampe allumée fait luire le rotin de l'intérieur
  useFrame(() => void (rattan.emissiveIntensity = smooth(mood.night) * 0.7))
  return (
    <group position={[0.85, 0, -2.89]}>
      <Part geo={cyl(0.04, 0.05, 0.03, 14)} m={A.brass} p={[0, 4.075, 0]} castShadow={false} />
      <Part geo={cyl(0.007, 0.007, 0.78, 6)} m={A.ink} p={[0, 3.67, 0]} castShadow={false} />
      <Part geo={cyl(0.02, 0.03, 0.04, 10)} m={A.brass} p={[0, 3.3, 0]} castShadow={false} />
      <Part geo={DOME} m={rattan} p={[0, 3.04, 0]} scale={0.92} />
      {([[0.03, 0.3], [0.11, 0.272], [0.2, 0.2]] as const).map(([h, r]) => (
        <Part key={h} geo={ring} m={A.oakDark} p={[0, 3.04 + h * 0.92, 0]} rotation-x={Math.PI / 2} scale={r * 0.92 * 1.01} castShadow={false} />
      ))}
      <Part geo={SPH} m={A.bulb} scale={[0.05, 0.065, 0.05]} p={[0, 3.1, 0]} castShadow={false} />
      <Part geo={cyl(0.28, 0.28, 0.004, 28)} m={rattanLit} p={[0, 3.055, 0]} castShadow={false} />
    </group>
  )
}
