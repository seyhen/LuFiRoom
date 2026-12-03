import { BufferGeometry, Color, Euler, Float32BufferAttribute, LatheGeometry, Matrix4, Quaternion, SphereGeometry, Vector2, Vector3 } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { rbox, type V3 } from '../../parts'

// Les objets de toilette du ciel : sur les nuages de mousse les plus lointains (les coins, dont rien ne remplissait la silhouette), un flacon
// de shampoing, une brosse à dents dans son gobelet, un savon sur sa coupelle, un canard de bain, un bocal de sels. Tous en pastel, d'un seul
// maillage à couleurs de sommets (un seul tracé), tournés (`LatheGeometry`) quand c'est rond, assez grands pour se lire de loin. Ils prennent
// le matériau des grosses bulles (`O.thing`) et le fondu large de la mousse : plus ils sont loin, plus ils sont pâles.

const SPH = new SphereGeometry(1, 14, 10)
const M4 = new Matrix4(), Q = new Quaternion(), E = new Euler()

/** Une copie colorée de `g` (non indexée, sans autre attribut que position, normale, uv, couleur), posée en `p`, tournée de `r`, à l'échelle `s`. */
function bake(g: BufferGeometry, color: number, p: V3 = [0, 0, 0], r: V3 = [0, 0, 0], s: V3 | number = 1): BufferGeometry {
  const c = g.index ? g.toNonIndexed() : g.clone()
  for (const k of Object.keys(c.attributes)) if (k !== 'position' && k !== 'normal' && k !== 'uv') c.deleteAttribute(k)
  const sv = typeof s === 'number' ? new Vector3(s, s, s) : new Vector3(...s)
  c.applyMatrix4(M4.compose(new Vector3(...p), Q.setFromEuler(E.set(...r)), sv))
  if (!c.attributes.uv) c.setAttribute('uv', new Float32BufferAttribute(new Float32Array(c.attributes.position.count * 2), 2))
  const n = c.attributes.position.count, tint = new Color(color), a = new Float32Array(n * 3)
  for (let i = 0; i < n; i++) a.set([tint.r, tint.g, tint.b], i * 3)
  c.setAttribute('color', new Float32BufferAttribute(a, 3))
  return c
}
const lathe = (pts: [number, number][], seg = 22) => new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), seg)
const sph = (p: V3, s: V3 | number, color: number) => bake(SPH, color, p, [0, 0, 0], s)

/** Le flacon de shampoing rose, à pompe (haut ~1,5) : épaules rondes, bandeau d'étiquette clair, bague blanche, tige et bec lilas. */
function shampoo(): BufferGeometry[] {
  const body = lathe([[0, 0], [0.3, 0], [0.34, 0.05], [0.35, 0.2], [0.35, 0.7], [0.32, 0.9], [0.22, 1.02], [0.13, 1.06], [0, 1.06]])
  const band = lathe([[0.352, 0.28], [0.36, 0.3], [0.36, 0.64], [0.352, 0.66]])
  const ring = lathe([[0, 1.04], [0.14, 1.04], [0.14, 1.12], [0.11, 1.14], [0, 1.14]])
  return [
    bake(body, 0xf4a3bf), bake(band, 0xfff1f4), bake(ring, 0xfff6f0),
    bake(lathe([[0, 1.12], [0.04, 1.12], [0.04, 1.3], [0, 1.3]], 8), 0xe6dcf5),
    bake(rbox(0.34, 0.12, 0.13, 0.05), 0xc9b4ea, [0.1, 1.34, 0]),
    sph([-0.1, 0.46, 0.355], [0.07, 0.08, 0.02], 0xf0809f), // un petit cœur sur l'étiquette
    sph([-0.04, 0.46, 0.355], [0.07, 0.08, 0.02], 0xf0809f),
  ]
}

/** Une brosse à dents (haut ~1,5) : manche plat lilas qui s'évase, tête en bout, rang de poils blancs et bleus. Penchée dans un gobelet menthe. */
function toothbrush(): BufferGeometry[] {
  const cup = lathe([[0, 0], [0.36, 0], [0.38, 0.04], [0.42, 0.62], [0.45, 0.66], [0.42, 0.68], [0.36, 0.68], [0.36, 0.55], [0, 0.55]])
  const stripe = lathe([[0.388, 0.2], [0.4, 0.22], [0.416, 0.4], [0.404, 0.42]])
  const out: BufferGeometry[] = [bake(cup, 0xa8e4d0), bake(stripe, 0xfff2f0)]
  // une brosse se construit droite (pied à l'origine) puis s'incline autour du fond du gobelet
  const brush = (lean: number, z: number, handle: number, head: number): BufferGeometry[] => {
    const at: V3 = [0, 0.15, z], rot: V3 = [0, 0, lean]
    return [
      bake(rbox(0.1, 1.15, 0.06, 0.025), handle, [0, 0.9, 0], [0, 0, 0]),
      bake(rbox(0.14, 0.34, 0.07, 0.03), handle, [0, 1.62, 0], [0, 0, 0]),
      bake(rbox(0.12, 0.28, 0.05, 0.02), 0xfdfdfd, [0, 1.64, 0.055], [0, 0, 0]),
      bake(rbox(0.06, 0.1, 0.055, 0.02), head, [0, 1.5, 0.058], [0, 0, 0]),
    ].map((g) => { g.applyMatrix4(M4.compose(new Vector3(...at), Q.setFromEuler(E.set(...rot)), new Vector3(1, 1, 1))); return g })
  }
  out.push(...brush(-0.2, 0.0, 0xc8b4f0, 0x7ab8f0), ...brush(0.15, -0.14, 0xf6a6c0, 0xf47a9c))
  return out
}

