import { Part, cyl, rbox } from '../parts'
import { blob, box, cone, ell } from '../blob'
import { R } from './materials'

// Le canapé d'extérieur : un cadre de teck à lattes, et dessus de vrais coussins moulés d'une seule peau (blob) : deux assises
// bombées, deux dossiers mous, trois coussins de couleur et un plaid écossais jeté sur le bout. Repère : le centre du canapé,
// le dossier à -x, l'assise regarde +x (la caméra voit l'avant et le bout +z).
const CREAM = 0xefe4cf, CREAM_DEEP = 0xdfd2b8

const SEAT = blob(
  [
    box([0, 0, 0], [0.37, 0.075, 0.63], 0.07, { color: CREAM_DEEP }),
    ell([0, 0.03, 0], [0.35, 0.065, 0.61], { color: CREAM, k: 0.06 }),
  ],
  { h: 0.02 },
)
const BACK = blob(
  [
    box([0, 0, 0], [0.1, 0.24, 0.62], 0.09, { color: CREAM_DEEP }),
    ell([0.03, 0.02, 0], [0.09, 0.22, 0.6], { color: CREAM, k: 0.06 }),
  ],
  { h: 0.02 },
)
/** Un coussin carré aux coins tirés, de la couleur `c`, avec sa couture de pourtour et un pli au centre. */
const pillow = (c: number, l: number, deep = c) =>
  blob(
    [
      box([0, 0, 0], [0.07, l, l * 0.95], 0.06, { color: deep }),
      ell([0.02, 0, 0], [0.07, l * 0.9, l * 0.86], { color: c, k: 0.05 }),
      // le pli en croix, un creux tendu
      ell([0.09, 0, 0], [0.02, l * 0.2, l * 0.2], { op: 'sub', k: 0.04 }),
    ],
    { h: 0.014 },
  )
const MUSTARD = pillow(0xd9a441, 0.17, 0xc48f30), RUST = pillow(0xb4573a, 0.16, 0xa14a30), TEAL = pillow(0x2f6b6b, 0.15, 0x265a5a)

// le plaid écossais : le dessus sur le coussin du bout, qui retombe devant ; les raies tracées sur les sommets
const PLAID = blob(
  [
    box([0, 0, 0], [0.27, 0.02, 0.3], 0.02, { color: 0x8e2f3a }),
    cone([0.27, 0.0, -0.3], [0.27, 0.0, 0.3], 0.028, 0.028, { color: 0x8e2f3a }),
    box([0.3, -0.07, 0], [0.02, 0.075, 0.3], 0.02, { color: 0x8e2f3a, k: 0.04 }),
  ],
  {
    h: 0.014,
    paint: (p, c) => {
      const a = Math.abs((p.z * 11 + 100) % 2) < 0.28, b = Math.abs((p.x * 9 + p.y * 9 + 100) % 2) < 0.28
      if (a && b) return c.setHex(0x3b1620)
      if (a || b) return c.setHex(0xc9a64a).lerp(c, 0.55)
      return c
    },
  },
)

/** Le canapé d'extérieur en teck contre le parapet : lattes, pieds tournés, coussins moelleux, un plaid écossais, trois coussins de couleur. */
export function Sofa() {
  return (
    <group position={[-2.6, 0, 0.15]}>
      {/* le cadre de teck : socle, bouts, dossier à lattes ; les pieds sont tournés */}
      <Part geo={rbox(0.92, 0.24, 2.9, 0.05)} m={R.teak} p={[0, 0.26, 0]} />
      {[[-0.4, -1.38], [-0.4, 1.38], [0.4, -1.38], [0.4, 1.38]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={cyl(0.04, 0.03, 0.14, 10)} m={R.log} p={[x, 0.07, z]} />
      ))}
      {[-1.38, 1.38].map((z) => (
        <Part key={z} geo={rbox(0.92, 0.62, 0.14, 0.05)} m={R.teak} p={[0, 0.36, z]} />
      ))}
      {/* les accoudoirs ont un chapeau plat plus large que le montant */}
      {[-1.38, 1.38].map((z) => (
        <Part key={z} geo={rbox(0.98, 0.04, 0.2, 0.02)} m={R.teak} p={[0, 0.7, z]} castShadow={false} />
      ))}
      <Part geo={rbox(0.1, 0.1, 2.9, 0.04)} m={R.teak} p={[-0.43, 0.84, 0]} />
      {[0.46, 0.6, 0.74].map((y) => (
        <Part key={y} geo={rbox(0.05, 0.07, 2.76, 0.02)} m={R.teak} p={[-0.43, y, 0]} />
      ))}
      {[-1.25, -0.62, 0, 0.62, 1.25].map((z) => (
        <Part key={z} geo={rbox(0.07, 0.4, 0.07, 0.02)} m={R.log} p={[-0.43, 0.6, z]} castShadow={false} />
      ))}
      {/* une latte de façade en teck plus clair, au ras du socle */}
      <Part geo={rbox(0.02, 0.05, 2.7, 0.01)} m={R.log} p={[0.465, 0.3, 0]} castShadow={false} />
      {[-0.66, 0.66].map((z) => (
        <group key={z}>
          <Part geo={SEAT} m={R.plush} p={[0.02, 0.45, z]} />
          <Part geo={BACK} m={R.plush} p={[-0.3, 0.74, z]} rotation-z={-0.13} />
        </group>
      ))}
      <Part geo={MUSTARD} m={R.plush} p={[-0.17, 0.73, -0.98]} rotation={[0.15, 0.2, -0.28]} castShadow={false} />
      <Part geo={RUST} m={R.plush} p={[-0.17, 0.72, 1.0]} rotation={[-0.15, -0.2, -0.28]} castShadow={false} />
      <Part geo={TEAL} m={R.plush} p={[-0.15, 0.7, 0.16]} rotation={[0, 0.1, -0.22]} castShadow={false} />
      <Part geo={PLAID} m={R.plush} p={[0.15, 0.545, 0.93]} castShadow={false} />
    </group>
  )
}
