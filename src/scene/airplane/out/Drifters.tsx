import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { SphereGeometry, type Group } from 'three'
import { reduceMotion } from '../../anim'
import { Batch, type Item } from '../../parts'
import { LIVE } from '../../Static'
import { O } from './materials'
import { S } from './layout'

// Des cirrus : de longues traînées de nuages hauts et plats, bien au-dessus de la mer de nuages, qui défilent très lentement de gauche à droite
// dans le ciel du haut et reviennent de l'autre côté hors du cadre. Chacun : cinq boules très aplaties, de longueur différente, qui se
// chevauchent. Deux plans de profondeur (le proche va un peu plus vite) : deux groupes, deux tracés. Immobiles avec `prefers-reduced-motion`.
const BALL = new SphereGeometry(1, 12, 8)
const streak = (x: number, y: number, len: number, hgt: number, c = 0xe6ecf9): Item[] =>
  [[0, 0, 1], [-0.62, -0.04, 0.7], [0.66, 0.03, 0.78], [-1.15, 0.06, 0.42], [1.2, -0.02, 0.4]].map(([dx, dy, k]) => ({ p: [x + dx * len, y + dy * hgt * 4, 0], s: [len * 0.55 * k, hgt * k, hgt * 1.7], c }))
const FAR: { sy: number; items: Item[] }[] = [
  { sy: 7.7, items: [...streak(-9, 0, 1.7, 0.14), ...streak(1.5, 0.5, 1.2, 0.1), ...streak(12, -0.2, 1.5, 0.12)] },
  { sy: 6.2, items: [...streak(-3.5, 0, 1.4, 0.11), ...streak(7, 0.3, 1.8, 0.14), ...streak(-14, 0.2, 1.3, 0.1)] },
]
const NEAR: { sy: number; items: Item[] }[] = [{ sy: 8.4, items: [...streak(-12, 0, 1.4, 0.1), ...streak(3, 0.1, 1.9, 0.13), ...streak(15, 0, 1.2, 0.09)] }]
const SPAN = 36

function Layer({ sy, dz, speed, x0, items }: { sy: number; dz: number; speed: number; x0: number; items: Item[] }) {
  const g = useRef<Group>(null!), x = useRef(x0)
  useFrame((_, dt) => {
    if (!reduceMotion) x.current += Math.min(dt, 0.05) * speed
    const sx = ((((x.current + SPAN / 2) % SPAN) + SPAN) % SPAN) - SPAN / 2
    g.current.position.set(...S(sx, sy, dz))
  })
  return (
    <group ref={g} position={S(x0, sy, dz)} rotation-y={Math.PI / 4} userData={LIVE}>
      <Batch geo={BALL} m={O.bank} items={items} />
    </group>
  )
}

export function Cirrus() {
  return (
    <>
      {FAR.map((l, i) => <Layer key={`f${i}`} sy={l.sy} dz={-10 - i} speed={0.07 + i * 0.03} x0={i * 4} items={l.items} />)}
      {NEAR.map((l, i) => <Layer key={`n${i}`} sy={l.sy} dz={-10} speed={0.1} x0={-2 + i} items={l.items} />)}
    </>
  )
}
