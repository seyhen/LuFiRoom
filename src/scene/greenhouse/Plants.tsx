import { TAU } from '../../math'
import { Part, SPH, cyl, type V3 } from '../parts'
import { usePlant } from './models'
import { G } from './materials'

/** Un palmier kentia dans son grand pot (scripts/blender/greenhouse/palm.py) : neuf stipes qui s'arquent en longues palmes pennées. */
export function Palm({ position, s = 1 }: { position: V3; s?: number }) {
  const geo = usePlant('palm')
  return <Part geo={geo} m={G.plant} p={position} scale={s} />
}

/** Un monstera : grandes feuilles fendues sur de longues tiges, tuteur de mousse, pot de faïence (monstera.py). */
export function Monstera({ position, s = 1 }: { position: V3; s?: number }) {
  const geo = usePlant('monstera')
  return <Part geo={geo} m={G.plant} p={position} scale={s} />
}

/** Un citronnier dans son pot de cuivre : houppier rond, citrons, fleurs, deux citrons tombés (lemontree.py). */
export function LemonTree({ position }: { position: V3 }) {
  const geo = usePlant('lemontree')
  return <Part geo={geo} m={G.plant} p={position} />
}

/** Une fougère de Boston sur son piédestal de bois tourné (fernstand.py). */
export function FernStand({ position, ry = 0 }: { position: V3; ry?: number }) {
  const geo = usePlant('fernstand')
  return <Part geo={geo} m={G.plant} p={position} rotation-y={ry} />
}

/** Une suspension : un panier de fil de fer garni de coco, plein de lierre ou d'une fougère (basket.py), accroché à trois chaînes. */
export function HangingBasket({ position, drop = 0.6, seed = 1, kind = 'vines' }: { position: V3; drop?: number; seed?: number; kind?: 'vines' | 'fern' }) {
  const geo = usePlant(kind === 'fern' ? 'basket_fern' : 'basket')
  return (
    <group position={position}>
      {[0, 1, 2].map((i) => (
        <group key={i} rotation-y={(i / 3) * TAU}>
          <Part geo={cyl(0.004, 0.004, Math.hypot(drop, 0.185), 4)} m={G.brass} p={[0.0925, -drop / 2, 0]} rotation-z={Math.atan2(0.185, drop)} castShadow={false} />
        </group>
      ))}
      <Part geo={SPH} m={G.brass} scale={0.025} castShadow={false} />
      <Part geo={geo} m={G.plant} p={[0, -drop, 0]} rotation-y={(seed % 3) * (TAU / 3)} />
    </group>
  )
}
