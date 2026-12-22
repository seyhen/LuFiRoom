import { useRef, type RefObject } from 'react'
import type { Group } from 'three'
import { reduceMotion } from '../anim'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../parts'
import { Static } from '../Static'
import { useBeat } from '../objects/useBeat'
import { L } from './materials'
import { PLASTIC, useBaked } from './baked'

const D = 0.15 // la profondeur (x : la façade regarde vers +x) ; largeur 0,56 (z), hauteur 0,28
const FX = D / 2 // la façade

/** Le cône d'un haut-parleur, qui bat sur le kick (sa ref). */
function Speaker({ z, cone }: { z: number; cone: RefObject<Group> }) {
  return (
    <group position={[FX, 0.13, z]}>
      <group ref={cone} position={[0.012, 0, 0]}>
        <Part geo={SPH} m={L.boomboxDark} scale={[0.012, 0.045, 0.045]} castShadow={false} />
        <Part geo={SPH} m={L.chrome} scale={[0.01, 0.018, 0.018]} p={[0.008, 0, 0]} castShadow={false} />
      </group>
    </group>
  )
}

/**
 * Le radiocassette posé sur le lave-linge n° 4 : c'est l'objet « radio » de la laverie. Un boîtier jaune beurre aux angles ronds,
 * deux haut-parleurs à bague chromée, la fenêtre de la cassette au milieu (ses deux bobines tournent quand la musique joue), le
 * cadran FM / AM et son aiguille, les touches de lecture sur le dessus, la poignée, l'antenne. Sur le kick : il rebondit, les cônes
 * battent, le voyant s'allume, des notes s'envolent. À côté, le boîtier d'une autre cassette.
 */
export function Boombox({ position, ry = 0 }: { position: V3; ry?: number }) {
  const reels = [useRef<Group>(null!), useRef<Group>(null!)], cones = [useRef<Group>(null!), useRef<Group>(null!)], turn = useRef(0)
  const { g, notes } = useBeat(position, 0.5, (on, _t, pulse) => {
    if (on && !reduceMotion) turn.current += 0.05
    reels.forEach((r) => (r.current.rotation.x = -turn.current))
    const k = on ? 1 + pulse * 0.9 : 1
    cones.forEach((c) => c.current.scale.set(k, 1, 1))
    L.led.emissiveIntensity = on ? 0.5 + pulse * 1.2 : 0
    L.tuner.emissiveIntensity = on ? 0.45 + pulse * 0.2 : 0.12
  }, 0.04, { vy: 0.45, dx: 0.35 })
  const { geo, m } = useBaked('boombox', PLASTIC, 1.08, 0.12)
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={ry}>
        <Static>
          {/* le boîtier, la façade, les haut-parleurs, les touches, la poignée, l'antenne, l'autre cassette : un modèle (boombox.glb) */}
          <Part geo={geo} m={m} />
          {/* la fenêtre de la cassette, le cadran et son aiguille (peints) */}
          <mesh material={L.cassette} position={[FX + 0.0155, 0.13, 0]} rotation-y={Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[0.14, 0.07]} />
          </mesh>
          <mesh material={L.tuner} position={[FX + 0.0155, 0.215, 0]} rotation-y={Math.PI / 2} raycast={noRay}>
            <planeGeometry args={[0.3, 0.035]} />
          </mesh>
          {/* le voyant */}
          <Part geo={SPH} m={L.led} scale={0.009} p={[FX + 0.016, 0.215, 0.2]} castShadow={false} />
        </Static>
        <Speaker z={-0.17} cone={cones[0]} />
        <Speaker z={0.17} cone={cones[1]} />
        {/* les deux bobines de la cassette, qui tournent */}
        {[-0.035, 0.035].map((z, i) => (
          <group key={z} ref={reels[i]} position={[FX + 0.016, 0.124, z]}>
            <Static>
              <Part geo={cyl(0.017, 0.017, 0.006, 14)} m={L.reel} rotation-z={Math.PI / 2} castShadow={false} />
              {[0, 1, 2].map((k) => (
                <Part key={k} geo={rbox(0.004, 0.022, 0.005, 0.002)} m={L.boomboxDark} p={[0.004, 0, 0]} rotation-x={(k * Math.PI) / 3} castShadow={false} />
              ))}
            </Static>
          </group>
        ))}
      </group>
      <group ref={notes.group} />
    </>
  )
}
