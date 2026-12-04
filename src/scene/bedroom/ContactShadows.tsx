import { BufferGeometry, CanvasTexture, DoubleSide, Float32BufferAttribute, MeshBasicMaterial } from 'three'
import { noRay } from '../parts'
import { makeCanvas } from '../textures'

// Les ombres de contact : sous le lit, les meubles, les pots et le pouf, un halo doux et sombre sur le parquet. L'ombre portée du soleil ne
// donne rien sous un meuble (le lit flottait à l'écran, ses pieds ne touchaient pas le sol) et l'occlusion ambiante ne descend pas si
// bas. Un seul tracé : tous les plans sont fondus dans un maillage, l'opacité de chacun vient de son sommet (couleur à quatre composantes).
// Le plan est à 7,5 cm : au-dessus du tapis (qui s'étend sous le lit), invisible de côté.
const Y = 0.076
// [x du centre, z du centre, largeur sur x, profondeur sur z, opacité]
const SPOTS: [number, number, number, number, number][] = [
  [-1.6, -0.7, 3.2, 2.95, 0.55], // le lit
  [-2.5, -2.52, 1.35, 1.3, 0.4], // la table de chevet
  [1.6, -2.45, 3.0, 1.35, 0.28], // le bureau
  [1.55, -1.55, 1.2, 1.2, 0.3], // la chaise
  [-2.5, 2.45, 0.95, 0.95, 0.38], // le pot de la monstera
  [3.0, -1.7, 0.7, 0.7, 0.35], // la sansevière
  [-1.1, 2.55, 1.0, 1.0, 0.38], // le panier
  [2.4, 2.25, 0.95, 0.95, 0.4], // l'ours
  [1.92, 1.02, 1.3, 1.25, 0.32], // le pouf
  [2.82, 0.5, 0.8, 0.8, 0.3], // le tabouret
  [-2.45, 1.05, 0.9, 0.7, 0.3], // la pile de livres
]

// le halo : un rectangle aux coins ronds dont on ne garde que l'ombre floue (le rectangle est dessiné hors de la toile)
const tex = (() => {
  const [c, x] = makeCanvas(128, 128)
  x.clearRect(0, 0, 128, 128)
  x.shadowColor = 'rgba(70,45,110,1)'
  x.shadowBlur = 22
  x.shadowOffsetX = 1000
  x.fillStyle = '#000'
  x.beginPath()
  x.roundRect(30 - 1000, 30, 68, 68, 22)
  x.fill()
  const t = new CanvasTexture(c)
  t.anisotropy = 2
  return t
})()

const geo = (() => {
  const pos: number[] = [], uv: number[] = [], col: number[] = []
  for (const [cx, cz, w, d, a] of SPOTS) {
    for (const [u, v] of [[0, 0], [1, 0], [1, 1], [0, 0], [1, 1], [0, 1]] as const) {
      pos.push(cx + (u - 0.5) * w, Y, cz + (v - 0.5) * d)
      uv.push(u, 1 - v)
      col.push(1, 1, 1, Math.min(0.9, a * 1.7))
    }
  }
  const g = new BufferGeometry()
  g.setAttribute('position', new Float32BufferAttribute(pos, 3))
  g.setAttribute('uv', new Float32BufferAttribute(uv, 2))
  g.setAttribute('color', new Float32BufferAttribute(col, 4))
  return g
})()
const mat = new MeshBasicMaterial({ map: tex, vertexColors: true, transparent: true, depthWrite: false, side: DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 })

/** Les ombres de contact sous les meubles de la chambre. */
export function ContactShadows() {
  return <mesh geometry={geo} material={mat} raycast={noRay} renderOrder={1} />
}
