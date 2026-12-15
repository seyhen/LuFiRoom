import { blob, box, ell } from '../blob'
import { preloadGlb, useGlbSkin } from '../glb'
import { Batch, Part, SPH, SPH_MID, cyl, rbox, worldUV, type Item } from '../parts'
import { K } from './materials'
import { useMemo } from 'react'
import { skin } from '../materials'
import { turned, velour } from './soft'

// Le fauteuil à oreilles, d'une seule peau de velours bordeaux (blob) : une assise gonflée, un dossier haut et bombé, deux oreilles qui
// avancent, deux accoudoirs roulés. Le dossier est capitonné : six boutons creusent le velours en losange. Repère : le pied du fauteuil,
// tourné vers +z (le dossier est derrière, côté -z).
// Le pied : une toupie tournée, sur une bague de laiton.
const FOOT = turned([[0.001, 0], [0.04, 0], [0.05, 0.01], [0.055, 0.04], [0.035, 0.08], [0.04, 0.14], [0.05, 0.19], [0.001, 0.2]], 14)
const BUTTONS: Item[] = [[-0.2, 1.15], [0.2, 1.15], [0, 0.98], [-0.2, 0.81], [0.2, 0.81], [0, 0.64], [0, 1.32], [-0.4, 0.98], [0.4, 0.98]].map(([x, y]) => ({ p: [x, y, -0.2], s: [0.03, 0.03, 0.022], c: 0xe9b948 }))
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
preloadGlb('cafe', ['armchair'])

export function Armchair() {
  // le corps de velours vient de Blender (scripts/blender/cafe/armchair.py)
  const { geo: BODY, map, normalMap } = useGlbSkin('cafe', 'armchair')
  const bodySkin = useMemo(() => skin({ map, normalMap, vertexColors: false, roughness: 0.82, clearcoat: 0.04, sheen: 0.85, sheenRoughness: 0.55 }), [map, normalMap])
  return (
    <group position={[-1.23, 0, -0.8]} rotation-y={-0.42}>
      {/* pieds tournés */}
      {[[-0.38, -0.34], [0.38, -0.34], [-0.38, 0.36], [0.38, 0.36]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={FOOT} m={K.walnut} p={[x, 0, z]} />
      ))}
      <Part geo={BODY} m={bodySkin} />
      <Batch geo={SPH_MID} m={K.brass} items={BUTTONS} />
      {/* les clous de laiton qui bordent le bas du dossier et de l'assise */}
      <Batch geo={SPH_MID} m={K.brass} items={Array.from({ length: 11 }, (_, i): Item => ({ p: [-0.4 + i * 0.08, 0.35, 0.462], s: 0.022 }))} />
      <Part geo={CUSHION} m={velour} p={[0.14, 0.87, -0.1]} rotation={[-0.15, 0.1, 0.18]} castShadow={false} />
      <Part geo={worldUV(rbox(0.3, 0.3, 0.1, 0.05), 0.45)} m={K.stewart} p={[-0.16, 0.85, -0.08]} rotation={[-0.15, -0.2, -0.2]} castShadow={false} />
      <group position={[0.46, 0.95, 0.08]}>
        <Part geo={THROW} m={velour} rotation-z={0.04} castShadow={false} />
        <Batch geo={cyl(1, 1, 1, 5)} m={K.mustard} items={FRINGE} />
      </group>
      {/* un livre ouvert, retourné sur l'accoudoir droit */}
      <group position={[-0.46, 0.95, 0.12]} rotation-y={0.3}>
        {[-1, 1].map((s) => (
          <Part key={s} geo={rbox(0.12, 0.025, 0.17, 0.01)} m={K.navy} p={[s * 0.055, 0, 0]} rotation-z={-s * 0.32} castShadow={false} />
        ))}
        <Part geo={SPH} m={K.cream} scale={[0.1, 0.008, 0.15]} p={[0, 0.014, 0]} castShadow={false} />
      </group>
    </group>
  )
}
