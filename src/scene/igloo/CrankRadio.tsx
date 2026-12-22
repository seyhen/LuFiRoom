import { useRef } from 'react'
import type { Group } from 'three'
import { reduceMotion } from '../anim'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../parts'
import { Static } from '../Static'
import { useBeat } from '../objects/useBeat'
import { I } from './materials'
import { useBaked, GLOSSY } from './models'

/**
 * La radio de secours de l'expédition, posée au bout de la banquette. C'est l'objet « radio » de l'igloo. Un boîtier orange aux coins
 * de caoutchouc, sa façade grise : le haut-parleur rond à grille, le cadran gradué (FM, AM) et son aiguille, deux boutons crantés, un
 * voyant ; sur le dessus, le petit panneau solaire et la poignée de transport ; l'antenne télescopique déployée ; sur le flanc, la
 * manivelle (bras, moyeu, poignée qui tourne). Quand la musique joue : la manivelle tourne, le cadran s'allume, le voyant brille sur
 * le temps, la radio rebondit et des notes s'envolent.
 */
export function CrankRadio({ position, ry = 0 }: { position: V3; ry?: number }) {
  const [geo, m] = useBaked('radio', GLOSSY)
  const crank = useRef<Group>(null!), turn = useRef(0)
  const { g, notes } = useBeat(position, 0.6, (on, _t, pulse) => {
    if (on && !reduceMotion) turn.current += 0.035
    crank.current.rotation.x = turn.current
    I.dialFace.emissiveIntensity = on ? 0.55 + pulse * 0.3 : 0.1
    I.led.emissiveIntensity = on ? 0.4 + pulse * 1.2 : 0
    // sous la voûte : les notes partent vers le centre du dôme et montent moins haut (sinon elles sortent par le toit)
  }, 0.04, { vy: 0.3, life: 2.4, dx: 0.47, dz: 0.17 })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={ry}>
        <group scale={1.25}>
          {/* le modèle Blender (radio.py) : boîtier, coins de caoutchouc, façade, haut-parleur, lunettes, boutons, poignée, panneau solaire, antenne, moyeu */}
          <Static>
            <Part geo={geo} m={m} />
          </Static>
          {/* le cadran (il s'allume) et le voyant */}
          <mesh material={I.dialFace} position={[0.095, 0.195, 0.0945]} raycast={noRay}>
            <planeGeometry args={[0.15, 0.056]} />
          </mesh>
          <Part geo={SPH} m={I.led} scale={0.009} p={[0.165, 0.135, 0.095]} castShadow={false} />
          {/* la manivelle : son bras et sa poignée, qui tournent */}
          <group ref={crank} position={[0.255, 0.15, 0]}>
            <Part geo={rbox(0.018, 0.13, 0.03, 0.008)} m={I.darkSteel} p={[0, 0.05, 0]} castShadow={false} />
            <Part geo={cyl(0.017, 0.017, 0.075, 10)} m={I.orange} p={[0.04, 0.105, 0]} rotation-z={Math.PI / 2} castShadow={false} />
            <Part geo={SPH} m={I.rubber} scale={0.019} p={[0.08, 0.105, 0]} castShadow={false} />
          </group>
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
