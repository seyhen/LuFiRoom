import { M } from '../materials'
import { Batch, Part, SPH, cyl, rbox, type Item } from '../parts'
import { C } from './materials'
import { Candles, type Candle } from '../objects/Candles'
import { turned } from './soft'

// La lanterne : un socle tourné à gradins, un chapeau en cloche, quatre montants fins autour du verre.
const BASE = turned([[0.001, 0], [0.16, 0], [0.17, 0.012], [0.15, 0.03], [0.125, 0.045], [0.13, 0.058], [0.001, 0.058]], 24)
const CAP = turned([[0.001, 0], [0.145, 0], [0.16, 0.012], [0.13, 0.04], [0.085, 0.07], [0.05, 0.1], [0.055, 0.115], [0.035, 0.13], [0.001, 0.14]], 24)

// Par terre, devant à droite, loin du meuble du tourne-disque : deux livres, la lanterne posée dessus.
const [X, Z] = [2.5, 1.7]
const TOP = 0.195

// Couverture, puis les pages en retrait (elles dépassent un peu sur la tranche).
const book = (y: number, w: number, h: number, d: number, r: number, cover: number): Item[] => [
  { p: [X, y, Z], s: [w, h, d], r: [0, r, 0], c: cover },
  { p: [X, y, Z], s: [w - 0.04, h - 0.025, d + 0.006], r: [0, r, 0], c: 0xfff3dc },
]
const BOOKS: Item[] = [...book(0.05, 0.62, 0.1, 0.46, 0.2, 0xd25c72), ...book(0.15, 0.5, 0.09, 0.38, -0.15, 0x6db492)]
const CANDLE: Candle[] = [{ p: [X, TOP + 0.04, Z], h: 0.14, r: 0.045 }]

/** Lanterne blanche à bougie, posée sur une pile de livres. Elle luit surtout la nuit. */
export function Lantern() {
  return (
    <>
      <Batch geo={rbox(1, 1, 1, 0.1)} m={C.paper} items={BOOKS} shadow />
      <group position={[X, TOP, Z]}>
        <Part geo={BASE} m={M.cream} />
        <mesh geometry={cyl(0.12, 0.12, 0.32, 24)} material={M.glass} position={[0, 0.2, 0]} />
        {[0, 1, 2, 3].map((i) => (
          <Part key={i} geo={cyl(0.007, 0.007, 0.32, 5)} m={M.cream} p={[Math.cos((i * Math.PI) / 2 + 0.4) * 0.125, 0.2, Math.sin((i * Math.PI) / 2 + 0.4) * 0.125]} castShadow={false} />
        ))}
        <Part geo={CAP} m={M.cream} p={[0, 0.355, 0]} />
        <Part geo={SPH} m={M.cream} scale={0.03} p={[0, 0.5, 0]} castShadow={false} />
        <Part m={M.plum} p={[0, 0.48, 0]} rotation-y={Math.PI / 4} castShadow={false}>
          <torusGeometry args={[0.075, 0.012, 8, 20, Math.PI]} />
        </Part>
      </group>
      <Candles items={CANDLE} />
    </>
  )
}
