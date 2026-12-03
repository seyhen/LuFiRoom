import { useFrame } from '@react-three/fiber'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { Steam } from '../../objects/Steam'
import { GlowPoints } from '../../objects/GlowPoints'
import { Part, SPH, cyl, rbox, type V3 } from '../../parts'
import { O } from './materials'
import { snowY } from './ground'

/** Le chalet de la forêt : tout le monde y dort déjà. Ses fenêtres s'allument le soir (ou par temps sombre), sa cheminée fume. */
export const CHALET = { x: -1.9, z: -11.1 }
const lit = () => Math.min(1, smooth(mood.night) + mood.rain * 0.25 + mood.snow * 0.25)

/** Les fenêtres du chalet : à poser dans le `<Static>` (matériau partagé, éclat réglé à l'image). */
export function Chalet() {
  const g = snowY(CHALET.x, CHALET.z) - 0.04
  useFrame(() => {
    const k = lit()
    O.chaletGlass.emissiveIntensity = 0.12 + k * 1.7
  })
  // le chalet regarde la caméra (+x, +z) : son pignon est en +z local après la rotation de 45 degrés
  return (
    <group position={[CHALET.x, g, CHALET.z]} rotation-y={Math.PI / 4} scale={1.25}>
      {/* le soubassement de pierre, les murs de rondins (trois lits), le pignon */}
      <Part geo={rbox(2.1, 0.22, 1.6, 0.06)} m={O.rock} p={[0, 0.08, 0]} castShadow={false} />
      {/* les lits de rondins : de fines bandes claires sur le mur, que les fenêtres recouvrent */}
      {[0.32, 0.5, 0.68, 0.86, 1.04].map((y, i) => <Part key={y} geo={rbox(2.0, 0.07, 0.03, 0.012)} m={i % 2 ? O.plank : O.plankDark} p={[0, y, 0.7]} castShadow={false} />)}
      {[-1, 1].flatMap((sx) => [0.32, 0.5, 0.68, 0.86, 1.04].map((y) => <Part key={`${sx}${y}`} geo={SPH} m={O.plank} p={[sx * 1.0, y, 0.7]} scale={[0.07, 0.07, 0.08]} castShadow={false} />))}
      {/* le toit : deux pans épais sous un édredon de neige, un faîtage rond */}
      {[-1, 1].map((s) => (
        <group key={s} position={[0, 1.42, s * 0.42]} rotation-x={s * 0.62}>
          <Part geo={rbox(2.35, 0.07, 1.0, 0.03)} m={O.plankDark} castShadow={false} />
          <Part geo={rbox(2.3, 0.13, 0.96, 0.06)} m={O.snowCap} p={[0, 0.09, 0]} castShadow={false} />
        </group>
      ))}
      <Part geo={cyl(0.1, 0.1, 2.4, 10)} m={O.snowCap} p={[0, 1.78, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      {/* la cheminée de pierre sous son bonnet */}
      <Part geo={rbox(0.34, 0.8, 0.34, 0.05)} m={O.rock} p={[0.6, 1.7, -0.05]} castShadow={false} />
      <Part geo={rbox(0.42, 0.1, 0.42, 0.04)} m={O.snowCap} p={[0.6, 2.14, -0.05]} castShadow={false} />
      {/* la porte, deux fenêtres à croisillons, la lucarne */}
      <Part geo={rbox(0.4, 0.66, 0.04, 0.03)} m={O.iron} p={[0.0, 0.52, 0.69]} castShadow={false} />
      <Part geo={rbox(0.34, 0.6, 0.06, 0.03)} m={O.plank} p={[0.0, 0.52, 0.7]} castShadow={false} />
      <Part geo={rbox(0.16, 0.16, 0.07, 0.03)} m={O.chaletGlass} p={[0.0, 0.66, 0.71]} castShadow={false} />
      {[-0.62, 0.62].map((x) => (
        <group key={x} position={[x, 0.72, 0.71]}>
          <Part geo={rbox(0.38, 0.34, 0.04, 0.03)} m={O.iron} p={[0, 0, -0.01]} castShadow={false} />
          <Part geo={rbox(0.31, 0.27, 0.05, 0.025)} m={O.chaletGlass} castShadow={false} />
          <Part geo={rbox(0.025, 0.28, 0.06, 0.01)} m={O.iron} castShadow={false} />
          <Part geo={rbox(0.32, 0.025, 0.06, 0.01)} m={O.iron} castShadow={false} />
          <Part geo={rbox(0.46, 0.05, 0.08, 0.025)} m={O.snowCap} p={[0, -0.2, 0.02]} castShadow={false} />
        </group>
      ))}
      <Part geo={rbox(0.26, 0.24, 0.05, 0.03)} m={O.chaletGlass} p={[0, 1.34, 0.9]} castShadow={false} />
      {/* un tas de bois contre le mur de gauche : les bouts coupés regardent vers l'avant */}
      {[0, 1, 2].flatMap((row) => Array.from({ length: 4 - row }, (_, k) => (
        <Part key={`${row}${k}`} geo={cyl(0.06, 0.06, 0.5, 8)} m={O.bark} p={[-1.2 - row * 0.02, 0.2 + row * 0.11, 0.1 + (k + row * 0.5) * 0.13]} rotation-x={Math.PI / 2} castShadow={false} />
      )))}
    </group>
  )
}

/** La fumée du chalet et son halo de fenêtres (le halo ne sert que la nuit, un seul tracé). */
export function ChaletLife() {
  const g = snowY(CHALET.x, CHALET.z) - 0.04, a = Math.PI / 4, k = 1.25
  // le monde du haut de la cheminée : (0,6 ; 2,2 ; -0,05) tourné de 45 degrés
  const cx = CHALET.x + (0.6 * Math.cos(a) - 0.05 * Math.sin(a)) * k, cz = CHALET.z + (-0.6 * Math.sin(a) - 0.05 * Math.cos(a)) * k
  const win = (x: number, y: number, z: number): V3 => [CHALET.x + (x * Math.cos(a) + z * Math.sin(a)) * k, g + y * k, CHALET.z + (-x * Math.sin(a) + z * Math.cos(a)) * k]
  return (
    <>
      <Steam at={[cx, g + 2.25 * k, cz]} every={1.6} />
      <GlowPoints points={[win(-0.62, 0.72, 0.9), win(0.62, 0.72, 0.9), win(0, 0.52, 0.9)]} size={1.1} color={0xffc277} level={() => lit() * 0.7} />
    </>
  )
}
