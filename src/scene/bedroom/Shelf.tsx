import { M } from '../materials'
import { Batch, Part, SPH, cyl, rbox, type Item } from '../parts'
import { Candles } from '../objects/Candles'
import { Vines } from '../nature/Vines'
import { B } from './materials'

// Livres serrés de gauche à droite ; le dernier penche vers la gauche, son coin du haut appuyé contre son voisin, son coin du bas
// posé sur la planche (y = 2,34) : il reste entre les livres et le cadre photo, sans entrer dans l'un ni dans l'autre.
const TILT = 0.3
const BOOKS = (() => {
  const mats = [M.pink, M.mint, M.butter, M.peri, M.teal, M.terracotta]
  let x = -2.1
  return mats.map((m, i) => {
    const w = 0.09 + (i % 3) * 0.02, h = 0.36 + ((i * 7) % 5) * 0.03, last = i === mats.length - 1
    const c = Math.cos(TILT), s = Math.sin(TILT)
    // le coin le plus bas (bas gauche, une fois penché) et le coin le plus à gauche (haut gauche)
    const low = (w / 2) * s + (h / 2) * c, left = (w / 2) * c + (h / 2) * s
    const book = last
      ? { m, w, h, x: x - 0.012 + 0.006 + left, y: 2.34 + low, tilt: TILT }
      : { m, w, h, x: x + w / 2, y: 2.34 + h / 2, tilt: 0 }
    x += w + 0.012
    return book
  })
})()

// Sur le dos de chaque livre (la face +z, vers la pièce) : deux filets crème en haut et en bas, et une étiquette au milieu.
const SPINES: Item[] = BOOKS.flatMap((b) => {
  const c = Math.cos(b.tilt), s = Math.sin(b.tilt)
  const at = (dy: number): [number, number, number] => [b.x - s * dy, b.y + c * dy, -2.695]
  return [
    { p: at(b.h / 2 - 0.05), s: [b.w * 0.9, 0.012, 0.01], r: [0, 0, b.tilt], c: 0xfff5e6 },
    { p: at(-b.h / 2 + 0.05), s: [b.w * 0.9, 0.012, 0.01], r: [0, 0, b.tilt], c: 0xfff5e6 },
    { p: at(0.02), s: [b.w * 0.6, 0.07, 0.01], r: [0, 0, b.tilt], c: 0xfff5e6 },
  ]
})

const CANDLE = [{ p: [-0.93, 2.34, -2.8] as [number, number, number], h: 0.15, r: 0.065 }]

/** Étagère sur équerres : livres, cadre photo, bougie, pot d'où retombe une plante. Trois cadres au mur au-dessus. */
export function Shelf() {
  return (
    <>
      <Part geo={rbox(1.7, 0.08, 0.34, 0.03)} m={M.woodLight} p={[-1.35, 2.3, -2.83]} />
      {/* équerres en volute : un quart de tore sous la planche, une boule au bout */}
      {[-2.0, -0.7].map((x) => (
        <group key={x} position={[x, 2.26, -2.97]}>
          <group rotation-y={-Math.PI / 2}>
            <Part m={B.trim} rotation-z={-Math.PI / 2} castShadow={false}>
              <torusGeometry args={[0.2, 0.022, 8, 16, Math.PI / 2]} />
            </Part>
          </group>
          <Part geo={SPH} m={B.trim} scale={0.03} p={[0, -0.2, 0]} castShadow={false} />
        </group>
      ))}
      {BOOKS.map((b, i) => (
        <Part key={i} geo={rbox(b.w, b.h, 0.26, 0.025)} m={b.m} p={[b.x, b.y, -2.83]} rotation-z={b.tilt} />
      ))}
      <Batch geo={rbox(1, 1, 1, 0.3)} m={B.trim} items={SPINES} />
      {/* petit cadre photo debout */}
      <group position={[-1.13, 2.34, -2.86]} rotation-y={0.2}>
        <Part geo={rbox(0.22, 0.28, 0.03, 0.015)} m={M.plum} p={[0, 0.15, 0]} rotation-x={-0.1} />
        <mesh position={[0, 0.151, 0.0175]} rotation-x={-0.1} material={B.moonPrint}>
          <planeGeometry args={[0.175, 0.225]} />
        </mesh>
        {/* la béquille du cadre, derrière */}
        <Part geo={rbox(0.03, 0.2, 0.012, 0.005)} m={M.plum} p={[0, 0.1, -0.05]} rotation-x={0.35} castShadow={false} />
      </group>
      {/* le pothos : le pot au bord de la planche (le bord avant est à z = -2,66), les tiges pendent dans le vide, devant */}
      <Part geo={cyl(0.09, 0.075, 0.15, 18)} m={M.terracotta} p={[-0.75, 2.415, -2.73]} />
      <Vines p={[-0.75, 2.48, -2.73]} strands={[[-0.07, 0.12, 0.75], [0.0, 0.13, 0.5], [0.07, 0.12, 0.9]]} m={M.leaf} m2={B.leafDeep} size={0.085} crown={7} seed={4} />
      <Candles items={CANDLE} />
      {/* au mur : trois cadres, le grand au milieu */}
      <Part geo={rbox(0.9, 1.1, 0.06, 0.04)} m={M.plum} p={[-1.3, 3.42, -2.97]} />
      <mesh position={[-1.3, 3.42, -2.935]} material={B.sunset} receiveShadow>
        <planeGeometry args={[0.78, 0.98]} />
      </mesh>
      <Part geo={rbox(0.5, 0.64, 0.05, 0.035)} m={B.trim} p={[-2.4, 3.3, -2.975]} />
      <mesh position={[-2.4, 3.3, -2.945]} material={B.moonPrint} receiveShadow>
        <planeGeometry args={[0.4, 0.52]} />
      </mesh>
      <Part geo={rbox(0.44, 0.56, 0.05, 0.035)} m={B.trim} p={[-2.62, 2.5, -2.975]} />
      <mesh position={[-2.62, 2.5, -2.945]} material={B.leafPrint} receiveShadow>
        <planeGeometry args={[0.35, 0.45]} />
      </mesh>
    </>
  )
}
