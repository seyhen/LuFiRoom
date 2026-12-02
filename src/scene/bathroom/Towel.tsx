import { Color, type Material, type MeshPhysicalMaterial } from 'three'
import { Part, type V3 } from '../parts'
import { blob, box, cone, ell } from '../blob'
import { B } from './materials'
import { rolledTowel, TOWEL, type TowelName } from './soft'

/** Le nom du coloris d'une serviette d'après son matériau (la teinte vient des sommets d'une peau molle). */
export const towelName = (m: Material): TowelName => (m === B.towelRose ? 'rose' : m === B.towelSage ? 'sage' : m === B.towelPeach ? 'peach' : 'cream')

const drapes = new Map<string, ReturnType<typeof blob>>()
/** La serviette jetée sur la barre : une seule peau (le pli sur la barre, un pan devant, un pan derrière plus court, deux plis creusés). */
function drape(name: TowelName, w: number, drop: number, bar: number, hem: number) {
  const key = `${name}|${w}|${drop}|${bar}|${hem}`
  let g = drapes.get(key)
  if (!g) {
    const t = bar + 0.016, base = TOWEL[name], hc = new Color(hem), back = drop * 0.78
    g = blob(
      [
        cone([-w / 2 + 0.02, -bar, 0], [w / 2 - 0.02, -bar, 0], bar + 0.018, bar + 0.018, { color: base }),
        box([0, -bar - drop / 2, t + 0.012], [w / 2, drop / 2, 0.016], 0.016, { color: base, k: 0.03 }),
        box([0, -bar - back / 2, -t - 0.012], [w / 2, back / 2, 0.016], 0.016, { color: base, k: 0.03 }),
        // deux plis verticaux creusés dans le pan de devant, et le bas qui gondole
        ell([-w * 0.2, -bar - drop * 0.55, t + 0.036], [0.012, drop * 0.34, 0.014], { op: 'sub', k: 0.03 }),
        ell([w * 0.16, -bar - drop * 0.5, t + 0.036], [0.01, drop * 0.3, 0.014], { op: 'sub', k: 0.03 }),
      ],
      {
        h: 0.018,
        k: 0.03,
        pad: 0.03,
        paint: (p, c) => {
          const y = p.y + bar + drop
          if (y > 0.03 && y < 0.09) c.lerp(hc, 0.9)
          else if (y > 0.1 && y < 0.115) c.lerp(hc, 0.5)
          return c
        },
      },
    )
    drapes.set(key, g)
  }
  return g
}

/**
 * Une serviette jetée sur une barre qui court le long de x : le pli qui passe par-dessus, un pan devant, un pan derrière plus court,
 * un liseré de couleur près de l'ourlet. `position` est le dessus de la barre, `drop` la longueur du pan de devant.
 */
export function Towel({ position, width, drop, m, hem = B.trim, bar = 0.016 }: { position: V3; width: number; drop: number; m: Material; hem?: Material; bar?: number }) {
  return (
    <group position={position}>
      <Part geo={drape(towelName(m), width, drop, bar, (hem as MeshPhysicalMaterial).color.getHex())} m={B.soft} castShadow={false} />
    </group>
  )
}

/** Une serviette roulée : un boudin d'éponge, ses deux spirales sur les bouts. `p` est le centre ; l'axe est z. */
export function RolledTowel({ p, r = 0.058, len = 0.26, m, rotY = 0 }: { p: V3; r?: number; len?: number; m: Material; rotY?: number }) {
  return (
    <group position={p} rotation-y={rotY}>
      <Part geo={rolledTowel(towelName(m), r, len)} m={B.soft} castShadow={false} />
    </group>
  )
}
