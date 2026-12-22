import { Part } from '../parts'
import { Foliage } from '../nature/Foliage'
import { preloadGlb } from '../glb'
import { useBaked } from './baked'
import { O } from './materials'

/** Les azalées taillées en coussins (karikomi), en massifs de deux ou trois ; l'une roussit avec l'automne. */
function Azaleas() {
  const groups: [number, number, number, boolean][] = [[-0.3, -2.72, 0.3, false], [2.92, 2.2, 0.36, false]]
  return (
    <>
      {groups.map(([x, z, s, rust], g) => (
        <group key={g} position={[x, 0, z]} rotation-y={g * 1.3}>
          <Foliage v={g} p={[0, -0.02, 0]} s={[s * 1.25, s * 0.72, s]} m={rust ? O.azaleaRust : O.azaleaF} style="clipped" />
          <Foliage v={g + 2} p={[s * 1.0, -0.02, s * 0.35]} s={[s * 0.8, s * 0.5, s * 0.7]} m={O.azaleaDeep} style="clipped" />
          {g % 2 === 0 && <Foliage v={g + 4} p={[-s * 0.75, -0.02, s * 0.6]} s={[s * 0.65, s * 0.42, s * 0.6]} m={O.azaleaF} style="clipped" />}
        </group>
      ))}
    </>
  )
}

// Le nanten, les fougères, les touffes d'herbe dorée et le coussin de mousse sont un modèle Blender (scripts/blender/onsen/garden.py).
preloadGlb('onsen', ['garden'])

/**
 * Le jardin autour du bassin : le pin taillé, les azalées, le nanten, des fougères au pied de la palissade et de l'engawa,
 * des touffes d'herbe dorée au bord de l'eau, des coussins de mousse.
 */
export function Shrubs() {
  const garden = useBaked('garden', { roughness: 0.6, clearcoat: 0.25, sheen: 0 })
  return (
    <>
      <Azaleas />
      <Part geo={garden.geo} m={garden.m} castShadow={false} />
    </>
  )
}
