import { useEffect, useMemo } from 'react'
import { Color, DoubleSide, type BufferGeometry } from 'three'
import { blob, cone, ell, type Parts } from '../blob'
import { far } from '../materials'
import { skyFade } from '../outdoor'
import { Batch, SPH_LO, cyl, noRay, type Item, type V3 } from '../parts'
import { seeded } from '../../math'
import { farFoliage, farStone } from '../nature/materials'
import { C, WATER } from './isle'

// Les îles du large : de vraies îles d'une seule peau (`blob`) : plage de sable clair qui s'enfonce dans l'eau, croupes de jungle qui
// se chevauchent, un piton de roche, quelques palmiers minuscules qui cassent la silhouette. Fondu `F` (r0 9,5, r1 17,5) pour les
// proches, `F2` (12, 22) pour le grand large des grands écrans.

const F = { c: [C.x, C.z] as [number, number], r0: 9.5, r1: 17.5 }
const F2 = { c: [C.x, C.z] as [number, number], r0: 12, r1: 22 }
const mats = (f: typeof F) => ({
  skin: skyFade(far(0xffffff, { vertexColors: true, roughness: 0.88 }), f),
  trunk: skyFade(farStone(0x8a6a4c, { roughness: 0.9 }), f),
  frond: skyFade(farFoliage(0x62b080, { roughness: 0.8, side: DoubleSide }), f),
  frond2: skyFade(farFoliage(0x4f9f72, { roughness: 0.8, side: DoubleSide }), f),
})
const A = mats(F), A2 = mats(F2)

const SAND = new Color(0xeed7b4), WET = new Color(0xc9b392), JUNGLE = new Color(0x4f9a6c), JUNGLE_HI = new Color(0x86c48f), JUNGLE_DK = new Color(0x3b7f5c), ROCK = new Color(0xa89a8e)

// Six sortes d'îles, pour que les îles du large ne se ressemblent pas : la jungle (la forme d'origine), l'atoll (un anneau de sable autour
// d'un lagon), la pile de roche (une aiguille grise à calotte verte), la sèche (une croupe dorée, presque sans arbres), les jumelles (deux
// collines séparées par un col), la barre de sable (basse, une touffe de palmiers).
type Kind = 'jungle' | 'atoll' | 'stack' | 'dry' | 'twin' | 'bar'
const KINDS: Kind[] = ['jungle', 'atoll', 'stack', 'dry', 'twin', 'bar']
const kindOf = (i: number, far: boolean): Kind => KINDS[(i * 5 + (far ? 2 : 0)) % KINDS.length]
const OCHRE = new Color(0xc9a45c), OLIVE = new Color(0x8f9a58), GRAVEL = new Color(0xb9a98f), TEAL = new Color(0x7fd3c4)

