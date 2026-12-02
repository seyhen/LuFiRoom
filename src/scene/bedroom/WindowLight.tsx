import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, BufferGeometry, CanvasTexture, Color, DoubleSide, Float32BufferAttribute, Matrix4, MeshBasicMaterial, PlaneGeometry } from 'three'
import { makeCanvas } from '../textures'
import { smooth } from '../../math'
import { mood } from '../anim'
import { noRay } from '../parts'
import { B } from './materials'
import { rainGlassTex } from './textures'

// La fenêtre projetée sur le sol et le tapis, un peu de biais : chaude le jour, bleutée la nuit, plus pâle sous la pluie, blanche sous la neige.
const geo = new PlaneGeometry(2.5, 1.9)
geo.applyMatrix4(new Matrix4().makeShear(0.35, 0, 0, 0, 0, 0))
const DAY = new Color(0xffe4a8), NIGHT = new Color(0x9db4ff), SNOW = new Color(0xe8f0ff)
rainGlassTex.repeat.set(2, 3)

// Le rayon de soleil : le volume de lumière qui relie la fenêtre (mur du fond) à sa tache au sol, quatre pans additifs, clairs
// près de la vitre et qui s'éteignent en touchant le sol. Chaque coin de la fenêtre descend vers le coin de la tache qui lui répond
// (le haut de la fenêtre éclaire le bord de la tache le plus loin du mur).
const WIN_C: [number, number, number][] = [[0.25, 3.8, -2.88], [2.55, 3.8, -2.88], [2.55, 2.15, -2.88], [0.25, 2.15, -2.88]]
const patch = (u: number, v: number): [number, number, number] => [1.5 + u + 0.35 * v, 0.1, -0.85 - v]
const FLOOR_C = [patch(-1.25, -0.95), patch(1.25, -0.95), patch(1.25, 0.95), patch(-1.25, 0.95)]
// Chaque pan porte un dégradé doux : fondu sur ses deux bords (pas d'arête nette), clair près de la vitre, éteint au sol.
const shaftTex = (() => {
  const [c, x] = makeCanvas(64, 128)
  const img = x.createImageData(64, 128)
  for (let j = 0; j < 128; j++) for (let i = 0; i < 64; i++) {
    const u = i / 63, v = j / 127
    const k = Math.sin(Math.PI * u) ** 2 * (1 - v) ** 1.6 * Math.min(1, v * 8 + 0.3)
    const o = (j * 64 + i) * 4
    img.data[o] = img.data[o + 1] = img.data[o + 2] = Math.round(255 * k)
    img.data[o + 3] = 255
  }
  x.putImageData(img, 0, 0)
  return new CanvasTexture(c)
})()
const shaft = (() => {
  const pos: number[] = [], uv: number[] = []
  for (let i = 0; i < 4; i++) {
    const a = WIN_C[i], b = WIN_C[(i + 1) % 4], c = FLOOR_C[(i + 1) % 4], d = FLOOR_C[i]
    for (const [p, u, v] of [[a, 0, 0], [b, 1, 0], [c, 1, 1], [a, 0, 0], [c, 1, 1], [d, 0, 1]] as const) {
      pos.push(...p)
      uv.push(u, 1 - v)
    }
  }
  const g = new BufferGeometry()
  g.setAttribute('position', new Float32BufferAttribute(pos, 3))
  g.setAttribute('uv', new Float32BufferAttribute(uv, 2))
  return g
})()
const shaftMat = new MeshBasicMaterial({ map: shaftTex, transparent: true, blending: AdditiveBlending, depthWrite: false, side: DoubleSide, opacity: 0 })

/** Tache de lumière de la fenêtre au sol ; fait aussi apparaître les gouttes sur la vitre quand il pleut (voir Window). */
export function WindowLight() {
  useFrame(({ clock }) => {
    const n = smooth(mood.night), r = smooth(mood.rain), sn = smooth(mood.snow)
    // Sous la neige, la tache devient blanche et froide, plus pâle : la lumière d'un ciel couvert renvoyée par la neige.
    B.lightPatch.color.copy(DAY).lerp(NIGHT, n).lerp(SNOW, sn * 0.7)
    B.lightPatch.opacity = (0.3 - 0.08 * n) * (1 - 0.75 * r) * (1 - 0.45 * sn) * (1 + 0.05 * Math.sin(clock.elapsedTime * 0.6))
    B.rainGlass.opacity = r * 0.8
    // le rayon : doré et visible le jour, un filet bleuté sous la lune, presque rien sous la pluie
    shaftMat.color.copy(B.lightPatch.color)
    shaftMat.opacity = (0.22 - 0.13 * n) * (1 - 0.8 * r) * (1 - 0.5 * sn) * (1 + 0.08 * Math.sin(clock.elapsedTime * 0.45))
  })
  return (
    <>
      <mesh geometry={geo} material={B.lightPatch} position={[1.5, 0.09, -0.85]} rotation-x={-Math.PI / 2} raycast={noRay} renderOrder={1} />
      <mesh geometry={shaft} material={shaftMat} raycast={noRay} renderOrder={2} />
    </>
  )
}
