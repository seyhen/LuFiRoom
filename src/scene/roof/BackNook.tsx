import { Part, cyl, rbox } from '../parts'
import { R } from './materials'
import { useBaked } from './models'

/** Un barbecue boule sur trois pieds à roulettes, sa tablette de teck, la pince, la spatule et la sauce (modèle Blender : kettle.py). `position` est le sol sous lui. */
function Kettle({ position, ry = 0 }: { position: [number, number, number]; ry?: number }) {
  const [geo, m] = useBaked('kettle', { roughness: 0.5, clearcoat: 0.25 }, 1.12)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** Une glacière : caisse sarcelle, couvercle crème, poignées, fermoir de laiton, une serviette mouillée posée dessus. */
function Cooler({ position, ry = 0 }: { position: [number, number, number]; ry?: number }) {
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rbox(0.7, 0.34, 0.42, 0.05)} m={R.teal} p={[0, 0.17, 0]} />
      <Part geo={rbox(0.72, 0.1, 0.44, 0.04)} m={R.cushion} p={[0, 0.39, 0]} />
      {[-0.39, 0.39].map((x) => <Part key={x} geo={rbox(0.05, 0.05, 0.2, 0.02)} m={R.steel} p={[x, 0.3, 0]} castShadow={false} />)}
      <Part geo={rbox(0.08, 0.07, 0.02, 0.01)} m={R.brass} p={[0, 0.34, 0.215]} castShadow={false} />
      <Part geo={rbox(0.3, 0.08, 0.012, 0.004)} m={R.label} p={[-0.12, 0.2, 0.213]} castShadow={false} />
      <Part geo={cyl(0.02, 0.02, 0.03, 10)} m={R.steel} p={[0.3, 0.06, 0.215]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={rbox(0.34, 0.025, 0.22, 0.01)} m={R.sheetStripe} p={[0.1, 0.455, 0.02]} rotation-y={0.18} castShadow={false} />
    </group>
  )
}

/**
 * Le coin du fond à droite, resté vide entre le fauteuil, l'olivier et le parapet : un barbecue boule et sa clayette,
 * une glacière de pique-nique posée à côté.
 */
export function BackNook() {
  return (
    <>
      <Kettle position={[1.5, 0, -1.25]} ry={-0.5} />
      <Cooler position={[2.4, 0, -1.72]} ry={0.18} />
    </>
  )
}
