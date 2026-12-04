import { Part, SPH, cyl, rbox } from '../parts'
import { B } from './materials'

/** Une bouée de sauvetage accrochée au mur du fond : blanche, quatre bandes corail, sa corde en guirlande, son clou. */
export function Lifebuoy() {
  return (
    <group position={[-2.5, 3.0, -2.9]} scale={0.9}>
      <Part m={B.linen}>
        <torusGeometry args={[0.27, 0.085, 14, 36]} />
      </Part>
      {[0, 1, 2, 3].map((i) => (
        <group key={i} rotation-z={i * (Math.PI / 2) + 0.35}>
          <Part m={B.coral} castShadow={false}>
            <torusGeometry args={[0.27, 0.0885, 12, 10, 0.72]} />
          </Part>
        </group>
      ))}
      {/* la corde : un grand arc lâche autour du boudin, fixée par quatre petits nœuds */}
      <group position={[0, 0, 0.03]} rotation-z={0.4}>
        <Part m={B.rope} castShadow={false}>
          <torusGeometry args={[0.365, 0.012, 6, 40, 5.3]} />
        </Part>
      </group>
      {[0.5, 2.1, 3.7, 5.3].map((a) => (
        <Part key={a} geo={SPH} m={B.rope} scale={0.026} p={[Math.cos(a) * 0.27, Math.sin(a) * 0.27, 0.088]} castShadow={false} />
      ))}
      {/* le clou et la ganse qui la tient */}
      <Part geo={cyl(0.012, 0.012, 0.07, 8)} m={B.wood} p={[0, 0.4, -0.04]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={cyl(0.007, 0.007, 0.16, 5)} m={B.rope} p={[-0.07, 0.34, 0.02]} rotation-z={0.55} castShadow={false} />
      <Part geo={cyl(0.007, 0.007, 0.16, 5)} m={B.rope} p={[0.07, 0.34, 0.02]} rotation-z={-0.55} castShadow={false} />
    </group>
  )
}

/** Une glacière turquoise à couvercle blanc, une serviette rayée pliée dessus, de la crème solaire et une paire de lunettes. */
export function Cooler() {
  return (
    <group position={[-2.05, 0, 2.55]} rotation-y={0.2}>
      <Part geo={rbox(0.62, 0.34, 0.38, 0.045)} m={B.turquoise} p={[0, 0.17, 0]} />
      <Part geo={rbox(0.66, 0.07, 0.42, 0.03)} m={B.linen} p={[0, 0.375, 0]} />
      {/* les poignées de corde sur les petits côtés, les fermoirs, les pieds */}
      {[-1, 1].map((sd) => (
        <group key={sd}>
          <Part m={B.rope} p={[sd * 0.325, 0.27, 0]} rotation-y={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.07, 0.012, 6, 14, Math.PI]} />
          </Part>
          <Part geo={rbox(0.05, 0.1, 0.012, 0.005)} m={B.coral} p={[sd * 0.16, 0.34, 0.2]} castShadow={false} />
          <Part geo={rbox(0.05, 0.03, 0.05, 0.01)} m={B.navy} p={[sd * 0.27, 0.015, 0.14]} castShadow={false} />
          <Part geo={rbox(0.05, 0.03, 0.05, 0.01)} m={B.navy} p={[sd * 0.27, 0.015, -0.14]} castShadow={false} />
        </group>
      ))}
      <Part geo={rbox(0.62, 0.012, 0.012, 0.004)} m={B.seaglass} p={[0, 0.3, 0.193]} castShadow={false} />
      {/* serviette pliée en trois, ses rayures marine */}
      <Part geo={rbox(0.42, 0.045, 0.3, 0.02)} m={B.stripeNavy} p={[-0.06, 0.435, 0.0]} rotation-y={-0.15} />
      {/* crème solaire : un flacon couché, bouchon beurre */}
      <group position={[0.2, 0.47, 0.06]} rotation={[0, 0.5, Math.PI / 2]}>
        <Part geo={cyl(0.034, 0.034, 0.15, 12)} m={B.coral} castShadow={false} />
        <Part geo={cyl(0.02, 0.026, 0.04, 10)} m={B.butter} p={[0, 0.095, 0]} castShadow={false} />
      </group>
      {/* lunettes de soleil : deux verres ronds et un pont, une branche repliée */}
      <group position={[-0.1, 0.462, 0.0]} rotation={[-Math.PI / 2, 0, 0.3]}>
        {[-0.045, 0.045].map((x) => (
          <Part key={x} m={B.navy} p={[x, 0, 0]} castShadow={false}>
            <torusGeometry args={[0.032, 0.006, 6, 16]} />
          </Part>
        ))}
        <Part geo={cyl(0.004, 0.004, 0.025, 5)} m={B.navy} rotation-z={Math.PI / 2} castShadow={false} />
      </group>
    </group>
  )
}

