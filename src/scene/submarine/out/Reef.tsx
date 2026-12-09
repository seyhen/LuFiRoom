import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { BufferGeometry, Color, Float32BufferAttribute, LatheGeometry, Vector2, type Group, type Points } from 'three'
import { TAU, rand, seeded } from '../../../math'
import { reduceMotion, useWorldPointSize } from '../../anim'
import { LIVE } from '../../Static'
import { Batch, Part, noRay, type Item, type V3 } from '../../parts'
import { blob, cone, ell, pair, type Blob } from '../../blob'
import { noise, sstep } from '../../outdoor'
import { D } from './materials'
import { floorY } from './Seabed'

// Le récif du fond : de grandes formations de roche sombre couvertes de corail (une arche, un bouquet d'aiguilles, des buttes), tout
// autour de la pièce à 9 à 13 du centre, pour que le haut de l'écran ne soit pas de l'eau vide ; des coraux en table et des éponges en
// vase posés devant ; une tortue qui passe très lentement derrière la pièce ; de la neige marine qui descend dans le courant.

/** Position au sol d'un point de l'arc derrière la pièce : angle en degrés (0 : haut gauche de l'écran, 90 : haut droit), distance. */
const arc = (deg: number, R: number): [number, number] => [-Math.cos((deg * Math.PI) / 180) * R, -Math.sin((deg * Math.PI) / 180) * R]

const ROCK = [0x4e6c74, 0x425f6a, 0x587a80]
const CORAL = [0xf08a9a, 0xffa86a, 0xd8a0f0, 0xf4d06a, 0x7ae0c8].map((c) => new Color(c))
const SAND = new Color(0xc8c0a0), tmp = new Color(), veilC = new Color(0x6fa6ae)

/** Peint la roche : des plaques de corail (rose, orange, mauve, or, menthe) sur le haut et les flancs, de l'algue au pied, du sable au ras du fond. */
function paintReef(h: number, seed: number, veil: number) {
  return (p: { x: number; y: number; z: number }, base: Color) => {
    // chaque formation a deux teintes de corail seulement, en grands massifs fondus (cinq teintes en plaques dures faisaient un camouflage)
    const n = noise(p.x * 1.7 + seed, p.z * 1.7 + p.y * 1.2), pick = noise(p.x * 0.8 + 3, p.z * 0.8 + seed * 2 + p.y * 0.5)
    const i0 = seed % CORAL.length, i1 = (seed * 2 + 1) % CORAL.length
    const idx = pick > 0 ? i0 : i1
    tmp.copy(base)
    // plus de corail en haut : la roche nue est surtout en bas
    const grow = sstep(0.1 * h, 0.45 * h, p.y) * 0.55 + 0.25
    tmp.lerp(CORAL[idx], sstep(-0.1 - grow * 0.3, 0.35 - grow * 0.2, n) * 0.7)
    tmp.lerp(SAND, sstep(0.12 * h, 0.0, p.y) * 0.7)
    return tmp.lerp(veilC, veil)
  }
}

/** L'arche : un mur de roche percé d'un grand passage (le courant le traverse), une aiguille à son bout, des blocs à son pied. */
function archGeo(seed: number, w: number, h: number, cell: number, veil = 0) {
  const parts: Blob[] = [
    ell([0, h * 0.1, 0], [w * 1.35, h * 0.72, w * 0.5], { color: ROCK[0], k: 0.4 }),
    ell([-w * 0.95, h * 0.0, 0], [w * 0.55, h * 0.5, w * 0.46], { color: ROCK[2], k: 0.4 }),
    ell([w * 0.85, h * 0.12, w * 0.05], [w * 0.55, h * 0.58, w * 0.5], { color: ROCK[1], k: 0.4 }),
    ell([w * 0.2, h * 0.0, w * 0.4], [w * 0.5, h * 0.3, w * 0.28], { color: ROCK[1], k: 0.3 }),
    cone([w * 1.9, -h * 0.2, w * 0.1], [w * 1.86, h * 0.82, w * 0.12], w * 0.36, w * 0.17, { color: ROCK[2], k: 0.25 }),
    ell([w * 1.5, -h * 0.02, w * 0.2], [w * 0.4, h * 0.22, w * 0.34], { color: ROCK[0], k: 0.3 }),
    ell([w * 0.2, h * 0.02, 0], [w * 0.5, h * 0.4, w * 1.2], { op: 'sub', k: 0.12 }),
  ]
  return blob(parts, { h: cell, k: 0.4, pad: 0.1, paint: paintReef(h, seed, veil) })
}

