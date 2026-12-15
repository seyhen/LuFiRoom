import { M } from '../materials'
import { Batch, Part, type Item } from '../parts'
import { useBaked, LEATHER } from './baked'
import { DOT, S } from './materials'
import { lathe } from './turned'

// Le fauteuil du capitaine, en cuir lie-de-vin (scripts/blender/submarine/tubchair.py) : un fauteuil crapaud, la coque en demi-baquet (dossier et accoudoirs
// d'un seul tenant, l'intérieur creusé), l'assise et son coussin à part, une plinthe sombre cloutée de laiton, quatre pieds tournés.
// Il regarde vers +z (la rotation est dans Seating).

// un pied : une boule de laiton, un fuseau, une bague
const FOOT = lathe([[0.03, 0], [0.04, 0.02], [0.045, 0.045], [0.032, 0.09], [0.028, 0.14], [0.036, 0.18], [0.034, 0.21]], 12)
// les clous de laiton de la plinthe
const STUDS: Item[] = Array.from({ length: 9 }, (_, i): Item => ({ p: [-0.36 + i * 0.09, 0.3, 0.436], s: 0.02, c: 0xd9b45a }))

/** Le fauteuil crapaud lie-de-vin du sous-marin : posé à son pied (le groupe parent le tourne vers la pièce). */
export function TubChair() {
  const { geo, m } = useBaked('tubchair', LEATHER)
  return (
    <>
      <Part geo={geo} m={m} />
      {[[-0.36, -0.34], [0.36, -0.34], [-0.36, 0.34], [0.36, 0.34]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={FOOT} m={S.brass} p={[x, 0, z]} />
      ))}
      <Batch geo={DOT} m={M.brass} items={STUDS} />
    </>
  )
}
