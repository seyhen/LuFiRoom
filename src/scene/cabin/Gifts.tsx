import { Color, TorusGeometry } from 'three'
import { blob, box } from '../blob'
import { skin } from '../materials'
import { Batch, Part, SPH, rbox, type Item } from '../parts'
import { C } from './materials'

interface Gift {
  x: number
  z: number
  /** Posé sur un autre paquet. */
  y?: number
  w: number
  h: number
  d: number
  /** Rotation autour de la verticale. */
  r: number
  paper: number
  ribbon: number
  pattern?: 'dots' | 'stripes'
}
// Au pied du sapin, du côté de la pièce. Le dessous des branches est à 0,36 du sol au plus bas (bout des lobes de l'étage du bas) :
// aucun paquet ne dépasse 24 cm, nœud compris ; ceux qui glissent sous les branches évitent les boules (vérifié point par point).
const GIFTS: Gift[] = [
  { x: -0.98, z: 1.52, w: 0.42, h: 0.24, d: 0.42, r: 0.35, paper: 0xd9506a, ribbon: 0xfff3dc, pattern: 'dots' },
  { x: -1.1, z: 2.2, w: 0.5, h: 0.22, d: 0.36, r: -0.25, paper: 0x7fbf9e, ribbon: 0xd9506a },
  { x: -0.85, z: 2.88, w: 0.26, h: 0.22, d: 0.26, r: 0.45, paper: 0xf6d071, ribbon: 0xd9506a, pattern: 'stripes' },
  { x: -1.62, z: 2.78, w: 0.34, h: 0.24, d: 0.34, r: 0.12, paper: 0x4fb0bf, ribbon: 0xf6d071 },
  { x: -2.7, z: 2.9, w: 0.3, h: 0.22, d: 0.26, r: -0.4, paper: 0xfff4e6, ribbon: 0xd9506a, pattern: 'dots' },
]

// Des paquets d'une seule peau molle : un coussin de papier aux arêtes arrondies, le ruban croisé peint sur les sommets (un peu renflé), le papier
// à pois ou à rayures. Les nœuds (deux boucles, un cœur, deux queues) sont posés dessus.
const paper = skin({ roughness: 0.5, clearcoat: 0.55, sheen: 0 })
const tint = new Color(), tint2 = new Color()
const GEO = GIFTS.map(({ w, h, d, paper: pc, ribbon, pattern }) =>
  blob(
    [box([0, 0, 0], [w / 2, h / 2, d / 2], 0.035, { color: pc })],
    {
      h: 0.023,
      k: 0.04,
      paint: (p, c) => {
        if (Math.abs(p.x) < 0.04 || Math.abs(p.z) < 0.04) return c.copy(tint.set(ribbon))
        if (pattern === 'dots') {
          // un réseau de boules de 3 cm tous les 9 cm : la surface les coupe en pois
          const gx = ((p.x + 5) % 0.09) - 0.045, gy = ((p.y + 5) % 0.09) - 0.045, gz = ((p.z + 5) % 0.09) - 0.045
          return Math.hypot(gx, gy, gz) < 0.03 ? c.lerp(tint2.set(ribbon), 0.85) : c
        }
        if (pattern === 'stripes') return Math.floor((p.y + 5) / 0.035) % 2 ? c.lerp(tint2.set(ribbon), 0.55) : c
        return c
      },
    },
  ),
)

// Une boucle de ruban : un anneau écrasé, debout.
const BOW = new TorusGeometry(1, 0.33, 6, 14)

const BOWS: Item[] = [], KNOTS: Item[] = [], TAILS: Item[] = []
for (const { x, z, y = 0, h, r, ribbon } of GIFTS) {
  const at = (ox: number, oy: number, oz: number): [number, number, number] => [x + ox * Math.cos(r) + oz * Math.sin(r), y + oy, z - ox * Math.sin(r) + oz * Math.cos(r)]
  for (const s of [-1, 1]) {
    BOWS.push({ p: at(s * 0.045, h + 0.045, 0), s: [0.05, 0.05, 0.03], r: [0, r, s * 0.35], c: ribbon })
    TAILS.push({ p: at(s * 0.04, h + 0.004, 0.045), s: [0.02, 0.006, 0.07], r: [0, r - s * 0.5, 0], c: ribbon })
  }
  KNOTS.push({ p: at(0, h + 0.03, 0), s: 0.03, c: ribbon })
}

/** Paquets au pied du sapin : papier à pois ou rayé, ruban croisé, nœud à deux boucles et queues. */
export function Gifts() {
  return (
    <>
      {GIFTS.map(({ x, z, y = 0, h, r }, i) => (
        <Part key={i} geo={GEO[i]} m={paper} p={[x, y + h / 2, z]} rotation-y={r} castShadow={false} />
      ))}
      <Batch geo={BOW} m={C.paper} items={BOWS} />
      <Batch geo={SPH} m={C.paper} items={KNOTS} />
      <Batch geo={rbox(1, 1, 1, 0.5)} m={C.paper} items={TAILS} />
      {/* une étiquette de carton, sur le ruban de la façade du paquet vert */}
      <Part geo={rbox(0.075, 0.055, 0.008, 0.003)} m={C.paper} p={[-1.1 + 0.19 * Math.sin(-0.25), 0.11, 2.2 + 0.19 * Math.cos(-0.25)]} rotation={[0, -0.25, 0.12]} castShadow={false} />
    </>
  )
}