/** Un bouquet d'aiguilles : quatre piliers de hauteurs différentes, un peu penchés, soudés par un socle de blocs. */
function spiresGeo(seed: number, w: number, h: number, cell: number, veil = 0) {
  const r = seeded(seed), parts: Blob[] = [ell([0, 0, 0], [w * 1.2, h * 0.22, w * 0.95], { color: ROCK[0], k: 0.4 })]
  const hs = [1, 0.74, 0.55, 0.38]
  hs.forEach((k, i) => {
    const a = i * 1.7 + 0.4, d = w * (i ? 0.55 : 0.1), x = Math.cos(a) * d, z = Math.sin(a) * d, lean = (r() - 0.5) * 0.5 * w
    parts.push(cone([x, -h * 0.1, z], [x + lean, h * k, z * 0.9], w * (0.42 - i * 0.04), w * 0.16, { color: ROCK[i % 3], k: 0.3 }))
  })
  parts.push(ell([w * 0.8, h * 0.05, -w * 0.3], [w * 0.5, h * 0.2, w * 0.4], { color: ROCK[2], k: 0.3 }))
  return blob(parts, { h: cell, k: 0.4, pad: 0.1, paint: paintReef(h, seed, veil) })
}

/** Une butte large et basse : des gros lobes qui se chevauchent, comme un cerveau de mer géant. */
function moundGeo(seed: number, w: number, h: number, cell: number, veil = 0) {
  const r = seeded(seed), parts: Blob[] = [ell([0, 0, 0], [w, h, w * 0.8], { color: ROCK[0], k: 0.6 })]
  for (let i = 0; i < 5; i++) {
    const a = (i / 5) * TAU + r() * 0.6, d = w * (0.3 + r() * 0.35), rr = w * (0.36 + r() * 0.18)
    parts.push(ell([Math.cos(a) * d, h * (0.0 + r() * 0.3), Math.sin(a) * d * 0.85], [rr, rr * (0.7 + r() * 0.3), rr * 0.85], { color: ROCK[i % 3], k: 0.3 }))
  }
  return blob(parts, { h: cell, k: 0.55, pad: 0.1, paint: paintReef(h, seed, veil) })
}

/** [forme, angle, distance, taille (demi-largeur), hauteur, graine, rotation, brume, maille] */
type Spec = ['a' | 's' | 'm', number, number, number, number, number, number, number, number]
const FORMS: Spec[] = [
  ['a', 16, 9.4, 1.9, 4.0, 1, Math.PI / 4, 0, 0.14],
  ['s', 62, 9.2, 1.6, 4.4, 2, 0.6, 0, 0.14],
  ['m', 108, 9.0, 2.4, 1.8, 3, 1.2, 0, 0.14],
  ['m', -34, 9.0, 2.2, 1.6, 4, 2.0, 0, 0.14],
  ['m', -4, 13.0, 3.2, 2.6, 5, 0.4, 0.3, 0.24],
  ['s', 38, 13.2, 2.2, 5.4, 6, 1.9, 0.3, 0.22],
  ['m', 84, 13.0, 3.2, 2.4, 7, 2.6, 0.3, 0.24],
  ['m', 124, 12.4, 2.6, 2.0, 8, 0.9, 0.3, 0.22],
]
const BUILD = { a: archGeo, s: spiresGeo, m: moundGeo }

let cache: BufferGeometry[] | undefined
const shapes = () => (cache ??= FORMS.map(([k, , , w, h, s, , veil, cell]) => BUILD[k](s, w, h, cell, veil)))

