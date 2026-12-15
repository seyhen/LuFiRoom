import { Part } from '../parts'
import { useBaked } from './models'
import { SHED } from './RoofShell'

/** Le château d'eau de bois sur ses pieds d'acier, perché sur la cage d'escalier, avec son échelle (modèle Blender : scripts/blender/roof/watertower.py). */
export function WaterTower() {
  const cx = (SHED.x0 + SHED.x1) / 2 + 0.05, cz = (SHED.z0 + SHED.z1) / 2
  const [geo, m] = useBaked('watertower', { roughness: 0.65, clearcoat: 0.15 }, 1.2)
  return (
    <group position={[cx, SHED.h + 0.05, cz]}>
      <Part geo={geo} m={m} />
    </group>
  )
}
