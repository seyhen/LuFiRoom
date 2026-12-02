import { LatheGeometry, Vector2, type BufferGeometry } from 'three'

/** Une pièce tournée : profil [rayon, hauteur] du bas vers le haut ; un profil qui revient vers l'axe est un récipient creux. */
export function turned(pts: [number, number][], seg = 32): BufferGeometry {
  const g = new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), seg)
  g.computeVertexNormals()
  return g
}
