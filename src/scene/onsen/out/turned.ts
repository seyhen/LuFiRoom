import { LatheGeometry, Vector2, type BufferGeometry } from 'three'

/**
 * Une pièce tournée : le profil est une liste [rayon, hauteur] du bas vers le haut (le rayon 0 est ramené à 0,0001 pour fermer le
 * fond). Un pied de table ventru, un balustre, un tonneau, un plateau à lèvre : tout ce qui est rond se fait ainsi.
 */
export const lathe = (pts: [number, number][], seg = 32): BufferGeometry => new LatheGeometry(pts.map(([r, y]) => new Vector2(Math.max(r, 0.0001), y)), seg)
