import { BufferGeometry, Color, LatheGeometry, Vector2 } from 'three'
import { blob, box, cone, ell } from '../blob'

/** Une pièce tournée : le profil est une liste de [rayon, hauteur], du bas vers le haut. */
export const turn = (profile: [number, number][], seg = 32) => new LatheGeometry(profile.map(([r, y]) => new Vector2(r, y)), seg)

const cache = new Map<string, BufferGeometry>()
const once = (key: string, make: () => BufferGeometry) => {
  let g = cache.get(key)
  if (!g) cache.set(key, (g = make()))
  return g
}

export const TOWEL = { rose: 0xeeb0bc, sage: 0xa9c9ac, cream: 0xf4ead8, peach: 0xf2b99a } as const
const LINE = { rose: 0xfbe6e6, sage: 0xeef4e6, cream: 0xe6a9b6, peach: 0xfdf1e2 } as const
export type TowelName = keyof typeof TOWEL

/** Une serviette éponge pliée : un coussin bombé, le pli arrondi sur +x, un liseré tissé peint près du pli. Le dessous est à y = 0. */
export function foldedTowel(name: TowelName, w: number, d: number, th: number) {
  return once(`fold|${name}|${w}|${d}|${th}`, () => {
    const base = TOWEL[name], line = new Color(LINE[name]), hw = w / 2, hd = d / 2, hh = th / 2
    return blob(
      [
        box([0, hh, 0], [hw, hh, hd], Math.min(hh, 0.03), { color: base }),
        ell([0, hh * 1.1, 0], [hw * 0.92, hh * 1.05, hd * 0.9], { color: base, k: 0.04 }),
        cone([hw - hh, hh, -hd + hh], [hw - hh, hh, hd - hh], hh, hh, { color: base, k: 0.02 }),
      ],
      {
        h: 0.02,
        k: 0.03,
        paint: (p, c) => {
          const u = (p.x - hw * 0.5) / 0.022
          if (Math.abs(u) < 1) c.lerp(line, 0.85)
          else if (Math.abs(Math.abs(u) - 1.4) < 0.12) c.multiplyScalar(0.92)
          return c
        },
      },
    )
  })
}

/** Une serviette roulée, l'axe le long de z, centrée : le boudin d'éponge et, sur chaque bout, la spirale du rouleau (peinte, deux tons). */
export function rolledTowel(name: TowelName, r: number, len: number) {
  return once(`roll|${name}|${r}|${len}`, () => {
    const base = TOWEL[name], alt = new Color(LINE[name]).lerp(new Color(base), 0.5)
    return blob(
      [cone([0, 0, -len / 2 + r * 0.6], [0, 0, len / 2 - r * 0.6], r, r, { color: base }), ell([0, 0, 0], [r * 1.02, r * 1.02, len / 2], { color: base, k: 0.03 })],
      {
        h: Math.max(0.018, r * 0.3),
        k: 0.03,
        paint: (p, c) => {
          if (Math.abs(p.z) > len / 2 - r * 0.45) {
            const rad = Math.hypot(p.x, p.y), a = Math.atan2(p.y, p.x)
            if (Math.sin(a + rad * 70) > 0.1) c.lerp(alt, 0.85)
          }
          return c
        },
      },
    )
  })
}
