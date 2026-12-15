import { far } from '../materials'
import { skyFade } from '../outdoor'
import { Busker, buskerMats } from '../objects/Busker'
import { Part, type V3 } from '../parts'
import { preloadGlb, useGlb, useGlbSkin } from '../glb'
import { useMemo } from 'react'
import type { MeshStandardMaterialParameters } from 'three'
import { SW } from './streetKit'

// Le joueur de handpan du trottoir de devant, sous la pluie d'Édimbourg : bonnet de laine, veste verte, son handpan sur un pied
// de fer, son étui ouvert à côté. Interactif (`handpan`) : touché, il joue (le son `handpan`) et se balance doucement.

const FADE = { c: [0, 0] as [number, number], r0: 7.5, r1: 12.5 }
const MATS = buskerMats(FADE, { shirt: 0x4a6a58, pants: 0x3a3f58, hair: 0x6a4a34 })
// Le handpan sur son pied, l'étui et le bonnet viennent de Blender (scripts/blender/cafe/handpanist.py) : couleurs de sommets, fondus dans le ciel.
// un matériau fondu par modèle (les images cuites viennent du .glb)
const baked = (name: string, o: MeshStandardMaterialParameters) => {
  const { map, normalMap } = useGlbSkin('cafe', name)
  return useMemo(() => skyFade(far(0xffffff, { map, normalMap, ...o }), FADE), [map, normalMap]) // eslint-disable-line react-hooks/exhaustive-deps
}
preloadGlb('cafe', ['handpan', 'case', 'hat'])

const PAN_Y = 0.78, PAN_Z = 0.44

/** Le handpan : coque en lentille, « ding » creusé, sept champs de notes, son pied de fer à trois branches (un seul modèle). */
function Handpan() {
  const geo = useGlb('cafe', 'handpan')
  const METAL = baked('handpan', { roughness: 0.4, metalness: 0.2 })
  return (
    <group position={[0, PAN_Y, PAN_Z]}>
      <Part geo={geo} m={METAL} castShadow={false} />
    </group>
  )
}

/** L'étui ouvert posé sur le trottoir, avec quelques pièces. `p` : le centre au sol, dans le repère du joueur. */
function OpenCase({ p }: { p: V3 }) {
  const geo = useGlb('cafe', 'case')
  const SOFT = baked('case', { roughness: 0.75 })
  return (
    <group position={p} rotation-y={-0.3}>
      <Part geo={geo} m={SOFT} castShadow={false} />
    </group>
  )
}

function HatPart() {
  const geo = useGlb('cafe', 'hat')
  const SOFT = baked('hat', { roughness: 0.9 })
  return <Part geo={geo} m={SOFT} castShadow={false} />
}

/** `at` : les pieds sur le trottoir (x, z) ; `ry` : l'orientation (π/4 : de face à la caméra). */
export function Handpanist({ at, ry }: { at: [number, number]; ry: number }) {
  return (
    <Busker
      id="handpan"
      at={[at[0], SW, at[1]]}
      ry={ry}
      mats={MATS}
      hands={[[0.13, 0.92, PAN_Z], [-0.13, 0.92, PAN_Z + 0.02]]}
      head={<HatPart />}
    >
      <Handpan />
      <OpenCase p={[0.75, 0, 0.55]} />
    </Busker>
  )
}
