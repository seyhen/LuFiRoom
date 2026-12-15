import { Part } from '../parts'
import { preloadGlb } from '../glb'
import { useBar } from './barSkin'
import { K } from './materials'

preloadGlb('cafe', ['chalkboard'])

/** Ardoise du menu, au-dessus du comptoir : le cadre, la corniche, la tablette et les craies viennent de Blender (scripts/blender/cafe/chalkboard.py) ; le texte est peint sur le plan. */
export function Chalkboard() {
  const [FRAME, waxed] = useBar('chalkboard')
  return (
    <>
      <Part geo={FRAME} m={waxed} p={[-1.62, 3.0, -2.96]} />
      <mesh material={K.chalk} position={[-1.62, 3.0, -2.918]} receiveShadow>
        <planeGeometry args={[1.5, 0.9]} />
      </mesh>
    </>
  )
}
