import { Part, cyl } from '../parts'
import { M } from '../materials'
import { Candles, type Candle } from '../objects/Candles'
import { useBaked } from './models'

const CANDLE: Candle[] = [{ p: [2.5, 0.255, 1.7], h: 0.14, r: 0.045 }]

/**
 * Ce qui est posé au sol autour de la pièce, en un seul modèle (scripts/blender/cabin/floor.py) : la caisse de disques à droite du coffre,
 * la lanterne sur ses deux livres, la souche-table au livre ouvert, l'étoile de Noël et la balle du chien. Ici, le verre et la bougie.
 */
export function FloorThings() {
  const [geo, m] = useBaked('floor', { roughness: 0.5, clearcoat: 0.35 })
  return (
    <>
      <Part geo={geo} m={m} />
      <mesh geometry={cyl(0.118, 0.118, 0.3, 20)} material={M.glass} position={[2.5, 0.4, 1.7]} />
      <Candles items={CANDLE} />
    </>
  )
}
