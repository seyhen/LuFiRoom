import { useRef } from 'react'
import type { Group } from 'three'
import { reduceMotion } from '../anim'
import { Part, cyl, type V3 } from '../parts'
import { Static } from '../Static'
import { useBeat } from '../objects/useBeat'
import { G } from './materials'
import { useBaked } from './models'

/**
 * Le phonographe à pavillon, objet « radio » de la serre : un coffret de bois verni sur ses quatre pieds, le plateau et son disque
 * (ils tournent quand la musique joue), le bras et son diaphragme, la manivelle de laiton, et le grand pavillon qui s'évase vers la
 * caméra. Sur le kick : le pavillon vibre un peu, des notes s'envolent.
 */
export function Phonograph({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [body, bodyM] = useBaked('phonograph', { roughness: 0.35, clearcoat: 0.7 }, 1.2)
  const [hornGeo, hornM] = useBaked('horn', { roughness: 0.25, metalness: 0.3, clearcoat: 1 }, 1.15)
  const disc = useRef<Group>(null!), crank = useRef<Group>(null!), horn = useRef<Group>(null!), spin = useRef(0)
  const { g, notes } = useBeat(position, 1.05, (on, _t, pulse) => {
    if (on && !reduceMotion) spin.current += 0.09
    disc.current.rotation.y = -spin.current
    crank.current.rotation.x = spin.current * 0.5
    const k = on ? 1 + pulse * 0.025 : 1
    horn.current.scale.set(k, 1, k)
  }, 0.03, { vy: 0.42, dx: 0.3 })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={ry}>
        <Static>
          {/* le coffret, le plateau, la colonne, le bras et le diaphragme (scripts/blender/greenhouse/phonograph.py) */}
          <Part geo={body} m={bodyM} />
        </Static>
        {/* le disque qui tourne, son étiquette crème et ses sillons */}
        <group ref={disc} position={[0.02, 0.37, 0]}>
          <Static>
            <Part geo={cyl(0.2, 0.2, 0.012, 32)} m={G.record} castShadow={false} />
            <Part geo={cyl(0.07, 0.07, 0.014, 20)} m={G.cream} p={[0, 0.002, 0]} castShadow={false} />
            <Part geo={cyl(0.12, 0.12, 0.0125, 28)} m={G.plaid} p={[0, -0.0005, 0]} castShadow={false} />
            <Part geo={cyl(0.012, 0.012, 0.03, 8)} m={G.steel} p={[0, 0.01, 0]} castShadow={false} />
          </Static>
        </group>
        {/* la manivelle sur le flanc : bras de laiton et poignée de bois */}
        <group ref={crank} position={[0, 0.22, 0.28]}>
          <Static>
            <Part geo={cyl(0.012, 0.012, 0.1, 8)} m={G.brass} p={[0, 0, 0.04]} rotation-x={Math.PI / 2} castShadow={false} />
            <Part geo={cyl(0.01, 0.01, 0.14, 8)} m={G.brass} p={[0, 0.07, 0.09]} castShadow={false} />
            <Part geo={cyl(0.018, 0.018, 0.06, 10)} m={G.woodDark} p={[0, 0.14, 0.09]} castShadow={false} />
          </Static>
        </group>
        {/* le pavillon : il part du coude et s'évase vers la caméra (+x, un peu levé) */}
        <group ref={horn} position={[-0.2, 0.57, 0]} rotation-z={-Math.PI / 2 + 0.25}>
          <Part geo={hornGeo} m={hornM} castShadow />
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
