import { useFrame } from '@react-three/fiber'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { Steam } from '../../objects/Steam'
import { GlowPoints } from '../../objects/GlowPoints'
import { Part, rbox, type V3 } from '../../parts'
import { useVC } from '../models'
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
      {/* rondins, toit sous la neige, cheminée, porte à couronne, volets, tas de bois : scripts/blender/cabin/yard.py (`chalet`) */}
      <Part geo={useVC('chalet')} m={O.vcWide} castShadow={false} />
      {[-0.66, 0.66].map((x) => <Part key={x} geo={rbox(0.36, 0.32, 0.05, 0.025)} m={O.chaletGlass} p={[x, 0.76, 0.78]} castShadow={false} />)}
      <Part geo={rbox(0.24, 0.22, 0.05, 0.03)} m={O.chaletGlass} p={[0, 1.67, 0.92]} castShadow={false} />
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
