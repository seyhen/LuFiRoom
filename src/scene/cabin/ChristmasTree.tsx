import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, CatmullRomCurve3, Color, ExtrudeGeometry, Shape, SphereGeometry, TubeGeometry, Vector2, Vector3, type InstancedMesh, type Sprite } from 'three'
import { TAU, smooth } from '../../math'
import { Batch, Part, noRay, type Item, type V3 } from '../parts'
import { mood, reduceMotion } from '../anim'
import { glowTex } from '../textures'
import { M } from '../materials'
import { C } from './materials'
import { useBaked } from './models'

const POS = [-2.0, 0, 2.0] as const

// Les cinq jupes du sapin (hauteur, rayon, étendue), leurs festons et leur phase : les mêmes que dans scripts/blender/cabin/tree.py, pour
// poser les ampoules sur la vraie surface du modèle.
const TIERS: [number, number, number][] = [[0.58, 0.98, 0.5], [0.92, 0.83, 0.5], [1.25, 0.67, 0.48], [1.56, 0.5, 0.44], [1.83, 0.33, 0.46]]
const LOBES = [11, 10, 9, 8, 6]
const STAR_Y = 2.45

/** Un point du flanc d'une jupe (`skirt_at` de scripts/blender/cabin/_lib.py), `out` au-dessus de la surface. `a` : angle depuis un creux ; `t` : 0 au centre, 1 au bord. */
export function skirtAt([y, R, h]: [number, number, number], lobes: number, ph: number, a: number, t: number, out: number): V3 {
  const l = Math.abs(Math.sin((a * lobes) / 2)) ** 0.55
  const r = R * (0.04 + 0.96 * t ** 0.95) * (1 - 0.2 * (1 - l) * t ** 1.5) + out
  return [Math.cos(a + ph) * r, y + h * (1 - t) ** 1.45 - h * 0.2 * l * t ** 3 + out * 0.5, Math.sin(a + ph) * r]
}

/** Étoile à cinq branches aux bouts arrondis. `depth` : épaisseur. */
function starGeo(R: number, r: number, depth = 0.05) {
  const pts = Array.from({ length: 10 }, (_, i) => {
    const a = Math.PI / 2 + (i * Math.PI) / 5, d = i % 2 ? r : R
    return new Vector2(Math.cos(a) * d, Math.sin(a) * d)
  })
  const k = 0.3, s = new Shape()
  const start = pts[0].clone().lerp(pts[1], k)
  s.moveTo(start.x, start.y)
  for (let i = 1; i <= 10; i++) {
    const p = pts[i % 10]
    if (i % 2) {
      s.lineTo(p.x, p.y)
      continue
    }
    const a = pts[i - 1].clone().lerp(p, 1 - k), b = p.clone().lerp(pts[(i + 1) % 10], k)
    s.lineTo(a.x, a.y)
    s.quadraticCurveTo(p.x, p.y, b.x, b.y)
  }
  const g = new ExtrudeGeometry(s, { depth, bevelEnabled: true, bevelThickness: depth * 0.7, bevelSize: depth * 0.6, bevelSegments: 4, curveSegments: 6 })
  g.center()
  return g
}
const STAR = starGeo(0.2, 0.095, 0.06)

// Tirage fixe, pour que le sapin soit le même à chaque visite.
const hash = (i: number) => {
  const v = Math.sin(i * 12.9898) * 43758.5453
  return v - Math.floor(v)
}

