import { Color, LatheGeometry, Vector2, type BufferGeometry } from 'three'
import { skin } from '../materials'

/** Velours et tissus d'une seule peau (blob) : la couleur vient des sommets. */
export const velour = skin({ roughness: 0.82, clearcoat: 0.04, sheen: 0.85, sheenRoughness: 0.55 })

/** Une pièce tournée : profil [rayon, hauteur] du bas vers le haut ; un profil qui revient vers l'axe est un récipient creux. */
export function turned(pts: [number, number][], seg = 32): BufferGeometry {
  const g = new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), seg)
  g.computeVertexNormals()
  return g
}

const mix = new Color()
/** Fonce une couleur de sommet vers `to` dans les creux (bas du meuble). */
export const shade = (to: number, y0: number, span: number, k = 0.5) => (p: { y: number }, c: Color) => c.lerp(mix.set(to), Math.max(0, Math.min(1, (y0 - p.y) / span)) * k)
