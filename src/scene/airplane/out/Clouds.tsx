import { useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, SphereGeometry } from 'three'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { seeded } from '../../paint'
import { Batch, type Item, type V3 } from '../../parts'
import { Static } from '../../Static'
import { CLOUD_LOOK, O } from './materials'
import { SEA, SLAB } from './layout'

// Les nuages : de gros volumes aplatis qui se chevauchent, des bosses larges et enfoncées sur leur dessus et leurs flancs (le chou-fleur de la
// chambre, remarque du 2026-12-02 : des boules lisses faisaient « guimauve », des petites bulles faisaient « mousse »). Deux finesses de
// sphère : plus fines près de l'avion, légères au loin (le fondu les voile de toute façon). Le dégradé (dessus clair, dessous teinté) et le
// liseré viennent du matériau (`CLOUD_LOOK`) ; les teintes par copie ne servent qu'à varier un peu.
const LUMP = new SphereGeometry(1, 16, 11), BUMP = new SphereGeometry(1, 12, 8)
const LUMP_FAR = new SphereGeometry(1, 10, 7), BUMP_FAR = new SphereGeometry(1, 9, 6)
const TOP = 0xe6ecf9, SIDE = 0xd8e0f2, UNDER = 0xc0cdea, DEEP = 0xaab8dc

interface CloudSet {
  near: Item[]
  far: Item[]
  bank: Item[]
}

/** Le chou-fleur : des bosses grosses (la moitié de la boule) et enfoncées sur le dessus et les côtés de chaque boule, jamais dessous. */
function bumps(items: Item[], seed: number, per = 3.5, max = 5): Item[] {
  const r = seeded(seed), out: Item[] = []
  for (const it of items) {
    const [sx, sy, sz] = it.s as V3
    const rad = Math.min(sx, sz)
    if (rad < 0.3 || it.c === UNDER || it.c === DEEP) continue
    const n = Math.min(max, Math.max(2, Math.round(rad * per)))
    for (let i = 0; i < n; i++) {
      const a = r() * Math.PI * 2, el = 0.25 + r() * 0.85
      const dx = Math.cos(a) * Math.cos(el), dy = Math.sin(el), dz = Math.sin(a) * Math.cos(el)
      const br = rad * (0.5 + r() * 0.18)
      out.push({ p: [it.p[0] + dx * sx * 0.55, it.p[1] + dy * sy * 0.55, it.p[2] + dz * sz * 0.55], s: [br, br * 0.82, br], c: dy > 0.55 ? TOP : (it.c ?? TOP) })
    }
  }
  return out
}

/**
 * Une tour de cumulus : un large pied de boules plates, un fût de trois étages de bourrelets qui se décalent et rétrécissent, un dôme au sommet
 * et, pour les plus hautes, une enclume plate qui déborde. Des gros volumes qui se chevauchent : la silhouette au loin a des épaules.
 */
function tower(out: Item[], r: () => number, c: V3, w: number, h: number, anvil: boolean) {
  const base = 7
  for (let i = 0; i < base; i++) {
    const a = (i / base) * Math.PI * 2 + r(), d = w * (0.35 + 0.25 * r()), s = w * (0.34 + 0.12 * r())
    out.push({ p: [c[0] + Math.cos(a) * d, c[1] + s * 0.1, c[2] + Math.sin(a) * d], s: [s, s * 0.5, s], c: i % 2 ? SIDE : TOP })
  }
  const levels = 3
  for (let l = 0; l < levels; l++) {
    const k = (l + 1) / (levels + 1), lw = w * (0.5 - 0.1 * l)
    const lx = (r() - 0.5) * w * 0.3, lz = (r() - 0.5) * w * 0.3
    for (let i = 0; i < 3; i++) {
      const a = (i / 3) * Math.PI * 2 + r() * 2, d = lw * (0.3 + 0.35 * r()), s = lw * (0.5 + 0.2 * r())
      out.push({ p: [c[0] + lx + Math.cos(a) * d, c[1] + h * k + (r() - 0.5) * h * 0.08, c[2] + lz + Math.sin(a) * d], s: [s, s * 0.8, s], c: l === 0 && i === 0 ? SIDE : TOP })
    }
  }
  const top = w * 0.4
  out.push({ p: [c[0], c[1] + h * 0.92, c[2]], s: [top, top * 0.85, top], c: TOP })
  if (anvil) out.push({ p: [c[0], c[1] + h * 0.8, c[2]], s: [w * 0.95, h * 0.1, w * 0.7], r: [0, Math.PI / 4, 0], c: SIDE })
}

