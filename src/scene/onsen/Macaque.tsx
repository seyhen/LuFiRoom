import { Part, SPH, rbox, type V3 } from '../parts'
import { preloadGlb } from '../glb'
import { FUR, useBaked } from './baked'
import { O } from './materials'

// Le corps d'une seule peau (dos et épaules fourrés, face rouge modelée, collier de poils, oreilles, bras) est un modèle Blender
// (scripts/blender/onsen/macaque.py) ; les yeux fermés, le sourire, les narines et la serviette restent ici.
preloadGlb('onsen', ['macaque'])

/**
 * Un macaque japonais qui prend son bain, de l'eau jusqu'aux épaules : une grosse tête ronde, la face rose-rouge dans un collier de
 * poils épais, deux petites oreilles, les yeux fermés d'aise, une serviette pliée sur le crâne, les bras posés devant lui. `p` est
 * le point de l'eau sous lui (la surface passe 0,1 plus haut), `s` sa taille (0,6 pour le petit). Il regarde vers la caméra (+x, +z).
 */
export function Macaque({ p, s = 1, ry = Math.PI / 4 }: { p: V3; s?: number; ry?: number }) {
  const { geo, m } = useBaked('macaque', FUR)
  return (
    <group position={p} rotation-y={ry} scale={s}>
      <mesh geometry={geo} material={m} castShadow receiveShadow />
      {/* les yeux fermés d'aise : deux arcs épais */}
      {[-1, 1].map((x) => (
        <Part key={x} m={O.eye} p={[x * 0.082, 0.382, 0.277]} rotation={[-0.2, x * 0.32, Math.PI]} castShadow={false}>
          <torusGeometry args={[0.036, 0.0105, 6, 14, Math.PI]} />
        </Part>
      ))}
      {/* le sourire : un trait sous le nez */}
      <Part m={O.eye} p={[0, 0.272, 0.327]} rotation={[0.35, 0, Math.PI]} castShadow={false}>
        <torusGeometry args={[0.03, 0.006, 6, 12, Math.PI]} />
      </Part>
      {/* les narines */}
      {[-1, 1].map((x) => (
        <Part key={x} geo={SPH} m={O.eye} scale={[0.0075, 0.009, 0.006]} p={[x * 0.02, 0.302, 0.335]} castShadow={false} />
      ))}
      {/* la serviette pliée sur le crâne, comme on la pose pour ne pas avoir trop chaud */}
      <Part geo={rbox(0.26, 0.055, 0.19, 0.022)} m={O.towel} p={[0, 0.585, -0.02]} rotation-z={0.06} />
      <Part geo={rbox(0.26, 0.012, 0.19, 0.005)} m={O.indigo} p={[0, 0.553, -0.02]} rotation-z={0.06} castShadow={false} />
    </group>
  )
}
