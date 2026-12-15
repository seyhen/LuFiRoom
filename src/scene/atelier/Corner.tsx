import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { PointLight } from 'three'
import { TAU, smooth } from '../../math'
import { mood } from '../anim'
import { Part, SPH, cyl, rbox } from '../parts'
import { Candle } from '../objects/Candle'
import { A } from './materials'
import { Cup } from './Kitchenette'
import { Vines } from '../nature/Vines'
import { Armchair } from './Armchair'
import { useAtelierModel } from './models'
import { LatheGeometry, Vector2 } from 'three'

// le pied tourné du guéridon : galette, balustre à deux renflements, collerette sous le plateau
const PEDESTAL = new LatheGeometry([[0.001, 0], [0.16, 0], [0.175, 0.012], [0.15, 0.03], [0.08, 0.05], [0.04, 0.09], [0.03, 0.14], [0.05, 0.2], [0.055, 0.26], [0.03, 0.32], [0.022, 0.38], [0.032, 0.44], [0.05, 0.5], [0.04, 0.55], [0.09, 0.585], [0.001, 0.585]].map(([x, y]) => new Vector2(x, y)), 20)

/** La bibliothèque haute à gauche de la verrière : le modèle de Blender (caisson, livres d'art, vase, cadre, bocaux, pot du dessus) ; la plante qui retombe et la bougie restent ici. */
export function Bookcase() {
  const model = useAtelierModel('bookcase')
  return (
    <group position={[-2.2, 0, -2.75]}>
      <Part geo={model.geo} m={model.m} />
      <Candle position={[0.3, 1.8, 0.05]} holder="jar" height={0.1} radius={0.035} />
      {/* une plante qui retombe du haut du meuble */}
      <Vines p={[0.35, 2.55, 0.02]} strands={[[0.04, 0.13, 0.7], [-0.09, 0.11, 0.5], [0.11, 0.08, 0.9]]} m={A.leafV} m2={A.leafVDark} size={0.075} seed={5} />
    </group>
  )
}

/** Le coin lecture : un fauteuil de velours ocre, un plaid, un guéridon et sa pile de livres, un lampadaire en arc. */
export function ReadingCorner() {
  return (
    <>
      <group position={[-1.15, 0, 2.15]} rotation-y={1.05}>
        <Armchair />
      </group>
      <group position={[-2.2, 0, 2.55]}>
        <Part geo={cyl(0.22, 0.22, 0.03, 22)} m={A.oak} p={[0, 0.6, 0]} />
        <Part geo={PEDESTAL} m={A.oakDark} />
        <Part m={A.brass} p={[0, 0.575, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.06, 0.007, 6, 18]} />
        </Part>
        {[[0.28, 0.04, A.terracotta], [0.24, 0.035, A.cream], [0.22, 0.04, A.prussian]].map(([w, h, m], i) => (
          <Part key={i} geo={rbox(w as number, h as number, 0.18, 0.01)} m={m as typeof A.cream} p={[0, 0.635 + i * 0.04, 0]} rotation-y={i * 0.25} castShadow={false} />
        ))}
        <Cup p={[0.12, 0.742, 0.06]} m={A.blush} ry={-0.6} />
      </group>
      {/* le lampadaire à abat-jour de lin, derrière le fauteuil */}
      <group position={[-1.75, 0, 2.95]}>
        <Part geo={cyl(0.15, 0.17, 0.04, 20)} m={A.steel} p={[0, 0.02, 0]} />
        <Part geo={cyl(0.014, 0.014, 1.5, 6)} m={A.brass} p={[0, 0.77, 0]} />
        <Part geo={cyl(0.2, 0.24, 0.3, 22)} m={A.lampShade} p={[0, 1.58, 0]} />
        <FloorLampLight />
      </group>
    </>
  )
}

