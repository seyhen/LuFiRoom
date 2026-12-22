import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { ExtrudeGeometry, Object3D, Path, Quaternion, Shape, Vector3, type Group, type Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { TAU, approach } from '../../math'
import { Batch, Part, SPH, cyl, noRay, type V3 } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { LIVE, Static } from '../Static'
import { seeded } from '../paint'
import { I } from './materials'
import { useBaked, WOODY } from './models'
import { SPH_LO } from './spheres'

const HOLE = 0.3
const TOP = 0.07 // le dessus de la glace dégagée
const WATER = 0.035 // l'eau, au fond du trou (la paroi de glace se voit entre les deux)
/** Le bord de la plaque de glace dégagée (rayon selon l'angle) : un rond qui ondule, comme dégagé à la pelle. */
const edge = (t: number) => 0.7 + 0.06 * Math.sin(3 * t + 1) + 0.04 * Math.sin(5 * t)
// La canne : le manche posé sur la glace, le corps qui passe dans le support en X, le scion au-dessus du trou.
const ROD = { p: [0.72, 0.1, -0.38] as V3, ry: 0.534, rz: -0.531, butt: 0.55, tip: 0.3 }
const FLOAT = { x: 0.06, z: 0.02 }
const UP = new Vector3(0, 1, 0), q = new Quaternion(), a = new Vector3(), b = new Vector3()

function sheetGeometry() {
  const s = new Shape(), n = 64
  for (let i = 0; i <= n; i++) {
    const t = (i / n) * TAU, r = edge(t)
    i ? s.lineTo(Math.cos(t) * r, -Math.sin(t) * r) : s.moveTo(Math.cos(t) * r, -Math.sin(t) * r)
  }
  const hole = new Path()
  hole.absarc(0, 0, HOLE, 0, TAU, true)
  s.holes.push(hole)
  const g = new ExtrudeGeometry(s, { depth: TOP - 0.03, bevelEnabled: true, bevelThickness: 0.013, bevelSize: 0.02, bevelSegments: 2, curveSegments: 48 })
  g.rotateX(-Math.PI / 2)
  g.translate(0, 0.017, 0)
  // les UV du dessus suivent la pièce : la texture (centrée sur le trou) couvre la plaque
  const p = g.attributes.position, uv = g.attributes.uv
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / 1.6 + 0.5, p.getZ(i) / 1.6 + 0.5)
  return g
}

/**
 * Le coin de pêche, au devant à droite : un trou percé dans la glace du lac. Autour, la glace a été dégagée à la pelle (une plaque
 * bleue et vernie, ses fêlures et ses bulles) et la neige repoussée en bourrelet ; le trou a sa paroi de glace, l'eau sombre plus bas,
 * des éclats de glace qui flottent, l'ombre d'un poisson qui tourne. La canne (manche de liège, moulinet, scion rouge) repose dans
 * son support en X, son drapeau orange d'alerte replié ; la tarière qui a percé le trou est plantée dans la neige, la boîte d'appâts
 * ouverte et l'écumoire posées sur la glace.
 * Quand le son joue, le flotteur danse sur le clapotis ; à chaque bulle qu'on entend (`pulses.icehole`), un rond s'élargit, le
 * flotteur plonge, le scion plie et le drapeau se dresse en tremblant.
 */
