import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { BufferGeometry, BoxGeometry, Color, ExtrudeGeometry, Float32BufferAttribute, LatheGeometry, MeshBasicMaterial, Shape, Vector2, type Group, type Material } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { smooth } from '../../../math'
import { blob, cone, ell, type Blob } from '../../blob'
import { mood, reduceMotion } from '../../anim'
import { far } from '../../materials'
import { Part, cyl, noRay, rbox } from '../../parts'
import { skyFade } from '../../outdoor'
import { LIVE } from '../../Static'

// Ce qu'on ajoute à la rue de la laverie (2026-12-02) : trois enseignes au néon sur la façade d'en face (la carotte du tabac, la croix verte
// d'une pharmacie, un verre de bar), une colonne Morris sur le trottoir de devant, et une passante sous son parapluie qui longe la vitrine
// de loin en loin. Tout reste dans les matériaux et les tracés de la rue : les enseignes sont UN seul maillage, la passante trois.

const F = { c: [0, 0] as [number, number], r0: 7.5, r1: 12.5 }
const SIDEWALK = -0.2

/* ---------------------------------------------------------------- les néons */

interface Piece { g: BufferGeometry; c: number; at?: [number, number, number]; rot?: [number, number, number] }
/** Fond des pièces en un seul maillage à couleurs de sommets (chacune est colorée, placée, passée en non indexé). */
function merge(pieces: Piece[]) {
  const gs = pieces.map(({ g, c, at = [0, 0, 0], rot = [0, 0, 0] }) => {
    const n = g.index ? g.toNonIndexed() : g.clone()
    for (const k of Object.keys(n.attributes)) if (k !== 'position' && k !== 'normal' && k !== 'uv') n.deleteAttribute(k)
    n.rotateX(rot[0]); n.rotateY(rot[1]); n.rotateZ(rot[2])
    n.translate(...at)
    const col = new Color(c), a = new Float32Array(n.attributes.position.count * 3)
    for (let i = 0; i < a.length; i += 3) { a[i] = col.r; a[i + 1] = col.g; a[i + 2] = col.b }
    n.setAttribute('color', new Float32BufferAttribute(a, 3))
    return n
  })
  return mergeGeometries(gs, false)!
}

/** Un polygone extrudé, dans le plan (z, y) : un panneau en drapeau, perpendiculaire à la façade (qui est sur +z). `w` d'épaisseur. */
function flag(pts: [number, number][], w: number) {
  const s = new Shape(pts.map(([x, y]) => new Vector2(x, y)))
  const g = new ExtrudeGeometry(s, { depth: w, bevelEnabled: false })
  g.translate(0, 0, -w / 2)
  g.rotateY(Math.PI / 2) // le plan du polygone (x, y) devient (z, y)
  return g
}
const grown = (pts: [number, number][], k: number): [number, number][] => pts.map(([x, y]) => [x * k, y * k])

const CARROT: [number, number][] = [[0, -0.95], [0.3, -0.1], [0.24, 0.35], [0, 0.95], [-0.24, 0.35], [-0.3, -0.1]]
const CROSS: [number, number][] = (() => {
  const a = 0.17, b = 0.55
  return [[-a, -b], [a, -b], [a, -a], [b, -a], [b, a], [a, a], [a, b], [-a, b], [-a, a], [-b, a], [-b, -a], [-a, -a]]
})()
const GLASS: [number, number][] = [[-0.4, 0.42], [0.4, 0.42], [0.05, -0.04], [0.05, -0.46], [0.26, -0.52], [-0.26, -0.52], [-0.05, -0.46], [-0.05, -0.04]]
const IRON = 0x1d2428

/** Une enseigne : un support, un fond sombre et la forme lumineuse un peu plus petite qui dépasse des deux côtés. `at` : le pied sur la façade (+z). */
function sign(pts: [number, number][], color: number, at: [number, number, number], span: number): Piece[] {
  const [x, y, z] = at
  return [
    { g: new BoxGeometry(0.05, 0.05, span * 0.9), c: IRON, at: [x, y, z + span * 0.45] },
    { g: flag(pts, 0.05), c: IRON, at: [x, y, z + span + 0.05] },
    { g: flag(grown(pts, 0.8), 0.1), c: color, at: [x, y, z + span + 0.05] },
  ]
}