/** Tapis berbère au milieu, et une échelle de bois contre le mur où sèchent deux plaids. */
export function RugAndLadder() {
  return (
    <>
      <mesh material={A.rug} position={[0.35, 0.008, 0.55]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[3.0, 2.25]} />
      </mesh>
      {[-1, 1].map((s) =>
        Array.from({ length: 12 }, (_, i) => (
          <Part key={`${s}${i}`} geo={cyl(0.01, 0.01, 0.1, 4)} m={A.cream} p={[0.35 + s * 1.53, 0.01, 0.55 - 1.0 + i * 0.18]} rotation-z={Math.PI / 2} castShadow={false} />
        )),
      )}
      {/* appuyée au mur de gauche (x = -3) : le pied à -2,62, le sommet contre le mur */}
      <group position={[-2.62, 0, 2.95]} rotation-z={0.18}>
        {[-0.2, 0.2].map((z) => (
          <Part key={z} geo={cyl(0.025, 0.025, 1.9, 8)} m={A.oak} p={[0, 0.95, z]} />
        ))}
        {[0.4, 0.85, 1.3, 1.7].map((y) => (
          <Part key={y} geo={cyl(0.018, 0.018, 0.42, 6)} m={A.oak} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false} />
        ))}
        {/* deux plaids jetés sur un barreau : un pan devant, un pan derrière, étroits pour ne pas toucher les montants */}
        {([[1.3, 0.44, A.terracotta], [0.85, 0.3, A.cream]] as const).map(([y, drop, m]) => (
          // l'échelle est penchée de +0,18 : on contre-tourne autour du barreau pour que le tissu pende à la verticale
          <group key={y} position={[0, y, 0]} rotation-z={-0.18}>
            <Part geo={rbox(0.12, 0.028, 0.34, 0.012)} m={m} p={[0, 0.03, 0]} castShadow={false} />
            <Part geo={rbox(0.022, drop, 0.34, 0.01)} m={m} p={[0.052, 0.03 - drop / 2, 0]} castShadow={false} />
            <Part geo={rbox(0.022, drop * 0.78, 0.34, 0.01)} m={m} p={[-0.052, 0.03 - (drop * 0.78) / 2, 0]} castShadow={false} />
          </group>
        ))}
      </group>
    </>
  )
}

/** Deux plantes suspendues devant la verrière, à des crochets du linteau. */
export function HangingPlants() {
  return (
    <>
      {[[-0.75, 0.7], [2.45, 0.55]].map(([x, drop], i) => (
        <group key={i} position={[x, 3.98, -2.8]}>
          {[0, 1, 2].map((k) => {
            const a = (k / 3) * TAU
            return <Part key={k} geo={cyl(0.008, 0.008, drop, 5)} m={A.paper} p={[Math.cos(a) * 0.06, -drop / 2, Math.sin(a) * 0.06]} castShadow={false} />
          })}
          <Part geo={SPH} m={i ? A.terracotta : A.cream} scale={[0.13, 0.1, 0.13]} p={[0, -drop - 0.05, 0]} />
          <Vines p={[0, -drop + 0.03, 0]} strands={i ? [[0.1, 0.05, 0.45], [-0.08, 0.07, 0.3], [0.02, -0.1, 0.55]] : [[0.09, 0.06, 0.35], [-0.1, -0.02, 0.5], [0.0, 0.11, 0.25], [0.05, -0.09, 0.4]]} m={A.leafV} m2={A.leafVDark} size={0.065} crown={7} seed={i + 8} />
        </group>
      ))}
    </>
  )
}

/** Le coin de droite : un grand caoutchouc dans son panier (avec un petit arrosoir) et le casier à toiles. Deux modèles de Blender. */
export function CanvasCorner() {
  const ficus = useAtelierModel('ficus'), rack = useAtelierModel('canvasrack')
  return (
    <>
      <group position={[2.7, 0, 2.55]}>
        <Part geo={ficus.geo} m={ficus.m} />
      </group>
      <group position={[2.45, 0, 1.4]} rotation-y={-0.2}>
        <Part geo={rack.geo} m={rack.m} />
      </group>
    </>
  )
}

/** La lumière chaude du lampadaire, le soir : elle fait un cocon autour du fauteuil. */
function FloorLampLight() {
  const l = useRef<PointLight>(null!)
  useFrame(() => void (l.current.intensity = smooth(mood.night) * 1.5 * Math.PI)) // × π : voir materials.ts
  return <pointLight ref={l} color={0xffbf78} intensity={0} distance={7} decay={1.4} position={[0.3, 1.35, -0.3]} />
}
