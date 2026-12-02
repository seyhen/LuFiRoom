import { Color, LatheGeometry, Vector2, type BufferGeometry } from 'three'
import { blob, box, ell, type Blob } from '../blob'
import { skin } from '../materials'

/** Les formes molles du bungalow (coussins, matelas, plaids, poufs) : une seule peau, la couleur vient des sommets. */
export const soft = skin({ roughness: 0.88, clearcoat: 0.04, sheen: 0.55 })

/** Une pièce tournée : profil [rayon, hauteur] du bas vers le haut, du centre vers le bord (les normales sortent). */
export function turned(pts: [number, number][], seg = 32): BufferGeometry {
  const g = new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), seg)
  g.computeVertexNormals()
  return g
}

const A = new Color(), B2 = new Color()

/** Des rayures : `band` de large le long de l'axe, deux couleurs. */
export const stripes = (axis: 'x' | 'y' | 'z', band: number, a: number, b: number) => (p: { x: number; y: number; z: number }, c: Color) => {
  const i = Math.floor((p[axis] + 10) / band) % 2
  return c.copy(i ? A.set(a) : B2.set(b))
}

/**
 * Un coussin dodu, centré à l'origine, de `w × h × d` (le plus mince en y pour un coussin posé à plat) : un bloc rond,
 * un ventre gonflé au milieu et deux coins tirés.
 */
export function pillow(w: number, h: number, d: number, color: number, o: { paint?: (p: { x: number; y: number; z: number }, c: Color) => Color; button?: boolean; hq?: number } = {}) {
  const rx = w / 2, ry = h / 2, rz = d / 2, m = Math.min(rx, ry, rz)
  const parts: Blob[] = [
    box([0, 0, 0], [rx, ry * 0.8, rz], m * 0.7, { color }),
    ell([0, 0, 0], [rx * 0.82, ry, rz * 0.82], { color, k: 0.05 }),
    ...[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => ell([sx * rx * 0.86, 0, sz * rz * 0.86], [rx * 0.16, ry * 0.5, rz * 0.16], { color, k: 0.04 })),
  ]
  return blob(parts, { h: o.hq ?? 0.018, k: 0.05, paint: o.paint ? (p, c) => o.paint!(p, c) : undefined })
}
