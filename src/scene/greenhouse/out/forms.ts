import { BufferGeometry, Color, LatheGeometry, SphereGeometry, Vector2 } from 'three'
import { blob, cone, ell, type Blob } from '../../blob'

// Les formes molles du parc, d'une seule peau (`blob`) : les arbres, les haies taillées, les buis en pagode et les massifs. Une masse se lit
// par sa silhouette : plusieurs gros volumes de tailles inégales qui se recouvrent, un contour qui ondule, un dessus plus clair que le dessous
// (couleur des sommets) ; jamais une boule lisse ni un tas de petites bulles. Chaque forme se calcule une fois, à la première visite.

const mix = (a: number, b: number, t: number) => a + (b - a) * Math.min(1, Math.max(0, t))
const tmp = new Color(), top = new Color()

/** Le dessus s'éclaircit et se dore un peu, le dessous et les creux restent profonds : `y0` le bas de la masse, `y1` le haut. */
function lit(y0: number, y1: number, light: number, gain = 0.5) {
  top.setHex(light)
  return (p: { y: number }, base: Color) => base.lerp(tmp.copy(top), mix(0, gain, (p.y - y0) / (y1 - y0)))
}

const DEEP = new Color(0x2c5a3a), GLINT = new Color(0xd2e89a)
/**
 * Le feuillage vu de près : des paquets de feuilles peints sur le houppier (un bruit de plages de 25 à 50 cm : des creux sombres entre les
 * paquets, des plages dorées là où le soleil les touche), sans un triangle de plus. Le houppier lisse se lit alors comme un arbre feuillu.
 */
function leafy(inner: (p: { x: number; y: number; z: number }, base: Color) => Color, amount = 0.5) {
  return (p: { x: number; y: number; z: number }, base: Color) => {
    inner(p, base)
    if (p.y < 1.2) return base // le tronc garde son écorce
    const a = Math.sin(p.x * 5.1 + p.z * 3.3) * Math.sin(p.y * 4.7 + p.x * 2.1) + Math.sin(p.z * 6.2 - p.y * 3.9) * 0.6
    if (a < -0.25) base.lerp(DEEP, Math.min(1, -a * amount))
    else if (a > 0.45) base.lerp(GLINT, Math.min(1, (a - 0.45) * amount * 0.9))
    return base
  }
}

const cache = new Map<string, BufferGeometry>()
const memo = (key: string, make: () => BufferGeometry) => {
  let g = cache.get(key)
  if (!g) cache.set(key, (g = make()))
  return g
}
/** À rendre au démontage de la scène : les formes sont refaites à la visite suivante. */
export function disposeForms() {
  cache.forEach((g) => g.dispose())
  cache.clear()
}

const BARK = 0x6a5042

/** Un chêne de parc : tronc court et fort qui se fend, un houppier de six ou sept gros volumes, plus larges que hauts. Pied à y = 0, rayon du houppier ~1,6. */
export function oakGeo(v: number) {
  return memo(`oak${v}`, () => {
    const s = v % 2 ? -1 : 1, G0 = [0x3f7a4c, 0x4f8a50, 0x437648][v % 3], G1 = [0x5f9a55, 0x6aa458, 0x58944f][v % 3]
    const parts: Blob[] = [
      cone([0, 0, 0], [0.04 * s, 1.3, 0], 0.34, 0.2, { color: BARK, k: 0.1 }),
      cone([0.02, 0.9, 0], [0.8 * s, 1.75, 0.2], 0.13, 0.08, { color: BARK, k: 0.1 }),
      cone([0.02, 1.0, 0], [-0.7 * s, 1.7, -0.25], 0.12, 0.07, { color: BARK, k: 0.1 }),
      ell([0.0, 2.15, 0.0], [1.3, 0.95, 1.2], { color: G0, k: 0.3 }),
      ell([1.05 * s, 1.85, 0.35], [0.95, 0.72, 0.9], { color: G1, k: 0.3 }),
      ell([-1.05 * s, 2.0, -0.3], [1.0, 0.78, 0.95], { color: G0, k: 0.3 }),
      ell([0.2 * s, 2.95, -0.35], [0.9, 0.62, 0.85], { color: G1, k: 0.3 }),
      ell([-0.35 * s, 2.75, 0.75], [0.7, 0.55, 0.65], { color: G0, k: 0.3 }),
      ell([0.85 * s, 2.7, -0.8], [0.62, 0.5, 0.58], { color: G1, k: 0.3 }),
      ell([-1.55 * s, 1.55, 0.45], [0.55, 0.42, 0.5], { color: G0, k: 0.3 }),
    ]
    return blob(parts, { h: 0.12, k: 0.3, paint: leafy(lit(1.2, 3.5, 0xc8e08a, 0.55)), pad: 0.1 })
  })
}

