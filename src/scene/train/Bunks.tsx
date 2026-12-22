import { Part, cyl } from '../parts'
import { T } from './materials'
import { useTrain } from './models'

const X = -2.5, Z0 = -2.85, Z1 = -0.45, ZM = (Z0 + Z1) / 2

/** Une couchette modélisée dans Blender (scripts/blender/train/berth.py) : cadre et têtières d'acajou à pommeaux, matelas, drap rabattu,
 *  couverture bleu nuit à liserés, oreiller et traversin ; celle du haut a son garde-corps de laiton et son lapin de peluche. */
function Berth({ y, top }: { y: number; top?: boolean }) {
  const [geo, m] = useTrain(top ? 'berth_top' : 'berth_low')
  return (
    <group position={[X, y, ZM]}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** L'abat-jour d'une applique de lecture au-dessus d'un oreiller (il s'allume avec la lampe de table) ; platine et bras sont dans bunkframe.py. */
function BerthLamp({ y }: { y: number }) {
  return <Part geo={cyl(0.045, 0.075, 0.09, 16)} m={T.shade} p={[-2.77, y + 0.135, -2.25]} castShadow={false} />
}

/** Les couchettes superposées contre la paroi ; le coffre, les montants, l'échelle, les appliques, le livre, les pantoufles et la pile de livres sont dans bunkframe.py. */
export function Bunks() {
  const [frame, frameM] = useTrain('bunkframe', 'glossy')
  return (
    <>
      <Part geo={frame} m={frameM} p={[X, 0, ZM]} />
      <Berth y={0.48} />
      <Berth y={2.15} top />
      <BerthLamp y={1.2} />
      <BerthLamp y={2.9} />
    </>
  )
}