/** Une île : base plate (la plage), trois croupes, un piton. R : rayon, H : hauteur du sommet au-dessus de l'eau. */
function isleParts(R: number, H: number, seed: number, kind: Kind): Parts {
  const r = seeded(seed), s = r() < 0.5 ? -1 : 1
  if (kind === 'atoll') {
    // un anneau de sable bas, creusé d'un lagon turquoise, un seul bouquet de jungle sur le bord
    return [
      ell([0, -0.1, 0], [R, 0.3, R * 0.9], { k: 0.25 }),
      ell([0, 0.2, 0], [R * 0.55, 0.3, R * 0.48], { op: 'sub', k: 0.2 }),
      ell([R * 0.55, H * 0.16, 0], [R * 0.3, H * 0.34, R * 0.26], { k: 0.3 }),
      ell([-R * 0.4, H * 0.1, -R * 0.45], [R * 0.2, H * 0.22, R * 0.18], { k: 0.3 }),
    ]
  }
  if (kind === 'stack') {
    return [
      ell([0, -0.1, 0], [R * 0.9, 0.3, R * 0.7], { k: 0.3 }),
      cone([0, 0, 0], [R * 0.05, H * 1.5, 0], R * 0.42, R * 0.13, { k: 0.2 }),
      cone([R * 0.5, 0, R * 0.1], [R * 0.5, H * 0.9, R * 0.1], R * 0.24, R * 0.1, { k: 0.2 }),
      ell([-R * 0.4, H * 0.05, -R * 0.1], [R * 0.32, H * 0.4, R * 0.28], { k: 0.3 }),
    ]
  }
  if (kind === 'dry') {
    return [
      ell([0, -0.1, 0], [R, 0.34, R * 0.8], { k: 0.3 }),
      ell([-R * 0.1, H * 0.15, 0], [R * 0.85, H * 0.7, R * 0.6], { k: 0.4 }),
      ell([R * 0.45, H * 0.1, R * 0.15], [R * 0.4, H * 0.4, R * 0.3], { k: 0.35 }),
    ]
  }
  if (kind === 'twin') {
    return [
      ell([0, -0.1, 0], [R, 0.34, R * 0.7], { k: 0.3 }),
      cone([-R * 0.45, 0, 0], [-R * 0.45, H, 0], R * 0.42, R * 0.16, { k: 0.35 }),
      cone([R * 0.5, 0, R * 0.05], [R * 0.5, H * 0.72, R * 0.05], R * 0.38, R * 0.14, { k: 0.35 }),
    ]
  }
  if (kind === 'bar') {
    return [
      ell([0, -0.12, 0], [R * 1.1, 0.3, R * 0.4], { k: 0.25 }),
      ell([R * 0.2, H * 0.1, 0], [R * 0.4, H * 0.28, R * 0.25], { k: 0.3 }),
    ]
  }
  return [
    ell([0, -0.1, 0], [R, 0.34, R * 0.78], { k: 0.3 }),
    cone([-R * 0.1, 0, 0], [-R * 0.1, H, 0], R * 0.62, R * 0.2, { k: 0.4 }),
    ell([s * R * 0.48, H * 0.12, R * 0.12], [R * 0.5, H * 0.46, R * 0.4], { k: 0.35 }),
    ell([-s * R * 0.5, H * 0.08, -R * 0.2], [R * 0.4, H * 0.34, R * 0.33], { k: 0.35 }),
    // un piton de roche à moitié enfoncé dans la croupe de devant
    ell([s * R * 0.18, H * 0.32, R * 0.52], [R * 0.2, H * 0.34, R * 0.18], { k: 0.2 }),
  ]
}

function paintIsle(R: number, H: number, kind: Kind) {
  const tmp = new Color()
  return (p: { x: number; y: number; z: number }, base: Color) => {
    // le lagon de l'atoll : le fond du creux est turquoise ; la roche de la pile est grise sur tout le fût
    if (kind === 'atoll' && Math.hypot(p.x / (R * 0.55), p.z / (R * 0.48)) < 1.05 && p.y < 0.28) return base.copy(tmp.copy(TEAL))
    if (kind === 'stack' && p.y > 0.25) return base.copy(tmp.copy(ROCK).lerp(GRAVEL, Math.max(0, 1 - p.y / H) * 0.6).lerp(JUNGLE, Math.max(0, (p.y - H * 1.2) / (H * 0.4))))
    if (kind === 'dry' && p.y > 0.27) return base.copy(tmp.copy(OCHRE).lerp(OLIVE, Math.min(1, p.y / H) * 0.7))
    const wob = Math.sin(p.x * 3.1 + p.z * 2.3) * 0.04 + Math.sin(p.z * 4.7 - p.x * 1.7) * 0.03
    const sandTop = 0.27 + wob
    if (p.y < sandTop) return base.copy(tmp.copy(p.y < 0.05 ? WET : SAND))
    // le piton : gris chaud, là où la croupe est raide et haute
    const rock = Math.hypot(p.x - 0.18 * R, p.z - 0.52 * R) < R * 0.22 && p.y > H * 0.2 && p.y < H * 0.62
    if (rock) return base.copy(tmp.copy(ROCK))
    const t = Math.min(1, Math.max(0, (p.y - 0.2) / H))
    return base.copy(tmp.copy(JUNGLE_DK).lerp(JUNGLE, Math.min(1, t * 2.2)).lerp(JUNGLE_HI, Math.max(0, t - 0.5) * 1.2 + wob * 2))
  }
}

