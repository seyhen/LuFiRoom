import { cyl } from '../parts'
import { Candle } from '../objects/Candle'
import { B } from './materials'

/** Le coin douillet du devant : un kilim tissé à plat, et la lumière de la lanterne de rotin (la lanterne et le panier aux plaids sont dans floorset.glb). */
export function Hearthside() {
  return (
    <>
      <mesh material={B.kilim} position={[-0.75, 0.014, 2.05]} rotation={[-Math.PI / 2, 0, 0.5]} receiveShadow>
        <planeGeometry args={[1.5, 2.25]} />
      </mesh>
      <group position={[-1.35, 0, 2.6]}>
        <mesh geometry={cyl(0.115, 0.115, 0.3, 24)} position={[0, 0.213, 0]}>
          <meshPhysicalMaterial color={0xfff0d8} transparent opacity={0.28} roughness={0.08} clearcoat={1} depthWrite={false} />
        </mesh>
        <Candle position={[0, 0.062, 0]} height={0.13} radius={0.04} />
      </group>
    </>
  )
}
