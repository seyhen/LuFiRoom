import { LatheGeometry, Vector2 } from 'three'
import { TAU } from '../../math'
import { M } from '../materials'
import { Part, SPH, cyl } from '../parts'
import { blob, box, cone, ell } from '../blob'
import { B } from './materials'

// La chaise de bureau, sculptée d'une seule peau par pièce (blob) : une assise et un dossier moulés et rembourrés, roses ; deux
// accoudoirs prune aux manchettes molles ; un piètement en étoile qui s'effile vers ses roulettes. Repère : le pied de la chaise.
// La personne qui s'y assoit regarde le bureau (-z) : la caméra voit le dos du dossier et le côté droit.
const PINK = 0xf3afc6, PINK_DEEP = 0xe58aa8, PLUM = 0x4a3a5a, BUTTER = 0xf6d071

const SEAT = blob(
  [
    box([0, 0.66, 0], [0.38, 0.06, 0.35], 0.06, { color: PINK_DEEP }),
    ell([0, 0.71, -0.02], [0.36, 0.07, 0.33], { color: PINK, k: 0.06 }),
    // le dossier : une coque un peu inclinée, bombée devant, avec une bosse lombaire
    box([0, 1.2, 0.36], [0.35, 0.4, 0.055], 0.055, { rot: [0.1, 0, 0], color: PINK_DEEP }),
    ell([0, 1.18, 0.32], [0.33, 0.38, 0.06], { rot: [0.1, 0, 0], color: PINK, k: 0.05 }),
    ell([0, 0.98, 0.31], [0.28, 0.1, 0.06], { color: PINK, k: 0.06 }),
  ],
  { h: 0.02, k: 0.04 },
)

// la tige qui relie l'assise au dossier, les accoudoirs, le moyeu et les cinq branches du piètement
const FEET = [0, 1, 2, 3, 4].map((i) => (i / 5) * TAU + 0.3)
const FRAME = blob(
  [
    cone([0, 0.62, 0.22], [0, 0.9, 0.38], 0.035, 0.03, { color: PLUM }),
    ...[1, -1].flatMap((s) => [
      cone([s * 0.36, 0.66, 0.1], [s * 0.38, 0.9, 0.08], 0.03, 0.026, { color: PLUM }),
      box([s * 0.38, 0.92, 0.02], [0.05, 0.03, 0.2], 0.028, { color: PLUM, k: 0.03 }),
    ]),
    // le vérin : une gaine large, puis la tige
    cone([0, 0.14, 0], [0, 0.42, 0], 0.06, 0.052, { color: PLUM }),
    cone([0, 0.42, 0], [0, 0.62, 0], 0.035, 0.035, { color: PLUM }),
    ...FEET.map((a) => cone([0, 0.12, 0], [Math.cos(a) * 0.34, 0.08, Math.sin(a) * 0.34], 0.05, 0.028, { color: PLUM, k: 0.04 })),
  ],
  { h: 0.018, k: 0.03 },
)

// un petit coussin jaune posé de travers sur l'assise, et les manchettes roses des accoudoirs
const CUSHION = blob([box([0, 0, 0], [0.24, 0.04, 0.22], 0.04, { color: BUTTER }), ell([0, 0.015, 0], [0.22, 0.05, 0.2], { color: BUTTER, k: 0.05 })], { h: 0.014 })
const PAD = blob([box([0, 0, 0], [0.045, 0.025, 0.17], 0.025, { color: PINK }), ell([0, 0.012, 0], [0.04, 0.03, 0.15], { color: PINK, k: 0.03 })], { h: 0.012 })

// Le tapis rond sous la chaise : un disque de laine rose pâle au bord épais, qui protège le parquet des roulettes.
const MAT = new LatheGeometry([[0.001, 0.006], [0.62, 0.006], [0.68, 0.022], [0.7, 0.04], [0.66, 0.05], [0.6, 0.04], [0.001, 0.034]].map(([r, y]) => new Vector2(r, y)), 40)
MAT.computeVertexNormals()

/** Chaise de bureau à roulettes : assise et dossier rembourrés, accoudoirs, coussin, piètement en étoile. */
export function Chair() {
  return (
    <group position={[1.55, 0, -1.6]}>
      <Part geo={MAT} m={B.blush} p={[0, 0.0, 0.05]} castShadow={false} />
      <Part geo={SEAT} m={B.plush} />
      <Part geo={FRAME} m={B.vinyl} />
      {[1, -1].map((s) => (
        <Part key={s} geo={PAD} m={B.plush} p={[s * 0.38, 0.955, 0.02]} castShadow={false} />
      ))}
      <Part geo={CUSHION} m={B.plush} p={[0, 0.8, -0.04]} rotation-y={0.2} />
      {/* les roulettes : une boule et sa chape */}
      {FEET.map((a) => (
        <group key={a} position={[Math.cos(a) * 0.36, 0, Math.sin(a) * 0.36]}>
          <Part geo={SPH} m={M.plum} scale={0.042} p={[0, 0.042, 0]} />
          <Part geo={cyl(0.02, 0.026, 0.05, 10)} m={M.ink} p={[0, 0.085, 0]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}
