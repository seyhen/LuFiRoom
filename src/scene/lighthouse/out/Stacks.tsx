import { Color } from 'three'
import { seeded } from '../../../math'
import { blob, box, cone, ell, type Blob } from '../../blob'
import { noise, sstep } from '../../outdoor'

// Les falaises de granit de la côte bretonne, d'un seul volume chacune : une masse large, un pilier qui monte, des épaules et des blocs
// effondrés à son pied, une calotte d'herbe rase et de bruyère. Les strates sont peintes dans les sommets (bandes de gris-bleu et de
// brun), le pied mouillé est plus sombre. Les bosses sont grosses et à moitié noyées : le contour se lit de loin.
// Chaque forme est calculée une fois (au premier passage) et gardée : ce sont des constantes, pas des ressources par visite.

const GRASS = new Color(0x6da15c), HEATHER = new Color(0x8a6a9a), tmp = new Color(), tint = new Color()

/** Peint la roche : strates qui ondulent, pied mouillé plus sombre, `veil` fond le tout vers un bleu pâle (le lointain). */
function paintRock(h: number, seed: number, veil: number) {
  return (p: { x: number; y: number; z: number }, base: Color) => {
    // l'herbe et la bruyère gardent leur couleur (seul un peu de lumière en haut)
    if (base.g > base.r + 0.06) {
      const n = noise(p.x * 1.6 + seed, p.z * 1.6)
      tmp.copy(base).lerp(HEATHER, sstep(0.25, 0.75, n * 0.5 + 0.5) * 0.5)
      return tmp.lerp(tint.setRGB(0.72, 0.8, 0.9), veil * 0.5)
    }
    const n = noise(p.x * 0.9 + seed, p.z * 0.9 - p.y * 0.4) * 1.2
    // strates irrégulières : peu de couches, déformées par le bruit (des cercles réguliers faisaient un sac rayé), plus des blocs verticaux
    const col = noise(p.x * 2.2 + seed * 3, p.z * 2.2 + seed)
    const band = 0.92 + 0.12 * Math.sin((p.y / h) * 11 + n * 5.0 + col * 2.0) + 0.05 * Math.sin((p.y / h) * 29 + col * 4.0) + 0.06 * col
    const wet = 0.62 + 0.38 * sstep(0.0, 0.16 * h, p.y)
    // un peu plus clair sur les faces tournées vers le haut est fait par l'éclairage ; ici seulement la tache de lichen
    const lichen = sstep(0.55, 0.9, noise(p.x * 2.4, p.y * 2.4 + seed) * 0.5 + 0.5) * 0.1
    tmp.copy(base).multiplyScalar(band * wet)
    tmp.r += lichen * 0.5; tmp.g += lichen * 0.6
    return tmp.lerp(tint.setRGB(0.72, 0.8, 0.9), veil * 0.55)
  }
}

const ROCKS = [0x9aa0aa, 0x8a909c, 0xa8a49c].map((c) => new Color(c))

/** Les volumes d'une falaise ordinaire : [w] demi-largeur, [h] hauteur au-dessus de l'eau. */
function cliffParts(seed: number, w: number, h: number): Blob[] {
  const r = seeded(seed), lean = (r() - 0.5) * 0.3 * w
  return [
    box([0, h * 0.34, 0], [w * 0.8, h * 0.5, w * 0.66], w * 0.22, { color: ROCKS[0].getHex(), k: 0.2 }),
    ell([0, h * 0.0, 0], [w, h * 0.3, w * 0.85], { color: ROCKS[0].getHex(), k: 0.4 }),
    cone([w * 0.1, -h * 0.15, 0], [lean, h * 0.82, w * 0.05], w * 0.74, w * 0.4, { color: ROCKS[1].getHex(), k: 0.3 }),
    ell([w * 0.5, h * 0.1, w * 0.2], [w * 0.52, h * 0.42, w * 0.46], { color: ROCKS[2].getHex(), k: 0.35 }),
    ell([-w * 0.52, h * 0.04, -w * 0.25], [w * 0.46, h * 0.3, w * 0.4], { color: ROCKS[0].getHex(), k: 0.35 }),
    ell([w * 0.2, h * 0.02, w * 0.62], [w * 0.34, h * 0.2, w * 0.3], { color: ROCKS[1].getHex(), k: 0.3 }),
    ell([-w * 0.1, h * 0.5, -w * 0.3], [w * 0.3, h * 0.22, w * 0.25], { color: ROCKS[2].getHex(), k: 0.2 }),
    // la calotte d'herbe : large, un peu en retrait du bord, plus une seconde sur l'épaule
    ell([lean, h * 0.8, w * 0.05], [w * 0.4, h * 0.07, w * 0.36], { color: GRASS.getHex(), k: 0.15 }),
    ell([w * 0.5, h * 0.48, w * 0.2], [w * 0.3, h * 0.05, w * 0.28], { color: GRASS.getHex(), k: 0.15 }),
  ]
}

/** Une falaise ordinaire. `cell` : taille de la maille (0,14 de près, 0,28 de loin) ; `veil` 0 à 1 : la brume du lointain. */
export function cliffGeo(seed: number, w: number, h: number, cell: number, veil = 0) {
  return blob(cliffParts(seed, w, h), { h: cell, k: 0.4, pad: 0.1, paint: paintRock(h, seed, veil) })
}

