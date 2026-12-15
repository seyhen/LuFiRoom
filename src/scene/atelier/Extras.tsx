import { useFrame } from '@react-three/fiber'
import { BoxGeometry, DoubleSide, LatheGeometry, TorusGeometry, Vector2 } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { gummy } from '../materials'
import { Part, SPH, cyl } from '../parts'
import { A } from './materials'
import { useAtelierModel } from './models'

// Ce qui habille l'atelier sans être un objet qu'on touche : des plinthes à talon, un meuble à plans devant (jarre de pinceaux, boîte
// d'aquarelle, dessins roulés), et un lustre de rotin accroché à la poutre du fond, devant la verrière.

const BOX = new BoxGeometry(1, 1, 1)
const lathe = (pts: [number, number][], seg = 22) => new LatheGeometry(pts.map(([x, y]) => new Vector2(x, y)), seg)
const ring = new TorusGeometry(1, 0.04, 6, 36)
// pendant : coupole de rotin, bord roulé (profil vu de côté, ouvert dessous)
const DOME = lathe([[0.03, 0.26], [0.1, 0.255], [0.2, 0.2], [0.27, 0.11], [0.3, 0.03], [0.305, 0.0], [0.29, 0.0], [0.285, 0.025], [0.255, 0.1], [0.19, 0.18], [0.1, 0.235], [0.03, 0.24]], 28)
const rattan = gummy(0xc9a26a, { roughness: 0.85, clearcoat: 0.05, side: DoubleSide, emissive: 0xffa85a, emissiveIntensity: 0 })
const rattanLit = gummy(0xf3e3b8, { roughness: 0.8, emissive: 0xffc07a, emissiveIntensity: 0.3, side: DoubleSide })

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
 * Le meuble à plans : cinq tiroirs de chêne à poignées de laiton, et dessus la jarre de pinceaux, le bloc de papier, la boîte d'aquarelle,
 * un verre d'eau trouble et trois dessins roulés. Un modèle de Blender (scripts/blender/atelier/planchest.py). Face à +z.
 */
export function PlanChest() {
  const model = useAtelierModel('planchest')
  return (
    <group position={[1.3, 0, 2.62]} rotation-y={0.08}>
      <Part geo={model.geo} m={model.m} />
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
