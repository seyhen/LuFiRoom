import { Part, SPH, rbox, worldUV } from '../parts'
import { C } from './materials'
import { useBaked } from './models'

/**
 * Un banc à bottes : planche d'assise, montants, claie du bas où sèchent deux paires de bottes (scripts/blender/cabin/bootbench.py),
 * un plaid plié et un bonnet à pompon posés dessus.
 */
export function BootBench() {
  const [geo, m] = useBaked('bootbench', { roughness: 0.55, clearcoat: 0.3 })
  return (
    <group position={[2.35, 0, 2.88]}>
      <Part geo={geo} m={m} />
      <Part geo={worldUV(rbox(0.46, 0.06, 0.28, 0.028), 0.5)} m={C.tartan} p={[-0.2, 0.5, 0.0]} rotation-y={0.06} />
      <Part geo={worldUV(rbox(0.4, 0.05, 0.26, 0.024), 0.5)} m={C.tartan} p={[-0.2, 0.555, 0.0]} rotation-y={-0.1} />
      <group position={[0.26, 0.5, 0.02]}>
        <Part geo={SPH} m={C.cranberry} scale={[0.11, 0.09, 0.11]} p={[0, 0.03, 0]} />
        <Part m={C.wool} p={[0, 0.0, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.1, 0.034, 8, 18]} />
        </Part>
        <Part geo={SPH} m={C.wool} scale={0.042} p={[0, 0.13, 0]} castShadow={false} />
      </group>
    </group>
  )
}
