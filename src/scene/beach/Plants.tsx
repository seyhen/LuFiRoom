import { TAU } from '../../math'
import { Part, SPH, cyl } from '../parts'
import { Leaf } from '../nature/Leaf'
import { Vines } from '../nature/Vines'
import { B } from './materials'
import { BASKET_TALL, soilMat } from './baskets'

/** Le panier de rotin des grandes plantes : bouche bordée d'un cordon, deux rangs de corde autour du ventre, deux anses, la terre et trois galets. */
function Basket({ s = 1 }: { s?: number }) {
  return (
    <group scale={[s, s, s]}>
      <Part geo={BASKET_TALL} m={B.rattan} />
      <Part geo={cyl(0.255, 0.255, 0.012, 24)} m={soilMat} p={[0, 0.405, 0]} castShadow={false} />
      {[0.11, 0.24].map((y) => (
        <Part key={y} m={B.cane} p={[0, y, 0]} rotation-x={Math.PI / 2} scale={[1, 1, 1]} castShadow={false}>
          <torusGeometry args={[0.263 + (y > 0.2 ? 0.035 : 0.025), 0.01, 5, 30]} />
        </Part>
      ))}
      {[-1, 1].map((sd) => (
        <Part key={sd} m={B.rope} p={[sd * 0.325, 0.3, 0]} castShadow={false}>
          <torusGeometry args={[0.055, 0.013, 6, 14]} />
        </Part>
      ))}
      {[[0.1, 0.07], [-0.12, 0.1], [0.04, -0.14]].map(([x, z], i) => (
        <Part key={i} geo={SPH} m={B.sand} scale={[0.04, 0.022, 0.032]} p={[x, 0.416, z]} rotation-y={i} castShadow={false} />
      ))}
    </group>
  )
}

/** Un palmier kentia dans un panier : des palmes longues et souples qui montent puis retombent en éventail. */
export function Kentia({ position, scale = 1 }: { position: [number, number, number]; scale?: number }) {
  return (
    <group position={position} scale={scale}>
      <Basket />
      {Array.from({ length: 10 }, (_, i) => {
        const a = (i / 10) * TAU + i * 0.3, rise = 1.0 + (i % 3) * 0.22, len = 0.95 + (i % 4) * 0.16
        return (
          <group key={i} position={[0, 0.4, 0]} rotation-y={a}>
            <Leaf kind="pinnate" r={[-rise, 0, (i % 2 ? 1 : -1) * 0.12]} w={len * 0.17} l={len} m={i % 3 ? B.palm : B.palmLight} shadow={i % 3 === 0} />
          </group>
        )
      })}
    </group>
  )
}

/** Un monstera dans un panier de jonc : de grandes feuilles fendues sur des tiges arquées. */
export function Monstera({ position }: { position: [number, number, number] }) {
  return (
    <group position={position}>
      <Basket s={1.07} />
      {Array.from({ length: 7 }, (_, i) => {
        const a = (i / 7) * TAU + 0.4, h = 0.3 + (i % 3) * 0.18, lean = 0.25 + (i % 2) * 0.15
        return (
          <group key={i} position={[0, 0.42, 0]} rotation-y={a}>
            <Part geo={cyl(0.01, 0.013, h, 6)} m={B.leafDark} p={[0, h / 2, Math.sin(lean) * h * 0.5]} rotation-x={lean} castShadow={false} />
            <Leaf kind="split" p={[0, h * Math.cos(lean), Math.sin(lean) * h]} r={[0.15 - (i % 3) * 0.15, 0, 0]} w={0.2} l={0.42} m={i % 2 ? B.monstera : B.monsteraDark} shadow={i % 2 === 0} />
          </group>
        )
      })}
    </group>
  )
}

/** Un pothos panaché dans une suspension de macramé, accrochée à une potence du mur. */
export function HangingPothos({ position }: { position: [number, number, number] }) {
  const [x, y, z] = position
  return (
    <group position={[x, y, z]}>
      <Part geo={cyl(0.015, 0.015, 0.36, 6)} m={B.wood} p={[0.18, 0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      {[0, 1, 2].map((i) => {
        const a = (i / 3) * TAU
        return <Part key={i} geo={cyl(0.005, 0.005, 0.55, 4)} m={B.rope} p={[0.32 + Math.cos(a) * 0.05, -0.28, Math.sin(a) * 0.05]} rotation={[-Math.sin(a) * 0.15, 0, Math.cos(a) * 0.15]} castShadow={false} />
      })}
      <Part geo={SPH} m={B.linen} scale={[0.13, 0.11, 0.13]} p={[0.32, -0.6, 0]} />
      <Vines p={[0.32, -0.52, 0]} strands={[[0.12, 0.05, 0.55], [0.06, -0.11, 0.4], [-0.1, 0.06, 0.7], [0.0, 0.12, 0.3]]} m={B.pothos} m2={B.pothosVar} size={0.075} crown={8} seed={3} />
    </group>
  )
}
