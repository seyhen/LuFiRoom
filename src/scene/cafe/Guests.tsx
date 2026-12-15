import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { M, skin } from '../materials'
import { preloadGlb, useGlbSkin } from '../glb'
import { useMemo, } from 'react'
import type { Texture } from 'three'
import { Part, SPH, cyl, rbox } from '../parts'
import { useParticles, useSquash } from '../anim'
import { bubbleTex } from './textures'
import { LIVE, Static } from '../Static'
import { K } from './materials'
import { Candle } from '../objects/Candle'
import { Vessel, innerR } from '../igloo/Vessel'

const AT = [1.4, 0, -2.22] as const

function Chair({ x, dir }: { x: number; dir: 1 | -1 }) {
  return (
    <group position={[x, 0, 0]}>
      {[[-0.17, -0.17], [0.17, -0.17], [-0.17, 0.17], [0.17, 0.17]].map(([dx, dz]) => (
        <Part key={`${dx}${dz}`} geo={cyl(0.025, 0.02, 0.5, 8)} m={K.walnut} p={[dx, 0.25, dz]} />
      ))}
      <Part geo={cyl(0.25, 0.25, 0.07, 22)} m={M.pink} p={[0, 0.5, 0]} />
      <Part geo={rbox(0.06, 0.5, 0.42, 0.025)} m={K.walnut} p={[-0.22 * dir, 0.78, 0]} />
    </group>
  )
}

// Les corps et les têtes viennent de Blender (scripts/blender/cafe/guests.py) : jambes, chaussures, buste penché, bras, mains ; crâne, oreilles,
// coiffure. Une seule peau à couleurs de sommets. Les yeux, les joues et le nez restent ici (petits, en matériaux propres).
const guestSkin = (map: Texture | null, normalMap: Texture | null, o = {}) => skin({ map, normalMap, vertexColors: false, roughness: 0.78, clearcoat: 0.06, sheen: 0.5, sheenRoughness: 0.6, ...o })
preloadGlb('cafe', ['guest_a', 'guest_b', 'guest_a_head', 'guest_b_head'])
interface GuestProps { x: number; dir: 1 | -1; id: 'guest_a' | 'guest_b'; head: React.RefObject<Group> }

/**
 * Un client assis : cuisses sur la chaise, jambes et chaussures sous la table, buste un peu penché vers l'autre, avant-bras
 * posés sur la table et mains autour de la tasse ; tête aux oreilles rondes, joues roses, une coiffure à soi (chignon roux,
 * boucles brunes). `dir` : le côté de la table (+x ou -x).
 */
function Guest({ x, dir, id, head }: GuestProps) {
  const f = (v: number) => v * dir
  const { geo: BODY, map: bm, normalMap: bn } = useGlbSkin('cafe', id)
  const { geo: HEAD, map: hm, normalMap: hn } = useGlbSkin('cafe', `${id}_head`)
  const bodyM = useMemo(() => guestSkin(bm, bn), [bm, bn])
  const headM = useMemo(() => guestSkin(hm, hn, { roughness: 0.6, sheen: 0.2 }), [hm, hn])
  return (
    <group position={[x, 0, 0]}>
      <Part geo={BODY} m={bodyM} />
      <group ref={head} userData={LIVE} position={[f(0.06), 1.3, 0]}>
        <Static>
        <group scale={1.15}>
        <Part geo={HEAD} m={headM} />
        {[-1, 1].map((s) => (
          <group key={s}>
            <Part geo={SPH} m={M.ink} scale={[0.012, 0.018, 0.012]} p={[f(0.13), 0.015, s * 0.05]} castShadow={false} />
            <Part geo={SPH} m={M.nose} scale={[0.006, 0.018, 0.026]} p={[f(0.125), -0.035, s * 0.075]} castShadow={false} />
          </group>
        ))}
        </group>
        </Static>
      </group>
    </group>
  )
}

