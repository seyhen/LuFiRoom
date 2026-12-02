import { Color } from 'three'
import { blob, box, ell } from '../blob'
import { Part, SPH } from '../parts'
import { skin } from '../materials'
import { C } from './materials'

// Un pouf de grosse maille, d'une seule peau molle : le corps rond, aplati sous le poids, creusé d'un pli sur le dessus. Côtes verticales de
// tricot (peintes), une bande canneberge en ceinture, un pompon au centre.
const CREAM = 0xf4e4cf, RIB = new Color(0xdcc6a8), CRAN = new Color(0xd25c72), tmp = new Color()
const POUF = blob(
  [
    box([0, 0, 0], [0.34, 0.19, 0.34], 0.17, { color: CREAM }),
    ell([0, 0.01, 0], [0.355, 0.17, 0.355], { color: CREAM, k: 0.06 }),
    ell([0, 0.2, 0], [0.12, 0.05, 0.12], { op: 'sub', k: 0.06 }),
  ],
  {
    h: 0.024,
    k: 0.05,
    paint: (p, c) => {
      const a = Math.atan2(p.z, p.x), rib = 0.5 + 0.5 * Math.sin(a * 34)
      if (Math.abs(p.y + 0.0) < 0.04 && Math.hypot(p.x, p.z) > 0.25) return c.copy(tmp.copy(CRAN).lerp(RIB, rib * 0.25))
      return c.lerp(RIB, rib * 0.55 * Math.min(1, Math.hypot(p.x, p.z) / 0.2))
    },
  },
)
const knit = skin({ roughness: 0.9, clearcoat: 0.03, sheen: 0.7 })

/** Pouf en grosse maille au bord du tapis. */
export function Pouf() {
  return (
    <group position={[1.2, 0.19, 0.95]} rotation-y={0.4}>
      <Part geo={POUF} m={knit} />
      {/* le pompon de laine au creux du dessus */}
      <Part geo={SPH} m={C.wool} scale={[0.06, 0.05, 0.06]} p={[0, 0.17, 0]} castShadow={false} />
    </group>
  )
}
