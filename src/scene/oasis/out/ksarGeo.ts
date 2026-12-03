import { BufferGeometry, Color, Float32BufferAttribute, LatheGeometry, Shape, ShapeGeometry, Vector2 } from 'three'
import { sstep } from '../../outdoor'

// Les formes de terre du ksar : toutes tournées (`LatheGeometry`) puis passées en carré arrondi (une tour de pisé a des arêtes molles, jamais
// vives), la couleur dans les sommets (le pied poudré de sable, le haut plus clair) et des UV en mètres pour la tuile de pisé (`ksarTex.ts`).
// Aucune géométrie partagée n'est transformée : chaque appel en fabrique une neuve.

const SAND = new Color(0xe0c08c)

export interface TowerSpec {
  /** Demi-côtés au pied et au sommet du fût (x, z). */
  rx: number
  rz: number
  /** Rapport du demi-côté du sommet à celui du pied (0,8 : une tour qui s'effile). */
  taper?: number
  h: number
  /** Exposant du carré arrondi : 2 un cylindre, 4 un carré mou, 8 une boîte aux arêtes à peine adoucies. */
  p?: number
  /** Teinte du pisé (multiplie la texture). */
  tone?: number
  /** Parapet : hauteur de la couronne (0 : pas de parapet, un toit plat). */
  parapet?: number
}

/** Un fût de ksar : pied évasé, corps effilé qui se creuse un peu, corniche en saillie, parapet creux (ou toit plat). L'origine est au pied (y = 0), le pied s'enterre de 0,4. */
export function tower(s: TowerSpec): BufferGeometry {
  const { rx, rz, taper = 0.82, h, p = 4.5, tone = 0xffffff, parapet = 0.22 } = s
  const body: [number, number][] = []
  const N = 7
  for (let i = 0; i <= N; i++) {
    const t = i / N
    // un fût qui rentre vers le haut, avec une légère panse
    body.push([1 - (1 - taper) * t + 0.025 * Math.sin(t * Math.PI), t * h])
  }
  const top = body[body.length - 1][0]
  const prof: [number, number][] = [[0, -0.4], [1.14, -0.4], [1.14, 0.0], [1.07, 0.16], ...body.slice(0, -1).filter((_, i) => i > 0)]
  prof.push([top, h - 0.2])
  // la corniche : un bourrelet qui déborde puis la paroi du parapet
  prof.push([top * 1.04, h - 0.1], [top * 1.05, h + 0.04])
  if (parapet > 0) prof.push([top * 1.04, h + parapet], [top * 0.9, h + parapet], [top * 0.88, h + 0.02], [0, h + 0.02])
  else prof.push([top * 0.9, h + 0.09], [0, h + 0.1])
  const g = new LatheGeometry(prof.map(([r, y]) => new Vector2(r, y)), 56)
  const pos = g.attributes.position, uv = g.attributes.uv, col: number[] = []
  const tc = new Color(tone), c = new Color()
  // le périmètre moyen décide du nombre de tuiles autour (entier : la couture tombe sur la coupe de la tuile)
  const per = Math.max(1, Math.round((4 * (rx + rz)) / 1.6 / 2) * 2)
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), z = pos.getZ(i), y = pos.getY(i)
    const r = Math.hypot(x, z), th = Math.atan2(z, x)
    // carré arrondi : on ramène le rayon (cercle) sur la superellipse |x|^p + |z|^p = r^p
    const k = (Math.abs(Math.cos(th)) ** p + Math.abs(Math.sin(th)) ** p) ** (-1 / p)
    pos.setXYZ(i, Math.cos(th) * r * k * rx, y, Math.sin(th) * r * k * rz)
    uv.setXY(i, ((th + Math.PI) / (Math.PI * 2)) * per, y / 3.2)
    // le sable remonte sur le pied, le haut est un peu plus clair
    c.copy(tc).multiplyScalar(0.9 + 0.13 * sstep(0, h, y))
    c.lerp(SAND, 0.5 * sstep(0.9, -0.1, y))
    col.push(c.r, c.g, c.b)
  }
  g.setAttribute('color', new Float32BufferAttribute(col, 3))
  g.computeVertexNormals()
  return g
}

/** Un dôme blanchi (le marabout, le toit du minaret) : une demi-sphère un peu élancée, un bouton en haut. Origine à la base du dôme. */
export function dome(r: number, tall = 0.82): BufferGeometry {
  const pts: Vector2[] = []
  for (let i = 0; i <= 12; i++) {
    const a = (i / 12) * (Math.PI / 2)
    pts.push(new Vector2(Math.cos(a) * r, Math.sin(a) * r * tall))
  }
  pts.push(new Vector2(r * 0.07, r * tall + r * 0.06), new Vector2(r * 0.07, r * tall + r * 0.22), new Vector2(0, r * tall + r * 0.3))
  pts.unshift(new Vector2(0, -0.05))
  const g = new LatheGeometry(pts, 32)
  g.computeVertexNormals()
  return g
}

/** Une arche pleine (porte, niche) à plat, tournée vers +z : largeur `w`, hauteur `h`, le pied à y = 0. */
export function arch(w: number, h: number): BufferGeometry {
  const s = new Shape(), r = w / 2
  s.moveTo(-r, 0)
  s.lineTo(-r, h - r)
  s.absarc(0, h - r, r, Math.PI, 0, true)
  s.lineTo(r, 0)
  s.closePath()
  return new ShapeGeometry(s, 10)
}