const neonGeo = () => merge([
  // la carotte rouge du tabac, la croix verte d'une pharmacie sur le même immeuble, un verre magenta d'un bar sur celui d'à côté
  ...sign(CARROT, 0xff4a4a, [4.1, 2.3, -8.2], 0.55),
  ...sign(CROSS, 0x3fe08a, [9.2, 2.9, -8.2], 0.7),
  ...sign(GLASS, 0xff5fb8, [0.3, 2.4, -10.4], 0.6),
])

/** Les enseignes au néon : un tracé, une teinte qui s'allume le soir (ou sous la pluie) et reste douce le jour. */
export function Neon() {
  const geo = useMemo(neonGeo, [])
  const mat = useMemo(() => skyFade(new MeshBasicMaterial({ vertexColors: true, color: 0x888888 }), { ...F, r0: 11, r1: 18 }), [])
  useEffect(() => () => { geo.dispose(); mat.dispose() }, [geo, mat])
  useFrame(() => {
    const k = Math.min(1, smooth(mood.night) + mood.rain * 0.4)
    mat.color.setScalar(0.5 + 0.5 * k)
  })
  return <mesh geometry={geo} material={mat} raycast={noRay} />
}

/* ------------------------------------------------------------ colonne Morris */

const MORRIS = (() => {
  const base = new LatheGeometry([[0, 0], [0.4, 0], [0.42, 0.05], [0.4, 0.1], [0.34, 0.16], [0.31, 0.3], [0.33, 0.42], [0.31, 0.5], [0.29, 0.62], [0, 0.62]].map(([r, y]) => new Vector2(r, y)), 20)
  const cap = new LatheGeometry([[0, 0], [0.36, 0], [0.38, 0.04], [0.34, 0.1], [0.4, 0.14], [0.36, 0.2], [0.26, 0.3], [0.16, 0.4], [0.07, 0.5], [0.03, 0.62], [0, 0.66]].map(([r, y]) => new Vector2(r, y)), 20)
  return { base, cap }
})()

/**
 * Une colonne Morris : socle et chapeau de fonte verte tournés, un fût d'affiches éclairé de l'intérieur (il luit le soir), des montants verts
 * entre les panneaux. Dans le `<Static>` de la rue : elle ne prend que les matériaux déjà là (`green` pour la fonte, `lit` pour les
 * affiches, `red` et `stripe` pour quelques affiches de couleur).
 */
export function Morris({ at, green, lit, red, stripe }: { at: [number, number, number]; green: Material; lit: Material; red: Material; stripe: Material }) {
  const H = 1.5
  return (
    <group position={at}>
      <Part geo={MORRIS.base} m={green} castShadow={false} />
      <Part geo={cyl(0.31, 0.31, H, 20)} m={lit} p={[0, 0.62 + H / 2, 0]} castShadow={false} />
      {/* les affiches : des panneaux plats autour du fût, de trois teintes ; entre eux, un montant de fonte */}
      {Array.from({ length: 8 }, (_, i) => {
        const a = (i / 8) * Math.PI * 2, x = Math.cos(a) * 0.318, z = Math.sin(a) * 0.318
        return (
          <group key={i} position={[x, 0.62 + H / 2, z]} rotation-y={-a + Math.PI / 2}>
            <Part geo={rbox(0.2, 0.9 - (i % 3) * 0.14, 0.02, 0.008, 1)} m={i % 3 === 0 ? red : i % 3 === 1 ? stripe : lit} p={[0, (i % 2 ? 0.08 : -0.04), 0.005]} castShadow={false} />
            <Part geo={rbox(0.045, H, 0.05, 0.015, 1)} m={green} p={[0.15, 0, -0.012]} castShadow={false} />
          </group>
        )
      })}
      <Part geo={cyl(0.33, 0.33, 0.08, 20)} m={green} p={[0, 0.62 + 0.04, 0]} castShadow={false} />
      <Part geo={cyl(0.33, 0.33, 0.06, 20)} m={green} p={[0, 0.62 + H - 0.03, 0]} castShadow={false} />
      <Part geo={MORRIS.cap} m={green} p={[0, 0.62 + H, 0]} castShadow={false} />
    </group>
  )
}

/* ------------------------------------------------------- la passante au parapluie */

