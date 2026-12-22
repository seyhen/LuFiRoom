import { Part, cyl } from '../parts'
import { S } from './materials'
import { useBaked, METAL, WOODY } from './baked'

/** Un périscope d'observation de laiton (scripts/blender/submarine/periscope.py) ; ici restent les deux lentilles de verre. */
function Periscope() {
  const { geo, m } = useBaked('periscope', METAL)
  return (
    <group position={[0.35, 0, 2.35]} rotation-y={0.7}>
      <Part geo={geo} m={m} />
      {[-0.055, 0.055].map((x) => (
        <Part key={x} geo={cyl(0.025, 0.025, 0.012, 12)} m={S.glass} p={[x, 1.63, 0.152]} rotation-x={Math.PI / 2} castShadow={false} />
      ))}
      <Part geo={cyl(0.04, 0.04, 0.03, 14)} m={S.glass} p={[0.0, 2.91, -0.075]} rotation-x={Math.PI / 2} castShadow={false} />
    </group>
  )
}

/** Deux bouteilles d'air sur leur râtelier de bois, sanglées de cuir, avec le tuyau enroulé devant (scripts/blender/submarine/tanks.py) ; un tonneau de cartes roulées (barrel.py). */
function Tanks() {
  const { geo, m } = useBaked('tanks', METAL)
  return (
    <group position={[1.3, 0, 2.5]} rotation-y={-0.3}>
      <Part geo={geo} m={m} />
    </group>
  )
}

function ChartBarrel() {
  const { geo, m } = useBaked('barrel', WOODY)
  return (
    <group position={[2.62, 0, 0.45]} rotation-y={0.4}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** Tout ce qu'on a ajouté à la coque du sous-marin. */
export function SubDress() {
  return (
    <>
      <Periscope />
      <Tanks />
      <ChartBarrel />
    </>
  )
}
