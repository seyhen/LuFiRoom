import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { Candles } from '../objects/Candles'
import { SOFT, useBaked } from './baked'

// Le coin lecture, modelé dans Blender (scripts/blender/bedroom/nook.py, repère du monde) : le gros pouf-poire menthe et ses coutures, le
// plaid à carreaux, les deux coussins, le tabouret tourné et son napperon, et par terre le goûter de l'ours (théière, tasses, biscuits).
preloadGlb('bedroom', ['nook'])

/** Coin lecture : pouf-poire, plaid, coussins, tabouret en bois et une bougie qui brille la nuit (le diffuseur d'huiles est dessus : Diffuser). */
export function ReadingNook() {
  const { geo, m } = useBaked('nook', SOFT, true)
  return (
    <>
      <Part geo={geo} m={m} />
      <Candles items={[{ p: [2.95, 0.536, 0.64], h: 0.13, r: 0.055 }]} />
    </>
  )
}
