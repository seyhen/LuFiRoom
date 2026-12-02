import { LatheGeometry, Vector2, type BufferGeometry } from 'three'

const cache = new Map<string, BufferGeometry>()

/**
 * Une pièce tournée (pot, bouteille, tabouret, thermos…) : `profile` est une suite de [rayon, hauteur] qu'on parcourt du bas vers
 * le haut ; le premier point est sur l'axe pour fermer le fond, le dernier sur l'axe pour fermer le dessus (ou ailleurs, pour un
 * bord ouvert). Mise en cache : à ne jamais transformer sur place (`.clone()` d'abord).
 */
export function turn(profile: [number, number][], seg = 28): BufferGeometry {
  const key = `${seg}|${profile.join(';')}`
  let g = cache.get(key)
  if (!g) {
    g = new LatheGeometry(profile.map(([r, y]) => new Vector2(Math.max(r, 1e-4), y)), seg)
    cache.set(key, g)
  }
  return g
}
