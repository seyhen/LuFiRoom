import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group, Texture } from 'three'
import { isActive, useStore } from '../../state/store'
import { rand } from '../../math'
import { skin } from '../materials'
import { preloadGlb, useGlbSkin } from '../glb'
import { Part, SPH, cyl } from '../parts'
import { useParticles, useSquash } from '../anim'
import { pageTex } from './textures'
import { Static } from '../Static'
import { K } from './materials'
import { Vines } from '../nature/Vines'

// Les bibliothèques encadrent la cheminée, contre le mur de gauche (face intérieure à x = -3).
// Les deux travées viennent de Blender (scripts/blender/cafe/bookshelf.py) : le meuble de noyer, ses six planches, ses livres (cinq rangées,
// des piles couchées, des bibelots dans les vides), le rayon d'exposition du haut et la barre de laiton ; l'échelle est un modèle à part.
const X = -2.78
/** La matière d'un modèle cuit (couleur, occlusion et relief viennent du .glb). */
const baked = (t: { map: Texture | null; normalMap: Texture | null }) => skin({ map: t.map, normalMap: t.normalMap, vertexColors: false, roughness: 0.55, clearcoat: 0.3, sheen: 0 })
preloadGlb('cafe', ['bookshelf_front', 'bookshelf_back', 'ladder'])

/** La travée du fond, entre le comptoir et la cheminée. Une plante retombe de la corniche. */
export function BackShelf() {
  const t = useGlbSkin('cafe', 'bookshelf_back')
  const m = useMemo(() => baked(t), [t])
  return (
    <>
      <Part geo={t.geo} m={m} />
      <Pothos at={[-2.55, 3.79, -1.55]} />
    </>
  )
}

const Z0 = 1.04, Z1 = 2.72

/** La travée de devant, avec son échelle et sa barre de laiton : on la touche, les pages se tournent. */
export function Bookshelf() {
  const g = useRef<Group>(null!)
  const tf = useGlbSkin('cafe', 'bookshelf_front'), tl = useGlbSkin('cafe', 'ladder')
  const mf = useMemo(() => baked(tf), [tf]), ml = useMemo(() => baked(tl), [tl])
  const pages = useParticles(), since = useRef(0)
  useSquash('books', g)
  useFrame((_, delta) => {
    since.current += Math.min(delta, 0.05)
    if (isActive(useStore.getState(), 'books') && since.current > 1.2) {
      since.current = 0
      pages.emit(pageTex, X + 0.55, rand(1.0, 2.8), rand(Z0 + 0.25, Z1 - 0.25), { size: 0.22, life: 2.6, vy: 0.3, sway: 0.15, peak: 0.95 })
    }
  })
  return (
    <>
      {/* le rebond agrandit le groupe autour de son origine : au pied de la travée, pas à l'origine du monde */}
      <group ref={g} userData={{ id: 'books' }} position={[X, 0, (Z0 + Z1) / 2]}>
        <group position={[-X, 0, -(Z0 + Z1) / 2]}>
        <Static>
          <Part geo={tf.geo} m={mf} />
          {/* l'échelle, appuyée contre la barre de laiton : son haut reste devant les livres */}
          <group position={[-1.99, 0, 2.05]} rotation-z={0.1}>
            <Part geo={tl.geo} m={ml} />
          </group>
          <Globe at={[-2.74, 3.79, 2.35]} />
        </Static>
        </group>
      </group>
      <group ref={pages.group} />
    </>
  )
}

/** Un globe terrestre sur son pied de laiton, posé sur la corniche. */
function Globe({ at }: { at: [number, number, number] }) {
  const [x, y, z] = at
  return (
    <group position={[x, y, z]}>
      <Part geo={cyl(0.09, 0.11, 0.04, 18)} m={K.walnut} p={[0, 0.02, 0]} />
      <Part geo={cyl(0.012, 0.016, 0.1, 8)} m={K.brass} p={[0, 0.09, 0]} castShadow={false} />
      <group position={[0, 0.27, 0]} rotation-x={0.4}>
        <Part geo={SPH} m={K.teal} scale={0.15} />
        <Part geo={SPH} m={K.mustard} scale={[0.07, 0.09, 0.06]} p={[0.06, 0.04, 0.1]} castShadow={false} />
        <Part geo={SPH} m={K.mustard} scale={[0.06, 0.05, 0.05]} p={[-0.09, -0.05, 0.09]} castShadow={false} />
        <Part m={K.brass} castShadow={false} rotation-y={Math.PI / 2}>
          <torusGeometry args={[0.175, 0.01, 6, 28, Math.PI * 1.2]} />
        </Part>
      </group>
    </group>
  )
}

/** Un pothos en pot dont les tiges retombent le long de la corniche. */
export function Pothos({ at, drop = 0.9 }: { at: [number, number, number]; drop?: number }) {
  const [x, y, z] = at
  return (
    <group position={[x, y, z]}>
      <Part geo={cyl(0.15, 0.11, 0.2, 18)} m={K.pot} p={[0, 0.1, 0]} />
      <Part geo={cyl(0.158, 0.158, 0.03, 18)} m={K.pot} p={[0, 0.2, 0]} castShadow={false} />
      {/* les tiges tombent dans le vide, devant la corniche (dont le bord est à x = -2,45) : le pot est au bord, elles ne traversent pas la planche */}
      <Vines p={[0, 0.2, 0]} strands={[[0.17, -0.14, drop * 0.85], [0.18, -0.07, drop * 0.55], [0.17, 0.01, drop * 1.15], [0.18, 0.09, drop * 0.7], [0.16, 0.15, drop * 1.0]]} m={K.leafV} m2={K.leafVDark} size={0.1} crown={24} seed={Math.round((x + z) * 10)} />
    </group>
  )
}
