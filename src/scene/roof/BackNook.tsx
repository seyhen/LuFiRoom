import { Part } from '../parts'
import { R } from './materials'
import { useBaked, useToy } from './models'

/** Un barbecue boule sur trois pieds à roulettes, sa tablette de teck, la pince, la spatule et la sauce (modèle Blender : kettle.py). `position` est le sol sous lui. */
function Kettle({ position, ry = 0 }: { position: [number, number, number]; ry?: number }) {
  const [geo, m] = useBaked('kettle', { roughness: 0.5, clearcoat: 0.25 }, 1.12)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/**
 * Le coin du fond à droite, entre le fauteuil, l'olivier et le parapet : un barbecue boule et sa clayette, une glacière de pique-nique
 * posée à côté, avec sa serviette pliée et sa carafe de citronnade (modèle : props.py).
 */
export function BackNook() {
  const cooler = useToy('cooler')
  return (
    <>
      <Kettle position={[1.5, 0, -1.25]} ry={-0.5} />
      <Part geo={cooler} m={R.toy} p={[2.36, 0, -1.72]} rotation-y={0.18} />
    </>
  )
}
