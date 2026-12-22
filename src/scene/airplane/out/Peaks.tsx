import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { BufferAttribute, Color, DoubleSide, LatheGeometry, PlaneGeometry, SphereGeometry, Vector2, type BufferGeometry, type Group } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { far } from '../../materials'
import { noise, skyFade, sstep } from '../../outdoor'
import { seeded } from '../../paint'
import { Batch, type Item } from '../../parts'
import { reduceMotion } from '../../anim'
import { LIVE } from '../../Static'
import { LOOK, S, SEA } from './layout'
import { O } from './materials'

const ROCK = new Color(0xaab3d4), ROCK_D = new Color(0x97a1c6), SNOW = new Color(0xedf1f8)
const MAT = skyFade(far(0xffffff, { vertexColors: true, roughness: 0.8, side: DoubleSide, emissive: 0xb4bedc, emissiveIntensity: 0.1 }), { r0: 9, r1: 22, stars: 1 })

/**
 * Une montagne : un profil de révolution concave (large au pied, raide en haut), un sommet arrondi ou un cratère, des arêtes qui creusent
 * les flancs, une calotte de neige dont la limite descend en langues dans les ravines. Les couleurs sont dans les sommets.
 */
function peak(h: number, R: number, crater: number, seed: number): BufferGeometry {
  const pts: Vector2[] = []
  const N = 18
  // un cratère creuse le haut ; sinon le haut est un dôme arrondi (rien de pointu)
  if (crater > 0) pts.push(new Vector2(0, h - 0.12), new Vector2(crater * 0.7, h - 0.06))
  else pts.push(new Vector2(0, h + 0.08), new Vector2(0.14, h + 0.05))
  for (let k = 0; k <= N; k++) {
    const t = k / N
    pts.push(new Vector2((crater || 0.22) + (R - (crater || 0.22)) * t ** 1.7, h * (1 - t)))
  }
  pts.push(new Vector2(R * 1.05, -0.6))
  const g = new LatheGeometry(pts, 64)
  const p = g.attributes.position, col = new Float32Array(p.count * 3), c = new Color()
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i), a = Math.atan2(z, x), t = 1 - Math.max(0, y) / h
    // les arêtes et les ravines : un rayon qui ondule avec l'angle, plus marqué à mi-pente ; des éperons qui s'évasent au pied
    const ridge = Math.sin(a * 7 + seed) * 0.6 + Math.sin(a * 13 + seed * 2) * 0.4
    const spur = Math.max(0, Math.sin(a * 4 + seed * 1.7)) * sstep(0.55, 1, t) * 0.22
    const k = 1 + ridge * 0.07 * Math.sin(Math.min(1, t * 1.6) * Math.PI) + spur
    p.setX(i, x * k)
    p.setZ(i, z * k)
    const snow = h * (0.7 + 0.08 * Math.sin(a * 9 + seed) + 0.06 * ridge)
    // la roche : plus claire sur les arêtes, plus sombre dans les ravines, et plus bleue vers le pied (la brume de nuages)
    c.copy(y > snow ? SNOW : ridge > 0.2 ? ROCK : ROCK_D)
    if (y <= snow) c.multiplyScalar(0.9 + 0.12 * noise(a * 3 + seed, y * 1.4))
    col.set([c.r, c.g, c.b], i * 3)
  }
  g.setAttribute('color', new BufferAttribute(col, 3))
  g.computeVertexNormals()
  return g
}

/**
 * Un massif : une grille posée à plat dont la hauteur suit un bruit à grosses bosses (jamais pointu : trois octaves, la deuxième en arêtes
 * douces), une crête qui s'élève au milieu et retombe aux bouts. La neige coiffe le haut et les pentes tournées vers le ciel. Les couleurs
 * sont dans les sommets ; la grille est locale (x vers la droite de l'écran, z en profondeur), on la tourne avec la caméra.
 */