/** Deux clients attablés à la fenêtre devant une théière : ils bavardent (têtes qui dodelinent, bulles) quand leur son joue. */
export function Guests() {
  const g = useRef<Group>(null!), a = useRef<Group>(null!), b = useRef<Group>(null!)
  const bubbles = useParticles(), since = useRef(0), turn = useRef(0), talk = useRef(0)
  useSquash('guests', g)
  useFrame(({ clock }, delta) => {
    const dt = Math.min(delta, 0.05), t = clock.elapsedTime, on = isActive(useStore.getState(), 'guests')
    talk.current = approach(talk.current, on ? 1 : 0, dt * 3)
    const k = talk.current
    a.current.rotation.z = Math.sin(t * 7.3) * 0.07 * k
    a.current.rotation.y = Math.sin(t * 1.3) * 0.15 * k
    b.current.rotation.z = Math.sin(t * 6.1 + 1.7) * 0.07 * k
    b.current.rotation.y = Math.sin(t * 1.1 + 1) * 0.15 * k
    since.current += dt
    if (on && since.current > 1.1) {
      since.current = 0
      turn.current = (turn.current + 1) % 2
      bubbles.emit(bubbleTex, AT[0] + (turn.current ? 0.95 : -0.95) * 0.9, 1.65, AT[2], { size: 0.32, life: 2.1, vy: 0.22, sway: 0.05, grow: 0.3, peak: 0.95 })
    }
  })
  return (
    <>
      <group ref={g} userData={{ id: 'guests' }} position={AT as unknown as [number, number, number]}>
        <Static>
          {/* la table ronde et son service à thé */}
          <Part geo={cyl(0.5, 0.5, 0.06, 32)} m={K.oak} p={[0, 0.8, 0]} />
          <Part geo={cyl(0.07, 0.09, 0.76, 14)} m={K.walnut} p={[0, 0.4, 0]} />
          <Part geo={cyl(0.3, 0.32, 0.04, 24)} m={K.walnut} p={[0, 0.02, 0]} />
          {/* la théière : pied, panse, bec, anse, couvercle et son bouton, posée sur un dessous-de-plat */}
          <Part geo={cyl(0.12, 0.12, 0.012, 24)} m={K.walnut} p={[0, 0.836, 0]} castShadow={false} />
          <Part geo={cyl(0.07, 0.08, 0.03, 20)} m={M.pink} p={[0, 0.855, 0]} />
          <Part geo={SPH} m={M.pink} scale={[0.13, 0.11, 0.11]} p={[0, 0.96, 0]} />
          <Part geo={cyl(0.012, 0.025, 0.12, 8)} m={M.pink} p={[0.15, 0.98, 0]} rotation-z={-0.9} />
          <Part m={M.pink} p={[-0.125, 0.975, 0]} rotation-z={Math.PI * 0.4}>
            <torusGeometry args={[0.058, 0.016, 8, 18, Math.PI * 1.2]} />
          </Part>
          <Part geo={cyl(0.065, 0.075, 0.025, 22)} m={M.cream} p={[0, 1.062, 0]} />
          <Part geo={SPH} m={M.cream} scale={[0.07, 0.025, 0.07]} p={[0, 1.075, 0]} />
          <Part geo={SPH} m={M.pink} scale={0.026} p={[0, 1.112, 0]} />
          {/* les tasses : ouvertes, le thé dedans, leur anse, leur soucoupe */}
          {([[-0.28, 0.2, 0.6], [0.3, -0.18, -2.4]] as const).map(([x, z, r], i) => (
            <group key={i} position={[x, 0.83, z]} rotation-y={r}>
              <Part geo={cyl(0.085, 0.078, 0.01, 22)} m={M.cream} p={[0, 0.005, 0]} castShadow={false} />
              <Vessel p={[0, 0.01, 0]} rt={0.06} rb={0.048} h={0.09} m={M.mug} inner={K.cupInner} t={0.008} />
              <Part geo={cyl(innerR(0.06, 0.048, 0.09, 0.07, 0.008), innerR(0.06, 0.048, 0.09, 0.07, 0.008), 0.006, 20)} m={K.tea} p={[0, 0.08, 0]} castShadow={false} />
              <Part m={M.mug} p={[0.052, 0.055, 0]} rotation-z={-Math.PI / 2}>
                <torusGeometry args={[0.024, 0.008, 6, 14, Math.PI]} />
              </Part>
            </group>
          ))}
          <Part geo={cyl(0.1, 0.09, 0.012, 22)} m={M.cream} p={[0.06, 0.84, 0.28]} castShadow={false} />
          {[[-0.03, 0.02], [0.05, -0.02]].map(([dx, dz], i) => (
            <Part key={i} geo={rbox(0.07, 0.025, 0.035, 0.01)} m={K.scone} p={[0.06 + dx, 0.86, 0.28 + dz]} rotation-y={i * 0.6} castShadow={false} />
          ))}
          <Candle position={[-0.12, 0.83, -0.22]} holder="jar" height={0.07} radius={0.03} />
          <Chair x={-0.95} dir={1} />
          <Chair x={0.95} dir={-1} />
          <Guest x={-0.92} dir={1} id="guest_a" head={a} />
          <Guest x={0.92} dir={-1} id="guest_b" head={b} />
        </Static>
      </group>
      <group ref={bubbles.group} />
    </>
  )
}