/** Un peuplier d'Italie : une flamme étroite et haute, quelques lobes empilés qui se décalent, jamais un cairn de boules. Pied à y = 0. */
export function poplarGeo(v: number) {
  return memo(`poplar${v}`, () => {
    const G0 = [0x3a7048, 0x2f6244][v % 2], G1 = 0x5a9a50
    const parts: Blob[] = [
      cone([0, 0, 0], [0, 1.0, 0], 0.16, 0.12, { color: BARK }),
      ell([0.0, 1.5, 0.0], [0.62, 0.8, 0.58], { color: G0, k: 0.3 }),
      ell([0.1, 2.35, -0.05], [0.7, 0.85, 0.64], { color: G1, k: 0.3 }),
      ell([-0.08, 3.25, 0.04], [0.62, 0.85, 0.58], { color: G0, k: 0.3 }),
      ell([0.04, 4.1, 0.0], [0.5, 0.8, 0.46], { color: G1, k: 0.3 }),
      cone([0.0, 4.5, 0.0], [0.0, 5.3, 0.0], 0.34, 0.06, { color: G0, k: 0.25 }),
    ]
    return blob(parts, { h: 0.1, k: 0.3, paint: leafy(lit(1.0, 5.2, 0xb8dc86, 0.55), 0.4), pad: 0.1 })
  })
}

/**
 * Une haie taillée de `len` de long : un cœur bas et large, et dessus une rangée de bosses inégales (de grosses boules de buis dont le haut
 * ondule), plus claires en haut. Pied à y = 0, longue le long de x, large de 0,7.
 */
export function hedgeGeo(len: number, seed = 0) {
  return memo(`hedge${len}|${seed}`, () => {
    const D = 0x3f7a4e, L = 0x5e9a58
    const n = Math.max(3, Math.round(len / 0.78))
    const parts: Blob[] = [{ t: 'box', c: [0, 0.3, 0], r: [len / 2 - 0.12, 0.3, 0.3], round: 0.22, color: D, k: 0.1 }]
    for (let i = 0; i < n; i++) {
      const t = (i + 0.5) / n, x = (t - 0.5) * (len - 0.5), w = 0.4 + 0.07 * ((i * 5 + seed) % 3), h = 0.3 + 0.08 * ((i * 3 + seed) % 4)
      parts.push(ell([x, 0.5 + 0.06 * ((i + seed) % 3), 0.02 * (i % 2 ? 1 : -1)], [w + 0.08, h, 0.34], { color: i % 2 ? L : D, k: 0.16 }))
    }
    return blob(parts, { h: 0.08, k: 0.16, paint: lit(0.1, 1.0, 0x9cc66e, 0.6), pad: 0.08 })
  })
}

/** Un buis en pagode : trois étages qui rétrécissent et une boule au sommet, sur un fût. Pied à y = 0, 1,5 de haut. */
export function pagodaGeo() {
  return memo('pagoda', () => {
    const D = 0x3f7a4e, L = 0x5e9a58
    const parts: Blob[] = [
      cone([0, 0, 0], [0, 0.45, 0], 0.07, 0.06, { color: BARK }),
      ell([0, 0.62, 0], [0.5, 0.26, 0.5], { color: D, k: 0.1 }),
      ell([0, 0.98, 0], [0.38, 0.23, 0.38], { color: L, k: 0.1 }),
      ell([0, 1.3, 0], [0.26, 0.2, 0.26], { color: D, k: 0.1 }),
      ell([0, 1.55, 0], [0.16, 0.16, 0.16], { color: L, k: 0.1 }),
    ]
    return blob(parts, { h: 0.045, k: 0.08, paint: lit(0.4, 1.7, 0xa8cc78, 0.5), pad: 0.05 })
  })
}

