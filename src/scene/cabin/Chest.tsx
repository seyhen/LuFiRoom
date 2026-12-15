import { Part } from '../parts'
import { WOOD_M, useBaked } from './models'

// Le coffre vient de Blender (scripts/blender/cabin/chest.py) : corps et couvercle en planches de tons variés, socle, quatre pieds, deux pentures de fer
// à rivets de laiton, coins, serrure et moraillon, poignée de corde sur le flanc. Son dessus est plat à 0,71 : le tourne-disque y est posé (voir CabinScene).
// Le corps est centré en x = 1,9, z = -2,7 ; la façade est en z = -2,34.

/** Coffre en planches sous la fenêtre, cerclé de fer. */
export function Chest() {
  const [geo, m] = useBaked('chest', { ...WOOD_M, clearcoat: 0.35 })
  return <Part geo={geo} m={m} p={[1.9, 0, -2.7]} />
}
