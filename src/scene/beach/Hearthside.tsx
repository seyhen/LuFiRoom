import { Part, cyl } from '../parts'
import { soft, turned } from './soft'
import { BASKET_LOW, PLAID_ROLL, TOWEL_ROLL } from './baskets'
import { Candle } from '../objects/Candle'
import { B } from './materials'

// La lanterne : un socle tourné à gradins et un chapeau en cloche, tous deux en rotin tressé.
const LANTERN_BASE = turned([[0.001, 0], [0.15, 0], [0.16, 0.015], [0.14, 0.035], [0.115, 0.05], [0.12, 0.062], [0.001, 0.062]], 20)
const LANTERN_CAP = turned([[0.001, 0.0], [0.13, 0.0], [0.145, 0.015], [0.12, 0.04], [0.07, 0.07], [0.04, 0.09], [0.045, 0.105], [0.001, 0.11]], 20)

/**
 * Le coin douillet du devant : un kilim tissé à plat, une lanterne de rotin posée au sol avec sa bougie, un panier où
 * l'on a roulé un plaid et une serviette.
 */
export function Hearthside() {
  return (
    <>
      <mesh material={B.kilim} position={[-0.75, 0.014, 2.05]} rotation={[-Math.PI / 2, 0, 0.5]} receiveShadow>
        <planeGeometry args={[1.5, 2.25]} />
      </mesh>
      {/* la lanterne : socle et chapeau de rotin, verre, bougie, anse */}
      <group position={[-1.35, 0, 2.6]}>
        <Part geo={LANTERN_BASE} m={B.rattan} />
        <mesh geometry={cyl(0.11, 0.11, 0.3, 18)} position={[0, 0.21, 0]}>
          <meshPhysicalMaterial color={0xfff0d8} transparent opacity={0.28} roughness={0.08} clearcoat={1} depthWrite={false} />
        </mesh>
        <Part geo={LANTERN_CAP} m={B.rattan} p={[0, 0.36, 0]} />
        {[0, 1, 2, 3].map((i) => (
          <Part key={i} geo={cyl(0.008, 0.008, 0.3, 5)} m={B.cane} p={[Math.cos((i * Math.PI) / 2 + 0.4) * 0.112, 0.21, Math.sin((i * Math.PI) / 2 + 0.4) * 0.112]} castShadow={false} />
        ))}
        <Part m={B.rope} p={[0, 0.465, 0]} castShadow={false}>
          <torusGeometry args={[0.06, 0.008, 6, 16, Math.PI]} />
        </Part>
        <Candle position={[0, 0.06, 0]} height={0.13} radius={0.04} />
      </group>
      {/* le panier : un plaid corail et une serviette rayée, roulés */}
      <group position={[0.25, 0, 2.85]} rotation-y={0.4}>
        <Part geo={BASKET_LOW} m={B.rattan} />
        {[0.1, 0.22].map((y) => (
          <Part key={y} m={B.cane} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[y > 0.15 ? 0.27 : 0.255, 0.009, 5, 28]} />
          </Part>
        ))}
        {[-1, 1].map((sd) => (
          <Part key={sd} m={B.rope} p={[sd * 0.29, 0.27, 0]} castShadow={false}>
            <torusGeometry args={[0.05, 0.012, 6, 14]} />
          </Part>
        ))}
        <Part geo={PLAID_ROLL} m={soft} p={[-0.04, 0.38, -0.02]} rotation={[0, 0.2, 0.3]} castShadow={false} />
        <Part geo={TOWEL_ROLL} m={soft} p={[0.07, 0.36, 0.08]} rotation={[0.2, -0.3, -0.3]} castShadow={false} />
      </group>
    </>
  )
}
