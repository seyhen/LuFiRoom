import { BufferGeometry, LatheGeometry, Vector2 } from 'three'

/** Une pièce tournée : le profil est une liste de [rayon, hauteur], du bas vers le haut ; prolonge-le par le bord puis vers le bas pour avoir l'intérieur. */
export const turn = (profile: [number, number][], seg = 32) => new LatheGeometry(profile.map(([r, y]) => new Vector2(r, y)), seg)

const pots = new Map<string, BufferGeometry>()
/**
 * Un pot de terre cuite tourné, gardé en cache par taille : le pied, le ventre qui s'évase, le gros bourrelet du bord (qui plonge à
 * l'intérieur, de sorte qu'on voit la paroi dedans et la terre en dessous). `r` : rayon du bord, `h` : hauteur. Le sol est à y = 0.
 */
export function potGeo(r: number, h: number, seg = 28): BufferGeometry {
  const key = `${r}|${h}|${seg}`
  let g = pots.get(key)
  if (!g) {
    const P: [number, number][] = [
      [0.001, 0], [0.68, 0], [0.73, 0.03], [0.78, 0.18], [0.87, 0.5], [0.94, 0.8], [0.955, 0.855],
      // le bourrelet : il avance, s'arrondit et revient vers l'intérieur
      [1.08, 0.87], [1.13, 0.915], [1.12, 0.97], [1.07, 1.0], [1.0, 0.99], [0.95, 0.97], [0.92, 0.9],
    ]
    g = turn(P.map(([a, b]) => [a * r, b * h]), seg)
    pots.set(key, g)
  }
  return g
}