/** Un ballon de plage, quatre fuseaux corail et crème, un bouchon marine à chaque pôle. Posé sur le plancher. */
export function BeachBall() {
  return (
    <group position={[1.0, 0.2, 2.65]} rotation={[0.2, 0.6, 0.1]}>
      <Part geo={SPH} m={B.stripeCoral} scale={0.2} />
      {[1, -1].map((s) => (
        <Part key={s} geo={cyl(0.03, 0.036, 0.012, 12)} m={B.navy} p={[0, s * 0.198, 0]} castShadow={false} />
      ))}
    </group>
  )
}

/** Un paillasson de jute devant la porte, avec ses deux bandes marine et sa ganse de corde. */
export function Doormat() {
  return (
    <group position={[0.55, 0, -2.3]} rotation-y={0.08}>
      <mesh material={B.jute} position={[0, 0.012, 0]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[0.95, 0.55]} />
      </mesh>
      {[-0.15, 0.15].map((z) => (
        <mesh key={z} material={B.navy} position={[0, 0.0155, z]} rotation-x={-Math.PI / 2} receiveShadow>
          <planeGeometry args={[0.8, 0.045]} />
        </mesh>
      ))}
    </group>
  )
}

/** Au mur de gauche, au-dessus du ukulélé : un miroir rond cerclé de corde, trois coquillages cousus au cadre. */
export function RopeMirror() {
  return (
    <group position={[-2.955, 2.05, 1.3]} rotation-y={Math.PI / 2}>
      <Part geo={cyl(0.24, 0.24, 0.03, 28)} m={B.driftwood} rotation-x={Math.PI / 2} />
      <Part geo={cyl(0.205, 0.205, 0.012, 28)} m={B.mirror} p={[0, 0, 0.018]} rotation-x={Math.PI / 2} castShadow={false} />
      {[0.255, 0.275].map((R, i) => (
        <Part key={R} m={B.rope} p={[0, 0, 0.02 + i * 0.004]} rotation-z={i * 0.5} castShadow={false}>
          <torusGeometry args={[R - 0.03, 0.02, 7, 36]} />
        </Part>
      ))}
      {[0.9, 2.3, 3.7, 5.1].map((a) => (
        <Part key={a} m={B.wood} p={[Math.cos(a) * 0.245, Math.sin(a) * 0.245, 0.04]} rotation={[0, 0, a]} castShadow={false}>
          <boxGeometry args={[0.07, 0.03, 0.02]} />
        </Part>
      ))}
      {[[-0.18, -0.2, B.shellPink], [0.0, -0.27, B.shell], [0.18, -0.2, B.shellPink]].map(([x, y, m], i) => (
        <Part key={i} geo={SPH} m={m as typeof B.shell} scale={[0.035, 0.03, 0.012]} p={[x as number, y as number, 0.035]} rotation-z={(x as number) * -3} castShadow={false} />
      ))}
    </group>
  )
}
