import { Part, cyl } from '../parts'
import { Candle } from '../objects/Candle'
import { R } from './materials'
import { useBaked, useToy } from './models'

export { Sofa } from './Sofa'

/**
 * Le coin du feu : le tapis de laine à rayures et ses glands, deux fauteuils Adirondack (un plaid et un cacao sur le sarcelle, un livre sur le
 * moutarde), une caisse en guise de table avec du vin, deux lanternes. Modèles Blender : props.py, adirondack.py, crates.py.
 */
export function FireCorner() {
  const [crate, crateM] = useBaked('crate_wine', { roughness: 0.6, clearcoat: 0.1 }, 1.4)
  const rug = useToy('rug'), teal = useToy('adirondack_teal'), mustard = useToy('adirondack_mustard')
  return (
    <>
      <Part geo={rug} m={R.toy} p={[-1.0, 0.004, 0.35]} castShadow={false} />
      <Part geo={teal} m={R.toy} p={[0.62, 0, -0.55]} rotation-y={-2.2} />
      <Part geo={mustard} m={R.toy} p={[0.55, 0, 1.35]} rotation-y={-1.0} />
      {/* la caisse de bois (avec sa bouteille debout), deux verres de vin, le bouchon tiré */}
      <group position={[-1.75, 0, -1.25]}>
        <Part geo={crate} m={crateM} />
        {[[-0.1, -0.08], [0.14, -0.06]].map(([x, z], i) => (
          <group key={i} position={[x, 0.45, z]}>
            <Part geo={cyl(0.03, 0.03, 0.006, 12)} m={R.label} castShadow={false} />
            <Part geo={cyl(0.006, 0.006, 0.08, 6)} m={R.label} p={[0, 0.04, 0]} castShadow={false} />
            <Part geo={cyl(0.038, 0.024, 0.07, 12)} m={R.wine} p={[0, 0.105, 0]} castShadow={false} />
          </group>
        ))}
        <Part geo={cyl(0.012, 0.012, 0.035, 10)} m={R.label} p={[-0.14, 0.448, 0.12]} rotation-z={Math.PI / 2} castShadow={false} />
      </group>
      <Lantern position={[0.3, 0, -1.5]} />
      <Lantern position={[1.6, 0, 0.45]} />
    </>
  )
}

/** Une lanterne de métal noir à toit de pagode, une bougie dedans (modèle : props.py). */
export function Lantern({ position, scale = 1 }: { position: [number, number, number]; scale?: number }) {
  const geo = useToy('lantern')
  return (
    <group position={position} scale={scale}>
      <Part geo={geo} m={R.toy} />
      <Candle position={[0, 0.055, 0]} height={0.13} radius={0.042} />
    </group>
  )
}

/** Une grande caisse de bois à lattes au bout du canapé, le boombox dessus (modèle Blender : crates.py). */
export function RadioCrate() {
  const [geo, m] = useBaked('crate_radio', { roughness: 0.6, clearcoat: 0.1 }, 1.4)
  return (
    <group position={[-2.55, 0, 2.35]}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** La lunette astronomique sur son trépied de bois et de laiton, tournée vers le ciel (modèle : props.py). */
export function Telescope() {
  return <Part geo={useToy('telescope')} m={R.toy} p={[0.12, 0, 2.55]} rotation-y={0.35} />
}

/** Devant : un bac de zinc plein de glace, de bouteilles et de canettes, et des caisses de bois empilées (leurs plantes : Planters.tsx). */
export function FrontCorner() {
  const tub = useToy('icetub')
  const [stack, stackM] = useBaked('crate_stack', { roughness: 0.6, clearcoat: 0.1 }, 1.4)
  return (
    <>
      <Part geo={tub} m={R.toy} p={[1.5, 0, 2.3]} />
      <Part geo={stack} m={stackM} p={[-1.3, 0, 2.6]} rotation-y={0.3} />
    </>
  )
}