/** Un corail en table : un pied court et une grande assiette à bord roulé, un peu relevée. Rayon 1, hauteur 1. */
const TABLE = new LatheGeometry([[0.0001, 0], [0.16, 0], [0.12, 0.3], [0.1, 0.46], [0.3, 0.52], [0.68, 0.6], [0.94, 0.66], [1.0, 0.7], [0.96, 0.76], [0.8, 0.74], [0.5, 0.68], [0.0001, 0.62]].map(([r, y]) => new Vector2(r, y)), 22)
/** Une éponge en vase : une paroi épaisse qui s'évase, creuse, au bord arrondi. Rayon 1, hauteur 1. */
const VASE = new LatheGeometry([[0.5, 0], [0.62, 0.3], [0.86, 0.7], [1.0, 1.0], [0.9, 1.04], [0.74, 0.98], [0.6, 0.68], [0.38, 0.3], [0.0001, 0.18]].map(([r, y]) => new Vector2(r, y)), 18)

/** Le sol sous une position (x, z) : repère de la pose (les pieds s'enfoncent un peu). */
const at = (x: number, z: number, dy = -0.04): V3 => [x, floorY(x, z) + dy, z]

const TABLES: [number, number, number, number][] = [
  [-3.3, -8.0, 1.3, 0xf08a9a], [6.0, -7.2, 1.1, 0xffa86a], [-8.6, -4.6, 1.0, 0xd8a0f0], [9.0, -1.8, 0.9, 0x7ae0c8], [1.6, -9.4, 1.2, 0xf4d06a], [-9.0, 6.4, 0.8, 0xff9a6a], [8.6, 5.8, 0.8, 0xd8a0f0],
]
const VASES: [number, number, number, number][] = [
  [-1.2, -8.6, 0.9, 0xb07ad0], [4.4, -8.2, 0.8, 0xe8a86a], [-6.6, -6.4, 0.7, 0x7ad0b8], [8.2, -4.6, 0.8, 0xf08aa0], [-8.2, 2.8, 0.6, 0xb07ad0], [7.6, 6.6, 0.6, 0xe8a86a],
]

/** Les grandes formations et le décor posé du fond. À poser dans un `<Static>` pour les maillages ; les `Batch` restent des séries. */
export function ReefStatic() {
  const g = shapes()
  return (
    <>
      {FORMS.map(([, deg, R, , , , ry], i) => {
        const [x, z] = arc(deg, R), y = floorY(x, z) - FORMS[i][4] * 0.12
        return <Part key={i} geo={g[i]} m={D.reef} p={[x, y, z]} rotation-y={ry} castShadow={false} />
      })}
    </>
  )
}

/** Les coraux en table et les éponges en vase : deux séries. */
export function ReefDress() {
  const t = useMemo<Item[]>(() => TABLES.map(([x, z, s, c], i) => ({ p: at(x, z), s: [s * 0.9, s * 0.9, s * 0.9], r: [0, i * 1.3, 0.05 * ((i % 3) - 1)], c })), [])
  const v = useMemo<Item[]>(() => VASES.map(([x, z, s, c], i) => ({ p: at(x, z), s: [s * 0.45, s * 0.9, s * 0.45], r: [0, i, 0], c })), [])
  return (
    <>
      <Batch geo={TABLE} m={D.table} items={t} shadow={false} />
      <Batch geo={VASE} m={D.vase} items={v} shadow={false} />
    </>
  )
}

