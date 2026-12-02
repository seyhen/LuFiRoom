import { Color, LatheGeometry, Vector2 } from 'three'
import { blob, box, cone, ell } from '../blob'

/** Une pièce tournée : le profil est une liste de [rayon, hauteur], du bas vers le haut ; le dessus puis l'intérieur si on le prolonge vers le bas. */
export const turn = (profile: [number, number][], seg = 32) => new LatheGeometry(profile.map(([r, y]) => new Vector2(r, y)), seg)

const folds = new Map<string, ReturnType<typeof blob>>()
const c = (n: number) => new Color(n)

/**
 * Une serviette pliée d'une seule peau : un coussin d'éponge bombé, le pli arrondi du côté +x, et la bande tissée peinte sur les
 * sommets (elle suit le pli, pas un volume en plus). Une géométrie par couple de couleurs et de tailles, gardée en cache.
 */
export function foldedTowel(base: number, band: number, w: number, d: number) {
  const key = `${base}|${band}|${w}|${d}`
  let g = folds.get(key)
  if (!g) {
    const bc = c(band), hw = w / 2, hd = d / 2
    g = blob(
      [
        box([0, 0.0225, 0], [hw, 0.0225, hd], 0.02, { color: base }),
        ell([0, 0.03, 0], [hw * 0.9, 0.024, hd * 0.88], { color: base, k: 0.03 }),
        // le pli : un boudin arrondi sur le bord +x
        cone([hw - 0.012, 0.022, -hd + 0.012], [hw - 0.012, 0.022, hd - 0.012], 0.022, 0.022, { color: base, k: 0.02 }),
      ],
      {
        h: 0.014,
        k: 0.03,
        paint: (p, col) => {
          const u = (p.x - hw * 0.28) / 0.026
          if (Math.abs(u) < 1) col.lerp(bc, 0.9 * (1 - u * u * 0.3))
          // le fil tiré de l'ourlet : deux traits plus sombres de chaque côté de la bande
          else if (Math.abs(Math.abs(u) - 1.35) < 0.1) col.multiplyScalar(0.9)
          return col
        },
      },
    )
    folds.set(key, g)
  }
  return g
}
