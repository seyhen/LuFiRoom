import { M } from '../materials'
import { Batch, Part, rbox, type Item } from '../parts'
import { useBaked, LEATHER } from './baked'
import { DOT, S } from './materials'

// La banquette sous le hublot : trois coussins d'assise capitonnés et trois dossiers boutonnés, en cuir lie-de-vin, chacun d'une seule
// peau, sur un coffre d'acajou ; deux coussins sarcelle à passepoil. Les coussins sont séparés par un joint de 7 cm pour qu'on les lise.

/** Les coussins, dossiers et coussins sarcelle viennent de Blender (scripts/blender/submarine/banquette.py). */
const XS = [-0.77, 0, 0.77]
// les boutons de laiton au creux des dossiers, et un rang de clous le long du coffre
const BUTTONS: Item[] = XS.flatMap((x) => [
  ...[[-0.17, 0.05], [0.17, 0.05], [0, -0.06]].map(([dx, dy]): Item => ({ p: [x + dx, 0.8 + dy * 0.993, -0.168 - dy * 0.12], s: [0.02, 0.02, 0.012], c: 0xd9b45a })),
  { p: [x, 0.612, 0.03], s: [0.022, 0.012, 0.022], c: 0xd9b45a },
])
const STUDS: Item[] = Array.from({ length: 12 }, (_, i): Item => ({ p: [-1.05 + (2.1 * i) / 11, 0.5, 0.352], s: 0.018, c: 0xd9b45a }))

/** Le contenu du groupe de la banquette (voir Seating : le groupe est posé en (PORT.x, 0, -2,58), le coffre en 2,3 × 0,7). */
export function Banquette() {
  const { geo, m } = useBaked('banquette', LEATHER)
  return (
    <>
      <Part geo={rbox(2.3, 0.44, 0.7, 0.07)} m={S.wood} p={[0, 0.25, 0]} />
      <Part geo={rbox(2.36, 0.07, 0.74, 0.03)} m={S.woodDark} p={[0, 0.035, 0.0]} castShadow={false} />
      <Part geo={geo} m={m} castShadow={false} />
      <Batch geo={DOT} m={M.brass} items={STUDS} />
      <Batch geo={DOT} m={M.brass} items={BUTTONS} />
    </>
  )
}