/** La tortue verte : carapace aux plaques peintes, ventre clair, tête, quatre nageoires, d'une seule peau. */
function turtleGeo() {
  const SHELL = 0x7a8a46, BELLY = 0xe8dcA8, SKIN = 0x8ea05c, DARK = 0x1a2a20
  const plate = (p: { x: number; y: number; z: number }, base: Color) => {
    // des plaques : un damier doux de losanges sur le dessus de la carapace
    if (p.y > 0.02 && Math.abs(base.r - 0x7a / 255) < 0.06) {
      const a = Math.sin(p.x * 11) * Math.sin(p.z * 13)
      tmp.copy(base).multiplyScalar(0.84 + 0.2 * sstep(-0.3, 0.3, a))
      return tmp
    }
    return base
  }
  return blob([
    ell([0, 0.06, 0], [0.58, 0.22, 0.44], { color: SHELL, k: 0.08 }),
    ell([0, -0.1, 0], [0.52, 0.12, 0.4], { color: BELLY, k: 0.06 }),
    ell([0.66, 0.0, 0], [0.2, 0.12, 0.13], { color: SKIN, k: 0.1 }),
    cone([0.5, -0.02, 0], [0.7, 0.0, 0], 0.12, 0.1, { color: SKIN, k: 0.1 }),
    ...pair(ell([0.76, 0.03, 0.07], 0.028, { color: DARK, k: 0.02 })),
    ...pair(cone([0.28, -0.02, 0.34], [0.5, -0.12, 0.95], 0.1, 0.035, { color: SKIN, k: 0.1 })),
    ...pair(cone([-0.32, -0.03, 0.26], [-0.55, -0.05, 0.5], 0.07, 0.03, { color: SKIN, k: 0.08 })),
    cone([-0.55, 0.0, 0], [-0.8, -0.04, 0], 0.07, 0.015, { color: SKIN, k: 0.06 }),
  ], { h: 0.03, k: 0.08, paint: plate })
}

const SX = Math.SQRT1_2, TURTLE_D = 6.2

/** La tortue : de gauche à droite de l'écran, très lentement, derrière la pièce ; elle monte et descend, nage en roulant un peu. */
export function Turtle() {
  const g = useRef<Group>(null!), t = useRef(0.62), ph = useRef(0)
  const geo = useMemo(turtleGeo, [])
  useEffect(() => () => geo.dispose(), [geo])
  useFrame((_, dt) => {
    const d = reduceMotion ? 0 : Math.min(dt, 0.05)
    t.current = (t.current + d * 0.0085) % 1
    ph.current += d * 0.7
    const u = -11 + t.current * 22, y = 1.3 + Math.sin(ph.current * 0.5) * 0.35
    g.current.position.set((u - TURTLE_D) * SX, y, (-u - TURTLE_D) * SX)
    // la tête vers la droite de l'écran, un lent roulis et un nez qui suit la montée
    g.current.rotation.set(Math.sin(ph.current) * 0.12, -Math.PI / 4, Math.cos(ph.current * 0.5) * 0.12 + 0.05)
  })
  return (
    <group ref={g} userData={LIVE}>
      <mesh geometry={geo} material={D.turtle} scale={1.35} raycast={noRay} />
    </group>
  )
}

/** La neige marine : des grains pâles qui descendent lentement dans la colonne d'eau autour de la pièce, avec le courant. */
export function MarineSnow() {
  const pts = useRef<Points>(null!), mat = useRef(D.snow)
  const list = useMemo(() => Array.from({ length: 90 }, () => {
    const a = rand(0, TAU), d = 3.4 + Math.sqrt(Math.random()) * 8
    return { x: Math.cos(a) * d, z: Math.sin(a) * d, y: rand(-3, 6), v: rand(0.04, 0.12), ph: rand(0, TAU) }
  }), [])
  const geo = useMemo(() => new BufferGeometry().setAttribute('position', new Float32BufferAttribute(list.flatMap((s) => [s.x, s.y, s.z]), 3)), [list])
  useEffect(() => () => geo.dispose(), [geo])
  useWorldPointSize(mat, 0.07)
  useFrame((_, dt) => {
    const p = geo.attributes.position, d = reduceMotion ? 0 : Math.min(dt, 0.05)
    list.forEach((s, i) => {
      s.y -= s.v * d
      s.ph += d * 0.6
      if (s.y < -3) s.y = 6
      p.setXYZ(i, s.x + Math.sin(s.ph) * 0.25, s.y, s.z + Math.cos(s.ph * 0.8) * 0.25)
    })
    p.needsUpdate = true
  })
  return <points ref={pts} geometry={geo} material={D.snow} frustumCulled={false} raycast={noRay} renderOrder={3} userData={LIVE} />
}
