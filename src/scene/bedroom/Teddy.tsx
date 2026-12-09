import { Color } from 'three'
import { Part } from '../parts'
import { blob, cone, ell, pair } from '../blob'
import { B } from './materials'

// Un gros ours en peluche assis dans le coin de devant, à droite : caramel, ventre et museau crème, nœud papillon rose. D'une seule peau
// molle (blob). Il regarde vers la caméra (la face +x, +z). Pas interactif : c'est le coin qui n'avait rien.
const CARAMEL = 0xd9a066, CREAM = 0xf2d4ac, EAR = 0xf0b6a0, INK = 0x4a3a5a, BOW = 0xf3a6bd
const cream = new Color(CREAM), pad = new Color(EAR), bowC = new Color(BOW)
const BEAR = blob(
  [
    // le corps assis, le ventre rond
    ell([0, 0.34, 0], [0.3, 0.34, 0.27], { color: CARAMEL, k: 0.08 }),
    // la tête, un peu penchée en avant, les oreilles rondes sur les côtés
    ell([0, 0.8, 0.04], [0.26, 0.23, 0.24], { color: CARAMEL, k: 0.08 }),
    pair(ell([0.2, 0.99, 0.0], 0.1, { color: CARAMEL, k: 0.05 }), 'x'),
    pair(ell([0.2, 0.99, 0.05], [0.058, 0.058, 0.04], { op: 'sub', k: 0.02 }), 'x'),
    // le museau, le nez, les yeux
    ell([0, 0.73, 0.22], [0.11, 0.085, 0.09], { color: CREAM, k: 0.05 }),
    ell([0, 0.755, 0.305], [0.034, 0.024, 0.024], { color: INK, k: 0.015 }),
    pair(ell([0.095, 0.82, 0.25], [0.03, 0.036, 0.024], { color: INK, k: 0.012 }), 'x'),
    // les bras posés sur les cuisses, les pattes de devant
    pair(cone([0.26, 0.5, 0.04], [0.35, 0.3, 0.22], 0.095, 0.085, { color: CARAMEL, k: 0.06 }), 'x'),
    pair(ell([0.2, 0.1, 0.2], [0.14, 0.1, 0.2], { color: CARAMEL, k: 0.06 }), 'x'),
    // le nœud papillon
    pair(ell([0.08, 0.53, 0.25], [0.075, 0.048, 0.03], { color: BOW, k: 0.03, rot: [0, 0, 0.3] }), 'x'),
    ell([0, 0.53, 0.265], 0.032, { color: BOW, k: 0.02 }),
  ],
  {
    h: 0.022,
    k: 0.06,
    paint: (p, c) => {
      // le ventre et le dessous des pattes de devant en crème, un peu de rose au bout des pattes
      // le ventre : une tache ovale à bord fondu (pas un pavé qui déborde sur les cuisses : le crème tirait au vert-jaune sur les pattes)
      if (p.z > 0.14) {
        const e = Math.hypot(p.x / 0.19, (p.y - 0.36) / 0.17)
        if (e < 1) c.lerp(cream, 0.8 * (1 - e * e))
      }
      if (p.y < 0.13 && p.z > 0.34) c.lerp(pad, 0.8)
      if (c.r > 0.9 && c.g < 0.7) c.lerp(bowC, 0.1)
      return c
    },
  },
)

/** L'ours en peluche du coin de devant. */
export function Teddy() {
  return <Part geo={BEAR} m={B.plush} p={[2.4, 0, 2.25]} rotation-y={Math.PI / 4} scale={1.2} />
}
