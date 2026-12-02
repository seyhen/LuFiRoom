import { Color } from 'three'
import { blob, box, ell } from '../blob'
import { Batch, Part, SPH, SPH_MID, cyl, rbox, worldUV, type Item } from '../parts'
import { K } from './materials'
import { turned, velour } from './soft'

// Le fauteuil à oreilles, d'une seule peau de velours bordeaux (blob) : une assise gonflée, un dossier haut et bombé, deux oreilles qui
// avancent, deux accoudoirs roulés. Le dossier est capitonné : six boutons creusent le velours en losange. Repère : le pied du fauteuil,
// tourné vers +z (le dossier est derrière, côté -z).
const WINE = 0x8e2f3a, WINE_L = 0xa8404d
const dark = new Color(0x5e1822)
const BODY = blob(
  [
    box([0, 0.34, 0.02], [0.47, 0.14, 0.43], 0.12, { color: WINE }),
    // le coussin d'assise, plus clair, bombé
    box([0, 0.55, 0.08], [0.35, 0.09, 0.34], 0.08, { color: WINE_L, k: 0.06 }),
    // le dossier, un peu penché en arrière
    box([0, 0.97, -0.33], [0.45, 0.52, 0.12], 0.11, { rot: [-0.1, 0, 0], color: WINE }),
    ell([0, 1.46, -0.37], [0.4, 0.1, 0.11], { color: WINE, k: 0.07 }),
    // les oreilles : elles s'avancent de chaque côté de la tête
    ...[-1, 1].map((s) => box([s * 0.4, 1.0, -0.18], [0.07, 0.38, 0.21], 0.06, { rot: [0, s * 0.25, 0], color: WINE, k: 0.07 })),
    // les accoudoirs : un bloc et un rouleau qui dépasse devant, un couvre-bras plus clair
    ...[-1, 1].flatMap((s) => [
      box([s * 0.46, 0.6, 0.0], [0.09, 0.2, 0.41], 0.08, { color: WINE }),
      ell([s * 0.46, 0.8, 0.02], [0.12, 0.09, 0.42], { color: WINE_L, k: 0.06 }),
      ell([s * 0.46, 0.78, 0.43], [0.12, 0.11, 0.06], { color: WINE_L, k: 0.05 }),
    ]),
    // les boutons du capitonnage : des creux dans le dossier (côté pièce)
    ...[[-0.2, 1.15], [0.2, 1.15], [0, 0.98], [-0.2, 0.81], [0.2, 0.81], [0, 0.64]].map(([x, y]) => ell([x, y, -0.2], [0.03, 0.03, 0.025], { op: 'sub', k: 0.025 })),
  ],
  { h: 0.022, k: 0.06, paint: (p, c) => c.lerp(dark, Math.max(0, Math.min(1, (0.3 - p.y) / 0.3)) * 0.5) },
)
// Le pied : une toupie tournée, sur une bague de laiton.
const FOOT = turned([[0.001, 0], [0.04, 0], [0.05, 0.01], [0.055, 0.04], [0.035, 0.08], [0.04, 0.14], [0.05, 0.19], [0.001, 0.2]], 14)
const BUTTONS: Item[] = [[-0.2, 1.15], [0.2, 1.15], [0, 0.98], [-0.2, 0.81], [0.2, 0.81], [0, 0.64]].map(([x, y]) => ({ p: [x, y, -0.19], s: [0.02, 0.02, 0.014], c: 0xe9b948 }))
// Le coussin de velours vert, rond d'angles, et le plaid moutarde (une bande qui épouse l'accoudoir) avec ses franges.
const CUSHION = blob(
  [box([0, 0, 0], [0.19, 0.17, 0.05], 0.045, { color: 0x2f6b58 }), ell([0, 0, 0], [0.17, 0.17, 0.065], { color: 0x2f6b58, k: 0.05 })],
  { h: 0.016, k: 0.04 },
)
const THROW = blob(
  [box([0, 0, 0], [0.14, 0.018, 0.2], 0.015, { color: 0xd9a441 }), box([0.13, -0.12, 0], [0.018, 0.14, 0.2], 0.015, { color: 0xd9a441, k: 0.04 })],
  { h: 0.016, k: 0.04, paint: (p, c) => (Math.abs(Math.abs(p.z) - 0.16) < 0.012 ? c.set(0x8e2f3a) : c) },
)
const FRINGE: Item[] = Array.from({ length: 7 }, (_, i) => ({ p: [0.13, -0.275, -0.17 + i * 0.057], s: [0.008, 0.05, 0.008], c: 0xd9a441 }))

/**
 * Fauteuil à oreilles en velours bordeaux, capitonné, au coin du feu, tourné à moitié vers la cheminée et à moitié vers nous.
 * Un coussin de velours vert, un coussin de tartan, un plaid moutarde sur l'accoudoir, un livre ouvert retourné sur l'autre.
 */
export function Armchair() {
  return (
    <group position={[-1.23, 0, -0.8]} rotation-y={-0.42}>
      {/* pieds tournés */}
      {[[-0.38, -0.34], [0.38, -0.34], [-0.38, 0.36], [0.38, 0.36]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={FOOT} m={K.walnut} p={[x, 0, z]} />
      ))}
      <Part geo={BODY} m={velour} />
      <Batch geo={SPH_MID} m={K.brass} items={BUTTONS} />
      {/* les clous de laiton qui bordent le bas du dossier et de l'assise */}
      <Batch geo={SPH_MID} m={K.brass} items={Array.from({ length: 11 }, (_, i): Item => ({ p: [-0.4 + i * 0.08, 0.22, 0.455], s: 0.014 }))} />
      <Part geo={CUSHION} m={velour} p={[0.14, 0.82, -0.17]} rotation={[-0.15, 0.1, 0.18]} castShadow={false} />
      <Part geo={worldUV(rbox(0.3, 0.3, 0.1, 0.05), 0.45)} m={K.stewart} p={[-0.16, 0.8, -0.14]} rotation={[-0.15, -0.2, -0.2]} castShadow={false} />
      <group position={[0.46, 0.9, 0.08]}>
        <Part geo={THROW} m={velour} rotation-z={0.04} castShadow={false} />
        <Batch geo={cyl(1, 1, 1, 5)} m={K.mustard} items={FRINGE} />
      </group>
      {/* un livre ouvert, retourné sur l'accoudoir droit */}
      <group position={[-0.46, 0.9, 0.12]} rotation-y={0.3}>
        {[-1, 1].map((s) => (
          <Part key={s} geo={rbox(0.12, 0.025, 0.17, 0.01)} m={K.navy} p={[s * 0.055, 0, 0]} rotation-z={-s * 0.32} castShadow={false} />
        ))}
        <Part geo={SPH} m={K.cream} scale={[0.1, 0.008, 0.15]} p={[0, 0.014, 0]} castShadow={false} />
      </group>
    </group>
  )
}