const COAT = 0xe0b868, SKIN = 0xf2c9a8, HAIR = 0x3a2a24, TROUSER = 0x2f3a52, SHOE = 0x22262c, SCARF = 0x4aa890, UMB = 0xe0605e, UMB2 = 0xf2d0c0
/** Le corps (manteau, tête, bras, parapluie) en une peau ; les deux jambes en deux autres, qui pivotent à la hanche. Face à +x, pieds à y = 0. */
type Parts = Blob | Parts[]
const walkerBody = (): Parts => [
  cone([0, 0.5, 0], [0, 1.0, 0], 0.2, 0.15, { color: COAT, k: 0.05 }),
  ell([0, 0.98, 0], [0.17, 0.12, 0.16], { color: COAT, k: 0.05 }),
  ell([0, 1.05, 0], [0.16, 0.06, 0.15], { color: SCARF, k: 0.04 }),
  ell([0.01, 1.2, 0], 0.14, { color: SKIN, k: 0.04 }),
  ell([-0.02, 1.26, 0], [0.15, 0.1, 0.15], { color: HAIR, k: 0.04 }),
  cone([0.02, 1.02, 0.13], [0.16, 1.28, 0.14], 0.05, 0.04, { color: COAT, k: 0.03 }),
  cone([0.16, 1.2, 0.14], [0.16, 1.98, 0.14], 0.016, 0.014, { color: 0x3a2a24, k: 0.01 }),
  // le dôme : un demi-ellipsoïde creusé, mince
  ell([0.16, 1.9, 0.14], [0.62, 0.3, 0.62], { color: UMB, k: 0.02 }),
  { t: 'box', c: [0.16, 1.5, 0.14], r: [1, 0.4, 1], round: 0.01, op: 'sub', k: 0.01 },
  ell([0.16, 1.84, 0.14], [0.56, 0.26, 0.56], { op: 'sub', k: 0.01 }),
  ell([0.16, 2.17, 0.14], 0.035, { color: UMB2, k: 0.01 }),
]
const walkerLeg = (): Parts => [
  cone([0, 0, 0], [0.02, -0.4, 0], 0.075, 0.058, { color: TROUSER, k: 0.03 }),
  ell([0.06, -0.43, 0], [0.11, 0.05, 0.07], { color: SHOE, k: 0.03 }),
]

/** Le pas : de loin en loin, elle entre à gauche de la vitrine, longe le trottoir devant la laverie, et sort avant le scooter. */
const WALK = { z: 5.75, x0: -8.2, x1: 1.6, speed: 0.55 }

export function Walker() {
  const root = useRef<Group>(null!), legs = useRef<Group[]>([])
  const body = useMemo(() => blob(walkerBody(), { h: 0.032, k: 0.04, pad: 0.04 }), [])
  const leg = useMemo(() => blob(walkerLeg(), { h: 0.026, k: 0.03, pad: 0.04 }), [])
  const mat = useMemo(() => skyFade(far(0xffffff, { vertexColors: true, roughness: 0.6 }), F), [])
  useEffect(() => () => { body.dispose(); leg.dispose(); mat.dispose() }, [body, leg, mat])
  const st = useRef({ x: WALK.x0, wait: 6, stride: 0, on: false })
  useFrame((_, delta) => {
    const s = st.current, g = root.current, dt = Math.min(delta, 0.05)
    if (reduceMotion || document.visibilityState !== 'visible') { g.visible = false; return }
    if (!s.on) {
      s.wait -= dt
      g.visible = false
      if (s.wait <= 0) { s.on = true; s.x = WALK.x0 }
      return
    }
    s.x += WALK.speed * dt
    s.stride += dt * WALK.speed * 4.4 // la phase du pas s'additionne image après image
    if (s.x > WALK.x1) { s.on = false; s.wait = 40 + Math.random() * 50; g.visible = false; return }
    g.visible = true
    const fade = Math.min(1, (s.x - WALK.x0) / 0.8, (WALK.x1 - s.x) / 0.8) // elle apparaît et disparaît sans s'arrêter net
    g.position.set(s.x, SIDEWALK + 0.0 + Math.abs(Math.sin(s.stride)) * 0.03, WALK.z)
    g.scale.setScalar(0.75 + 0.25 * fade)
    legs.current[0].rotation.z = Math.sin(s.stride) * 0.5
    legs.current[1].rotation.z = -Math.sin(s.stride) * 0.5
    root.current.rotation.z = Math.sin(s.stride * 0.5) * 0.015
  })
  return (
    <group ref={root} userData={LIVE} visible={false}>
      <mesh geometry={body} material={mat} raycast={noRay} />
      {[-0.09, 0.09].map((z, i) => (
        <group key={i} ref={(o) => { if (o) legs.current[i] = o }} position={[0, 0.5, z]}>
          <mesh geometry={leg} material={mat} raycast={noRay} />
        </group>
      ))}
    </group>
  )
}
