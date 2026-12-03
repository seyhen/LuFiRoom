import { useEffect, useMemo } from 'react'
import { Color, type BufferGeometry } from 'three'
import { blob, cone, ell, type Parts } from '../../blob'
import { far } from '../../materials'
import { skyFade } from '../../outdoor'
import { noRay } from '../../parts'
import { seeded } from '../../../math'
import { snowY } from './ground'

// Les montagnes derrière la forêt : de grosses masses douces d'une seule peau (`blob`), plusieurs sommets qui se chevauchent,
// épaulements et croupes enfoncés dans leurs flancs, la neige sur le haut et la roche bleutée dessous. Elles se voilent dans le
// ciel d'hiver (fondu large : r0 11,5, r1 22), si bien qu'on les lit bleu pâle, comme loin.

const M = skyFade(far(0xffffff, { vertexColors: true, roughness: 0.88 }), { c: [0, 0], r0: 11.5, r1: 22 })
const SNOW = new Color(0xeef3fc), SNOW_SHADE = new Color(0xd3deef), ROCK = new Color(0xa9b6d2), ROCK_DARK = new Color(0x8f9dbc), PINE = new Color(0x7fa5a0)

/** Un massif : sommet principal, deux sommets plus bas, épaulements. `H` : hauteur, `R` : rayon du pied. */
function massif(H: number, R: number, seed: number): Parts {
  const r = seeded(seed), side = r() < 0.5 ? -1 : 1
  return [
    cone([0, -0.6, 0], [0, H, 0], R * 0.95, R * 0.1, { k: 0.5 }),
    cone([side * R * 0.75, -0.6, R * 0.12], [side * R * 0.62, H * 0.62, R * 0.1], R * 0.62, R * 0.1, { k: 0.5 }),
    cone([-side * R * 0.68, -0.6, -R * 0.2], [-side * R * 0.55, H * 0.46, -R * 0.15], R * 0.55, R * 0.12, { k: 0.5 }),
    // des croupes à moitié enfoncées dans les flancs (la moitié du volume qui les porte)
    ell([-side * R * 0.2, H * 0.36, R * 0.55], [R * 0.5, H * 0.2, R * 0.38], { k: 0.4 }),
    ell([side * R * 0.35, H * 0.3, -R * 0.5], [R * 0.45, H * 0.18, R * 0.36], { k: 0.4 }),
    ell([0, H * 0.12, R * 0.15], [R * 1.05, H * 0.2, R * 0.9], { k: 0.5 }),
  ]
}

/** [distance derrière, côté (positif : à droite de l'écran), hauteur, rayon, graine]. */
const PEAKS: [number, number, number, number, number][] = [
  [11.5, -2.0, 3.6, 2.8, 3], [11.0, 6.5, 2.8, 2.3, 8], [12.0, -9.5, 3.0, 2.6, 14], [13.5, 3.0, 4.2, 3.2, 21],
  [9.5, 12.5, 2.6, 2.2, 5], [9.0, -13.5, 2.8, 2.4, 12],
]
/** Le point du monde : `d` derrière la pièce (vers -x, -z), `t` vers la droite de l'écran. */
const at = (d: number, t: number): [number, number] => [(-d + t) / Math.SQRT2, (-d - t) / Math.SQRT2]

function paint(H: number) {
  const n = seeded(5), tmp = new Color()
  return (p: { x: number; y: number; z: number }, base: Color) => {
    const y = (p.y + 0.6) / (H + 0.6), wob = Math.sin(p.x * 2.1 + p.z * 1.7) * 0.06 + Math.sin(p.z * 3.3 - p.x * 1.1) * 0.04 + (n() - 0.5) * 0.015
    const line = 0.4 + wob
    if (y > line) return base.copy(tmp.copy(SNOW).lerp(SNOW_SHADE, Math.max(0, 0.3 - (y - line)) * 1.2))
    const low = Math.max(0, 0.22 - y) / 0.22
    return base.copy(tmp.copy(ROCK).lerp(ROCK_DARK, 0.25 + wob * 2).lerp(PINE, low * 0.7))
  }
}

export function Peaks() {
  const geos = useMemo(() => PEAKS.map(([, , H, R, seed]) => blob(massif(H, R, seed), { h: 0.3, k: 0.5, pad: 0.4, paint: paint(H) })), [])
  useEffect(() => () => geos.forEach((g: BufferGeometry) => g.dispose()), [geos])
  return (
    <>
      {PEAKS.map(([d, t], i) => {
        const [x, z] = at(d, t)
        return <mesh key={i} geometry={geos[i]} material={M} position={[x, snowY(x, z) - 0.2, z]} rotation-y={Math.PI / 4 + i * 0.9} raycast={noRay} />
      })}
    </>
  )
}