/**
 * La falaise à l'arche, comme à Étretat : un mur de granit long (il court en travers de la vue), percé d'une arche haute que le ciel
 * traverse, et une aiguille à son bout. À poser tournée de 45° (`rotation-y` π/4) pour que l'arche regarde la caméra.
 */
export function archGeo(seed: number, w: number, h: number, cell: number, veil = 0) {
  const parts: Blob[] = [
    ell([0, h * 0.1, 0], [w * 1.35, h * 0.72, w * 0.5], { color: ROCKS[0].getHex(), k: 0.4 }),
    ell([-w * 0.95, h * 0.0, 0], [w * 0.55, h * 0.5, w * 0.46], { color: ROCKS[2].getHex(), k: 0.4 }),
    ell([w * 0.85, h * 0.12, w * 0.05], [w * 0.55, h * 0.58, w * 0.5], { color: ROCKS[1].getHex(), k: 0.4 }),
    ell([w * 0.2, h * 0.0, w * 0.38], [w * 0.5, h * 0.3, w * 0.28], { color: ROCKS[1].getHex(), k: 0.3 }),
    // l'aiguille isolée, un peu penchée, au pied de l'arche
    cone([w * 1.9, -h * 0.2, w * 0.1], [w * 1.86, h * 0.88, w * 0.12], w * 0.36, w * 0.17, { color: ROCKS[2].getHex(), k: 0.25 }),
    ell([w * 1.5, -h * 0.02, w * 0.2], [w * 0.4, h * 0.22, w * 0.34], { color: ROCKS[0].getHex(), k: 0.3 }),
    // l'herbe sur le mur
    ell([-w * 0.05, h * 0.78, 0], [w * 1.05, h * 0.1, w * 0.4], { color: GRASS.getHex(), k: 0.22 }),
    ell([w * 0.9, h * 0.68, w * 0.05], [w * 0.4, h * 0.07, w * 0.38], { color: GRASS.getHex(), k: 0.2 }),
    // l'arche : un ovale qui traverse le mur de part en part, sa base sous l'eau
    ell([w * 0.2, h * 0.05, 0], [w * 0.5, h * 0.4, w * 1.2], { op: 'sub', k: 0.12 }),
  ]
  return blob(parts, { h: cell, k: 0.4, pad: 0.1, paint: paintRock(h, seed, veil) })
}

/** L'îlot du phare : un socle de granit à gradins, un tertre d'herbe où repose la tour, des blocs à son pied. Centré sur la tour. */
export function isletGeo(cell = 0.1) {
  const R = ROCKS.map((c) => c.getHex())
  const parts: Blob[] = [
    ell([0, -0.6, 0], [2.3, 1.05, 2.0], { color: R[0], k: 0.4 }),
    ell([0.2, -0.4, -0.2], [1.7, 0.85, 1.5], { color: R[1], k: 0.4 }),
    ell([-0.9, -0.3, 0.9], [1.1, 0.75, 0.9], { color: R[2], k: 0.35 }),
    ell([1.3, -0.3, 0.9], [0.95, 0.6, 0.8], { color: R[0], k: 0.35 }),
    ell([-1.5, -0.4, -0.6], [0.8, 0.55, 0.7], { color: R[1], k: 0.3 }),
    ell([0.0, 0.36, 0.0], [1.35, 0.24, 1.25], { color: GRASS.getHex(), k: 0.25 }),
    ell([-1.0, 0.1, 0.9], [0.55, 0.12, 0.45], { color: GRASS.getHex(), k: 0.2 }),
  ]
  return blob(parts, { h: cell, k: 0.4, pad: 0.1, paint: paintRock(1.6, 9, 0) })
}

/** Un chalutier : coque bleue à liston rouge, château blanc, mât et mât de charge, d'une seule peau. Proue vers +x. */
export function trawlerGeo() {
  const HULL = 0x2f6f8c, RED = 0xd8404a, WHITE = 0xf4f0e8, IRON = 0x2a2e36
  return blob([
    ell([0, 0.1, 0], [0.9, 0.22, 0.32], { color: HULL, k: 0.12 }),
    cone([0.5, 0.12, 0], [1.12, 0.3, 0], 0.22, 0.05, { color: HULL, k: 0.1 }),
    ell([-0.7, 0.14, 0], [0.3, 0.2, 0.3], { color: HULL, k: 0.12 }),
    ell([0, 0.3, 0], [0.9, 0.04, 0.34], { color: RED, k: 0.06 }),
    ell([-0.35, 0.44, 0], [0.3, 0.17, 0.22], { color: WHITE, k: 0.08 }),
    ell([-0.35, 0.58, 0], [0.22, 0.06, 0.2], { color: RED, k: 0.05 }),
    cone([0.25, 0.3, 0], [0.25, 1.0, 0], 0.03, 0.02, { color: IRON, k: 0.04 }),
    cone([0.25, 0.8, 0], [0.8, 0.45, 0], 0.016, 0.014, { color: IRON, k: 0.03 }),
    cone([-0.35, 0.58, 0], [-0.35, 0.95, 0], 0.025, 0.018, { color: IRON, k: 0.03 }),
  ], { h: 0.025, k: 0.08 })
}
