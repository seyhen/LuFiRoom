import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, type InstancedMesh } from 'three'
import { Batch, Part, type Item } from '../parts'
import { C } from './materials'
import { Candles, type Candle } from '../objects/Candles'
import { BULB, BULB_GEO, twinkle } from './ChristmasTree'
import { useBaked } from './models'

// Dans le repère de la cheminée. Le dessus du manteau est à 1.9, son bord avant à 0.51 ; le conduit occupe x ±0.78, z < 0.23.
const TOP = 1.9
/** La guirlande pend en deux festons devant le manteau (la même courbe que `alg` de scripts/blender/cabin/mantel.py). */
const along = (f: number): [number, number, number] => {
  const sag = Math.sin(Math.PI * ((f * 2) % 1))
  return [-1.12 + 2.24 * f, TOP + 0.03 - 0.17 * sag, 0.48 + 0.06 * sag]
}
const bulbs: Item[] = Array.from({ length: 14 }, (_, i) => {
  const [x, y, z] = along((i + 0.5) / 14)
  return { p: [x, y + 0.045 - (i % 2) * 0.05, z + 0.12], s: 0.034, c: BULB[i % 3] }
})

// Les bougies, plantées dans les trois bougeoirs de laiton du modèle.
const CANDLES: Candle[] = [
  { p: [0.98, TOP + 0.02, 0.12], h: 0.3 },
  { p: [0.84, TOP + 0.02, 0.33], h: 0.2 },
  { p: [0.63, TOP + 0.02, 0.35], h: 0.13, r: 0.05 },
]

/**
 * Sur la cheminée (scripts/blender/cabin/mantel.py, un seul modèle avec les chaussettes et les bûches de l'âtre) : guirlande de sapin à baies,
 * oranges et pommes de pin, maison de pain d'épice, casse-noisette, deux petits sapins, bougeoirs. Ici, les lumières et les bougies.
 */
export function MantelDecor() {
  const lights = useRef<InstancedMesh>(null!)
  const base = useMemo(() => bulbs.map((b) => new Color(b.c)), [])
  const [geo, m] = useBaked('mantel', { roughness: 0.55, clearcoat: 0.3 })
  useFrame(({ clock }) => twinkle(lights.current, base, clock.elapsedTime + 3))
  return (
    <>
      <Part geo={geo} m={m} />
      <Batch ref={lights} geo={BULB_GEO} m={C.bulb} items={bulbs} />
      <Candles items={CANDLES} />
    </>
  )
}