function massif(w: number, d: number, h: number, seed: number): BufferGeometry {
  const nx = 44, nz = 9
  const g = new PlaneGeometry(w, d, nx, nz)
  g.rotateX(-Math.PI / 2)
  const p = g.attributes.position, col = new Float32Array(p.count * 3), c = new Color()
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), z = p.getZ(i), u = x / w + 0.5, v = z / d + 0.5
    const env = sstep(0, 0.28, u) * sstep(1, 0.72, u) * sstep(0, 0.34, v) * sstep(1, 0.5, v)
    const bump = 0.5 + 0.5 * noise(x * 0.34 + seed, z * 0.5 + seed * 2)
    const soft = 0.5 + 0.5 * noise(x * 0.8 + seed * 3, z * 1.1)
    const arete = 1 - Math.abs(noise(x * 0.55 + seed * 5, z * 0.7))
    const y = env * h * (0.35 + 0.45 * bump + 0.22 * soft * arete) - 0.6
    p.setY(i, Math.max(-0.7, y))
    const t = Math.max(0, y) / h
    const snow = 0.62 + 0.12 * noise(x * 1.2 + seed, z * 1.2)
    c.copy(t > snow ? SNOW : ROCK_D).lerp(ROCK, 0.45 * arete)
    c.multiplyScalar(0.88 + 0.14 * noise(x * 2.2, z * 2.2 + seed))
    col.set([c.r, c.g, c.b], i * 3)
  }
  g.setAttribute('color', new BufferAttribute(col, 3))
  g.computeVertexNormals()
  return g
}

/** Le pied d'une montagne posé un peu au-dessus du fond de la mer de nuages (ses flancs de roche sortent : enfoui plus bas, on ne voyait qu'un cône blanc), à la place d'écran `sx` et à la profondeur `dz` (voir `S`). */
function at(sx: number, dz: number) {
  const y = SEA + 0.2, sy = (y - LOOK[1] - 0.492 * dz) / 0.861
  const p = S(sx, sy, dz)
  return [p[0], y, p[2]] as const
}

/** Un chapeau de nuage lenticulaire : une soucoupe à bord arrondi, plus épaisse au milieu (le profil tourne autour de y). */
function saucer(r: number, h: number): BufferGeometry {
  const pts = [[0, h], [0.4, h * 0.95], [0.75, h * 0.7], [0.95, h * 0.3], [1, 0], [0.94, -h * 0.35], [0.7, -h * 0.7], [0.35, -h * 0.9], [0, -h]].map(([x, y]) => new Vector2(x * r, y)).reverse() // du bas vers le haut : sinon les faces regardent dedans
  return new LatheGeometry(pts, 36)
}

const CAP = [
  { r: 1.35, h: 0.16, y: 0, tilt: 0.04 },
  { r: 1.0, h: 0.13, y: 0.2, tilt: -0.05 },
  { r: 0.64, h: 0.11, y: 0.38, tilt: 0.06 },
]
const SUMMIT = at(1.6, -13)

/**
 * Le volcan et son chapeau : un nuage lenticulaire (trois soucoupes empilées) posé juste au-dessus du cratère, qui tourne si lentement qu'on
 * ne le voit pas bouger tout de suite, et respire un peu. Il prend le matériau des nuages (dessus clair, ventre teinté, liseré).
 */