/** [x, z, rayon, hauteur] : les îles du large, à gauche (-x), au fond et au fond à droite, à 11 à 16 du centre. */
export const ISLES: [number, number, number, number][] = [
  [-13.6, -3.0, 2.5, 1.9], [-11.8, 5.0, 1.5, 0.8], [-4.6, -14.6, 2.2, 1.5], [11.6, -10.2, 2.0, 1.3], [-9.6, -11.2, 1.6, 1.0], [4.8, -14.8, 1.4, 0.8],
]
/** Le grand large (fondu large) : plus loin, plus petites, pour les coins du haut des grands écrans. */
export const FAR_ISLES: [number, number, number, number][] = [[-5.2, -20.5, 2.8, 2.0], [3.6, -16.6, 1.5, 0.8], [-17.8, -2.4, 2.4, 1.6], [-16.4, 3.2, 1.5, 0.7]]

/** Les palmiers d'une île : trois ou quatre, penchés, sur les croupes. */
function palmsOf(isles: typeof ISLES, offset: number) {
  const r = seeded(91 + offset), trunks: Item[] = [], fr: Item[] = [], fr2: Item[] = []
  isles.forEach(([x, z, R, H], i) => {
    const ry = i * 1.3 + offset, c = Math.cos(ry), s = Math.sin(ry)
    const kd = kindOf(i, offset > 0)
    const n = kd === 'stack' ? 0 : kd === 'dry' ? 1 : kd === 'bar' ? 4 : R > 1.8 ? 4 : R > 1.2 ? 3 : 2
    for (let k = 0; k < n; k++) {
      // position locale sur la croupe, tournée comme l'île
      const lx = (-0.1 + (r() - 0.5) * 0.9) * R, lz = (r() - 0.5) * 1.1 * R
      const lh = H * (0.55 + 0.4 * Math.max(0, 1 - Math.hypot(lx + 0.1 * R, lz) / (R * 0.7)))
      const th = 0.42 + r() * 0.3, lean = (r() - 0.5) * 0.35
      const bx = x + lx * c + lz * s, bz = z - lx * s + lz * c, by = WATER + lh - 0.05
      trunks.push({ p: [bx, by + th * 0.45, bz], s: [0.03, th, 0.03], r: [lean, 0, lean * 0.6] })
      const top: V3 = [bx + Math.sin(lean * 0.6) * th * 0.9, by + th * 0.95, bz - Math.sin(lean) * th * 0.9]
      for (let j = 0; j < 6; j++) {
        const a = (j / 6) * 6.28 + k + r() * 0.4
        ;(j % 2 ? fr2 : fr).push({ p: [top[0] + Math.cos(a) * 0.11, top[1] + 0.01, top[2] + Math.sin(a) * 0.11], s: [0.2, 0.035, 0.07], r: [0, -a, -0.28] })
      }
    }
  })
  return { trunks, fr, fr2 }
}

const TRUNK = cyl(0.5, 0.7, 1, 5)

/** Les îles du large et leurs palmiers (à poser dans le `<Static>` de la pièce). `far` : le grand large, au fondu plus large. */
export function Isles({ far: isFar = false }: { far?: boolean }) {
  const list = isFar ? FAR_ISLES : ISLES, M = isFar ? A2 : A
  const geos = useMemo(() => list.map(([, , R, H], i) => blob(isleParts(R, H, i + (isFar ? 40 : 7), kindOf(i, isFar)), { h: Math.max(0.1, R * 0.06), k: 0.3, pad: 0.3, paint: paintIsle(R, H, kindOf(i, isFar)) })), [list, isFar])
  useEffect(() => () => geos.forEach((g: BufferGeometry) => g.dispose()), [geos])
  const palms = useMemo(() => palmsOf(list, isFar ? 5 : 0), [list, isFar])
  return (
    <>
      {list.map(([x, z], i) => (
        <mesh key={i} geometry={geos[i]} material={M.skin} position={[x, WATER, z]} rotation-y={i * 1.3 + (isFar ? 5 : 0)} raycast={noRay} />
      ))}
      <Batch geo={TRUNK} m={M.trunk} items={palms.trunks} />
      <Batch geo={SPH_LO} m={M.frond} items={palms.fr} />
      <Batch geo={SPH_LO} m={M.frond2} items={palms.fr2} />
    </>
  )
}
