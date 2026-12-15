import { Color, MeshStandardMaterial, Texture } from 'three'
import { far } from '../../materials'
import { snowTop } from '../../snowTop'
import { skyFade } from '../../outdoor'
import { useGlbSkin } from '../../glb'
import { Part, SPH, cyl, type V3 } from '../../parts'
import { O } from './materials'

/**
 * Ce qui fait un toit de New York : les châteaux d'eau de bois sur pieds d'acier qui coiffent presque chaque immeuble, et la
 * cheminée de vapeur rayée orange et blanc du réseau de chauffage urbain, qui fume jour et nuit.
 */

/** Le matériau du château d'eau cuit : la texture vient du modèle, le fondu dans le ciel est celui des immeubles. Un seul pour tous les châteaux d'eau (ils fusionnent dans `<Static>`). */
const tankMats = new WeakMap<Texture, MeshStandardMaterial>()
function tankMat(map: Texture | null, normalMap: Texture | null) {
  const k = map ?? NO_MAP
  let m = tankMats.get(k)
  if (!m) {
    m = skyFade(snowTop(far(0xffffff, { map, normalMap, roughness: 0.8, color: new Color(1.25, 1.25, 1.25) }), 0.8, 0.5, 0.85), { c: [0, 0], r0: 7.5, r1: 12.5, below: -4.2 })
    tankMats.set(k, m)
  }
  return m
}
const NO_MAP = new Texture()

/** Un château d'eau de bois : douelles à cerceaux de fer, toit de bardeaux, quatre pieds croisés, échelle (modèle Blender : scripts/blender/roof/woodtank.py). `p` est le sol du toit. */
export function WoodTank({ p, s = 1 }: { p: V3; s?: number }) {
  const { geo, map, normalMap } = useGlbSkin('roof', 'woodtank')
  return (
    <group position={p} scale={s}>
      <Part geo={geo} m={tankMat(map, normalMap)} castShadow={false} />
    </group>
  )
}

/** La cheminée de vapeur du chauffage urbain : fût rayé orange et blanc, évasé en haut, deux haubans. `p` est le sol du toit. */
export function SteamStack({ p }: { p: V3 }) {
  return (
    <group position={p}>
      <Part geo={cyl(0.28, 0.3, 0.2, 14)} m={O.metalDark} p={[0, 0.1, 0]} castShadow={false} />
      {[0, 1, 2, 3, 4, 5].map((i) => <Part key={i} geo={cyl(0.19, 0.2, 0.3, 14)} m={i % 2 ? O.coping : O.rust} p={[0, 0.35 + i * 0.3, 0]} castShadow={false} />)}
      <Part geo={cyl(0.27, 0.19, 0.2, 14)} m={O.coping} p={[0, 2.25, 0]} castShadow={false} />
      <Part geo={cyl(0.28, 0.28, 0.04, 14)} m={O.metalDark} p={[0, 2.37, 0]} castShadow={false} />
      <Part geo={SPH} m={O.metalDark} scale={[0.22, 0.04, 0.22]} p={[0, 2.38, 0]} castShadow={false} />
    </group>
  )
}
