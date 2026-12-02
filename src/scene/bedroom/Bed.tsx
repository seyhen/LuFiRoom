import { Color } from 'three'
import { M } from '../materials'
import { blob, box, cone, ell } from '../blob'
import { Batch, Part, cyl, rbox, type Item } from '../parts'
import { B } from './materials'

const LEGS = [[-2.85, -1.82], [-2.85, 0.42], [-0.35, -1.82], [-0.35, 0.42]]
// Les bosses du nuage qui sert de tête de lit : z, hauteur du centre, rayon sur z, rayon sur y.
const PUFFS = [[-1.8, 0.95, 0.34, 0.32], [-1.27, 1.08, 0.4, 0.38], [-0.7, 1.18, 0.46, 0.44], [-0.13, 1.08, 0.4, 0.38], [0.4, 0.95, 0.34, 0.32]]

// Croissant de lune en peluche, d'une seule peau toute ronde (blob) : un gros galet creusé par un autre, décalé, assez peu pour
// garder un croissant dodu. Sur sa face, une joue rose.
const cheek = new Color(0xf3a6bd)
const moon = blob([ell([0, 0, 0.05], [0.29, 0.29, 0.12], { color: 0xf6d071 }), ell([0.17, 0.06, 0.05], [0.21, 0.21, 0.3], { op: 'sub', k: 0.05 })], {
  h: 0.012,
  k: 0.04,
  paint: (p, c) => {
    if (p.z < 0.1) return c
    const e = Math.hypot(p.x + 0.17, p.y + 0.07)
    if (e < 0.055) c.lerp(cheek, 0.6 * Math.min(1, (0.055 - e) / 0.03))
    return c
  },
})

// La couette, d'une seule peau molle (blob) : un plateau de 4 × 5 carrés matelassés qui gonflent, des pans qui retombent sur les
// côtés et au pied (arrondis là où ils se rejoignent), et le revers roulé, rose, en tête. Repère : le centre du dessus de la couette.
const MINT = 0xa9e1d1, BLUSH = 0xf6c3d3
const white = new Color(0xffffff), seamC = new Color(0x7fc4b2), star = new Color(0xfff6e2)
const PUFFS_Q: [number, number][] = []
for (let i = 0; i < 4; i++) for (let j = 0; j < 5; j++) PUFFS_Q.push([-0.93 + (i + 0.5) * 0.465, -1.24 + (j + 0.5) * 0.496])
const QUILT = blob(
  [
    box([0, 0, 0], [0.93, 0.06, 1.24], 0.05, { color: MINT }),
    ...PUFFS_Q.map(([x, z]) => ell([x, 0.045, z], [0.2, 0.055, 0.21], { color: MINT, k: 0.07 })),
    // les pans : devant (+z, face à la caméra), derrière, et au pied
    box([0.02, -0.15, 1.25], [0.93, 0.2, 0.045], 0.04, { color: MINT, k: 0.06 }),
    box([0.02, -0.15, -1.25], [0.93, 0.2, 0.045], 0.04, { color: MINT, k: 0.06 }),
    box([0.97, -0.15, 0], [0.045, 0.2, 1.24], 0.04, { color: MINT, k: 0.06 }),
    // des plis souples dans le pan de devant, et un ourlet roulé au bas
    ...[-0.7, -0.23, 0.23, 0.7].map((x) => ell([x, -0.16, 1.285], [0.13, 0.17, 0.035], { color: MINT, k: 0.08 })),
    cone([-0.9, -0.34, 1.27], [0.93, -0.34, 1.27], 0.04, 0.04, { color: MINT, k: 0.04 }),
    // le revers roulé
    cone([-0.93, 0.05, -1.27], [-0.93, 0.05, 1.27], 0.12, 0.12, { color: BLUSH, k: 0.03 }),
  ],
  {
    h: 0.03,
    k: 0.05,
    paint: (p, c) => {
      if (c.r > 0.9) return c // le revers rose
      // le dessus : le haut des carrés s'éclaire, les coutures entre eux foncent ; une étoile crème sur un carré sur deux
      if (p.y > 0.04) {
        const t = Math.min(1, Math.max(0, (p.y - 0.062) / 0.04))
        c.lerp(t < 0.12 ? seamC : white, t < 0.12 ? 0.35 : t * 0.32)
        PUFFS_Q.forEach(([x, z], n) => {
          if ((n + (n >> 2)) % 2 === 0 && Math.hypot(p.x - x, p.z - z) < 0.045) c.lerp(star, 0.85)
        })
      } else c.lerp(seamC, Math.min(1, (0.04 - p.y) / 0.4) * 0.5) // les pans foncent vers le bas
      return c
    },
  },
)

// Oreillers gonflés : une boîte très arrondie et un ventre qui la bombe. Debout contre le nuage (lilas, rose) et couchés devant (crème).
const pillow = (r: [number, number, number], color: number) =>
  blob([box([0, 0, 0], r, Math.min(...r) * 0.95, { color }), ell([0, 0, 0], [r[0] * 1.25, r[1] * 0.9, r[2] * 0.88], { color, k: 0.08 })], { h: 0.024, k: 0.06 })
const PILLOW_UP = [pillow([0.12, 0.33, 0.46], 0xcdbcf0), pillow([0.12, 0.33, 0.46], 0xf6c3d3)]
const PILLOW_FLAT = pillow([0.23, 0.085, 0.47], 0xfffaf4)

