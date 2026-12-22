import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { type Group } from 'three'
import { Part, SPH, SPH_LO, cyl, type V3 } from '../../parts'
import { LIVE, Static } from '../../Static'
import { reduceMotion, useSquash } from '../../anim'
import { useBaked } from '../baked'
import { isActive, useStore } from '../../../state/store'
import { O } from './materials'
import { groundY } from './ground'

/** Une clochette de cuivre pendue à son cordon : le cordon, l'anneau, la robe évasée, le bord roulé, le battant qui dépasse. `h` : la hauteur de la robe. Fusionnée (un tracé par matière), le groupe parent la balance. */
function Bell({ h }: { h: number }) {
  const r = h * 0.55
  return (
    <Static>
      <Part geo={cyl(0.008, 0.008, 0.07, 5)} m={O.rope} p={[0, -0.035, 0]} castShadow={false} />
      <Part m={O.bellBrass} p={[0, -0.075, 0]} castShadow={false}><torusGeometry args={[0.018, 0.006, 6, 12]} /></Part>
      <Part geo={cyl(r * 0.45, r, h, 14)} m={O.bellBrass} p={[0, -0.09 - h / 2, 0]} />
      <Part m={O.bellBrass} p={[0, -0.09 - h, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[r, 0.012, 6, 18]} /></Part>
      <Part geo={SPH} m={O.bellDark} scale={r * 0.32} p={[0, -0.1 - h, 0]} castShadow={false} />
    </Static>
  )
}

/**
 * Le dromadaire accroupi au bord du campement, le bât (une couverture rayée, deux sacoches) sur sa bosse : le modèle Blender `camel` (peau d'un seul
 * tenant, museau, yeux, oreilles, callosités, collier, longe). `at` est le sol (x, z), `ry` le cap de la tête. Interactif (`camel`, le son `caravan`) :
 * une cloche de cuivre pend à son collier et deux clochettes sous les sacoches ; à chaque tintement du dromadaire le plus proche (le
 * compteur `pulses.caravan`), elles reçoivent un élan et se balancent (un pendule amorti), et le dromadaire respire un peu plus large.
 */
export function KneelingCamel({ at, ry }: { at: [number, number]; ry: number }) {
  const root = useRef<Group>(null!), body = useRef<Group>(null!), bells = useRef<(Group | null)[]>([])
  const s = useRef({ a: 0, w: 0, last: -1, amp: 0, breath: 0 })
  useSquash('camel', root)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), S = s.current, st = useStore.getState(), on = isActive(st, 'camel') && !reduceMotion
    const n = st.pulses.caravan ?? 0
    if (S.last < 0) S.last = n
    if (n !== S.last) { S.last = n; if (on) S.w += (Math.random() < 0.5 ? -1 : 1) * (1.6 + Math.random()) }
    // un pendule amorti (élan à chaque tintement), qui revient au repos quand le son s'arrête
    S.w += (-26 * S.a - 2.2 * S.w) * dt
    S.a += S.w * dt
    S.amp += ((on ? 1 : 0) - S.amp) * Math.min(1, dt * 0.8)
    S.breath += dt * 1.3
    bells.current.forEach((b, i) => { if (b) { b.rotation.z = S.a * (i ? 0.7 : 1); b.rotation.x = S.a * (i ? -0.5 : 0.35) } })
    body.current.scale.y = 1 + Math.sin(S.breath) * 0.012 * S.amp
  })
  // le modèle Blender `camel` : la peau, la couverture rayée, les sacoches, le collier à pompons, le licol, la longe. La nuit, la lampe de la
  // tente l'éclaire de dos : sans une lueur de son pelage (la texture cuite en émission, `useNightGlow` de `useBaked`), il sortait en silhouette noire.
  const [geo, mat] = useBaked('camel', { roughness: 0.9, clearcoat: 0, sheen: 0.2, sheenRoughness: 0.7 }, 1.08, 0.02)
  const [x, z] = at, y = groundY(x, z)
  const p: V3 = [x, y - 0.02, z]
  return (
    <group ref={root} position={p} userData={{ id: 'camel' }}>
    <group ref={body} rotation-y={ry} scale={0.8} userData={LIVE}>
      <Static>
        <Part geo={geo} m={mat} />
      </Static>
      {/* la cloche du collier, et une clochette sous chaque sacoche : elles se balancent à chaque tintement */}
      <group ref={(g) => { bells.current[0] = g }} position={[1.14, 0.83, 0]}><Bell h={0.24} /></group>
      {[-1, 1].map((z, i) => (
        <group key={z} ref={(g) => { bells.current[i + 1] = g }} position={[-0.1, 0.36, z * 0.55]}><Bell h={0.15} /></group>
      ))}
    </group>
    </group>
  )
}

/** Un dromadaire de loin (une caravane sur une crête) : un corps, la bosse, le cou et la tête, quatre pattes droites. Trois volumes de base, rien de plus. */
export function FarCamel({ p, ry = 0, s = 1 }: { p: V3; ry?: number; s?: number }) {
  return (
    <group position={p} rotation-y={ry} scale={s}>
      <Part geo={SPH_LO} m={O.camelFar} scale={[0.85, 0.36, 0.34]} p={[0, 1.35, 0]} castShadow={false} />
      <Part geo={SPH_LO} m={O.camelFar} scale={[0.26, 0.32, 0.24]} p={[-0.1, 1.72, 0]} castShadow={false} />
      <Part geo={cyl(0.1, 0.17, 0.85, 7)} m={O.camelFar} p={[0.95, 1.8, 0]} rotation-z={-0.35} castShadow={false} />
      <Part geo={SPH_LO} m={O.camelFar} scale={[0.22, 0.11, 0.1]} p={[1.28, 2.2, 0]} rotation-z={-0.25} castShadow={false} />
      {[[0.6, 0.2], [0.6, -0.2], [-0.6, 0.2], [-0.6, -0.2]].map(([x, z], i) => <Part key={i} geo={cyl(0.07, 0.05, 1.1, 6)} m={O.camelFar} p={[x, 0.55, z]} castShadow={false} />)}
    </group>
  )
}