function HatCloud() {
  const g = useRef<Group>(null!), parts = useRef<(Group | null)[]>([])
  const geos = useMemo(() => CAP.map((c) => saucer(c.r, c.h)), [])
  useEffect(() => () => geos.forEach((x) => x.dispose()), [geos])
  const ph = useRef(0)
  useFrame((_, dt) => {
    if (reduceMotion) return
    ph.current += Math.min(dt, 0.05) * 0.35
    parts.current.forEach((o, i) => {
      if (!o) return
      o.rotation.y = ph.current * 0.12 * (i % 2 ? -1 : 1)
      o.scale.y = 1 + Math.sin(ph.current + i * 1.7) * 0.06
    })
  })
  // le sommet : cratère à 2,7 de haut, le chapeau le coiffe
  return (
    <group ref={g} position={[SUMMIT[0], SUMMIT[1] + 2.7 + 0.18, SUMMIT[2]]} userData={LIVE}>
      {geos.map((geo, i) => (
        <group key={i} ref={(o) => void (parts.current[i] = o)} position={[0, CAP[i].y, 0]} rotation-z={CAP[i].tilt}>
          <mesh geometry={geo} material={O.bank} />
        </group>
      ))}
    </group>
  )
}

/**
 * Les sommets qui percent la mer de nuages au fond : un grand volcan enneigé au cratère tronqué, coiffé d'un nuage lenticulaire (on approche de
 * Tokyo : l'étiquette de la valise dit « TYO »), trois pics plus bas dans les coins du haut, et deux massifs au fond à gauche et à droite, aux
 * crêtes bosselées, qui remplissent les coins du haut. Pâles et loin, fondus dans le ciel (`skyFade` large) ; la nuit, la lune les éclaire et les
 * étoiles les voilent. Un seul maillage, un seul tracé ; le chapeau de nuages et des bouts de brume en plus.
 */
export function Peaks() {
  const geo = useMemo(() => {
    const parts: BufferGeometry[] = ([
      [1.6, -13, 2.7, 4.6, 0.25, 1],
      [-6.6, -11, 1.9, 3.2, 0, 3],
      [-8.8, -10, 1.3, 2.4, 0, 5],
      [7.6, -10, 1.8, 3.0, 0, 7],
    ] as const).map(([sx, dz, h, R, cr, seed]) => {
      const g = peak(h, R, cr, seed), [x, y, z] = at(sx, dz)
      g.translate(x, y, z)
      return g
    })
    // deux massifs lointains : un à gauche (haut gauche de l'écran), un à droite ; la grille est tournée pour que x aille vers la droite de l'écran
    for (const [sx, dz, w, d, h, seed] of [[-13.5, -12.5, 11, 4.2, 2.6, 2], [12.5, -11.5, 10, 4, 2.3, 6], [-0.5, -17, 13, 4, 1.9, 9]] as const) {
      const g = massif(w, d, h, seed)
      g.rotateY(Math.PI / 4)
      const [x, y, z] = at(sx, dz)
      g.translate(x, y, z)
      parts.push(g)
    }
    const m = mergeGeometries(parts)
    parts.forEach((g) => g.dispose())
    return m
  }, [])
  useEffect(() => () => geo.dispose(), [geo])
  // de la brume au pied : des bancs plats et pâles qui ceinturent les montagnes (elles ne sortent pas d'un trait net du sol de nuages)
  const mist = useMemo<Item[]>(() => {
    const r = seeded(5), out: Item[] = []
    for (const [sx, dz, w, n] of [[1.6, -13, 4.6, 9], [-6.6, -11, 3.2, 6], [-8.8, -10, 2.6, 5], [7.6, -10, 3.0, 6], [-13.5, -12.5, 6, 8], [12.5, -11.5, 5, 7]] as const) {
      const [x, y, z] = at(sx, dz)
      for (let i = 0; i < n; i++) {
        const a = (i / n) * Math.PI * 2 + r(), d = w * (0.55 + 0.35 * r()), s = 0.55 + r() * 0.5
        out.push({ p: [x + Math.cos(a) * d, y + 0.05 + r() * 0.15, z + Math.sin(a) * d], s: [s * 1.5, s * 0.5, s * 1.1], c: 0xdfe6f6 })
      }
    }
    return out
  }, [])
  return (
    <>
      <mesh geometry={geo} material={MAT} />
      <Batch geo={MIST} m={O.bank} items={mist} />
      <HatCloud />
    </>
  )
}
const MIST = new SphereGeometry(1, 10, 7)