export function FishingHole({ position }: { position: V3 }) {
  const g = useRef<Group>(null!), float = useRef<Group>(null!), ring = useRef<Mesh>(null!), fish = useRef<Group>(null!), line = useRef<Mesh>(null!)
  const tip = useRef<Group>(null!), tipEnd = useRef<Object3D>(null!), flag = useRef<Group>(null!)
  const st = useRef({ seen: useStore.getState().pulses.icehole ?? 0, t: 9, ph: 0, k: 0, swim: 0, flag: 0 })
  const sheet = useMemo(sheetGeometry, [])
  // les éclats de glace qui flottent dans le trou (le bourrelet de neige est dans le modèle)
  const slush = useMemo(() => {
    const r = seeded(41)
    return Array.from({ length: 7 }, () => {
      const t = r() * TAU, d = 0.06 + r() * 0.17, w = 0.012 + r() * 0.02
      return { p: [Math.cos(t) * d, WATER + 0.003, Math.sin(t) * d] as V3, s: [w, 0.004, w * 0.8] as V3, r: [0, r() * TAU, 0] as V3 }
    })
  }, [])
  const [geo, m] = useBaked('fishing', WOODY, 1.03)
  useSquash('icehole', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, store = useStore.getState(), on = isActive(store, 'icehole')
    const n = store.pulses.icehole ?? 0
    if (n !== s.seen) {
      s.seen = n
      if (on && !reduceMotion) {
        s.t = 0
        s.flag = 1
      }
    }
    s.t += dt
    s.k = approach(s.k, on ? 1 : 0, dt)
    if (!reduceMotion) {
      s.ph += dt * 1.6
      s.swim += dt * (0.25 + s.k * 0.2)
    }
    // la touche : le flotteur plonge, le scion plie un instant
    const bite = s.t < 0.6 ? Math.sin((s.t / 0.6) * Math.PI) : 0
    float.current.position.y = WATER + 0.012 + Math.sin(s.ph) * 0.007 * s.k - bite * 0.025
    float.current.rotation.z = Math.sin(s.ph * 0.7) * 0.15 * s.k
    tip.current.rotation.z = -bite * 0.22 - Math.sin(s.ph) * 0.02 * s.k
    // le drapeau se dresse et tremble, puis se replie lentement
    s.flag = Math.max(0, s.flag - dt * 0.12)
    const up = Math.min(1, s.flag * 3)
    flag.current.rotation.z = (1 - up) * 1.35 + Math.sin(s.t * 14) * Math.exp(-s.t * 3) * 0.25 * up
    // la ligne, du bout du scion au flotteur
    tipEnd.current.getWorldPosition(a)
    g.current.worldToLocal(a)
    b.set(FLOAT.x, float.current.position.y + 0.05, FLOAT.z)
    line.current.position.copy(a).add(b).multiplyScalar(0.5)
    line.current.quaternion.copy(q.setFromUnitVectors(UP, b.clone().sub(a).normalize()))
    line.current.scale.set(1, a.distanceTo(b), 1)
    // le poisson tourne en rond sous la glace, la tête dans le sens de la nage
    fish.current.position.set(Math.cos(s.swim) * 0.15, 0, Math.sin(s.swim) * 0.15)
    fish.current.rotation.y = -s.swim
    // le rond dans l'eau : il s'élargit et s'efface en une seconde et demie
    const r = Math.min(1, s.t / 1.5)
    ring.current.scale.setScalar(0.06 + r * 0.5)
    I.ring.opacity = s.t < 1.5 ? (1 - r) * 0.7 : 0
  })
  return (
    <group ref={g} userData={{ id: 'icehole' }} position={position}>
      <Static>
        {/* la plaque de glace dégagée, et la neige repoussée en bourrelet tout autour */}
        <mesh geometry={sheet} material={I.lakeIce} castShadow receiveShadow />
        {/* la paroi du trou, dans l'épaisseur de la glace, et son bord arrondi */}
        <mesh material={I.holeWall} position={[0, (TOP + WATER) / 2, 0]}>
          <cylinderGeometry args={[HOLE, HOLE, TOP - WATER, 32, 1, true]} />
        </mesh>
        <Part m={I.iceRim} p={[0, TOP, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[HOLE, 0.016, 8, 40]} />
        </Part>
        {/* le modèle Blender (fishing.py) : bourrelet de neige, éclats, tarière, support et canne, boîte d'appâts, écumoire */}
        <Part geo={geo} m={m} />
        {/* le support en X de la canne, posé sur la glace */}
        <group position={[0.5, TOP, -0.25]} rotation-y={0.55}>
          {/* le drapeau d'alerte : sa tige de ressort, replié contre le support */}
          <group ref={flag} position={[0, 0.07, 0.03]} userData={LIVE}>
            <Part geo={cyl(0.006, 0.006, 0.3, 5)} m={I.darkSteel} p={[0, 0.15, 0]} castShadow={false} />
            <mesh material={I.flag} position={[0.05, 0.27, 0]}>
              <planeGeometry args={[0.1, 0.07]} />
            </mesh>
          </group>
        </group>
      </Static>
      {/* l'eau au fond du trou, les éclats qui flottent, l'ombre du poisson juste sous la surface */}
      <mesh material={I.holeWater} position={[0, WATER, 0]} rotation-x={-Math.PI / 2} receiveShadow>
        <circleGeometry args={[HOLE, 36]} />
      </mesh>
      <Batch geo={SPH_LO} m={I.snow} items={slush} />
      <group ref={fish} position={[0, WATER + 0.002, 0]}>
        <mesh material={I.fishShadow} rotation-x={-Math.PI / 2} scale={[0.045, 0.12, 1]} raycast={noRay}>
          <circleGeometry args={[1, 16]} />
        </mesh>
        <mesh material={I.fishShadow} position={[0, 0, -0.135]} rotation={[-Math.PI / 2, 0, -Math.PI / 2]} scale={[0.05, 0.05, 1]} raycast={noRay}>
          <circleGeometry args={[1, 3]} />
        </mesh>
      </group>
      <mesh ref={ring} material={I.ring} position={[FLOAT.x, WATER + 0.004, FLOAT.z]} rotation-x={-Math.PI / 2} raycast={noRay}>
        <planeGeometry args={[1, 1]} />
      </mesh>
      {/* la canne : le manche de liège, le moulinet, le corps rouge ; le scion qui plie, et son bout, d'où part la ligne */}
      <group position={ROD.p} rotation={[0, ROD.ry, ROD.rz]}>
        <group ref={tip} position={[-ROD.butt, 0, 0]}>
          <Part geo={cyl(0.004, 0.007, ROD.tip, 6)} m={I.rust} p={[-ROD.tip / 2, 0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
          <Part m={I.steel} p={[-ROD.tip + 0.01, -0.008, 0]} rotation-y={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.007, 0.0018, 4, 8]} />
          </Part>
          <object3D ref={tipEnd} position={[-ROD.tip, 0, 0]} />
        </group>
      </group>
      {/* la ligne */}
      <mesh ref={line} material={I.thread}>
        <cylinderGeometry args={[0.0045, 0.0045, 1, 5]} />
      </mesh>
      {/* le flotteur, rouge dessus, blanc dessous, sa petite antenne */}
      <group ref={float} position={[FLOAT.x, WATER + 0.012, FLOAT.z]}>
       <Static>
        <Part geo={SPH} m={I.woolRed} scale={[0.035, 0.03, 0.035]} p={[0, 0.012, 0]} castShadow={false} />
        <Part geo={SPH} m={I.enamel} scale={[0.034, 0.022, 0.034]} p={[0, -0.006, 0]} castShadow={false} />
        <Part geo={cyl(0.008, 0.008, 0.05, 6)} m={I.ink} p={[0, 0.045, 0]} castShadow={false} />
       </Static>
      </group>
    </group>
  )
}