/** Un savon et sa coupelle (bas, ~0,6) : coupelle ivoire à bord relevé, deux pains (beurre, rose) de biais, des bulles dessus. */
function soapDish(): BufferGeometry[] {
  const dish = lathe([[0, 0], [0.55, 0], [0.62, 0.05], [0.66, 0.14], [0.6, 0.12], [0.54, 0.08], [0, 0.08]])
  return [
    bake(dish, 0xfff0e2),
    bake(rbox(0.7, 0.26, 0.42, 0.1), 0xfbe39a, [-0.05, 0.2, 0.05], [0, 0.35, 0]),
    bake(rbox(0.5, 0.2, 0.34, 0.08), 0xf8b8cc, [0.12, 0.44, 0.0], [0, -0.3, 0.1]),
    sph([-0.28, 0.5, 0.22], 0.12, 0xffffff), sph([-0.1, 0.55, 0.3], 0.08, 0xfef6fb), sph([0.34, 0.6, -0.12], 0.1, 0xffffff), sph([0.26, 0.66, -0.18], 0.06, 0xfef6fb),
  ]
}

/** Un canard de bain (haut ~1,1), de sept sphères : corps, queue relevée, tête, bec, deux ailes, deux yeux, sur un flocon de mousse. Tourné vers +x. */
function duck(): BufferGeometry[] {
  const Y = 0xf8d24c, W = 0xf1c23c
  return [
    sph([0, 0.0, 0], [0.62, 0.15, 0.5], 0xfff4ee),
    sph([0, 0.4, 0], [0.5, 0.36, 0.4], Y),
    sph([-0.44, 0.6, 0], [0.2, 0.15, 0.17], Y),
    sph([0.26, 0.86, 0], [0.27, 0.26, 0.25], Y),
    sph([0.52, 0.8, 0], [0.16, 0.07, 0.15], 0xf49a3c),
    sph([-0.05, 0.46, 0.34], [0.3, 0.2, 0.1], W), sph([-0.05, 0.46, -0.34], [0.3, 0.2, 0.1], W),
    sph([0.42, 0.96, 0.15], 0.045, 0x2b2233), sph([0.42, 0.96, -0.15], 0.045, 0x2b2233),
  ]
}

/** Un bocal de sels de bain (haut ~1,1) : verre lilas pâle, sels roses dedans, bouchon de liège, ruban. */
function saltJar(): BufferGeometry[] {
  const jar = lathe([[0, 0], [0.38, 0], [0.42, 0.06], [0.44, 0.2], [0.44, 0.62], [0.38, 0.74], [0.24, 0.8], [0.24, 0.9], [0, 0.9]])
  const salt = lathe([[0, 0.04], [0.36, 0.04], [0.395, 0.2], [0.395, 0.52], [0, 0.56]])
  return [
    bake(jar, 0xe4d8f4), bake(salt, 0xf6b6cf),
    bake(lathe([[0, 0.9], [0.22, 0.9], [0.24, 0.98], [0.21, 1.1], [0, 1.1]], 14), 0xd9ae7c),
    bake(lathe([[0.245, 0.8], [0.262, 0.81], [0.262, 0.89], [0.245, 0.9]], 14), 0xf48aa8),
  ]
}

const TOYS: { make: () => BufferGeometry[]; size: number; turn: number }[] = [
  { make: shampoo, size: 1.5, turn: 0.4 },
  { make: duck, size: 1.7, turn: -Math.PI / 4 },
  { make: toothbrush, size: 1.3, turn: 0.2 },
  { make: soapDish, size: 2.2, turn: 0.3 },
  { make: saltJar, size: 1.6, turn: 0.1 },
]

/** Les objets de toilette posés sur les perchoirs des nuages lointains (voir `makeCloudlets`) : une seule géométrie pour tous. */
export function makeToiletries(perches: { p: V3; k: number }[]): BufferGeometry {
  const parts = perches.map(({ p, k }, i) => {
    const toy = TOYS[i % TOYS.length], s = toy.size * (0.85 + 0.3 * k)
    const pieces = toy.make(), g = mergeGeometries(pieces, false)!
    pieces.forEach((x) => x.dispose())
    g.applyMatrix4(M4.compose(new Vector3(p[0], p[1] - 0.12 * s, p[2]), Q.setFromEuler(E.set(0, toy.turn, 0)), new Vector3(s, s, s)))
    return g
  })
  if (!parts.length) return new BufferGeometry()
  const out = mergeGeometries(parts, false)!
  parts.forEach((x) => x.dispose())
  return out
}