/** Un massif de plantes à fleurs : un monticule de feuillage de cinq ou six bosses inégales (les fleurs se posent dessus à part). Pied à y = 0. */
export function moundGeo(w: number, d: number, seed = 0) {
  return memo(`mound${w}|${d}|${seed}`, () => {
    const D = 0x3f7a4e, L = 0x5e9a58
    const parts: Blob[] = [{ t: 'box', c: [0, 0.1, 0], r: [w / 2 - 0.1, 0.1, d / 2 - 0.1], round: 0.1, color: D, k: 0.1 }]
    const n = Math.round(w * d * 1.6) + 3
    for (let i = 0; i < n; i++) {
      const u = ((i * 0.7549 + seed * 0.31) % 1) - 0.5, t = ((i * 0.5698 + 0.17) % 1) - 0.5
      const r = 0.2 + 0.07 * ((i * 7 + seed) % 4)
      parts.push(ell([u * (w - 0.4), 0.14 + 0.05 * (i % 3), t * (d - 0.4)], [r * 1.15, r * 0.85, r * 1.15], { color: i % 2 ? L : D, k: 0.1 }))
    }
    return blob(parts, { h: 0.07, k: 0.1, paint: lit(0, 0.4, 0x9cc66e, 0.5), pad: 0.06 })
  })
}

/** Un fût de lampadaire de fonte (pied cannelé, bagues, colonne qui s'effile, collerette), tourné. Pied à y = 0, 2,3 de haut. */
export function lampPostGeo() {
  return memo('lamppost', () => {
    const P: [number, number][] = [
      [0, 0], [0.17, 0], [0.19, 0.03], [0.17, 0.07], [0.14, 0.1], [0.15, 0.2], [0.11, 0.34], [0.085, 0.42], [0.1, 0.46], [0.065, 0.5], [0.05, 0.56],
      [0.045, 1.4], [0.052, 1.46], [0.08, 1.5], [0.05, 1.54], [0.04, 1.62], [0.04, 2.2], [0.075, 2.26], [0.1, 2.3], [0, 2.3],
    ]
    return new LatheGeometry(P.map(([r, y]) => new Vector2(r, y)), 14)
  })
}

/** La lanterne de verre du lampadaire : un fût à pans qui s'évase vers le haut. Centre à y = 0. */
export function lanternGeo() {
  return memo('lantern', () => new LatheGeometry([[0, -0.15], [0.06, -0.15], [0.1, -0.12], [0.14, 0.12], [0.145, 0.15], [0, 0.15]].map(([r, y]) => new Vector2(r, y)), 6))
}
/** Le chapeau de la lanterne : un toit pointu un peu cintré, un bouton. Pied à y = 0. */
export function lampCapGeo() {
  return memo('lampcap', () => new LatheGeometry([[0, 0.3], [0.025, 0.24], [0.05, 0.14], [0.12, 0.06], [0.2, 0.0], [0.17, -0.02], [0, -0.02]].map(([r, y]) => new Vector2(r, y)), 6))
}

/** Un balustre de pierre tourné (pied, ventre, col, chapiteau). Pied à y = 0, 0,7 de haut. */
export function balusterGeo() {
  return memo('baluster', () => {
    const P: [number, number][] = [[0, 0], [0.1, 0], [0.1, 0.05], [0.07, 0.09], [0.1, 0.18], [0.115, 0.3], [0.09, 0.42], [0.055, 0.5], [0.05, 0.58], [0.085, 0.62], [0.09, 0.7], [0, 0.7]]
    return new LatheGeometry(P.map(([r, y]) => new Vector2(r, y)), 10)
  })
}

/** Une urne de jardin tournée : pied, panse ronde, col, lèvre. Pied à y = 0, 0,55 de haut. */
export function urnGeo() {
  return memo('urn', () => {
    const P: [number, number][] = [[0, 0], [0.16, 0], [0.18, 0.03], [0.1, 0.08], [0.09, 0.14], [0.2, 0.24], [0.27, 0.34], [0.24, 0.44], [0.17, 0.5], [0.2, 0.53], [0.3, 0.55], [0.26, 0.58], [0, 0.56]]
    return new LatheGeometry(P.map(([r, y]) => new Vector2(r, y)), 18)
  })
}

/** Une sphère basse définition pour les fleurs et les boutons : 8 x 6, 80 triangles. */
export const BUD = new SphereGeometry(1, 8, 6)