// Le plaid tricoté jeté en travers du pied du lit : il couvre la couette et retombe au pied, plié en un coude arrondi.
// Des côtes de tricot (bandes plus claires et plus foncées) le long de z.
const knitA = new Color(0xf6bfd0), knitB = new Color(0xeea3ba)
const PLAID_FOLDS = [-1.0, -0.55, -0.1, 0.35, 0.8, 1.15]
const PLAID = blob(
  [
    // le dessus, qui s'affaisse un peu entre deux plis
    box([0, 0, 0], [0.3, 0.035, 1.27], 0.03, { color: 0xf6bfd0 }),
    ...PLAID_FOLDS.map((z) => ell([0.05, 0.02, z], [0.24, 0.04, 0.12], { color: 0xf6bfd0, k: 0.07 })),
    // le pan qui retombe au pied, avec ses plis verticaux et ses franges
    box([0.43, -0.2, 0], [0.032, 0.24, 1.27], 0.03, { color: 0xf6bfd0, k: 0.08 }),
    ...PLAID_FOLDS.map((z) => ell([0.455, -0.2, z], [0.035, 0.22, 0.1], { color: 0xf6bfd0, k: 0.07 })),
  ],
  {
    h: 0.021,
    k: 0.05,
    paint: (p, c) => c.copy(Math.floor((p.z + 3) / 0.09) % 2 ? knitA : knitB).lerp(white, p.y > 0.02 ? 0.1 : 0),
  },
)

// Les franges du plaid : de petits glands crème sous l'ourlet (plus fins que le pas de la peau molle, ils sont à part).
const FRINGE: Item[] = Array.from({ length: 21 }, (_, i) => ({ p: [-0.055, 0.47, -1.92 + i * 0.122], s: [0.018, 0.1, 0.018], c: 0xfff1f5 }))

// La tête de lit nuage, d'une seule peau molle (blob) : un panneau rembourré et cinq bosses qui s'y fondent sans couture, un peu
// plus rosées dans les creux. Repère : le milieu du pied de la tête de lit (z du lit).
const cloudPink = new Color(0xf6e3ec)
const HEADBOARD = blob(
  [
    box([0, 0.85, 0], [0.13, 0.36, 1.24], 0.1, { color: 0xfffaf6 }),
    ...PUFFS.map(([z, y, rz, ry]) => ell([0, y, z + 0.7], [0.14, ry, rz], { color: 0xfffaf6, k: 0.1 })),
  ],
  { h: 0.022, k: 0.08, paint: (p, c) => c.lerp(cloudPink, Math.max(0, Math.min(1, (0.9 - p.y) / 0.5)) * 0.5) },
)

/** Lit : cadre en bois clair, matelas passepoilé, tête de lit nuage, couette matelassée qui retombe, oreillers gonflés, plaid tricoté et lune en peluche. */
export function Bed() {
  return (
    <>
      <Part geo={rbox(2.75, 0.3, 2.5, 0.12)} m={M.woodLight} p={[-1.6, 0.27, -0.7]} />
      {LEGS.map(([x, z]) => (
        <Part key={`${x}${z}`} geo={cyl(0.07, 0.045, 0.16, 16)} m={M.woodLeg} p={[x, 0.08, z]} />
      ))}
      <Part geo={rbox(2.62, 0.32, 2.36, 0.14)} m={M.cream} p={[-1.6, 0.58, -0.7]} />
      {/* le passepoil rose au bas du matelas, devant et au pied */}
      <Part geo={cyl(0.022, 0.022, 2.5, 8)} m={B.blushDeep} p={[-1.6, 0.44, 0.49]} rotation-z={Math.PI / 2} castShadow={false} />
      <Part geo={cyl(0.022, 0.022, 2.26, 8)} m={B.blushDeep} p={[-0.28, 0.44, -0.7]} rotation-x={Math.PI / 2} castShadow={false} />
      {/* tête de lit : un nuage */}
      <Part geo={HEADBOARD} m={B.plush} p={[-2.86, 0, -0.7]} />
      <Part geo={QUILT} m={B.plush} p={[-1.12, 0.82, -0.7]} />
      {/* deux gros oreillers debout contre le nuage, deux couchés devant (sans ombre portée : la couette et le nuage la font déjà, et leur peau fine coûterait cher dans la passe des ombres) */}
      <Part geo={PILLOW_UP[0]} m={B.plush} p={[-2.6, 1.1, -1.25]} rotation-z={0.12} castShadow={false} />
      <Part geo={PILLOW_UP[1]} m={B.plush} p={[-2.6, 1.1, -0.15]} rotation-z={0.12} castShadow={false} />
      {[-1.28, -0.12].map((z, i) => (
        <Part key={z} geo={PILLOW_FLAT} m={B.plush} p={[-2.25, 0.88, z]} rotation={[0, i ? 0.06 : -0.05, 0.18]} castShadow={false} />
      ))}
      <Part geo={moon} m={B.plush} p={[-2.0, 1.0, -0.55]} rotation={[0, Math.PI / 4 + 0.25, 0.35]} />
      <Part geo={PLAID} m={B.plush} p={[-0.5, 0.955, -0.7]} castShadow={false} />
      <Batch geo={cyl(1, 0.6, 1, 8)} m={B.trim} items={FRINGE} />
    </>
  )
}