/**
 * L'aile du fond (z < 0) ne passe pas derrière un nuage : son bout (et l'ailette) flottait seul au-dessus d'une bosse. Sous son emprise (plan : bord d'attaque
 * x = 2,7 - 0,88 (|z| - 3,35), bord de fuite x = -3,2 - 0,28 (|z| - 3,35)), plus une marge devant pour le réacteur, le dessus des nuages (bosses comprises)
 * reste sous le dessous de l'aile (y = -0,33).
 */
function underWing(list: Item[]) {
  for (const it of list) {
    const [x, , z] = it.p, zz = -z
    if (zz < 3 || zz > 15) continue
    if (x > 2.7 - (zz - 3.35) * 0.88 + 2.6 || x < -3.2 - (zz - 3.35) * 0.28 - 1.6) continue
    const sy = typeof it.s === 'number' ? it.s : it.s[1]
    it.p[1] = Math.min(it.p[1], -0.5 - sy)
  }
}

/**
 * La mer de nuages : une jupe de boules autour du socle (plus basse devant, où l'on voit le sol), trois couronnes qui rétrécissent dessous,
 * puis un champ de nuages à perte de vue, plus haut et plus gonflé à mesure qu'on s'éloigne, des vallées sombres entre les bancs, et des
 * tours de cumulus aux coins du haut.
 */
function cloudSet(): CloudSet {
  const r = seeded(41), near: Item[] = [], far: Item[] = [], bank: Item[] = []
  const half = SLAB.h + 0.08
  const N = 26
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2 + (r() - 0.5) * 0.14, dx = Math.cos(a), dz = Math.sin(a)
    const edge = half / Math.max(Math.abs(dx), Math.abs(dz))
    const rad = 0.85 + r() * 0.55, d = edge + 0.35 + r() * 0.6
    const front = dx > 0.3 || dz > 0.3
    near.push({ p: [SLAB.c + dx * d, (front ? -1.05 : -1.25) + (r() - 0.5) * 0.24, SLAB.c + dz * d], s: [rad, rad * 0.7, rad], c: i % 3 === 0 ? SIDE : TOP })
  }
  for (const [y, k, n, sz] of [[-1.6, 0.94, 14, 1.3], [-2.4, 0.7, 9, 1.25], [-3.1, 0.42, 5, 1.05]] as const) {
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2 + y + (r() - 0.5) * 0.2, d = SLAB.h * k + 0.4, rad = sz * (0.85 + r() * 0.35)
      near.push({ p: [SLAB.c + Math.cos(a) * d, y + (r() - 0.5) * 0.2, SLAB.c + Math.sin(a) * d], s: [rad, rad * 0.75, rad], c: i % 2 ? UNDER : DEEP })
    }
  }
  near.push({ p: [SLAB.c, -3.6, SLAB.c], s: [1.6, 0.8, 1.6], c: DEEP })
  // le champ : un quadrillage irrégulier, plus haut en s'éloignant derrière (-x, -z), plus plat devant ; les creux (vallées) montrent le fond sombre
  const step = 1.65
  for (let gx = -26; gx <= 13; gx += step) {
    for (let gz = -26; gz <= 13; gz += step) {
      const x = gx + (r() - 0.5) * step * 0.9, z = gz + (r() - 0.5) * step * 0.9
      const d = Math.hypot(x - SLAB.c, z - SLAB.c)
      if (Math.max(Math.abs(x - SLAB.c), Math.abs(z - SLAB.c)) < half + 1.5) continue
      if (d > 21) continue
      const back = Math.max(0, -(x + z) / 2)
      const hill = Math.sin(x * 0.31 + 1.7) * Math.cos(z * 0.27 - 0.6) * 0.5 + 0.5
      const rad = 1.0 + r() * 0.7 + back * 0.03
      const vale = hill < 0.2 && d > 7
      const y = vale ? SEA - 0.55 : SEA + hill * (0.5 + back * 0.09) + (r() - 0.5) * 0.25
      const it: Item = { p: [x, y, z], s: [rad, rad * (0.55 + 0.08 * hill), rad], c: vale ? UNDER : r() < 0.55 ? TOP : r() < 0.7 ? SIDE : UNDER }
      ;(d > 11.5 ? far : near).push(it)
    }
  }
  // les tours de cumulus, loin derrière et sur les côtés (haut gauche, haut droit, gauche) : de grosses masses à épaules, enclume pour les plus hautes
  const T: [V3, number, number, boolean][] = [
    [[-13.5, SEA + 0.2, -3], 3.4, 3.4, false],
    [[-5.5, SEA + 0.2, -14.5], 3.8, 4.0, true],
    [[7.5, SEA + 0.1, -13.5], 3.2, 3.0, false],
    [[-15.5, SEA, 7.5], 2.8, 2.4, false],
    [[-17.5, SEA + 0.3, -11.5], 3.4, 3.6, true],
    [[11, SEA, -6], 2.8, 2.2, false],
  ]
  for (const [c, w, h, anvil] of T) tower(bank, r, c, w, h, anvil)
  underWing(near)
  underWing(far)
  underWing(bank)
  return { near, far, bank }
}

