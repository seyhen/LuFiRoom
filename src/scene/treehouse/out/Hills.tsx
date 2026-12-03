import { useEffect, useMemo } from 'react'
import { Color } from 'three'
import { skyFade } from '../../outdoor'
import { Static } from '../../Static'
import { seeded } from '../../paint'
import { far } from '../../materials'
import { snowTop } from '../../snowTop'
import { Part, type V3 } from '../../parts'
import { GROUND } from '../layout'
import { lumps, type Lump } from './lumps'

// Le lointain de la cabane perchée : des collines boisées qui dépassent derrière la forêt en contrebas et remplissent les coins du
// haut des grands écrans. Chaque colline est un gros dôme (un contour irrégulier, des épaules de part et d'autre) coiffé de houppiers
// d'arbres : deux ou trois masses qui se chevauchent, dans quatre verts, quelques-uns plus dorés. Deux plans, le second plus pâle et
// plus bleuté. Fondu large et tardif (r0 11, r1 22) : elles restent nettes dans les coins du haut au lieu de se noyer dans le ciel.
// Un tracé par plan (les couleurs viennent des sommets).

const F = { c: [0, 0] as [number, number], r0: 11, r1: 22 }
const mat = () => skyFade(snowTop(far(0xffffff, { vertexColors: true, roughness: 0.92 }), 0.8, 0.45, 0.8), F)

const GREENS = [[0x3f6c3c, 0x78a64e], [0x477544, 0x86b055], [0x386238, 0x6e9c4c], [0x4d7a40, 0x9ab85a]]
const GOLD = [0x5a7a3a, 0xb2c25e]
const HAZE = new Color(0xa9c2b6)
const mix = (hex: number, k: number) => new Color(hex).lerp(HAZE, k).getHex()

/** Les masses des collines d'un anneau : du fond gauche (-x) au fond droit (-z), jamais devant. */
function ringLumps(seed: number, n: number, r0: number, r1: number, a0: number, a1: number, h: number, pale: number): Lump[] {
  const r = seeded(seed), out: Lump[] = []
  for (let i = 0; i < n; i++) {
    const a = ((a0 + ((a1 - a0) * (i + r() * 0.5)) / n) * Math.PI) / 180, rad = r0 + r() * (r1 - r0)
    const w = 1.9 + r() * 1.0, y = GROUND.y + 0.5, hh = h * (0.85 + r() * 0.4)
    const x = Math.cos(a) * rad - 0.4, z = Math.sin(a) * rad - 0.4, base = GREENS[i % GREENS.length]
    out.push({ p: [x, y, z], s: [w * 1.15, hh, w], seed: seed + i, low: mix(base[0], pale), high: mix(base[1], pale) })
    // deux épaules plus basses : la silhouette n'est plus un seul dôme
    for (const s of [-1, 1]) {
      out.push({ p: [x + Math.cos(a + 1.57) * w * 1.05 * s, y - 0.1, z + Math.sin(a + 1.57) * w * 1.05 * s], s: [w * 0.85, hh * (0.55 + r() * 0.25), w * 0.8], seed: seed + i * 3 + s, low: mix(base[0], pale), high: mix(base[1], pale) })
    }
    // les houppiers : sur le dessus du dôme, à moitié enfoncés, de gros lobes qui se chevauchent
    const crowns = 6 + Math.floor(r() * 3)
    for (let k = 0; k < crowns; k++) {
      const th = r() * Math.PI * 2, el = 0.35 + r() * 0.9, d: V3 = [Math.cos(th) * Math.cos(el), Math.sin(el), Math.sin(th) * Math.cos(el)]
      const cs = w * (0.3 + r() * 0.2), gold = r() < 0.15, c = gold ? GOLD : GREENS[(i + k + 1) % GREENS.length]
      const cx = x + d[0] * w * 1.15 * 0.92, cy = y + d[1] * hh * 0.95, cz = z + d[2] * w * 0.92
      const seedK = seed * 7 + i * 13 + k
      out.push({ p: [cx, cy, cz], s: [cs, cs * 0.85, cs], seed: seedK, low: mix(c[0], pale), high: mix(c[1], pale), flat: 0.1 })
      out.push({ p: [cx + (r() - 0.5) * cs * 1.2, cy - cs * 0.15, cz + (r() - 0.5) * cs * 1.2], s: [cs * 0.72, cs * 0.62, cs * 0.72], seed: seedK + 5, low: mix(c[0], pale), high: mix(c[1], pale), flat: 0.1 })
    }
  }
  return out
}

export function Hills() {
  const g = useMemo(() => ({
    near: lumps(ringLumps(7, 9, 12.4, 14.4, 168, 322, 1.0, 0)),
    far: lumps(ringLumps(11, 9, 16.2, 18.6, 164, 326, 1.3, 0.45)),
    mNear: mat(), mFar: mat(),
  }), [])
  useEffect(() => () => { g.near.dispose(); g.far.dispose(); g.mNear.dispose(); g.mFar.dispose() }, [g])
  return (
    <Static>
      <Part geo={g.far} m={g.mFar} castShadow={false} receiveShadow={false} />
      <Part geo={g.near} m={g.mNear} castShadow={false} receiveShadow={false} />
    </Static>
  )
}
