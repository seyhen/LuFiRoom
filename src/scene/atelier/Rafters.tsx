import { CatmullRomCurve3, MeshStandardMaterial, PlaneGeometry, TubeGeometry, Vector3 } from 'three'
import { canvasTex } from '../paint'
import { Part, SPH, noRay } from '../parts'
import { A } from './materials'
import { useShape } from './shape'

/** La charpente de vieux chêne : une sablière sur chaque mur, trois entraits, leurs jambettes et leurs ferrures (Blender : beams.py). */
export function Rafters() {
  return <Part geo={useShape('beams')} m={A.prop} />
}

// Petits cadres au mur de gauche : [z, y, largeur, hauteur, motif].
const FRAMES: [number, number, number, number, number][] = [[0.3, 2.95, 0.42, 0.52, 0], [0.82, 3.05, 0.34, 0.34, 1], [0.78, 2.6, 0.34, 0.26, 2], [1.25, 2.85, 0.42, 0.62, 3], [1.68, 3.1, 0.28, 0.36, 4], [1.7, 2.65, 0.28, 0.28, 0]]
const COLORS = ['#f0c4bc', '#9db59a', '#2c4a6e', '#d9a441', '#c7703e']
// les cinq motifs sur une seule planche, 96 × 128 chacun : un seul matériau, un seul tracé pour toute la galerie
const N = COLORS.length
const sheet = new MeshStandardMaterial({
  roughness: 0.8,
  map: canvasTex(96 * N, 128, (x) => COLORS.forEach((c, i) => {
    x.save(); x.translate(96 * i, 0); x.beginPath(); x.rect(0, 0, 96, 128); x.clip()
    x.fillStyle = '#fbf8f0'; x.fillRect(0, 0, 96, 128)
    x.fillStyle = c
    if (i % 3 === 0) { x.beginPath(); x.arc(48, 56, 26, 0, Math.PI * 2); x.fill(); x.fillStyle = COLORS[(i + 2) % 5]; x.fillRect(14, 86, 68, 20) }
    else if (i % 3 === 1) { x.beginPath(); x.moveTo(10, 110); x.lineTo(40, 40); x.lineTo(62, 80); x.lineTo(86, 30); x.lineTo(86, 110); x.fill() }
    else { for (let k = 0; k < 4; k++) { x.fillRect(16 + k * 18, 30 + (k % 2) * 14, 12, 70 - (k % 2) * 14) } }
    x.restore()
  })),
})
const printGeos = FRAMES.map(([, , w, h, k]) => {
  const g = new PlaneGeometry(w - 0.075, h - 0.075), uv = g.attributes.uv
  // un liseré de 2 % : le motif voisin ne bave pas au bord
  for (let i = 0; i < uv.count; i++) uv.setX(i, (k + 0.02 + uv.getX(i) * 0.96) / N)
  return g
})

/** Les illustrations au-dessus du fauteuil (leurs cadres sont dans `leftwall`), et une guirlande d'ampoules qui court le long de la sablière. */
export function Gallery() {
  return (
    <>
      {FRAMES.map(([z, y], i) => <mesh key={i} geometry={printGeos[i]} material={sheet} position={[-2.963, y, z]} rotation-y={Math.PI / 2} receiveShadow />)}
      <mesh geometry={wire} material={A.ink} raycast={noRay} />
      {BULBS.map((p, i) => (
        <mesh key={i} geometry={SPH} material={A.bulb} scale={[0.035, 0.045, 0.035]} position={[p.x, p.y - 0.05, p.z]} />
      ))}
    </>
  )
}
const pts = Array.from({ length: 31 }, (_, i) => { const k = i / 30, z = -2.8 + k * 5.8; return new Vector3(-2.75, 3.95 - 0.16 * Math.abs(Math.sin(k * Math.PI * 4)), z) })
const wire = new TubeGeometry(new CatmullRomCurve3(pts), 90, 0.007, 4, false)
const BULBS = Array.from({ length: 16 }, (_, i) => pts[Math.round(((i + 0.5) / 16) * 30)])
