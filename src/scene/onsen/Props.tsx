import { DoubleSide } from 'three'
import { Part, cyl } from '../parts'
import { blob, box, ell } from '../blob'
import { skin } from '../materials'
import { drape } from './cloth'
import { Steam } from '../objects/Steam'
import { O } from './materials'
import { preloadGlb } from '../glb'
import { LACQUER, WOOD, useBaked } from './baked'

const DECK = 0.42

// Le plateau de thé, le séchoir, le panier, le seau et le tabouret sont des modèles Blender (scripts/blender/onsen/*.py).
preloadGlb('onsen', ['tray', 'rack', 'basket', 'bathset'])
const cloth = skin({ roughness: 0.9, clearcoat: 0.02, sheen: 0.45 })
// la serviette pliée du tabouret
const TOWEL_SEAT = blob([box([0, 0.025, 0], [0.18, 0.025, 0.13], 0.02, { color: 0xfbf8f2 }), box([0, 0.063, 0], [0.17, 0.016, 0.12], 0.014, { color: 0xeae4d8, k: 0.02 })], { h: 0.018, k: 0.02 })
// des serviettes, jetées sur la barre : la blanche, la bleue, la rayée
const TOWEL_W = drape(0.26, 0.4, 0.44, 0.02, 0.016, 3)
const TOWEL_B = drape(0.26, 0.5, 0.42, 0.02, 0.018, 3)
const TOWEL_Y = drape(0.26, 0.36, 0.46, 0.02, 0.014, 4)
const dbl = (m: typeof O.towel) => {
  const c = m.clone()
  c.side = DoubleSide
  return c
}
const towelMats = [dbl(O.towel), dbl(O.indigo), dbl(O.yukata)]
// la serviette roulée sur le panier : un boudin à deux spires
const ROLLED = blob([ell([0, 0.04, 0], [0.17, 0.045, 0.1], { color: 0xfbf8f2, k: 0.04 }), ell([0, 0.075, 0], [0.15, 0.035, 0.08], { color: 0x6f86c4, k: 0.03 }), ell([-0.16, 0.05, 0], [0.025, 0.04, 0.09], { color: 0xfbf8f2, k: 0.03 })], { h: 0.02, k: 0.03 })

/** Sur l'engawa : le plateau de thé (bouilloire de fonte, deux bols, des gâteaux) ; le coussin et le yukata plié sont dans engawa.py. */
export function TeaTray() {
  const { geo, m } = useBaked('tray', LACQUER)
  return (
    <>
      <group position={[-2.42, DECK, -1.35]}>
        <Part geo={geo} m={m} />
        {/* la vapeur de la bouilloire */}
        <group position={[-0.14, 0.03, 0]}>
          <Steam at={[0.2, 0.24, 0]} every={1.4} />
        </group>
      </group>
    </>
  )
}

/** Le séchoir à serviettes et le panier de bain, sur les dalles devant le bassin : on vient ici pour se baigner. */
export function TowelRack() {
  const { geo: rack, m: rackM } = useBaked('rack', WOOD)
  const { geo: basket, m: basketM } = useBaked('basket', WOOD)
  return (
    <>
      <group position={[2.15, 0, 1.55]} rotation-y={0.12}>
        <Part geo={rack} m={rackM} />
        {/* trois serviettes jetées sur la barre, leurs plis qui ondulent : la blanche, la bleue, la rayée */}
        {[[-0.28, TOWEL_W, 0], [0.04, TOWEL_B, 1], [0.34, TOWEL_Y, 2]].map(([x, geo, k]) => (
          <Part key={k as number} geo={geo as typeof TOWEL_W} m={towelMats[k as number]} p={[x as number, 0.94, 0]} />
        ))}
      </group>
      <group position={[1.0, 0, 2.15]} rotation-y={-0.3}>
        <Part geo={basket} m={basketM} />
        <Part geo={ROLLED} m={cloth} p={[0.02, 0.26, 0.02]} rotation-y={0.4} castShadow={false} />
      </group>
    </>
  )
}

/** Le seau de hinoki et le petit tabouret au bord du bassin, une serviette pliée (les geta et les pas japonais sont dans court.py). */
export function BathThings() {
  const { geo: bathGeo, m: bathM } = useBaked('bathset', WOOD)
  return (
    <>
      {/* le seau de hinoki (oke), son eau, la louche et le tabouret : un seul modèle, la serviette pliée et l'eau restent ici */}
      <group position={[-0.72, 0, 1.05]}>
        <Part geo={bathGeo} m={bathM} />
        <Part geo={cyl(0.17, 0.17, 0.01, 22)} m={O.water} p={[0.27, 0.18, -0.05]} castShadow={false} />
        {/* la serviette pliée sur l'assise creuse (le creux est à 0,24) */}
        <Part geo={TOWEL_SEAT} m={cloth} p={[-0.28, 0.236, 0.05]} rotation-y={0.5} castShadow={false} />
      </group>
    </>
  )
}
