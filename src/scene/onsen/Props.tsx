import { DoubleSide } from 'three'
import { Part, cyl, rbox } from '../parts'
import { blob, box, ell } from '../blob'
import { skin } from '../materials'
import { drape } from './cloth'
import { Steam } from '../objects/Steam'
import { O } from './materials'
import { preloadGlb } from '../glb'
import { LACQUER, WOOD, useBaked } from './baked'
import { FLAT_ROCKS, Rock } from '../nature/Rock'

const DECK = 0.42

// Le plateau de thé, le séchoir, le panier, le seau et le tabouret sont des modèles Blender (scripts/blender/onsen/*.py).
preloadGlb('onsen', ['tray', 'rack', 'basket', 'bathset'])
// le zabuton (coussin de sol) : un matelas carré à coins ronds et une couture, bouton noué au centre ; le yukata plié, la ceinture et la
// serviette, trois étages d'étoffe pliée
const ZABUTON = blob(
  [
    box([0, 0.04, 0], [0.3, 0.04, 0.3], 0.04, { color: 0x2f3f6e }),
    ell([0, 0.065, 0], [0.26, 0.03, 0.26], { color: 0x3a4c80, k: 0.05 }),
    ell([0, 0.075, 0], 0.03, { color: 0x2f3f6e, op: 'sub', k: 0.03 }),
  ],
  { h: 0.022, k: 0.03 },
)
const FOLDED = blob(
  [
    box([0, 0.032, 0], [0.26, 0.032, 0.2], 0.026, { color: 0x6f86c4 }),
    box([0, 0.088, 0.0], [0.24, 0.026, 0.19], 0.022, { color: 0xf4efe6, k: 0.03 }),
    box([0, 0.12, 0.01], [0.2, 0.016, 0.17], 0.014, { color: 0xc23a3a, k: 0.02 }),
    box([0.0, 0.15, 0.0], [0.17, 0.02, 0.14], 0.016, { color: 0xfbf8f2, k: 0.02 }),
  ],
  { h: 0.017, k: 0.025 },
)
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

/** Sur l'engawa : le plateau de thé (bouilloire de fonte, deux bols, des gâteaux), un coussin, le yukata plié. */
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
      {/* le coussin, et le yukata plié avec sa ceinture et sa serviette */}
      <Part geo={ZABUTON} m={cloth} p={[-2.45, DECK, -0.62]} rotation-y={0.12} castShadow={false} />
      <Part geo={FOLDED} m={cloth} p={[-2.5, DECK, 0.65]} rotation-y={0.2} castShadow={false} />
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

/** Les geta sur la pierre, le seau de hinoki et le petit tabouret au bord du bassin, une serviette pliée. */
export function BathThings() {
  const { geo: bathGeo, m: bathM } = useBaked('bathset', WOOD)
  return (
    <>
      {[[-1.68, -0.25], [-1.52, -0.08]].map(([x, z], i) => (
        <group key={i} position={[x, 0.18, z]} rotation-y={0.3}>
          <Part geo={rbox(0.11, 0.025, 0.24, 0.01)} m={O.hinoki} />
          {[-0.06, 0.06].map((dz) => (
            <Part key={dz} geo={rbox(0.1, 0.04, 0.02, 0.005)} m={O.hinoki} p={[0, -0.03, dz]} castShadow={false} />
          ))}
          <Part m={O.red} p={[0, 0.015, -0.05]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.04, 0.006, 4, 10, Math.PI]} />
          </Part>
        </group>
      ))}
      {/* le seau de hinoki (oke), son eau, la louche et le tabouret : un seul modèle, la serviette pliée et l'eau restent ici */}
      <group position={[-0.72, 0, 1.05]}>
        <Part geo={bathGeo} m={bathM} />
        <Part geo={cyl(0.17, 0.17, 0.01, 22)} m={O.water} p={[0.27, 0.18, -0.05]} castShadow={false} />
        {/* la serviette pliée sur l'assise creuse (le creux est à 0,24) */}
        <Part geo={TOWEL_SEAT} m={cloth} p={[-0.28, 0.236, 0.05]} rotation-y={0.5} castShadow={false} />
      </group>
      {/* les pas japonais, de l'engawa au bassin */}
      {[[-1.05, -0.05, 0.3], [-0.55, -0.35, 0.25]].map(([x, z, s], i) => (
        <Rock key={i} v={FLAT_ROCKS[i]} p={[x, 0, z]} s={[s, 0.07, s * 0.8]} ry={i * 1.3 + 0.4} m={O.stone[i]} />
      ))}
    </>
  )
}