const DAY = new Color(0xd4dcee), NIGHT = new Color(0x7384b8), RAIN = new Color(0xb5bccb), STORM = new Color(0x6c7488)
const EM_DAY = new Color(0xc8d3ec), EM_NIGHT = new Color(0x46568f)
const RIM_DAY = new Color(0xfff2e2), RIM_NIGHT = new Color(0xb9c8ff), UNDER_DAY = new Color(0xc6d2ee), UNDER_NIGHT = new Color(0x93a2dc)

/** Les couleurs d'un nuage suivent le temps : blanc bleuté le jour, lunaire la nuit (avec un éclat propre), plombé sous la pluie, ardoise à l'orage. */
export function useCloudWeather() {
  useFrame(() => {
    const n = smooth(mood.night), r = Math.max(mood.rain, mood.snow * 0.5)
    for (const m of [O.cloud, O.bank]) {
      m.color.copy(DAY).lerp(RAIN, r * 0.8).lerp(STORM, mood.storm * 0.8).lerp(NIGHT, n)
      m.emissive.copy(EM_DAY).lerp(EM_NIGHT, n)
      m.emissiveIntensity = 0.05 + n * 0.12 - r * 0.03
    }
    // le liseré : doré le jour, lune la nuit, presque éteint sous la pluie ; le dessous bleuit la nuit
    CLOUD_LOOK.uCloudRim.value.copy(RIM_DAY).lerp(RIM_NIGHT, n)
    CLOUD_LOOK.uCloudRimK.value = (0.22 + n * 0.04) * (1 - r * 0.7)
    CLOUD_LOOK.uCloudUnder.value.copy(UNDER_DAY).lerp(UNDER_NIGHT, n)
  })
}

export function CloudSea() {
  const set = useMemo(cloudSet, [])
  const lists = useMemo(() => {
    const l = { nearBumps: bumps(set.near, 77), farBumps: bumps(set.far, 78, 2.6, 3), bankBumps: bumps(set.bank, 79, 3.2, 4) }
    Object.values(l).forEach(underWing)
    return l
  }, [set])
  useCloudWeather()
  return (
    <Static>
      <Batch geo={LUMP} m={O.cloud} items={set.near} />
      <Batch geo={BUMP} m={O.cloud} items={lists.nearBumps} />
      <Batch geo={LUMP_FAR} m={O.cloud} items={set.far} />
      <Batch geo={BUMP_FAR} m={O.cloud} items={lists.farBumps} />
      <Batch geo={LUMP_FAR} m={O.bank} items={set.bank} />
      <Batch geo={BUMP_FAR} m={O.bank} items={lists.bankBumps} />
    </Static>
  )
}