// Les ampoules, en un seul tracé : une par feston du sapin (au milieu, juste au-dessus du bord), et les vingt de la guirlande du mur de
// gauche. Or et blanc chaud surtout, un peu de rose et de menthe.
export const BULB = [0xffd36b, 0xfff0c8, 0xff9fb0, 0xffd36b, 0xfff0c8, 0x9ff0d4]
export const BULB_GEO = new SphereGeometry(1, 12, 8)
const onTree: Item[] = TIERS.flatMap((tier, k) =>
  Array.from({ length: LOBES[k] }, (_, j): Item => {
    const [x, y, z] = skirtAt(tier, LOBES[k], k * 1.1, ((j + 0.5) / LOBES[k]) * TAU, 0.7 + (j % 2) * 0.12, 0.03)
    return { p: [POS[0] + x, y, POS[2] + z], s: 0.036, c: BULB[(j + k * 2) % BULB.length] }
  }),
)
const fy = (f: number) => 4.1 - 0.3 * Math.sin(Math.PI * ((f * 2) % 1))
const onWall: Item[] = Array.from({ length: 20 }, (_, i): Item => {
  const f = (i + 0.5) / 20
  return { p: [-2.9, fy(f) - 0.075, 2.95 - f * 5.85], s: [0.052, 0.07, 0.052], c: BULB[i % 3] }
})
const SOCKETS: Item[] = onWall.map((b) => ({ p: [b.p[0], b.p[1] + 0.072, b.p[2]], s: [0.03, 0.03, 0.03] }))
const WIRE = new TubeGeometry(new CatmullRomCurve3(Array.from({ length: 41 }, (_, i) => new Vector3(-2.92, fy(i / 40), 2.95 - (i / 40) * 5.85))), 80, 0.013, 5, false)
const bulbs = [...onTree, ...onWall]
const bulbBase = bulbs.map((b) => new Color(b.c))

const lit = new Color()
/** Fait scintiller une série d'ampoules (`base` : leurs couleurs), plus vives la nuit. Fixes si on réduit les animations. */
export function twinkle(mesh: InstancedMesh, base: Color[], t: number) {
  const n = smooth(mood.night)
  base.forEach((c, i) => {
    const tw = reduceMotion ? 0.5 : 0.5 + 0.5 * Math.sin(t * 1.9 + hash(i + 200) * TAU)
    mesh.setColorAt(i, lit.copy(c).multiplyScalar(0.72 + n * 0.2 + tw * (0.12 + n * 0.25)))
  })
  mesh.instanceColor!.needsUpdate = true
}

/**
 * Le sapin (scripts/blender/cabin/tree.py) : cinq jupes à festons, guirlande de perles, boules, nœuds, sucres d'orge, bonshommes de pain
 * d'épice, jupe de feutre à pompons. Ici, ce qui brille : les ampoules (avec la guirlande du mur), l'étoile et les halos.
 */
export function ChristmasTree() {
  const [body, needles] = useBaked('tree', { roughness: 0.55, clearcoat: 0.3, clearcoatRoughness: 0.3 })
  const lights = useRef<InstancedMesh>(null!), glow = useRef<Sprite>(null!), starGlow = useRef<Sprite>(null!)
  useFrame(({ clock }) => {
    const n = smooth(mood.night)
    twinkle(lights.current, bulbBase, clock.elapsedTime)
    C.gold.emissiveIntensity = 0.2 + n * 0.8
    glow.current.material.opacity = n * 0.42
    starGlow.current.material.opacity = 0.12 + n * 0.6
  })
  return (
    <group>
      <Part geo={body} m={needles} p={[POS[0], 0, POS[2]]} />
      <Batch ref={lights} geo={BULB_GEO} m={C.bulb} items={bulbs} />
      <Batch geo={BULB_GEO} m={M.plum} items={SOCKETS} />
      <Part geo={WIRE} m={M.plum} castShadow={false} />
      <Part geo={STAR} m={C.gold} p={[POS[0], STAR_Y, POS[2]]} rotation-y={Math.PI / 4} castShadow={false} />
      <sprite ref={starGlow} scale={0.85} position={[POS[0] + 0.05, STAR_Y, POS[2] + 0.05]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
      <sprite ref={glow} scale={3.4} position={[POS[0] + 0.3, 1.3, POS[2] + 0.3]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}
